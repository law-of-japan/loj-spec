"""Audit specification artifacts; NOT a general loj L1 validator.

Positive source traces are compared with independently authored expected trees.
Negative L1 fixture semantics require a future implementation adapter/review.
"""
import json
import posixpath
import re
import unicodedata
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from jsonschema import Draft202012Validator, FormatChecker
from markdown_it import MarkdownIt
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[1]
MD = MarkdownIt("commonmark")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    def pairs(values):
        result = {}
        for key, value in values:
            require(key not in result, "Duplicate JSON key: " + key)
            result[key] = value
        return result
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=pairs)


def load_yaml(raw):
    """A deliberately restricted YAML 1.2 JSON-data-model loader, not PyYAML 1.1 resolution."""
    for token in yaml.scan(raw):
        require(not isinstance(token, (yaml.tokens.AliasToken, yaml.tokens.AnchorToken,
                                       yaml.tokens.TagToken, yaml.tokens.DirectiveToken)), "MAN-01: YAML extension")
    root = yaml.compose(raw, Loader=yaml.BaseLoader)

    def convert(node):
        if isinstance(node, yaml.MappingNode):
            result = {}
            for key, value in node.value:
                require(isinstance(key, yaml.ScalarNode), "MAN-01: non-string key")
                require(key.value not in result and key.value != "<<", "MAN-01: duplicate/merge key")
                result[key.value] = convert(value)
            return result
        if isinstance(node, yaml.SequenceNode):
            return [convert(value) for value in node.value]
        require(isinstance(node, yaml.ScalarNode), "MAN-01: empty document")
        value = node.value
        if node.style is None:
            require(not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value), "MAN-01: quote dates")
            if value in ("true", "false", "null") or re.fullmatch(r"-?(0|[1-9][0-9]*)(\.[0-9]+)?([eE][+-]?[0-9]+)?", value):
                return json.loads(value)
        return value
    return convert(root)


def check_bytes(raw):
    text = raw.decode("utf-8", errors="strict")
    require(bool(raw) and not raw.startswith(b"\xef\xbb\xbf") and "\x00" not in text,
            "BASIC-02: empty/BOM/NUL")
    require("\r" not in text.replace("\r\n", ""), "BASIC-02: bare CR")
    return text


def path_ok(path):
    if not re.fullmatch(r"(?:[A-Za-z0-9_.-]+/)*[A-Za-z0-9_.-]+\.md", path):
        return False
    reserved = re.compile(r"^(con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\.|$)", re.I)
    return all(part not in (".", "..") and not part.endswith(".") and not reserved.match(part)
               for part in path.split("/"))


def line_version(raw):
    """VAL-04 (common/v1alpha3): read the version of a YAML file that breaks CORE-03 from its schemaVersion lines.

    Returns None when there is no such line, the lines have different values, or one holds undecodable bytes or a
    NUL (unprocessable)."""
    if raw.startswith(b"\xef\xbb\xbf"):
        raw = raw[3:]
    lines = [line for line in re.split(rb"\r\n|\n|\r", raw) if line.startswith(b"schemaVersion:")]
    values = set()
    for line in lines:
        if b"\x00" in line:
            return None
        try:
            value = line[len(b"schemaVersion:"):].decode("utf-8", errors="strict").strip(" \t")
        except UnicodeError:
            return None
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
            value = value[1:-1]
        values.add(value)
    return values.pop() if len(values) == 1 else None


def inspect_manifest(path, validator, version="loj/v1alpha1"):
    raw = path.read_bytes()
    try:
        text = check_bytes(raw)
    except (ValueError, UnicodeError):
        return ["BASIC-02" if line_version(raw) == version else "BASIC-01"], None
    try:
        man = load_yaml(text)
    except (ValueError, yaml.YAMLError):
        # The published common versions do not say how the version of such a file is read.
        unread = version == "loj/v1alpha4" and line_version(raw) != version
        return ["BASIC-01" if unread else "MAN-01"], None
    if isinstance(man, dict) and man.get("schemaVersion") != version:
        return ["BASIC-01"], man
    if list(validator.iter_errors(man)):
        return ["MAN-01"], man
    issues, seen, inodes, parents = [], set(), set(), []
    declared = ["main"]
    for field, prefix in [("supplements", "supplement/"), ("appendices", "appendix/")]:
        keys = [value["key"] for value in man.get(field, [])]
        if len(keys) != len(set(keys)):
            issues.append("MAN-03")
        declared += [prefix + key for key in keys]
    for doc in man["documents"]:
        name = doc["path"]
        if not path_ok(name) or name.lower() in seen:
            issues.append("MAN-02")
            continue
        seen.add(name.lower())
        target = path.parent / name
        # Check each component for both POSIX symlinks and Windows reparse points.
        current = path.parent
        bad = False
        for part in name.split("/"):
            current = current / part
            if current.exists() or current.is_symlink():
                stat = current.lstat()
                bad |= current.is_symlink() or bool(getattr(stat, "st_file_attributes", 0) & 0x400)
        if bad or not target.is_file() or path.parent.resolve() not in target.resolve().parents:
            issues.append("MAN-02")
            continue
        stat = target.stat()
        inode = (stat.st_dev, stat.st_ino)
        if inode in inodes:
            issues.append("MAN-02")
        inodes.add(inode)
        try:
            check_bytes(target.read_bytes())
        except (UnicodeError, ValueError):
            issues.append("BASIC-02")
        if not parents or parents[-1] != doc["parent"]:
            parents.append(doc["parent"])
    if parents != declared:
        issues.append("MAN-03")
    return issues, man


RANK = {"Part": 1, "Chapter": 2, "Section": 3, "Subsection": 4, "Division": 5, "Article": 6}
TEXT_KINDS = {"Paragraph", "Item", "Subitem", "AppendedMaterial"}
TEXT_KINDS_V2 = TEXT_KINDS | {"List", "Cell", "Preamble", "EnactStatement", "Toc", "Amendment", "AmendmentContent"}
# FIG-01, DIR-02 of loj/v1alpha4: a figure is one marker line without a close; the kinds that may hold one,
# outside the content of an amendment.
FIGURE_PARENTS = {"Paragraph", "Item", "Subitem", "AppendedMaterial"}
CONTAINERS_V2 = {"paragraph": "Paragraph", "item": "Item", "subitem": "Subitem", "list": "List", "table": "Table", "row": "Row",
                 "cell": "Cell", "preamble": "Preamble", "enact-statement": "EnactStatement", "toc": "Toc",
                 "amendment": "Amendment", "amendment-content": "AmendmentContent"}
# DISP-01: iroha subitem display numbers, valued by their position in this sequence (1..47).
IROHA = "イロハニホヘトチリヌルヲワカヨタレソツネナラムウヰノオクヤマケフコエテアサキユメミシヱヒモセス"


def japanese(value):
    digits = "一二三四五六七八九"
    result = ""
    for unit, glyph in [(1000, "千"), (100, "百"), (10, "十"), (1, "")]:
        digit, value = divmod(value, unit)
        if digit:
            result += ("" if digit == 1 and unit > 1 else digits[digit - 1]) + glyph
    return result


JAPANESE = {japanese(value): str(value) for value in range(1, 10000)}


def subitem_display_kind(value):
    """DISP-01 (v1alpha2): kind of an iroha or parenthesized subitem display number, else None."""
    if len(value) == 1 and value in IROHA:
        return "iroha"
    if re.fullmatch(r"（[1-9][0-9]{0,3}）", value):
        return "parenAscii"
    if re.fullmatch(r"（[１-９][０-９]{0,3}）", value):
        return "parenFullwidth"
    return None


def normalized_display(value, kind, v2=False, ranked_items=False):
    if ranked_items and kind == "Item" and value.startswith("第"):
        component = value[1:]
        if component not in JAPANESE:
            raise ValueError("Invalid ranked item number: " + value)
        return JAPANESE[component]
    if v2 and kind == "Subitem":
        display_kind = subitem_display_kind(value)
        if display_kind == "iroha":
            return str(IROHA.index(value) + 1)
        if display_kind:
            return str(int(value[1:-1]))
    parts = []
    for part in re.split("[のノ]" if v2 else "の", value):
        if re.fullmatch(r"[1-9][0-9]{0,3}", part):
            parts.append(part)
        elif kind != "Subitem" and re.fullmatch(r"[１-９][０-９]{0,3}", part):
            parts.append(str(int(part)))
        elif kind not in ("Paragraph", "Subitem") and part in JAPANESE:
            parts.append(JAPANESE[part])
        else:
            raise ValueError("Invalid display number: " + value)
    return "-".join(parts)


def caption_balanced(value):
    """HEAD-01 (v1alpha2): the opening "（" pairs with the final "）" and every parenthesis nests."""
    depth = 0
    for i, char in enumerate(value):
        depth += {"（": 1, "）": -1}.get(char, 0)
        if depth < 0 or depth == 0 and i < len(value) - 1:
            return False
    return depth == 0 and len(value) > 2


NUMERAL = "[0-9０-９一二三四五六七八九十百千]+"
ARTICLE_NUMBER = "第" + NUMERAL + "[条條](?:[のノ]" + NUMERAL + ")*"
RANGE_LABEL = re.compile("(" + ARTICLE_NUMBER + ")(及び|及ヒ|乃至|から)(" + ARTICLE_NUMBER + ")(まで)?")


def number_key(number):
    """HEAD-04 number order: components compared as numbers; a number precedes its own extensions."""
    return tuple(int(x) for x in number.split("-"))


def article_range(display, number):
    """HEAD-04 (v1alpha2): the (start, end) keys of a deleted article with a range label, checked against its number."""
    match = RANGE_LABEL.fullmatch(display)
    require(bool(match) and (match[2] == "から") == bool(match[4]), "Invalid range label: " + display)
    ends = []
    for label in (match[1], match[3]):
        part = re.fullmatch("第(" + NUMERAL + ")[条條]((?:[のノ]" + NUMERAL + ")*)", label)
        ends.append(normalized_display(part[1] + part[2], "Article", True))
    require(":".join(ends) == number, "Range number mismatch: " + display)
    start, end = (number_key(x) for x in ends)
    require(start < end, "Range start must precede its end (HEAD-04): " + display)
    return start, end


def nodes(node):
    yield node
    for child in node["content"]:
        if "kind" in child:
            yield from nodes(child)


