"""Look up requirements in spec/ without reading whole version directories (reference tool, not a validator).

    python scripts/req.py --current          the latest version of each kind and its state
    python scripts/req.py REF-02 [ID ...]    the versions that have the ID, and its text in the latest one
    python scripts/req.py REF-02 --version v1alpha3
    python scripts/req.py --diff v1alpha4    what changed from the previous version of the same kind
    python scripts/req.py --diff v1alpha4 --brief
    python scripts/req.py --index            every requirement of every version as JSON (see index())

Versions come from the state tables in spec/README.md (verify.check_states()); nothing is written to the
repository. The output is a reading aid: it makes no conformance judgement and is not a source of truth.
"""
import argparse
import difflib
import functools
import json
import re
import sys

import verify

VERSION = re.compile(r"v(\d+)(alpha|beta)?(\d+)?$")
STAGES = {"alpha": 0, "beta": 1, None: 2}
# Version tokens such as "v1alpha3" in links ("../common/v1alpha3/…") and schemaVersion ("loj/v1alpha4").
VERSION_TOKEN = re.compile(r"(?<![A-Za-z0-9])v\d+(?:alpha|beta)\d+(?![0-9])")
SECTION = re.compile(r"#{1,2} ")
# `## <ID> <name>`; the frozen v1alpha1 writes `## <ID>` alone.
REQUIREMENT = re.compile(r"## ([A-Z]+-\d+)(?: |\n|$)")
REQUIREMENT_KEY = re.compile(r"[A-Z]+-\d+")  # the key sections() gives a requirement section
# Requirement words (spec/README.md); the longer forms first so "MUST NOT" is not read as "MUST".
WORD = re.compile(r"(?<![A-Za-z0-9_])(MUST NOT|MUST|SHOULD NOT|SHOULD|MAY)(?![A-Za-z0-9_])")
# A heading inside a fenced code block (an example of a law's Markdown) does not start a section.
FENCE = re.compile(r" {0,3}(`{3,}|~{3,})")


def version_key(folder):
    """Sort key of a version directory ("loj-glyphs/v1alpha3" -> (1, 0, 3))."""
    match = VERSION.match(folder.rsplit("/", 1)[-1])
    verify.require(bool(match), "Not a version directory: " + folder)
    return int(match[1]), STAGES[match[2]], int(match[3] or 0)


def versions():
    """{kind: [(directory, state), ...] oldest first}; kind is "" for the version package (verify.version_kind)."""
    kinds = {}
    for folder, state in verify.check_states().items():
        kinds.setdefault(verify.version_kind(folder), []).append((folder, state))
    for listed in kinds.values():
        listed.sort(key=lambda item: version_key(item[0]))
    return kinds


def current():
    """{kind: (directory, state)} for the latest version of each kind that is not frozen."""
    found = {}
    for kind, listed in versions().items():
        live = [item for item in listed if item[1] != "凍結"]
        if live:
            found[kind] = live[-1]
    return found


def previous(folder):
    """The version before `folder` of the same kind, or None."""
    listed = [name for name, _ in versions()[verify.version_kind(folder)]]
    verify.require(folder in listed, "Unknown version: " + folder)
    index = listed.index(folder)
    return listed[index - 1] if index else None


def sections(folder):
    """{key: text} of one version directory, in file order.

    A requirement section (`## <ID> <name>`, up to the next `##` or `#`) is keyed by its ID. Other text is keyed
    by "<file>" (the title and the text before the first `##`) or "<file>#<heading>".
    Read once per run: several IDs on one command line would otherwise read every version for each ID.
    The cache is keyed by verify.ROOT too, so tests that point ROOT elsewhere get their own entries.
    """
    return dict(_sections(verify.ROOT, folder))