def check_tree(ast, man, v2=False):
    require(ast["law"] == man["law"], "AST metadata differs from Manifest")
    seen = set()
    lid = ast["law"]["id"]
    scopes = [("MainProvision", lid + "/main")]
    scopes += [("SupplementaryProvision", lid + "/supplement/" + x["key"]) for x in man.get("supplements", [])]
    scopes += [("AppendedMaterial", lid + "/appendix/" + x["key"]) for x in man.get("appendices", [])]
    root = ast["root"]
    require(root["kind"] == "Law" and root["id"] == lid and root["display"] == ast["law"]["title"], "Bad root")
    top = [(c.get("kind"), c.get("id")) for c in root["content"]]
    if v2:
        lead = [x for x in [("EnactStatement", lid + "/enact-statement"), ("Toc", lid + "/toc"),
                            ("Preamble", lid + "/preamble")] if x in top]
        scopes = lead + scopes
    require(top == scopes, "Scope order")
    text_kinds = TEXT_KINDS_V2 if v2 else TEXT_KINDS
    spans = {}  # HEAD-02: article numbers (ranges included) per scope must not overlap.

    def visit(node, parent=None, scope=None, quoted=False):
        kind, ident = node["kind"], node["id"]
        require(ident not in seen, "Duplicate ID: " + ident)
        seen.add(ident)
        if kind in ("MainProvision", "SupplementaryProvision", "AppendedMaterial"):
            scope = ident
        elif kind in ("EnactStatement", "Preamble", "Toc"):
            require(node["number"] is None and node["display"] == "", "Preamble/enact/toc fields")
        elif kind == "AmendmentContent":
            # AMEND-01/02: the content of an amendment is a scope of its own for its divisions and articles.
            require(parent["kind"] == "Amendment" and ident == parent["id"] + "/content" and node["number"] is None
                    and node["display"] == "", "Amendment content ID/fields: " + ident)
            scope, quoted = ident, True
        elif kind == "Row":
            require(ident == parent["id"] + "/row/" + node["key"] and node["number"] is None, "Row ID: " + ident)
        elif kind == "Cell":
            position = str([c["id"] for c in parent["content"] if "kind" in c].index(ident) + 1)
            require(node["number"] == position and ident == parent["id"] + "/cell/" + position, "Cell ID: " + ident)
        elif parent:
            prefix = scope if kind == "Article" else parent["id"]
            level = str(node["level"]) + "/" if kind == "Subitem" else ""
            require(ident == prefix + "/" + kind.lower() + "/" + level + node["number"], "ID derivation: " + ident)
        content = node["content"]
        children = [c for c in content if "kind" in c]
        texts = [c["text"] for c in content if "text" in c]
        require(not texts or kind in text_kinds, "Text in structural parent")
        require(all(not ("text" in x and "text" in y) for x, y in zip(content, content[1:])), "Adjacent text")
        implicit = kind == "Amendment" and node.get("instruction") == "implicit"
        if kind in text_kinds and not (kind in ("AmendmentContent", "AppendedMaterial") and children) and not implicit:
            require(bool("".join(texts).strip()), "Empty body")
        if kind in ("List", "Cell", "Preamble", "EnactStatement", "Toc"):
            require(not children and len(texts) == 1, "Text-only container")
        if v2:
            # AMEND-01: an implicit amendment never directly follows another implicit one (no non-blank text between).
            previous = None
            for c in content:
                if c.get("kind") == "Amendment":
                    require(not (c.get("instruction") == "implicit" and previous == "implicit"),
                            "Adjacent implicit amendments: " + c["id"])
                    previous = c.get("instruction")
                elif "kind" in c or c["text"].strip():
                    previous = None
            # LIST-01: lists are numbered by their order among the sibling lists, 1..n, and carry no display number.
            lists = [c for c in children if c["kind"] == "List"]
            require([c["number"] for c in lists] == [str(i) for i in range(1, len(lists) + 1)]
                    and all(c["display"] == "" for c in lists), "List order/display: " + ident)
            # LIST-02: an item or subitem never shares its parent with a list (outside an amendment content).
            require(kind == "AmendmentContent" or not lists or
                    all(c["kind"] not in ("Item", "Subitem") for c in children), "Items/subitems mixed with lists: " + ident)
        if kind == "Table":
            headers = ["role" in c for c in children]
            require(headers == sorted(headers, reverse=True), "Non-leading header row: " + ident)
        if kind in ("Table", "Row"):
            require(bool(children) and all(c["kind"] == ("Row" if kind == "Table" else "Cell") for c in children),
                    "Table rows/cells")
            require(node["display"] == "", "Table display")
        if kind in RANK and kind != "Article" or kind in ("MainProvision", "SupplementaryProvision"):
            require(bool(children), "Empty structural container")
        figures = [c for c in children if c["kind"] == "Figure"]
        require(not figures or man["schemaVersion"] == "loj/v1alpha4" and kind in FIGURE_PARENTS and not quoted,
                "Figure parent: " + ident)
        require([c["number"] for c in figures] == [str(i) for i in range(1, len(figures) + 1)], "Figure order: " + ident)
        if kind == "Figure":
            require(not content and node["display"] == "", "Figure with content or display: " + ident)
        # The rules below on the kinds of children do not concern figures.
        children = [c for c in children if c["kind"] != "Figure"]
        child_kinds = [c["kind"] for c in children]
        if kind in RANK and kind != "Article":
            require(all(RANK.get(k, 0) > RANK[kind] for k in child_kinds), "Rank constraint")
        elif kind == "MainProvision":
            # PARA-03 (v1alpha2): the article form or the paragraph form, never mixed.
            require(all(k in RANK for k in child_kinds) or (v2 and all(k == "Paragraph" for k in child_kinds)),
                    "Main children")
        elif kind == "SupplementaryProvision":
            require(all(k in RANK for k in child_kinds) or all(k == "Paragraph" for k in child_kinds), "Supplement mode")
            require(bool(re.fullmatch("附\u3000*則", node["display"])) if v2 else node["display"] == "附則",
                    "Supplement label")
        elif kind == "Article":
            require((node["status"] == "deleted" and not content) or
                    (node["status"] == "active" and bool(children) and all(k == "Paragraph" for k in child_kinds)), "Article children")
        elif kind == "Paragraph":
            require(all(k == "Item" or v2 and k in ("List", "Table", "Amendment") for k in child_kinds), "Paragraph children")
        elif kind in ("Item", "Subitem"):
            next_level = 1 if kind == "Item" else node["level"] + 1
            require(all(c["kind"] == "Subitem" and c["level"] == next_level or v2 and c["kind"] in ("List", "Table", "Amendment")
                        for c in children), "Subitem children")
            if v2:
                kinds = {subitem_display_kind(c["display"]) or "decimal" for c in children if c["kind"] == "Subitem"}
                require(len(kinds) <= 1, "Sibling subitem displays mix character kinds (DISP-01): " + ident)
        elif kind == "Amendment":
            # AMEND-01: instruction text first, then exactly one content, nothing after it; never inside a content.
            # With instruction=implicit there is no instruction text: the content is all there is.
            require(not quoted and child_kinds == ["AmendmentContent"] and "kind" in content[-1]
                    and node["display"] == "" and node.get("instruction") in ("explicit", "implicit")
                    and (len(content) == 1 if implicit else "text" in content[0]), "Amendment shape: " + ident)
        elif kind == "AmendmentContent":
            # AMEND-02: exactly one group, or text only.
            groups = [all(k in RANK for k in child_kinds), all(k == "Paragraph" for k in child_kinds),
                      all(k == "Item" for k in child_kinds), all(k == "Table" for k in child_kinds),
                      all(k == "List" for k in child_kinds),
                      all(k == "Subitem" for k in child_kinds) and len({c["level"] for c in children}) == 1]
            require((bool(children) and not texts and any(groups)) or (not children and len(texts) == 1),
                    "Amendment content group: " + ident)
            kinds = {subitem_display_kind(c["display"]) or "decimal" for c in children if c["kind"] == "Subitem"}
            require(len(kinds) <= 1, "Sibling subitem displays mix character kinds (DISP-01): " + ident)
        elif kind == "AppendedMaterial":
            if man["schemaVersion"] in ("loj/v1alpha3", "loj/v1alpha4"):
                require(all(k == "Table" for k in child_kinds), "Appendix children")
                require([c["number"] for c in children] == [str(i) for i in range(1, len(children) + 1)],
                        "Appendix table order")
            else:
                require(not children, "Opaque appendix children")
        if kind == "MainProvision":
            require(node["display"] == "", "Main display")
        if v2 and kind == "Article" and ":" in node["number"]:
            require(node["status"] == "deleted", "Range label on an active article (HEAD-04): " + ident)
            start, end = article_range(node["display"], node["number"])
        elif kind == "Article":
            require(":" not in node["number"], "Range number outside loj/v1alpha2: " + ident)
            start = end = number_key(node["number"])
        if kind == "Article":
            for low, high in spans.setdefault(scope, []):
                require(end < low or high < start, "Overlapping article numbers (HEAD-02): " + ident)
            spans[scope].append((start, end))
        if kind in RANK and man["schemaVersion"] == "loj/v1alpha4" and not heading_matches(node, v2):
            # HEAD-05: a heading marker gives the kind and number; the label is kept as written.
            require(":" not in node["number"] and node["display"].strip() != "" and "\n" not in node["display"],
                    "Heading marker label (HEAD-05): " + ident)
        elif kind in RANK and not (kind == "Article" and ":" in node["number"]):
            match = heading_label(kind, node["display"], v2)
            require(bool(match), "Invalid heading display")
            if kind == "Article" and match[3]:
                if v2:
                    require(caption_balanced(match[3]),
                            "Article caption: the opening parenthesis must pair with the final one, all nested")
                else:
                    require(bool(re.fullmatch(r"（[^（）]+）", match[3])), "Article caption: no parentheses inside (v1alpha1)")
            require(normalized_display(match[1] + match[2], kind, v2) == node["number"], "Heading number mismatch")
        if kind == "Paragraph" and v2:
            require(node["numbering"] in ("explicit", "implicit"), "Paragraph numbering")
        if kind == "Table":
            require(ident == parent["id"] + "/table/" + node["number"], "Table ID: " + ident)
        if kind in ("Paragraph", "Item", "Subitem"):
            first = texts[0].lstrip("\r\n")
            if "caption" in node:
                # PARA-02: the caption line is the first nonblank line of the text; the display is checked on the next one.
                line, _, rest = first.partition("\n")
                require(line.rstrip("\r") == node["caption"] and caption_balanced(node["caption"]),
                        "Paragraph caption must be the balanced first line of the text (PARA-02): " + ident)
                first = rest.lstrip("\r\n")
                require(first.strip() != "", "Paragraph caption needs a body line before any child (PARA-02): " + ident)
            if node.get("numbering") == "implicit":
                require(node["display"] == "", "Implicit paragraph display")
            elif node["display"]:
                separated = first.startswith(node["display"] + " ") or first.startswith(node["display"] + "　")
                # DISP-01 of loj/v1alpha4: a display number with no separator (display-length) is followed on the
                # same line by a nonblank body.
                joined = (man["schemaVersion"] == "loj/v1alpha4" and first.startswith(node["display"])
                          and first[len(node["display"]):].partition("\n")[0].strip() != "")
                require(separated or joined, "Display/body differs")
                number = normalized_display(node["display"], kind, v2, ranked_items=man["schemaVersion"] in ("loj/v1alpha3", "loj/v1alpha4"))
                require(number == node["number"], "Display number mismatch")
            else:
                require(kind == "Paragraph" and node["number"] == "1", "Required display")
        for child in content:
            if "kind" in child:
                visit(child, node, scope, quoted)
    visit(root)
    return seen