@functools.lru_cache(maxsize=None)
def _sections(root, folder):
    found = {}
    for path in sorted((root / "spec" / folder).glob("*.md")):
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        starts, fence = [0], None
        for number, line in enumerate(lines):
            marker = FENCE.match(line)
            if marker and (fence is None or (marker[1][0] == fence[0] and len(marker[1]) >= len(fence))):
                fence = marker[1] if fence is None else None
            elif fence is None and SECTION.match(line) and number:
                starts.append(number)
        for start, end in zip(starts, starts[1:] + [len(lines)]):
            part = "".join(lines[start:end])
            requirement = REQUIREMENT.match(part)
            if requirement:
                key = requirement[1]
            elif part.startswith("## "):
                key = path.name + "#" + part.splitlines()[0][3:].strip()
            elif part.startswith("# ") and start:
                key = path.name + "#" + part.splitlines()[0][2:].strip()
            else:
                key = path.name
            verify.require(key not in found, "Section found twice in " + folder + ": " + key)
            found[key] = part
    return found


def lookup(ident, folder=None):
    """(versions that have `ident`, the directory shown, its section text)."""
    kinds = versions()
    having = [name for listed in kinds.values() for name, _ in listed if ident in sections(name)]
    verify.require(bool(having), "No requirement in spec/: " + ident)
    if folder is None:
        live = current()
        shown = [name for name in having if live.get(verify.version_kind(name), (None,))[0] == name]
        folder = shown[0] if shown else max(having, key=version_key)
    verify.require(folder in having, ident + " is not in " + folder + " (it is in " + ", ".join(having) + ")")
    return having, folder, sections(folder)[ident]


def compare(old, new):
    """{"added": [...], "removed": [...], "changed": [...], "renamed": [...]} of section keys.

    "renamed" holds sections that differ only in version tokens (links to the next common version,
    schemaVersion strings); they are listed apart from "changed" so the real changes stand out.
    """
    before, after = sections(old), sections(new)
    result = {"added": [], "removed": [], "changed": [], "renamed": []}
    for key, text in after.items():
        if key not in before:
            result["added"].append(key)
        elif text != before[key]:
            same = VERSION_TOKEN.sub("v", text) == VERSION_TOKEN.sub("v", before[key])
            result["renamed" if same else "changed"].append(key)
    result["removed"] = [key for key in before if key not in after]
    return result


def print_diff(folder, brief=False):
    old = previous(folder)
    verify.require(old is not None, folder + " has no previous version")
    result = compare(old, folder)
    before, after = sections(old), sections(folder)
    print(f"{old} -> {folder}")
    labels = {"added": "追加", "removed": "削除", "changed": "変更", "renamed": "版の表記だけ変更"}
    for kind, label in labels.items():
        print(f"{label}（{len(result[kind])}）: " + (", ".join(result[kind]) or "なし"))
    if result["renamed"]:
        print("注意: 版の表記だけの変更でも、リンク先の版が変われば引く要件は変わりうる。引く先の版の--diffで確かめる。")
    if brief:
        return
    for key in result["changed"]:
        print()
        sys.stdout.writelines(difflib.unified_diff(
            before[key].splitlines(keepends=True), after[key].splitlines(keepends=True),
            f"{old} {key}", f"{folder} {key}"))
    for key in result["added"]:
        print(f"\n+++ {folder} {key}（追加）\n" + after[key].rstrip("\n"))