def heading_label(kind, display, v2):
    """HEAD-01: the match of a division or article label of this kind, else None."""
    unit = {"Part": "編", "Chapter": "章", "Section": "節", "Subsection": "款", "Division": "目", "Article": "条"}[kind]
    if v2 and kind == "Article":
        unit = "[条條]"
    sep = "[のノ]" if v2 else "の"
    tail = r"(（[^\r\n]+）)?" if kind == "Article" else r"[ 　][^\r\n]+"
    return re.fullmatch("第(.+?)" + unit + r"((?:" + sep + r"[^ 　（）]+)*)" + tail, display)


def heading_matches(node, v2):
    """HEAD-05: whether the label is in the HEAD-01 form of the node's kind with its number (so no heading marker).
    Range labels (HEAD-04) are their own form and never take a marker."""
    if node["kind"] == "Article" and ":" in node["number"]:
        return True
    match = heading_label(node["kind"], node["display"], v2)
    if not match or (node["kind"] == "Article" and match[3] and not caption_balanced(match[3])):
        return False
    try:
        return normalized_display(match[1] + match[2], node["kind"], v2) == node["number"]
    except ValueError:
        return False


def display_length(node):
    """DISP-01 of loj/v1alpha4: the display-length a marker carries, or None when the display number is
    followed by a space (or the node has no display number)."""
    texts = [c["text"] for c in node["content"] if "text" in c]
    if not node.get("display") or not texts:
        return None
    first = texts[0].lstrip("\r\n")
    if "caption" in node:
        first = first.partition("\n")[2].lstrip("\r\n")
    after = first[len(node["display"]):len(node["display"]) + 1]
    return None if after in (" ", "\u3000") else str(len(node["display"]))


def marker_attrs(kind, node):
    """Attributes a v1alpha2 marker carries for this node (defaults omitted)."""
    attrs = {}
    if kind in ("Paragraph", "Item", "Subitem", "List", "Table", "Amendment"):
        attrs["number"] = node["number"]
    if kind == "Subitem":
        attrs["level"] = str(node["level"])
    if kind == "Paragraph" and node["numbering"] == "implicit":
        attrs["numbering"] = "implicit"
    if kind == "Paragraph" and "caption" in node:
        attrs["caption"] = "present"
    if kind in ("Paragraph", "Item", "Subitem") and display_length(node):
        attrs["display-length"] = display_length(node)
    if kind == "Amendment" and node.get("instruction") == "implicit":
        attrs["instruction"] = "implicit"
    if kind == "Row":
        attrs["key"] = node["key"]
        if "role" in node:
            attrs["role"] = node["role"]
    for span in ("rowspan", "colspan"):
        if span in node:
            attrs[span] = str(node[span])
    return attrs


def expected_trace(node, v2=False):
    """Linear observations of a hand-authored tree, not an inferred AST."""
    result = []
    kind = node["kind"]
    names = {v: k for k, v in CONTAINERS_V2.items()}
    if v2 and kind in RANK and not heading_matches(node, v2):
        result.append(("label", {"kind": kind.lower(), "number": node["number"]}, node["id"]))
    if kind in RANK or kind in ("SupplementaryProvision", "AppendedMaterial"):
        result.append(("heading", node["display"], node["id"]))
    if kind == "Figure":
        result.append(("figure", node["number"], node["id"]))
    if v2 and kind in names:
        result.append(("open", (names[kind], marker_attrs(kind, node)), node["id"]))
    elif kind in ("Paragraph", "Item", "Subitem"):
        result.append(("open", (kind.lower(), node["number"], node.get("level")), node["id"]))
    if node.get("status") == "deleted":
        result.append(("deleted", "削除", node["id"]))
    for child in node["content"]:
        if "text" in child:
            result.append(("text", child["text"], None))
        else:
            result += expected_trace(child, v2)
    if v2 and kind in names:
        result.append(("close", names[kind], node["id"]))
    elif kind in ("Paragraph", "Item", "Subitem"):
        result.append(("close", kind.lower(), node["id"]))
    return result


# AST-01 of loj/v1alpha3: an inline link whose destination starts with lojref: (an L2 reference mark, REF-02) is
# replaced in text by its link text. Bounded to the positive fixtures: no title, no nested brackets or parentheses.
INLINE_MARK = re.compile(r"\[([^\[\]\n]+)\]\((?i:lojref:)([^()\s]*)\)")


CLAUSE_MARK = re.compile(r"(?<!!)\[([^\[\]\n]+)\]\((?i:lojxref:)([^()\s]*)\)")


# RUBY-01/02 of loj/v1alpha4: a ruby is replaced in text by its base; code spans are left alone. Bounded to the positive
# fixtures: no ruby in fenced or indented code, an HTML block, an image or an escape.
RUBY = re.compile(r"(`+)(?!`).*?(?<!`)\1(?!`)|<ruby>([^<>]+)<rt>([^<>]+)</rt></ruby>")


def strip_marks(line, clauses=False):
    if clauses:
        line = RUBY.sub(lambda m: m[0] if m[1] else m[2], line)
        line = CLAUSE_MARK.sub(r"\1", line)
    return INLINE_MARK.sub(r"\1", line)


def source_trace(path, man, v2=False, marks=False):
    """Bounded positive-fixture audit. Does not diagnose arbitrary invalid L1 input.
    With marks, remove L2 marks and, since loj/v1alpha4, clause marks (AST-01)."""
    trace, spans, open_stack = [], [], []
    seen_scopes = set()
    for doc in man["documents"]:
        raw = (path.parent / doc["path"]).read_bytes()
        text = raw.decode("utf-8")
        lines = text.splitlines(keepends=True)
        offsets, at = [], 0
        for line in lines:
            offsets.append(at)
            at += len(line.encode("utf-8"))
        protected, depth = set(), 0
        for token in MD.parse(text):
            if token.type in ("blockquote_open", "bullet_list_open", "ordered_list_open"):
                if token.map:
                    protected.update(range(*token.map))
            if token.type in ("fence", "code_block"):
                protected.update(range(*token.map))
            if token.type == "html_block" and not re.match(r"<!--\s*loj:", token.content, re.I):
                protected.update(range(*token.map))
        appendix = doc["parent"].startswith("appendix/")
        first_scope = doc["parent"] not in seen_scopes
        seen_scopes.add(doc["parent"])
        for i, line in enumerate(lines):
            clean = line.rstrip("\r\n")
            span = {"path": doc["path"], "start": offsets[i], "end": offsets[i] + len(line.encode("utf-8"))}
            heading = re.fullmatch(r"#{1,6} (.+)", clean) if i not in protected else None
            names = "|".join(CONTAINERS_V2) if v2 else "paragraph|item|subitem"
            marker = re.fullmatch(r"<!-- loj:(" + names + r")((?: [^ ]+)*) -->", clean) if i not in protected else None
            close = re.fullmatch(r"<!-- loj:end-(" + names + r") -->", clean) if i not in protected else None
            label = re.fullmatch(r"<!-- loj:heading((?: [^ ]+)*) -->", clean) if v2 and i not in protected else None
            figure = (re.fullmatch(r"<!-- loj:figure number=([^ ]+) -->", clean)
                      if man["schemaVersion"] == "loj/v1alpha4" and i not in protected else None)
            if appendix and not (first_scope and i == 0):
                heading = None
                if man["schemaVersion"] not in ("loj/v1alpha3", "loj/v1alpha4"):
                    marker = close = None
            # Directly inside an amendment content, a heading starts an article of the content (AMEND-02).
            in_content = v2 and bool(open_stack) and trace[open_stack[-1]][1][0] == "amendment-content"
            if figure:
                trace.append(("figure", figure[1])); spans.append(span)
            elif label:
                trace.append(("label", dict(pair.split("=", 1) for pair in label[1].split(" ") if pair))); spans.append(span)
            elif heading:
                trace.append(("heading", heading[1])); spans.append(span)
            elif marker:
                attrs = dict(pair.split("=", 1) for pair in marker[2].split(" ") if pair)
                if v2:
                    trace.append(("open", (marker[1], attrs)))
                else:
                    trace.append(("open", (marker[1], attrs["number"], int(attrs["level"]) if "level" in attrs else None)))
                spans.append(span)
                open_stack.append(len(spans) - 1)
            elif close:
                trace.append(("close", close[1])); spans.append(span)
                require(bool(open_stack), "Positive source has extra close")
                spans[open_stack.pop()]["end"] = span["end"]
            elif clean == "削除" and not appendix and (not open_stack or in_content and trace[-1][0] == "heading"):
                trace.append(("deleted", clean)); spans.append(span)
            elif in_content and trace[-1][0] == "deleted" and not clean.strip():
                pass  # HEAD-04/AMEND-02: the blank line after a deleted article in an amendment content separates it.
            elif open_stack or appendix:
                if trace and trace[-1][0] == "text":
                    trace[-1] = ("text", trace[-1][1] + (strip_marks(line, man["schemaVersion"] == "loj/v1alpha4") if marks else line))
                else:
                    trace.append(("text", strip_marks(line, man["schemaVersion"] == "loj/v1alpha4") if marks else line)); spans.append(span)
            else:
                require(not clean.strip(), "Positive source has unowned body: " + clean)
        require(not open_stack, "Positive source crosses file boundary")
    return trace, spans


def check_positive(path, man, expected, v2=False, marks=False):
    ids = check_tree(expected["ast"], man, v2)
    want = expected_trace(expected["ast"]["root"], v2)
    observed, spans = source_trace(path, man, v2, marks)
    if man["schemaVersion"] == "loj/v1alpha4":
        check_rubies(path, man, expected["ast"]["root"])
    require(observed == [(k, value) for k, value, _ in want], "Source/expected trace mismatch: " + str(path))
    by_id = {ident: span for (kind, _, ident), span in zip(want, spans) if kind in ("heading", "open", "figure")}
    for position in expected.get("positions", []):
        ident = position["nodeId"]
        require(ident in ids, "Position ID missing")
        require(by_id[ident] == {k: v for k, v in position.items() if k != "nodeId"},
                "Fixed byte position mismatch: " + str(position) + "; observed " + str(by_id[ident]))
    return len(ids)


def check_rubies(path, man, root):
    """RUBY-02 self-consistency of a positive: the rubies of the AST are those of the source, and lie on the text."""
    texts, listed = own_texts(root), []

    def visit(node):
        end = 0
        for ruby in node.get("rubies", []):
            start = ruby["offset"]
            require(start >= end, "Rubies out of order: " + node["id"])
            end = start + len(ruby["base"])
            require(texts[node["id"]][start:end] == ruby["base"], "Ruby base is not the text at offset: " + node["id"])
            listed.append((ruby["base"], ruby["text"]))
        for child in node["content"]:
            if "text" not in child:
                visit(child)

    visit(root)
    sources = [(path.parent / doc["path"]).read_text(encoding="utf-8") for doc in man["documents"]]
    written = [(m[2], m[3]) for source in sources for line in source.splitlines() for m in RUBY.finditer(line) if m[2]]
    require(sorted(listed) == sorted(written), "Rubies do not match the source: " + str(path))


def own_texts(node, found=None):
    """{node ID: the node's own text, its text children joined in order} (GLYPH-04, REF-07)."""
    found = {} if found is None else found
    found[node["id"]] = "".join(child["text"] for child in node["content"] if "text" in child)
    for child in node["content"]:
        if "text" not in child:
            own_texts(child, found)
    return found