def index():
    """A machine-readable index of the requirements, generated from spec/ (law-of-japan/loj-spec#255).

    spec/ stays the source of truth: the index is read from it and from the conformance manifests on each run,
    and never written to the repository.
    - "versions": for each version directory (state from spec/README.md), each requirement section with its ID,
      name, file and line, the requirement words it uses, and the requirement IDs it cites (any ID with a
      section somewhere in spec/, other than its own).
    - "cases": for each requirement ID, the conformance cases whose index lists it, from every manifest.
      A case tests the versions its suite is used with (spec/README.md); this index does not resolve which.
    Whether a word belongs to the requirement's own rule or to a summary is not told apart (verify.py warns
    about restatements), and a citation does not say which version it points to.
    """
    kinds = versions()
    known = {key for listed in kinds.values() for name, _ in listed for key in sections(name) if REQUIREMENT_KEY.fullmatch(key)}
    result = []
    for kind, listed in sorted(kinds.items()):
        for folder, state in listed:
            # sections() splits the files in their sorted order without gaps (ReqRepositoryTests), so a section's
            # file and line follow from the sections before it; searching for its text could hit another place.
            files = [(path.name, len(path.read_text(encoding="utf-8")))
                     for path in sorted((verify.ROOT / "spec" / folder).glob("*.md"))]
            requirements, file_number, offset, line = [], 0, 0, 1
            for key, text in sections(folder).items():
                while offset == files[file_number][1]:
                    file_number, offset, line = file_number + 1, 0, 1
                name, start = files[file_number][0], line
                offset, line = offset + len(text), line + text.count("\n")
                if not REQUIREMENT_KEY.fullmatch(key):
                    continue
                heading, _, body = text.partition("\n")
                requirements.append({
                    "id": key, "name": heading[3 + len(key):].strip(), "file": "spec/" + folder + "/" + name,
                    "line": start, "words": sorted(set(WORD.findall(body))),
                    "cites": sorted({ref for ref in verify.REQUIREMENT_REF.findall(body) if ref in known and ref != key})})
            result.append({"directory": folder, "kind": kind or "loj", "state": state, "requirements": requirements})
    cases = {}
    for manifest in sorted((verify.ROOT / "conformance").glob("**/manifest.json")):
        where = manifest.relative_to(verify.ROOT).as_posix()
        for case in verify.read_json(manifest)["cases"]:
            for ident in case["requirements"]:
                cases.setdefault(ident, []).append({"manifest": where, "case": case["id"]})
    return {"note": "Generated from spec/ and conformance/ by scripts/req.py --index; spec/ is the source of truth. "
                    "A reading aid, not a conformance judgement.",
            "versions": result, "cases": dict(sorted(cases.items()))}


def print_current():
    for kind, (folder, state) in sorted(current().items()):
        print(f"{folder}\t{state}")


def main(argv=None):
    parser = argparse.ArgumentParser(description="spec/の要件を引く（参考の道具。適合を判定しない）")
    parser.add_argument("ids", nargs="*", help="要件ID（例: REF-02）")
    parser.add_argument("--version", help="IDを引く版のディレクトリ（例: v1alpha3、common/v1alpha2）")
    parser.add_argument("--current", action="store_true", help="種類ごとの最新の版（凍結を除く）と状態")
    parser.add_argument("--diff", metavar="VERSION", help="同じ種類の直前の版からの変更")
    parser.add_argument("--brief", action="store_true", help="--diffで、変わった節の一覧だけを出す")
    parser.add_argument("--index", action="store_true", help="全版の要件の索引をJSONで出す（spec/から生成する）")
    args = parser.parse_args(argv)
    if not (args.ids or args.current or args.diff or args.index):
        parser.error("要件ID、--current、--diff、--indexのいずれかを指定する")
    if args.index and (args.ids or args.current or args.diff):
        parser.error("--indexはほかの指定と併せない（出力をJSONだけにするため）")
    # Piped output (an agent reading it) should be UTF-8 whatever the locale; a console keeps its own.
    if not sys.stdout.isatty() and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        if args.index:
            json.dump(index(), sys.stdout, ensure_ascii=False, indent=1)
            print()
        if args.current:
            print_current()
        if args.diff:
            print_diff(args.diff, args.brief)
        for ident in args.ids:
            having, folder, text = lookup(ident, args.version)
            print(f"{ident}: {', '.join(having)}（表示: spec/{folder}）\n")
            print(text.rstrip("\n") + "\n")
    except ValueError as error:
        parser.exit(1, f"req.py: {error}\n")


if __name__ == "__main__":
    main()