def check_node_references(ident, path, man, expected):
    """REF-07/CONF-01 self-consistency of an L2 positive: the listed references are the inline marks of the source.

    The phrase each reference points at in its node's own text (as written in the expected AST) must be the link
    text of a mark, mark for mark, and a positive without marks expects L2 notApplicable. Whether a reference
    resolves is not judged here."""
    sources = [(path.parent / doc["path"]).read_text(encoding="utf-8") for doc in man["documents"]]
    link_texts = sorted(m[1] for source in sources for m in INLINE_MARK.finditer(source))
    texts = own_texts(expected["ast"]["root"])
    phrases = []
    for ref in expected.get("nodeReferences", []):
        place = ref["from"]
        require(place["node"] in texts, ident + " nodeReferences from an unknown node: " + place["node"])
        body = texts[place["node"]]
        require(place["offset"] + place["length"] <= len(body), ident + " nodeReferences outside the text: " + str(place))
        phrases.append(body[place["offset"]:place["offset"] + place["length"]])
    if "nodeReferences" in expected:
        require(sorted(phrases) == link_texts, ident + " nodeReferences do not match the marks of the source: "
                + str(sorted(phrases)) + " / " + str(link_texts))
    l2 = [r["result"] for r in expected.get("results", []) if r["check"] == "L2"]
    require((l2 == ["notApplicable"]) == (not link_texts), ident + " L2 notApplicable must match a source without marks")


def location_problem(law_path, man, location, rule=None):
    """SRC-01/CONF-01: an expected diagnostic location names a listed document, stays inside it,
    and covers one whole line (its line break included), or, for MAN-03 only, the whole file (a blank follow-up file).
    Returns None when the location is well formed; does not decide which line the rule points at.
    law.yaml is never named: its violations are Manifest violations, whose location SRC-01 does not fix.
    Empty files and bare CR line breaks never reach here (BASIC-02 rejects them at L0), so start < end and LF suffice."""
    name = location["path"]
    if name == "law.yaml":
        return "law.yaml has no fixed location (SRC-01: Manifest violations)"
    if name not in [doc["path"] for doc in man["documents"]]:
        return "unknown path " + name
    raw = (law_path.parent / name).read_bytes()
    start, end = location["start"], location["end"]
    if not 0 <= start < end <= len(raw):
        return "out of range"
    if (start and raw[start - 1:start] != b"\n") or (end < len(raw) and raw[end - 1:end] != b"\n"):
        return "not at line boundaries"
    if b"\n" in raw[start:end - 1] and not (rule == "MAN-03" and (start, end) == (0, len(raw))):
        return "more than one line"
    return None


L0_PASS = {"check": "L0", "result": "pass"}


SUITES = {"loj-glyphs/v1alpha3": ("loj-glyphs/v1alpha3", "glyph"),
          "loj-collation/v1alpha1": ("loj-collation/v1alpha1", "coll"),
          "loj/v1alpha4": ("v1alpha4", "pkg"), "common/v1alpha3": ("common/v1alpha3", "common"),
          "loj/v1alpha3": ("v1alpha3", "pkg"), "loj/v1alpha2": ("v1alpha2", "pkg"), "common/v1alpha1": ("common/v1alpha1", "common"),
          "loj-history/v1alpha1": ("loj-history/v1alpha1", "hist"), "loj-glyphs/v1alpha1": ("loj-glyphs/v1alpha1", "glyph"),
          "loj-glyphs/v1alpha2": ("loj-glyphs/v1alpha2", "glyph"),
          "loj-registry/v1alpha1": ("loj-registry/v1alpha1", "reg"), "loj-registry/v1alpha2": ("loj-registry/v1alpha2", "reg"),
          "loj-registry/v1alpha3": ("loj-registry/v1alpha3", "reg"),
          "loj-rebuild/v1alpha1": ("loj-rebuild/v1alpha1", "rebuild"),
          "loj-rebuild/v1alpha2": ("loj-rebuild/v1alpha2", "rebuild")}
# The common types each suite is checked with (spec/README.md, the table of versions used together).
SUITE_COMMON = {"loj-glyphs/v1alpha3": "common/v1alpha3", "loj-registry/v1alpha3": "common/v1alpha3",
                "loj-collation/v1alpha1": "common/v1alpha3",
                "loj/v1alpha4": "common/v1alpha3", "common/v1alpha3": "common/v1alpha3",
                "loj-rebuild/v1alpha2": "common/v1alpha2", "loj/v1alpha3": "common/v1alpha2"}
KIND_SCHEMAS = {"loj-glyphs/v1alpha3": "loj-glyphs/v1alpha3/glyphs.schema.json",
                "loj-history/v1alpha2": "loj-history/v1alpha2/history.schema.json",
                "loj-collation/v1alpha1": "loj-collation/v1alpha1/collation.schema.json",
                "loj/v1alpha4": "v1alpha4/manifest.schema.json",
                "loj/v1alpha3": "v1alpha3/manifest.schema.json", "loj/v1alpha2": "v1alpha2/manifest.schema.json", "loj-history/v1alpha1": "loj-history/v1alpha1/history.schema.json",
                "loj-glyphs/v1alpha1": "loj-glyphs/v1alpha1/glyphs.schema.json",
                "loj-glyphs/v1alpha2": "loj-glyphs/v1alpha2/glyphs.schema.json",
                "loj-registry/v1alpha1": "loj-registry/v1alpha1/record.schema.json",
                "loj-registry/v1alpha2": "loj-registry/v1alpha2/record.schema.json",
                "loj-registry/v1alpha3": "loj-registry/v1alpha3/record.schema.json",
                "loj-rebuild/v1alpha1": "loj-rebuild/v1alpha1/rebuild.schema.json",
                "loj-rebuild/v1alpha2": "loj-rebuild/v1alpha2/rebuild.schema.json"}


def all_schemas():
    schemas = {path.relative_to(ROOT / "schemas").as_posix(): read_json(path) for path in (ROOT / "schemas").rglob("*.json")}
    registry = Registry().with_resources((s["$id"], Resource.from_contents(s)) for s in schemas.values())
    validators = {}
    for name, value in schemas.items():
        Draft202012Validator.check_schema(value)
        validators[name] = Draft202012Validator(value, registry=registry, format_checker=FormatChecker())
    return validators


def next_rules():
    rules = set()
    for path in (ROOT / "spec").rglob("*.md"):
        if "v1alpha1" in path.relative_to(ROOT / "spec").parts[:1]:
            continue
        rules.update(re.findall(r"^## ([A-Z]+-\d+) ", path.read_text(encoding="utf-8"), re.M))
    return rules


def input_files(case):
    spec = case["input"]
    paths = [spec[key] for key in ("path", "registry", "bundle") if key in spec] + spec.get("repositories", [])
    return [ROOT / value for value in paths]


def schema_failures(folder, validators):
    """Schema-check every LoJ YAML file below a repository/registry input.

    Returns the number of files checked and, for each file that breaks the schema of its
    schemaVersion, its path and the first error message.
    """
    count, failures = 0, []
    # CORE-03: LoJ YAML files use the .yaml extension (load_yaml rejects other YAML forms).
    for path in sorted(folder.rglob("*.yaml")):
        raw = check_bytes(path.read_bytes())
        count += 1
        try:
            data = load_yaml(raw)
        except (ValueError, yaml.YAMLError) as error:
            # A file outside the YAML data model (CORE-03) fits no schema.
            failures.append((path, "not in the YAML data model: " + str(error).splitlines()[0]))
            continue
        version = data.get("schemaVersion") if isinstance(data, dict) else None
        if version not in KIND_SCHEMAS:
            # A missing or unknown schemaVersion has no schema to fit, so it counts as a schema failure.
            failures.append((path, "unknown schemaVersion: " + repr(version)))
            continue
        errors = list(validators[KIND_SCHEMAS[version]].iter_errors(data))
        if errors:
            failures.append((path, errors[0].message))
    return count, failures


def check_schema_mark(ident, case, inputs, validators):
    """CONF-01 (management info; see CONTRIBUTING): a case marked rejectedBy: schema has an input YAML file that breaks its schema;
    every input YAML file of any other case conforms to its schema. Returns the files checked."""
    count, failures = 0, []
    # Directory inputs hold the YAML files; file inputs are git bundles, whose YAML is not unpacked here.
    for path in inputs:
        if path.is_dir():
            checked, failed = schema_failures(path, validators)
            count += checked
            failures += failed
    if case.get("rejectedBy") == "schema":
        require(bool(failures), ident + " is marked rejectedBy: schema, but every input YAML file fits its schema")
    else:
        require(not failures, ident + " input fails its schema without rejectedBy: schema (" + str(len(failures))
                + " files): " + "; ".join(str(path) + ": " + message for path, message in failures))
    return count


def tree_bytes(path):
    """The files below a directory by their relative path, or a single file under the empty name.

    Only files are compared (CONF-01 compares the set of files); Git keeps no empty directories.
    Symbolic links are rejected: Git on Windows may check them out as plain files."""
    entries = [path] + (sorted(path.rglob("*")) if path.is_dir() else [])
    links = [p for p in entries if p.is_symlink()]
    require(not links, "symbolic link in a copied input or its source: " + ", ".join(map(str, links)))
    if path.is_file():
        return {"": path.read_bytes()}
    return {p.relative_to(path).as_posix(): p.read_bytes() for p in entries[1:] if p.is_file()}


def derivation_problem(entry):
    """CONF-01 (management info; see CONTRIBUTING): applying the edits in order to a copy of from gives path, byte for byte. Returns the problem or None."""
    # The index schema's path pattern admits "." and ".." segments; a copy and its source stay inside the repository.
    for name in [entry["from"], entry["path"]] + [edit["file"] for edit in entry["edits"]]:
        if any(part in (".", "..") for part in name.split("/")):
            return "path with a . or .. segment: " + name
    source, target = ROOT / entry["from"], ROOT / entry["path"]
    if not source.exists():
        return "missing source " + entry["from"]
    if source.is_file() and entry["edits"]:
        return "edits on a file source"
    built = tree_bytes(source)
    for number, edit in enumerate(entry["edits"], 1):
        name = edit["file"]
        if "content" in edit:
            built[name] = edit["content"].encode("utf-8")
            continue
        text = built[name].decode("utf-8") if name in built else None
        if text is None or edit["old"] not in text:
            return "edit %d: old text not found in %s" % (number, name)
        built[name] = text.replace(edit["old"], edit["new"], 1).encode("utf-8")
    actual = tree_bytes(target) if target.exists() else {}
    if set(built) != set(actual):
        return "file set differs: " + ", ".join(sorted(set(built) ^ set(actual)))
    changed = sorted(name for name in built if built[name] != actual[name])
    if changed:
        return "content differs from the source with the edits: " + ", ".join(changed)
    return None


def check_derivations(ident, case):
    """CONF-01 (management info; see CONTRIBUTING): each listed copy is an input of the case inside the case's own directory, and matches its source."""
    match = re.fullmatch(r"(conformance/.+)/expected/" + re.escape(ident) + r"\.json", case["expected"])
    require(match is not None, ident + " expected path is not <suite folder>/expected/<case ID>.json: " + case["expected"])
    own = match.group(1) + "/" + ("valid" if case["success"] else "invalid") + "/" + ident + "/"
    paths = [path.relative_to(ROOT).as_posix() for path in input_files(case)]
    if case["input"]["kind"] == "package":
        # A version package is the law.yaml and the Markdown beside it: its copy is the whole directory.
        paths += [posixpath.dirname(name) for name in paths]
    seen = set()
    for entry in case.get("derivedFrom", []):
        require(entry["path"] in paths and (entry["path"] + "/").startswith(own) and entry["path"] not in seen,
                ident + " derivedFrom path is not an own input of the case: " + entry["path"])
        seen.add(entry["path"])
        problem = derivation_problem(entry)
        require(problem is None, ident + " derivedFrom " + entry["path"] + ": " + str(problem))
    return len(seen)


# CONF-01: these checks list their own result. Version package cases (L0-L2) compare the AST and diagnostics,
# and reference cases compare references.
OWN_RESULT_CHECKS = ("L3", "L4", "change", "registry", "rebuild")


def own_result_listed(case, expected):
    """CONF-01: L3/L4, change, registry and rebuild cases list their own check (and category) exactly once."""
    if case["check"] not in OWN_RESULT_CHECKS:
        return True
    own = [r for r in expected.get("results", [])
           if r["check"] == case["check"] and r.get("category") == case.get("category")]
    return len(own) == 1


def audit_suite(name, validators, rules):
    folder, prefix = SUITES[name]
    base = ROOT / "conformance" / folder
    index = read_json(base / "manifest.json")
    common = SUITE_COMMON.get(name, "common/v1alpha1")
    # VAL-01/CONF-02: L2 is formal only with the common types that define it (common/v1alpha2).
    l2_formal = common != "common/v1alpha1"
    validators[common + "/conformance.schema.json"].validate(index)
    require(index["suite"] == name, "Suite mismatch: " + folder)
    seen, covered, expected_paths = set(), set(), set()
    stats = {"positive": 0, "negative": 0, "files": 0, "derived": 0, "l2": 0}
    for case in index["cases"]:
        ident = case["id"]
        require(ident.startswith(prefix + "-") and ident not in seen, "Bad or duplicate case ID: " + ident)
        seen.add(ident)
        unknown = set(case["requirements"]) - rules
        require(not unknown, ident + " unknown requirement: " + str(unknown))
        covered.update(case["requirements"])
        require(case["normative"] == (case["check"] != "L2" or l2_formal), ident + " normative/check mismatch")
        stats["l2"] += case["check"] == "L2"
        group = "/valid/" if case["success"] else "/invalid/"
        inputs = input_files(case)
        for path in inputs:
            require(path.exists(), ident + " missing input: " + str(path))
        stats["derived"] += check_derivations(ident, case)
        # The case's own inputs sit under <folder>/<valid|invalid>/<case ID>/ in its group; inputs shared with other
        # cases are positives; a case that reads only shared inputs is a positive (law-of-japan/loj-spec#78).
        rels = ["/" + path.relative_to(ROOT).as_posix() for path in inputs]
        own = [r for r in rels if any(r.startswith("/conformance/%s/%s/%s/" % (folder, g, ident)) for g in ("valid", "invalid"))]
        require(all(r.startswith("/conformance/%s%s%s/" % (folder, group, ident)) for r in own), ident + " case directory mismatch")
        shared_group = lambda r: (re.match(r"/conformance/.+?/(valid|invalid)/[^/]+/", r) or [None, None])[1]
        require(all(shared_group(r) == "valid" for r in rels if r not in own), ident + " case directory mismatch (shared input)")
        require(own or case["success"], ident + " case directory mismatch (negative without its own input)")
        exp_path = ROOT / case["expected"]
        require(exp_path.is_file() and case["expected"] not in expected_paths, ident + " expected file")
        expected_paths.add(case["expected"])
        expected = read_json(exp_path)
        validators[common + "/expected.schema.json"].validate(expected)
        require("nodeReferences" not in expected or (l2_formal and case["check"] == "L2"),
                ident + " nodeReferences outside a formal L2 case")
        # VAL-04 (common/v1alpha3): only the results of a law repository name the version package of each mark.
        require(all(("revision" in ref) == (case["input"]["kind"] == "repository")
                    for ref in expected.get("nodeReferences", [])), ident + " nodeReferences revision presence")
        # VAL-04 (common/v1alpha3): no diagnostic of one version package names a revision, nor the HIST-01 reasons of L0 to L2.
        require(not any("revision" in d and (case["input"]["kind"] == "package"
                                             or (case["check"] in ("L0", "L1", "L2") and d["rule"] == "HIST-01"))
                        for d in expected.get("diagnostics", [])), ident + " diagnostic revision presence")
        source_case = case.get("category") == "sourceMatch" and common == "common/v1alpha3"
        require(("sourceMatch" in expected) == source_case, ident + " sourceMatch presence")
        if source_case:
            match = expected["sourceMatch"]
            nodes = match["nodes"]
            require(len({(n["revision"], n["node"]) for n in nodes}) == len(nodes), ident + " duplicate source node")
            for count, result in (("matched", "match"), ("confirmed", "confirmed")):
                require(match[count] == sum(n["result"] == result for n in nodes), ident + " source count")
        clause_case = case.get("category") == "clauseReference" and common == "common/v1alpha3"
        require(("clauseReferences" in expected) == clause_case, ident + " clauseReferences presence")
        failed = any(r["result"] == "fail" for r in expected.get("results", []))
        errors = [d for d in expected.get("diagnostics", []) if d["class"] == "error"]
        require(all(d["rule"] in rules for d in expected.get("diagnostics", [])), ident + " unknown diagnostic rule")
        require(own_result_listed(case, expected), ident + " expected result must list the case's own check once")
        if case["success"]:
            # CONF-01: notApplicable and incomplete are allowed; the result values themselves are left to the schema.
            require(not failed and not errors, ident + " positive case expects failure")
        else:
            require(bool(errors), ident + " negative case needs an error diagnostic")
        located = [(d["location"], d["rule"]) for d in expected.get("diagnostics", []) if "location" in d]
        if case["input"]["kind"] == "package":
            # CONF-01: L1/L2 positives carry the full AST; L0 positives carry the L0 pass result and no AST.
            require(("ast" in expected) == (case["success"] and case["check"] != "L0"), ident + " AST presence")
            path = ROOT / case["input"]["path"]
            issues, man = inspect_manifest(path, validators[f"{folder}/manifest.schema.json"], name)
            for location, rule in located:
                problem = location_problem(path, man, location, rule)
                require(problem is None, ident + " diagnostic location " + str(location) + ": " + str(problem))
            if case["success"] and case["check"] == "L0":
                # unsupportedFeatures may be declared: it fails L1 (BASIC-03), not L0.
                require(not issues, ident + " invalid L0 positive Manifest: " + str(issues))
                require(L0_PASS in expected.get("results", []), ident + " L0 positive must list the L0 pass result")
            elif case["success"]:
                require(not issues and not man.get("unsupportedFeatures"), ident + " invalid positive Manifest: " + str(issues))
                validators[f"{folder}/ast.schema.json"].validate(expected["ast"])
                check_positive(path, man, expected, v2=True, marks=l2_formal)
                if case["check"] == "L2" and l2_formal:
                    check_node_references(ident, path, man, expected)
            elif case["check"] == "L0":
                wanted = {d["rule"] for d in errors}
                require(wanted <= set(issues), ident + " expected L0 rejection absent: " + str(issues))
            elif case["check"] == "L1":
                require(not issues, ident + " unexpected L0 failure: " + str(issues))
        else:
            # CONF-01: only SRC-01 (version packages) fixes diagnostic locations.
            require(not located, ident + " diagnostic location outside a version package case")
            # Version package cases (L0-L2) never carry the mark: their schema violations are L0 failures,
            # checked through inspect_manifest above, and the index schema rejects the mark there.
            stats["files"] += check_schema_mark(ident, case, inputs, validators)
        stats["positive" if case["success"] else "negative"] += 1
    on_disk = {p.relative_to(ROOT).as_posix() for p in (base / "expected").glob("*.json")}
    require(expected_paths == on_disk, folder + " orphan expected file")
    return len(seen), covered, stats


def audit_next(validators):
    rules = next_rules()
    covered, lines = set(), []
    for name, (folder, _) in SUITES.items():
        if not (ROOT / "conformance" / folder / "manifest.json").is_file():
            continue
        count, cov, stats = audit_suite(name, validators, rules)
        covered |= cov
        kind = "normative" if SUITE_COMMON.get(name, "common/v1alpha1") != "common/v1alpha1" else "informative"
        lines.append(f"{folder}: {count} cases ({stats['positive']} positive, {stats['negative']} negative; "
                     f"{stats['l2']} L2 cases, {kind}; "
                     f"{stats['files']} input YAML files schema-checked; {stats['derived']} copied inputs match their source)")
    return lines, sorted(rules - covered)


ROOT_DOCS = ("README.md", "CONTRIBUTING.md", "CHANGELOG.md", "AGENTS.md")


def check_links():
    count = 0
    files = [ROOT / name for name in ROOT_DOCS]
    files += list((ROOT / "spec").rglob("*.md")) + list((ROOT / "docs").rglob("*.md"))
    for path in files:
        for block in MD.parse(path.read_text(encoding="utf-8")):
            for token in block.children or []:
                if token.type not in ("link_open", "image"):
                    continue
                href = token.attrGet("href") or token.attrGet("src")
                parsed = urlsplit(href)
                if parsed.scheme:
                    continue
                target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
                require(target == ROOT or ROOT in target.parents, "Link escapes repository: " + href)
                require(target.exists(), "Broken link in " + str(path) + ": " + href)
                if parsed.fragment:
                    content = target.read_text(encoding="utf-8")
                    require('id="' + parsed.fragment + '"' in content or any(
                        re.sub(r"[^\w\- ]", "", h).lower().replace(" ", "-") == unquote(parsed.fragment)
                        for h in re.findall(r"^#+ (.+)$", content, re.M)), "Broken fragment: " + href)
                count += 1
    return count


ARCHIVE = ROOT / "docs/archive"
ID_HEADING = re.compile(r"^#+ ([A-Z]+)-\d+(?:\s|$)", re.M)


def local_link_targets(path):
    for block in MD.parse(path.read_text(encoding="utf-8")):
        for token in block.children or []:
            if token.type in ("link_open", "image"):
                parsed = urlsplit(token.attrGet("href") or token.attrGet("src"))
                if not parsed.scheme and parsed.path:
                    yield (path.parent / unquote(parsed.path)).resolve()


def check_archive():
    """Keep settled documents (docs/archive) from being read as normative."""
    archived = sorted(ARCHIVE.rglob("*.md"))
    require(archived, "docs/archive has no documents")
    for path in archived:
        lines = [line for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
        require(len(lines) > 1 and lines[0].startswith("# ") and lines[1].startswith("状態:"),
                "Archived document needs a 状態: line after its title: " + str(path))
    for path in (ROOT / "spec").rglob("*.md"):
        for target in local_link_targets(path):
            require(target != ARCHIVE and ARCHIVE not in target.parents,
                    "Normative text links to an archived document: " + str(path))
    outside = [ROOT / name for name in ROOT_DOCS]
    outside += list((ROOT / "docs").rglob("*.md")) + list((ROOT / "examples").rglob("*.md"))
    for path in outside:
        series = set(ID_HEADING.findall(path.read_text(encoding="utf-8"))) - {"DDR"}
        require(not series, "Requirement ID heading outside spec/ (prefix it with 案): "
                + str(path) + ": " + ", ".join(sorted(series)))
    return len(archived)


# 「字（U+XXXX）」「字 U+XXXX」: one character immediately before a code point notation.
CODEPOINT_NOTE = re.compile(r"(.)(?:（| )U\+([0-9A-F]{4,6})(?![0-9A-F])")


def codepoint_mismatches(text):
    """(line, actual, written) for each character written next to a code point that is not its own,
    e.g. a compatibility ideograph silently normalized to the unified one.

    The character must be a letter, digit or symbol standing alone: one that ends a word
    (空白（U+3000）), punctuation and range marks (U+F900〜U+FAFF) are not targets.
    Limitation: a character directly after another letter is never checked, so an example must be
    set off by a space or punctuation, and the notation must use a full-width parenthesis or a space
    and upper-case hex (half-width "(U+...)" and "u+..." are not checked) (「例: 神 U+FA19」, not 「互換漢字神（U+FA19）」) to be checked.
    """
    found = []
    for match in CODEPOINT_NOTE.finditer(text):
        char, point = match[1], int(match[2], 16)
        category = unicodedata.category(char)
        before = text[match.start() - 1] if match.start() else " "
        if category[0] not in "LNS" or category == "Sm" or unicodedata.category(before)[0] == "L":
            continue
        if ord(char) != point:
            found.append((text.count("\n", 0, match.start()) + 1, f"U+{ord(char):04X}", match[2]))
    return found


def check_codepoints():
    """Code point notations in spec/ and docs/ must match their characters.

    docs/archive is skipped: its content is fixed, and it keeps characters that were normalized
    before this check existed.
    """
    files = [ROOT / name for name in ROOT_DOCS]
    files += list((ROOT / "spec").rglob("*.md")) + list((ROOT / "docs").rglob("*.md"))
    files = [path for path in files if ARCHIVE not in path.resolve().parents]
    for path in files:
        problems = codepoint_mismatches(path.read_text(encoding="utf-8"))
        require(not problems, "Character does not match its code point notation in " + str(path) + ": "
                + ", ".join(f"line {line}: {actual} written as U+{written}" for line, actual, written in problems))
    return len(files)


def table_rows(text, heading, source="spec/README.md", level="##"):
    """Rows of the first Markdown table in the `## heading` section (or the `level` given), as dicts keyed by header cell.

    Cells are split on every `|`, so a cell must not contain one (not even escaped as `\\|`).
    A row broken that way fails check_states() instead of passing silently.
    """
    section = re.search(r"^" + level + " " + re.escape(heading) + r"\n(.*?)(?=^#{2," + str(len(level)) + r"} |\Z)",
                        text, re.M | re.S)
    require(bool(section), source + " has no section: " + heading)
    lines = []
    for line in section[1].splitlines():
        if line.startswith("|"):
            lines.append(line)
        elif lines:
            break  # the first table ends at its first line that is not a row
    require(len(lines) > 2, source + " section has no table: " + heading)
    cells = [[cell.strip() for cell in line.strip().strip("|").split("|")] for line in lines]
    for row in cells[1:]:
        require(len(row) == len(cells[0]), source + " table row has " + str(len(row)) + " cells, header has "
                + str(len(cells[0])) + ": " + heading + ": " + row[0])
    return [dict(zip(cells[0], row)) for row in cells[2:]]


def check_states():
    """Version states (spec/README.md) must be well-formed and cover every spec directory exactly once."""
    spec = ROOT / "spec"
    text = (spec / "README.md").read_text(encoding="utf-8")
    states = {}
    for heading, allowed in [("規範とするもの", ("草案", "公開")), ("凍結した版", ("凍結",))]:
        for row in table_rows(text, heading):
            name = re.match(r"\[([^\]]+)\]", next(iter(row.values())))
            require(bool(name), "Version table row needs a linked directory: " + heading)
            state = row.get("状態", "")
            if heading == "凍結した版":
                # The frozen table writes the state as a sentence followed by notes ("凍結。内容を変えない…");
                # only the part before the first "。" is the state.
                state = state.split("。")[0]
            require(state in allowed, "Bad version state for " + name[1] + ": " + (state or "(none)"))
            require(name[1] not in states, "Version listed twice: " + name[1])
            states[name[1]] = state
    # Deliberately strict: every directory under spec/ that holds Markdown is a version and needs a state.
    # A subdirectory inside a version (e.g. an appendix folder) fails here until this rule is revisited.
    folders = {path.parent.relative_to(spec).as_posix() for path in spec.rglob("*.md") if path.parent != spec}
    require(folders == set(states), "Version tables and spec/ directories differ: "
            + ", ".join(sorted(folders ^ set(states))))
    return states


def group_numbers(cell, source):
    """Group numbers of a cell such as `1・2・4・7` or `11（草案）`."""
    numbers = re.findall(r"\d+", cell.split("（")[0])
    require(bool(numbers) and "・".join(numbers) == cell.split("（")[0], source + " bad group cell: " + cell)
    return [int(n) for n in numbers]


def check_suite_groups():
    """The groups each conformance suite assumes (spec/README.md) cover every suite once and contain its version."""
    text = (ROOT / "spec/README.md").read_text(encoding="utf-8")
    columns = {}
    for row in table_rows(text, "組み合わせて使える版"):
        number = group_numbers(row["組"], "Version combinations")[0]
        require(number not in columns, "Version combinations list group twice: " + str(number))
        columns[number] = {key.strip("`"): value for key, value in row.items() if key != "組"}
    rebuild = {}
    for row in table_rows(text, "再構築報告の版", level="###"):
        version = re.fullmatch(r"`loj-rebuild/(v[0-9a-z]+)`(?:（草案）)?", row["再構築報告の版"])
        require(bool(version), "Rebuild report versions: bad version: " + row["再構築報告の版"])
        numbers = (set(columns) - set(rebuild) if row["組"] == "そのほかのすべての組"
                   else group_numbers(row["組"], "Rebuild report versions"))
        for number in numbers:
            rebuild[number] = version[1]
    # The registry is not a column: the versions read together with each common version have their own table.
    registries = {}
    for row in table_rows(text, "登録台帳の版", level="###"):
        common = row["共通の型"].split("（")[0]
        require(common not in registries, "Registry versions list common version twice: " + common)
        items = [re.fullmatch(r"`loj-registry/(v[0-9a-z]+)`(?:（草案）)?", item)
                 for item in row["読める登録台帳の版"].split("、")]
        require(all(items), "Registry versions: bad version: " + row["読める登録台帳の版"])
        registries[common] = {item[1] for item in items}
    commons = {values["共通の型"] for values in columns.values()}
    require(set(registries) == commons, "Registry versions and version combinations differ in common versions: "
            + ", ".join(sorted(set(registries) ^ commons)))
    listed = {}
    for row in table_rows(text, "適合ケースが前提とする組"):
        suite = row["スイート"]
        require(suite in SUITES and suite not in listed, "Suite groups: unknown or repeated suite: " + suite)
        numbers = group_numbers(row["前提とする組"], "Suite groups")
        kind, version = suite.split("/")
        column = {"common": "共通の型"}.get(kind, kind)
        for number in numbers:
            require(number in columns, "Suite groups: " + suite + " lists an unknown group: " + str(number))
            if kind == "loj-registry":
                held = registries[columns[number]["共通の型"]]
            else:
                held = {rebuild.get(number) if kind == "loj-rebuild" else columns[number].get(column)}
            require(version in held, "Suite groups: group " + str(number) + " does not hold " + suite)
        listed[suite] = numbers
    require(set(listed) == set(SUITES), "Suite groups do not list: " + ", ".join(sorted(set(SUITES) - set(listed))))
    return listed


REQUIREMENT_HEADING = re.compile(r"^## ([A-Z]+-\d+) ", re.M)
# ASCII boundaries: \b would fail next to Japanese letters (「MUST等」).
REQUIREMENT_WORD = re.compile(r"(?<![A-Za-z0-9_])(?:MUST|SHOULD|MAY)(?![A-Za-z0-9_])")
REQUIREMENT_REF = re.compile(r"(?<![A-Z])([A-Z]+-\d+)")


def sentences(line):
    """Split a line at 。 outside full-width parentheses (「（MUST NOT。HIST-12）」 is one sentence).

    Parentheses are counted by depth; an unpaired ） is ignored, so it cannot join later sentences.
    """
    parts, depth, start = [], 0, 0
    for index, char in enumerate(line):
        if char == "（":
            depth += 1
        elif char == "）":
            depth = max(0, depth - 1)
        elif char == "。" and depth == 0:
            parts.append(line[start:index + 1])
            start = index + 1
    parts.append(line[start:])
    return [part for part in parts if part]


def restated_requirement_words(texts):
    """Sentences that use a requirement word (MUST, MUST NOT, SHOULD, MAY) and also cite another
    requirement ID, as (name, line, own ID, cited IDs).

    A rule's requirement word belongs to one requirement, its source; other requirements summarize it
    without a requirement word and link to the source (DDR-022). A hit is a warning, not a failure:
    a sentence may rightly set its own rule and cite a related one (e.g. "satisfy TYPE-05"). Only
    sentences under a requirement heading are read; citations of unknown IDs are ignored.
    """
    ids = set()
    for text in texts.values():
        ids.update(REQUIREMENT_HEADING.findall(text))
    found = []
    for name, text in sorted(texts.items()):
        own = None
        for number, line in enumerate(text.splitlines(), 1):
            heading = REQUIREMENT_HEADING.match(line)
            if heading or line.startswith("## ") or line.startswith("# "):
                own = heading[1] if heading else None
                continue
            if own is None:
                continue
            for sentence in sentences(line):
                if REQUIREMENT_WORD.search(sentence):
                    cited = sorted({ref for ref in REQUIREMENT_REF.findall(sentence) if ref in ids and ref != own})
                    if cited:
                        found.append((name, number, own, cited))
    return found


def version_kind(folder):
    """The kind of a spec version directory: "loj-registry" for "loj-registry/v1alpha2", "" for the version
    package directories ("v1alpha2"), which sit directly under spec/."""
    return folder.split("/")[0] if "/" in folder else ""


def drop_copied_restatements(found, texts):
    """Keep one of the hits whose sentence line, own ID and cited IDs are the same in two versions of one kind.

    A new draft version starts as a copy of the published one, so its unchanged sentences would repeat the
    warnings of the older version without adding a new restatement (law-of-japan/loj-spec#194).
    """
    kept, seen = [], set()
    for name, number, own, cited in found:
        folder = posixpath.dirname(name.split("/", 1)[1])  # "spec/loj-registry/v1alpha2/x.md" -> "loj-registry/v1alpha2"
        # A copy may only repoint its links to the common types it is used with (e.g. loj/v1alpha3 to common/v1alpha2).
        line = re.sub(r"common/v1alpha\d+/", "common/*/", texts[name].splitlines()[number - 1])
        key = (version_kind(folder), posixpath.basename(name), line, own, tuple(cited))
        if key not in seen:
            seen.add(key)
            kept.append((name, number, own, cited))
    return kept


def check_restatements():
    """Warn about requirement words restated outside their source requirement (frozen versions excluded)."""
    spec = ROOT / "spec"
    texts = {path.relative_to(ROOT).as_posix(): path.read_text(encoding="utf-8")
             for path in spec.rglob("*.md") if (spec / "v1alpha1") not in path.parents}
    return drop_copied_restatements(restated_requirement_words(texts), texts)


# 「CHAR-02〜CHAR-04」「FIXREF-03」: one ID or an inclusive range within one series.
ID_OR_RANGE = re.compile(r"([A-Z]+)-(\d+)(?:〜(?:\1-)?(\d+))?")
ADDRESSEE_HEADING = "要件の名宛人と確かめ方"


def addressee_table_ids(text):
    """Requirement IDs named in the first column of the docs/coverage.md addressee table."""
    section = re.search(r"^## " + ADDRESSEE_HEADING + r"\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    require(bool(section), "docs/coverage.md has no section: " + ADDRESSEE_HEADING)
    rows = [line for line in section[1].splitlines() if line.startswith("|")][2:]
    require(rows, "docs/coverage.md addressee table is empty")
    ids = set()
    for row in rows:
        ids |= expand_ids(row.strip("|").split("|")[0])
    return ids


# 「CONF-01・02」: further numbers of the same series joined with 「・」 after an ID.
ID_FOLLOWERS = re.compile(r"([A-Z]+)-(\d+)((?:・\d+)+)")


def expand_ids(cell):
    """Requirement IDs written in a table cell: single IDs, ranges (「CHAR-02〜05」) and followers (「CONF-01・02」)."""
    cell = ID_FOLLOWERS.sub(lambda m: "、".join([m[1] + "-" + m[2]] + [m[1] + "-" + n for n in m[3].split("・")[1:]]), cell)
    ids = set()
    for series, first, last in ID_OR_RANGE.findall(cell):
        for number in range(int(first), int(last or first) + 1):
            ids.add("%s-%02d" % (series, number))
    return ids


def check_addressees():
    """Every requirement ID of the non-frozen versions appears in the addressee table, and no other ID does.

    The classification itself is a human judgment (reference only); this keeps the list from going stale
    when requirements are added or removed.
    """
    spec = ROOT / "spec"
    wanted = set()
    for path in spec.rglob("*.md"):
        if (spec / "v1alpha1") not in path.parents:
            wanted.update(REQUIREMENT_HEADING.findall(path.read_text(encoding="utf-8")))
    listed = addressee_table_ids((ROOT / "docs/coverage.md").read_text(encoding="utf-8"))
    compare_addressees(listed, wanted)
    return len(wanted)


def compare_addressees(listed, wanted):
    """Fail when the table misses a requirement ID (wanted - listed) or names an unknown one (listed - wanted)."""
    require(listed == wanted, "docs/coverage.md addressee table and spec/ requirement IDs differ: missing "
            + ", ".join(sorted(wanted - listed)) + "; unknown " + ", ".join(sorted(listed - wanted)))


PROHIBITION_HEADING = "条件の外で禁止するフィールド"


def pointer_token(key):
    """One JSON Pointer reference token (RFC 6901)."""
    return str(key).replace("~", "~0").replace("/", "~1")


def forbidden_fields(branch, where):
    """Fields a then/else branch forbids, from `not: {required: [x]}`, `not: {anyOf: [{required: [x]}, ...]}`
    and `properties: {x: false}` (or `{x: {not: {}}}`), directly in the branch or inside its `allOf`.

    Any other `not` there fails: a form this reader does not know could forbid a field unseen.
    Limitation: `not` under `anyOf`/`oneOf` of a branch, or behind a `$ref`, is not read.
    """
    fields = set()
    if not isinstance(branch, dict):
        return fields
    if "not" in branch:
        negated = branch["not"]
        require(isinstance(negated, dict), "Unsupported not in a then/else branch: " + where)
        if set(negated) == {"anyOf"}:
            options = negated["anyOf"]  # not: {anyOf: [{required: [x]}, ...]}
        else:
            require(set(negated) == {"required"}, "Unsupported not in a then/else branch: " + where)
            options = [negated]  # not: {required: [x]}
        for option in options:
            require(isinstance(option, dict) and set(option) == {"required"} and len(option["required"]) == 1,
                    "Unsupported not in a then/else branch: " + where)
            fields.update(option["required"])
    for name, value in branch.get("properties", {}).items():
        if value is False or value == {"not": {}}:
            fields.add(name)
    for part in branch.get("allOf", []):
        fields |= forbidden_fields(part, where)
    return fields


def conditional_prohibitions(schema):
    """{JSON Pointer of a then/else branch: fields it forbids} for every if/then/else in a schema.

    A field table reads a conditional field as required when its condition holds; whether it may appear
    otherwise is written in the requirement's text (spec/README.md). These are the places the schema forbids it.
    """
    found = {}

    def visit(node, pointer):
        if isinstance(node, dict):
            if "if" in node:
                for branch in ("then", "else"):
                    if branch in node:
                        fields = forbidden_fields(node[branch], pointer + "/" + branch)
                        if fields:
                            found[pointer + "/" + branch] = fields
            for key, value in node.items():
                visit(value, pointer + "/" + pointer_token(key))
        elif isinstance(node, list):
            for index, value in enumerate(node):
                visit(value, pointer + "/" + str(index))

    visit(schema, "")
    return found


def draft_schema_prohibitions():
    """{(schema path under schemas/, pointer): fields} for the schemas of the non-frozen versions."""
    found = {}
    for path in sorted((ROOT / "schemas").rglob("*.json")):
        name = path.relative_to(ROOT / "schemas").as_posix()
        # Only the top-level schemas/v1alpha1 is frozen; schemas/common/v1alpha1 and loj-*/v1alpha1 are drafts.
        if name.startswith("v1alpha1/"):
            continue
        for pointer, fields in conditional_prohibitions(read_json(path)).items():
            found[(name, pointer)] = fields
    return found


CODE_SPAN = re.compile(r"`([^`]+)`")


def prohibition_rows(text):
    """Rows of the docs/coverage.md table of conditional prohibitions, as
    {(schema, pointer): (fields, requirement IDs, fields with no text)}."""
    rows = {}
    for row in table_rows(text, PROHIBITION_HEADING, "docs/coverage.md"):
        key = (row["schema"].strip("`"), row["位置"].strip("`"))
        require(key not in rows, "docs/coverage.md prohibition table repeats a row: " + " ".join(key))
        fields = set(CODE_SPAN.findall(row["禁止するフィールド"]))
        ids = set(REQUIREMENT_REF.findall(row["本文の要件"]))
        missing = set(CODE_SPAN.findall(row["本文になし"]))
        require(missing <= fields, "docs/coverage.md prohibition row lists an unknown field as missing: " + " ".join(key))
        # A row with requirements may still mark some of its fields as having no text (partly written).
        require(ids or missing == fields,
                "docs/coverage.md prohibition row without a requirement must list every field as missing: " + " ".join(key))
        rows[key] = (fields, ids, missing)
    return rows


def requirement_sections(texts):
    """{requirement ID: text of its section} from the spec texts of one version directory.

    An ID found twice fails: within one version an ID names one requirement. Two versions of one kind
    may share IDs (spec/README.md); schema_sections() keeps them apart.
    """
    sections = {}
    for text in texts:
        for match in re.finditer(r"^## ([A-Z]+-\d+) .*?(?=^## |^# |\Z)", text, re.M | re.S):
            require(match[1] not in sections, "Requirement ID in two draft sections: " + match[1])
            sections[match[1]] = match[0]
    return sections


def schema_version_dir(schema):
    """The spec version directory of a schema path under schemas/ ("loj-registry/v1alpha2/x.json" -> "loj-registry/v1alpha2")."""
    return posixpath.dirname(schema)


def schema_sections(by_dir, schema):
    """{requirement ID: section} a prohibition row on this schema may cite.

    The schema's own version directory comes first; other versions of the same kind are never read
    (e.g. REG-02 of loj-registry/v1alpha1 for a row on loj-registry/v1alpha2). An ID of another kind is
    added only when no other directory has the same ID, so it cannot be matched with the wrong version:
    with loj-history/v1alpha1 and a later loj-history/v1alpha2 both holding HIST-07, a row on a
    loj-registry schema cannot cite HIST-07 (it is ambiguous), while a row on either history schema can.
    """
    own = schema_version_dir(schema)
    sections = dict(by_dir.get(own, {}))
    counts = {}
    for found in by_dir.values():
        for ident in found:
            counts[ident] = counts.get(ident, 0) + 1
    for folder, found in by_dir.items():
        if version_kind(folder) != version_kind(own):
            sections.update({ident: text for ident, text in found.items()
                             if ident not in sections and counts[ident] == 1})
    return sections


def compare_prohibitions(rows, schemas, sections):
    """Fail when the table and the schemas differ or a row names an unknown requirement; return warnings
    as (schema, pointer, field, why) for fields the table marks as having no text, and for fields not
    named in any requirement the row lists. Whether the named text forbids the field is not checked.

    sections is {schema path: {requirement ID: section}}, the requirements a row on that schema may cite."""
    wanted = {key: fields for key, fields in schemas.items()}
    listed = {key: value[0] for key, value in rows.items()}
    require(listed == wanted, "docs/coverage.md prohibition table and schemas differ: "
            + "; ".join(" ".join(key) + " " + ",".join(sorted(wanted.get(key, ())))
                        + " / listed " + ",".join(sorted(listed.get(key, ())))
                        for key in sorted(set(wanted) | set(listed)) if wanted.get(key) != listed.get(key)))
    warnings = []
    for key, (fields, ids, missing) in sorted(rows.items()):
        cited = sections.get(key[0], {})
        unknown = ids - set(cited)
        require(not unknown, "docs/coverage.md prohibition table names an unknown requirement: " + ", ".join(sorted(unknown)))
        for field in sorted(fields):
            if field in missing:
                warnings.append(key + (field, "no text"))
            elif not any("`" + field + "`" in cited[ident] for ident in ids):
                warnings.append(key + (field, "not named in " + ", ".join(sorted(ids))))
    return warnings


def check_prohibitions():
    """Conditional prohibitions in the draft schemas, matched with the docs/coverage.md table."""
    spec = ROOT / "spec"
    # Only the top-level spec/v1alpha1 is frozen (as in check_restatements); spec/common/v1alpha1 is a draft.
    texts = {}
    for path in spec.rglob("*.md"):
        if (spec / "v1alpha1") not in path.parents and path.parent != spec:
            texts.setdefault(path.parent.relative_to(spec).as_posix(), []).append(path.read_text(encoding="utf-8"))
    by_dir = {folder: requirement_sections(found) for folder, found in texts.items()}
    schemas = draft_schema_prohibitions()
    rows = prohibition_rows((ROOT / "docs/coverage.md").read_text(encoding="utf-8"))
    sections = {schema: schema_sections(by_dir, schema) for schema, _ in rows}
    return len(schemas), compare_prohibitions(rows, schemas, sections)


UNCOVERED_HEADING = "ケースのない要件"


def uncovered_table_ids(text):
    """Requirement IDs named in the first column of the docs/coverage.md table of requirements without a case."""
    section = re.search(r"^### " + UNCOVERED_HEADING + r"\n(.*?)(?=^#{1,3} |\Z)", text, re.M | re.S)
    require(bool(section), "docs/coverage.md has no section: " + UNCOVERED_HEADING)
    rows = []
    for line in section[1].splitlines():
        if line.startswith("|"):
            rows.append(line)
        elif rows:
            break  # only the first table: the paragraphs after it are not reasons for having no case
    require(len(rows) > 2, "docs/coverage.md section has no table: " + UNCOVERED_HEADING)
    ids = set()
    for row in rows[2:]:
        ids |= expand_ids(row.strip().strip("|").split("|")[0])
    return ids


def compare_uncovered(uncovered, listed, known):
    """Fail when a requirement has neither a case nor a row in the table, or a row names an unknown ID.

    Whether a listed requirement really cannot have a case is a human judgment (law-of-japan/loj-spec#255);
    a listed requirement that has a case is allowed, since a row may name only a part of it (「CHG-01の一部」).
    """
    require(set(uncovered) <= listed, "Requirements without a case and without a reason in docs/coverage.md ("
            + UNCOVERED_HEADING + "): " + ", ".join(sorted(set(uncovered) - listed)))
    require(listed <= known, "docs/coverage.md (" + UNCOVERED_HEADING + ") names unknown requirement IDs: "
            + ", ".join(sorted(listed - known)))


def check_uncovered(uncovered):
    """Every non-frozen requirement ID without a case is listed with a reason in docs/coverage.md."""
    listed = uncovered_table_ids((ROOT / "docs/coverage.md").read_text(encoding="utf-8"))
    compare_uncovered(uncovered, listed, next_rules())
    return len(listed)


CASE_TABLE_HEADING = "次期仕様（loj/v1alpha2と新しい4種類）"
CASE_RANGE = re.compile(r"([a-z0-9]+)-(\d{3})〜(\d{3})")
MANIFEST_LINK = re.compile(r"\]\(\.\./(conformance/[^)]+/manifest\.json)\)")


def case_table_ranges(text):
    """{manifest path: (first ID, last ID)} from the case table of docs/coverage.md."""
    ranges = {}
    for row in table_rows(text, CASE_TABLE_HEADING, "docs/coverage.md"):
        link = MANIFEST_LINK.search(row["ディレクトリ"])
        span = CASE_RANGE.fullmatch(row["ケース"])
        require(bool(link), "docs/coverage.md case table row needs a link to a manifest: " + row["ディレクトリ"])
        require(bool(span), "docs/coverage.md case table range must be <prefix>-NNN〜MMM: " + row["ケース"])
        require(link[1] not in ranges, "docs/coverage.md case table repeats a manifest: " + link[1])
        ranges[link[1]] = (span[1] + "-" + span[2], span[1] + "-" + span[3])
    return ranges


def compare_case_ranges(listed, indexed):
    """Fail when the table and the manifests differ in the suites listed or in the first and last case IDs."""
    require(set(listed) == set(indexed), "docs/coverage.md case table and manifests differ: missing "
            + ", ".join(sorted(set(indexed) - set(listed))) + "; unknown " + ", ".join(sorted(set(listed) - set(indexed))))
    for path in sorted(indexed):
        require(listed[path] == indexed[path], "docs/coverage.md case table range of " + path + " is "
                + "〜".join(listed[path]) + ", the manifest has " + "〜".join(indexed[path]))


def check_case_ranges():
    """The case table names every non-frozen manifest with its first and last case IDs (the contents are not checked)."""
    indexed = {}
    for path in sorted((ROOT / "conformance").glob("**/manifest.json")):
        name = path.relative_to(ROOT).as_posix()
        if name != "conformance/v1alpha1/manifest.json":
            ids = sorted(case["id"] for case in read_json(path)["cases"])  # zero-padded, so sorted as numbers
            require(bool(ids), name + " has no cases")
            indexed[name] = (ids[0], ids[-1])
    compare_case_ranges(case_table_ranges((ROOT / "docs/coverage.md").read_text(encoding="utf-8")), indexed)
    return len(indexed)


def main():
    schemas = {path.name: read_json(path) for path in (ROOT / "schemas/v1alpha1").glob("*.json")}
    registry = Registry().with_resources((s["$id"], Resource.from_contents(s)) for s in schemas.values())
    validators = {}
    for name, value in schemas.items():
        Draft202012Validator.check_schema(value)
        validators[name] = Draft202012Validator(value, registry=registry, format_checker=FormatChecker())
    index = read_json(ROOT / "conformance/v1alpha1/manifest.json")
    validators["conformance.schema.json"].validate(index)
    rules = set()
    for path in (ROOT / "spec/v1alpha1").glob("*.md"):
        rules.update(re.findall(r"^## ([A-Z]+-\d+)$", path.read_text(encoding="utf-8"), re.M))
    seen, covered, expected_paths, input_paths = set(), set(), set(), set()
    positive, negative_l0, negative_l1, illustrative = 0, 0, 0, 0
    for case in index["cases"]:
        ident = case["id"]
        require(ident not in seen, "Duplicate test ID: " + ident)
        seen.add(ident)
        require(set(case["requirements"]) <= rules, "Unknown requirement: " + ident)
        covered.update(case["requirements"])
        require(case["normative"] == (case["level"] in ("L0", "L1")), "Level/status mismatch")
        require(("/valid/" if case["success"] else "/invalid/") in case["input"], "Case directory mismatch")
        path, exp_path = ROOT / case["input"], ROOT / case["expected"]
        require(path.is_file() and exp_path.is_file(), "Missing case files")
        require(case["expected"] not in expected_paths, "Shared expected path")
        expected_paths.add(case["expected"]); input_paths.add(case["input"])
        expected = read_json(exp_path)
        validators["expected.schema.json"].validate(expected)
        require(("ast" in expected) == case["success"], "Outcome mismatch")
        issues, man = inspect_manifest(path, validators["manifest.schema.json"])
        if case["success"]:
            require(not issues, ident + " invalid positive Manifest: " + str(issues))
            require(not man.get("unsupportedFeatures"), "Unsupported positive")
            check_positive(path, man, expected)
            positive += 1
        elif not case["normative"]:
            illustrative += 1
        elif case["level"] == "L0":
            wanted = {x["rule"] for x in expected["diagnostics"]}
            require(wanted <= set(issues), ident + " expected L0 rejection absent: " + str(issues))
            negative_l0 += 1
        else:
            require(not issues, ident + " unexpected L0 failure: " + str(issues))
            require(all(d["rule"] in case["requirements"] for d in expected["diagnostics"]), "Diagnostic rule mismatch")
            negative_l1 += 1
    require(expected_paths == {p.relative_to(ROOT).as_posix() for p in (ROOT / "conformance/v1alpha1/expected").glob("*.json")}, "Orphan expected file")
    require(input_paths == {p.relative_to(ROOT).as_posix() for p in (ROOT / "conformance/v1alpha1").glob("*/T*/law.yaml")}, "Orphan input case")
    require(read_json(ROOT / "conformance/v1alpha1/expected/T016.json")["ast"] ==
            read_json(ROOT / "conformance/v1alpha1/expected/T017.json")["ast"], "Split/whole AST differs")
    sample_path = ROOT / "examples/fictional-law/law.yaml"
    issues, sample = inspect_manifest(sample_path, validators["manifest.schema.json"])
    require(not issues, "Sample Manifest invalid")
    sample_ast = read_json(sample_path.parent / "expected.ast.json")
    validators["ast.schema.json"].validate(sample_ast)
    node_count = check_positive(sample_path, sample, {"ast": sample_ast})
    next_lines, uncovered_next = audit_next(all_schemas())
    links = check_links()
    archived = check_archive()
    noted = check_codepoints()
    states = check_states()
    suite_groups = check_suite_groups()
    addressed = check_addressees()
    ranged = check_case_ranges()
    prohibited, unwritten = check_prohibitions()
    print(f"Artifact audit PASS: {len(schemas)} schemas; {len(seen)} case definitions; {links} local links.")
    labels = {"草案": "draft", "公開": "published", "凍結": "frozen"}  # ASCII: stdout may not encode Japanese
    print("Version states: " + "; ".join(name + "=" + labels[state] for name, state in sorted(states.items()))
          + " (tables only; publication tags are not checked).")
    print(f"Suite groups list all {len(suite_groups)} suites, each group holding the suite's version.")
    print(f"Code point notations match their characters in {noted} documents (docs/archive excluded).")
    print(f"Addressee table lists all {addressed} requirement IDs (the classification itself is not checked).")
    print(f"Case table ranges match {ranged} manifests (the contents column is not checked).")
    print(f"Archived documents: {archived} (status lines present; not linked from spec/).")
    print(f"Positive source/tree audits: {positive}; executed L0 negatives: {negative_l0}.")
    print(f"L1 negative definitions only (NOT executed): {negative_l1}; informative L2: {illustrative}.")
    print(f"Fictional sample: {node_count} nodes. Uncovered requirement IDs: {', '.join(sorted(rules - covered))}.")
    for line in next_lines:
        print("Next spec suite " + line + ".")
    reasons = check_uncovered(uncovered_next)
    print("Next spec requirement IDs without a case: " + (", ".join(uncovered_next) or "none")
          + f" (each listed with a reason in docs/coverage.md, {reasons} IDs; the reasons are not checked).")
    print("L1 negatives and L3/L4/registry/rebuild/change/reference cases are checked for shape only; "
          "their outcomes need a validator.")
    print("This is not full L1 conformance certification or an egov round-trip test.")
    restated = check_restatements()
    print(f"WARNING (not a failure): {len(restated)} sentences use a requirement word and cite another "
          "requirement; keep the requirement word only in the source requirement (DDR-022).")
    for name, number, own, cited in restated:
        print(f"  {name}:{number} {own} cites {', '.join(cited)}")
    print(f"Conditional prohibitions: the table lists all {prohibited} then/else branches of the draft schemas "
          "that forbid fields (whether the cited text forbids them is not checked).")
    print(f"WARNING (not a failure): {len(unwritten)} conditionally forbidden fields have no prohibition in the "
          "text, or are not named in the cited requirements (spec defects to report). No warning does not show "
          "that the text forbids a field.")
    for schema, pointer, field, why in unwritten:
        print(f"  {schema} {pointer} {field}: {why}")


if __name__ == "__main__":
    main()
