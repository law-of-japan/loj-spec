"""Hand-written sourceMatch cases with synthetic offline bytes. No validator is used."""
import hashlib
import json

from author_clause_cases import COMMON, CONFIRMED, ROOT, S, SRC, PATH, date, package, paragraph, write

GLYPH = "loj-glyphs/v1alpha3"
SUITE = "loj-collation/v1alpha1"
C = "conformance/" + SUITE
COMMON_INDEX = "conformance/" + COMMON + "/manifest.json"
TITLE = "架空の法令"
ARTICLE = SRC + "/main/article/1"
PARA = SRC + PATH
PAGE = b"synthetic page one"
OTHER = b"synthetic second page"


# The modes in which no node is compared: no entry, no fixed artifact, or no readable collation record (SRCM-02).
NOT_COMPARED = ("uri", "legacy", "digest", "none", "gapText", "unknownVersion")


# RUBY-02, SRCM-03: 旗竿 with the ruby ざお on 竿. The rubies of the transcription by mode (None: not written).
FIGURE_BODY = "次の図のとおりとする。\n<!-- loj:figure number=1 -->"
RUBY_BODY = "旗<ruby>竿<rt>ざお</rt></ruby>"
FIGURE = PARA + "/figure/1"
# SRCM-01, SRCM-03: a paragraph with one figure. The outcome of the figure by mode: (result, reason), None if not compared.
FIGURES = {"figure": ("confirmed", None), "figureUnverified": ("undetermined", "unverified"),
           "figureMissing": ("undetermined", "missingEntry"), "figureGap": None, "figureTranscribed": ("confirmed", None)}
RUBIES = {"ruby": "ざお", "rubyReplacement": "さお", "rubyMissing": None}


def digest(data):
    return "sha256:" + hashlib.sha256(data).hexdigest()


def source(name, data):
    return dict(id=name, title="架空資料" + name, kind="promulgation" if name == "primary" else "other", glyphPreservation="preserved",
                artifacts=[dict(digest=digest(data), mediaType="application/octet-stream", size=len(data), part="一頁")])


def evidence(name, data):
    return dict(source=name, locator="一頁", artifacts=[digest(data)])


def inputs(folder, mode, text, reading, roles=("illegible", "readable")):
    fixed = mode in ("fixed", "malformed", "differentSource")
    variant = mode
    if fixed:
        mode = "supplement"
    path = folder + "/versions/" + S
    body = paragraph(text)
    package(path, body.replace("\n", "\r\n") if mode == "crlf" else body, SRC)
    src = source("primary", PAGE)
    sources = [src]
    ev = evidence("primary", PAGE)
    if mode in ("uri", "legacy"):
        src.pop("artifacts")
        ev.pop("artifacts")
        if mode == "uri":
            src["uri"] = "https://example.org/page"
        else:
            src["fixed"] = digest(PAGE)
    else:
        cache = ROOT / folder / "artifacts"
        cache.mkdir(exist_ok=True, parents=True)
        (cache / (digest(PAGE)[7:] + ".bin")).write_bytes(b"wrong" if mode == "digest" else PAGE)
    if mode in ("partial", "supplement", "variance"):
        sources.append(source("second", OTHER))
    note_source = dict(source="primary", locator="一頁")
    content = dict(status="complete", sources=[note_source], glyphCheck="unverified")
    if mode in ("gapNodes", "gapText"):
        # HIST-08: a partial version; the second half of the paragraph is not recorded (SRCM-01, #286).
        gap = dict(text="第一条第一項の後半")
        if mode == "gapNodes":
            gap["nodes"] = [PARA]
        content.update(status="partial", gaps=[gap])
    if mode == "figureGap":
        # HIST-08: the figure is on another page (二頁), whose artifact is not recorded, so the figure is a gap.
        content.update(status="partial", gaps=[dict(text="第一条第一項", nodes=[FIGURE])])
    if mode == "variance":
        content["variances"] = [dict(scope=dict(text="第一条第一項", nodes=[PARA]),
            readings=[dict(source="primary", locator="一頁", raw="施行"),
                      dict(source="second", locator="一頁", raw="公布")],
            verification=dict(state="disputed", reason="正誤を確認できない"))]
    if mode in ("illegible", "supplement"):
        content["glyphNotes"] = "versions/" + S + "/glyphs.yaml"
        note = dict(id="g1", node=PARA, offset=0, recorded=text, kind="illegible", verification=CONFIRMED,
                    basis="undetermined" if mode == "illegible" else "otherSource", evidence=[note_source])
        if mode == "supplement":
            note["evidence"].append(dict(source="second", locator="一頁"))
        if fixed:
            note["evidence"] = [ev, evidence("second", OTHER)]
            (cache / (digest(OTHER)[7:] + ".bin")).write_bytes(OTHER)
            if variant == "malformed":
                note["evidence"][1]["artifacts"] = ["sha256:1234"]
            elif variant == "differentSource":
                note["evidence"][1]["artifacts"] = [digest(PAGE)]
        if mode == "supplement":
            # GLYPH-05 of loj-glyphs/v1alpha3: the primary (promulgation) place is illegible, the other one readable.
            # Copy: the same evidence objects are written to history.yaml and collation.yaml, which take no role.
            note["evidence"] = [dict(item, role=role) if role else dict(item)
                                for item, role in zip(note["evidence"], roles)]
        write(path + "/glyphs.yaml", dict(schemaVersion=GLYPH, revision=S, notes=[note]))
    revision = dict(id=S, origin="enactment", status="active", effective=dict(date(1950), evidence=[note_source]),
                    applicability=dict(state="unsurveyed"), text=content)
    write(folder + "/history.yaml", dict(schemaVersion="loj-history/v1alpha1" if mode == "legacy" else "loj-history/v1alpha2",
          record=dict(id=SRC), sources=sources, relations=[], revisions=[revision],
          coverage=dict(state="unconfirmed", knownGaps=[dict(text="後の改正")])))
    if mode in ("legacy", "none"):
        return
    entries = []
    for node, display, own in [(SRC, TITLE, ""), (ARTICLE, "第一条", ""), (PARA, "", reading + "\n")]:
        if node == PARA and mode in ("missing", "gapNodes"):
            continue
        item = dict(nodes=[node], evidence=[ev], verification=CONFIRMED)
        if node == PARA and mode == "partial":
            item["evidence"] = [evidence("second", OTHER)]
        if node == PARA and mode == "unverified":
            item["verification"] = dict(state="unverified", reason="照合前")
        elif mode != "human":
            item["transcription"] = dict(display=display, text=own)
            if node == PARA and RUBIES.get(mode):
                item["transcription"]["rubies"] = [dict(offset=1, base="竿", text=RUBIES[mode])]
        entries.append(item)
        if node == PARA and mode == "duplicate":
            # COLL-01 (#287): a second item for the same node.
            entries.append(dict(item))
    if mode in FIGURES and mode not in ("figureMissing", "figureGap"):
        item = dict(nodes=[FIGURE], evidence=[ev], verification=CONFIRMED)
        if mode == "figureUnverified":
            item["verification"] = dict(state="unverified", reason="照合前")
        if mode == "figureTranscribed":
            # COLL-01: an empty transcription would otherwise look like a match.
            item["transcription"] = dict(display="", text="")
        entries.append(item)
    if mode == "unknownNode":
        # COLL-01 (#287): an item for a node that is not in the semantic AST of the version.
        entries.append(dict(nodes=[SRC + "/main/article/2"], evidence=[ev], verification=CONFIRMED))
    # CORE-02 (#321): a value that differs only in case is an unknown schemaVersion; the file is unprocessable (VAL-04).
    version = "loj-collation/V1alpha1" if mode == "unknownVersion" else SUITE
    write(path + "/collation.yaml", dict(schemaVersion=version, entries=entries))


def cases():
    rows = [
        ("compatibility", "互換漢字", chr(0xFA19), "神", "mismatch", None),
        ("replacement", "誤字", "施工", "施行", "mismatch", None),
        ("illegible", "判読不能の注記", "〓", "〓", "match", None),
        ("supplement", "別資料を指す注記に実体の指定がない", "神", "〓", "undetermined", "unfixed"),
        ("missing", "一つのノードに対応なし", "神", "神", "undetermined", "missingEntry"),
        ("partial", "二つ目の実体を未取得", "神", "神", "undetermined", "unavailable"),
        ("human", "人の確認だけ", "神", "神", "confirmed", None),
        ("crlf", "本文のCRLFと翻字のLF", "神", "神", "match", None),
        ("uri", "URIだけの出典", "神", "神", "undetermined", "unfixed"),
        ("legacy", "組11の文字列のfixedだけでは対応なし", "神", "神", "undetermined", "missingEntry"),
        ("digest", "保存先のバイト列が違う", "神", "神", "undetermined", "digestMismatch"),
        ("none", "照合記録なし", "神", "神", "undetermined", "missingEntry"),
        ("variationSelector", "翻字だけに異体字セレクタ", "葛", "葛" + chr(0xE0100), "mismatch", None),
        ("unmarked", "注記のない判読不能の字", "〓", "〓", "undetermined", "unsupportedGlyph"),
        ("replacement", "補った出典がない字", "神", "〓", "mismatch", None),
        ("variance", "未解決の文言の食い違い", "施行", "施行", "undetermined", "variance"),
        ("unverified", "翻字がなく確認前", "神", "神", "undetermined", "unverified"),
        ("fixed", "別資料で補った字の両方の出典に実体を指定", "神", "〓", "match", None),
        ("gapNodes", "欠落範囲のノードを対象から除き祖先は照合する", "神", "神", "match", None),
        ("gapText", "字句だけの欠落範囲で対象を決められない", "神", "神", "undetermined", "unresolvedGap"),
        ("duplicate", "一つのノードを二つの項目に挙げる", "神", "神", "duplicate", "duplicateEntry"),
        ("unknownNode", "意味ASTにないノードを挙げる", "神", "神", "unknownNode", None),
        ("unknownVersion", "大文字・小文字だけが違うschemaVersionの照合記録", "神", "神", "unprocessable",
         "unprocessableCollation"),
        ("ruby", "ルビを持つノードの翻字", RUBY_BODY, "旗竿", "match", None),
        ("rubyReplacement", "ルビの字だけが違う翻字", RUBY_BODY, "旗竿", "mismatch", None),
        ("rubyMissing", "本文にあるルビのない翻字", RUBY_BODY, "旗竿", "mismatch", None),
        ("figure", "人が実体と確かめた図", FIGURE_BODY, "次の図のとおりとする。", "match", None),
        ("figureUnverified", "人が確かめていない図", FIGURE_BODY, "次の図のとおりとする。", "undetermined", "unverified"),
        ("figureMissing", "照合記録の項目のない図", FIGURE_BODY, "次の図のとおりとする。", "undetermined", "missingEntry"),
        ("figureGap", "実体を記録していない頁の図を、欠落として対象から除く", FIGURE_BODY, "次の図のとおりとする。", "match", None),
        ("figureTranscribed", "図に翻字を置く", FIGURE_BODY, "次の図のとおりとする。", "transcribed", None),
    ]
    index = []
    common = json.loads((ROOT / COMMON_INDEX).read_bytes())
    for i, (mode, title, text, reading, outcome, reason) in enumerate(rows, 1):
        ident = f"coll-{i:03}"
        base = C
        if mode == "legacy":
            # The input (loj-history/v1alpha1 and loj/v1alpha4) is in combination 11 only, which has no collation
            # record; its expected result follows SRCM-01 of common/v1alpha3, so the case is in that suite (#400).
            # coll-010 is left unused.
            base = "conformance/" + COMMON
            known = {case["title"]: case["id"] for case in common["cases"]}
            last = max(int(case["id"].split("-")[1]) for case in common["cases"])
            ident = known.get(title, f"common-{last + 1:03}")
        # The reason of an unprocessable file is an error diagnostic (VAL-04), which makes a negative case.
        ok = outcome not in ("mismatch", "duplicate", "unknownNode", "unprocessable", "transcribed")
        folder = base + ("/valid/" if ok else "/invalid/") + ident + "/repo"
        inputs(folder, mode, text, reading)
        nodes = []
        for node in (SRC, ARTICLE) if mode == "gapNodes" else (SRC, ARTICLE, PARA):
            result = outcome if node == PARA or mode in ("human", "uri", "legacy", "digest", "none", "gapText",
                                                         "unknownVersion") else "match"
            result = {"duplicate": "undetermined", "unknownNode": "match", "unprocessable": "undetermined"}.get(result, result)
            row = dict(revision=S, node=node, result=result)
            if result == "undetermined":
                row["reason"] = reason
            nodes.append(row)
        if mode in FIGURES:
            # The paragraph itself is compared as usual; only the figure has the outcome of the mode.
            nodes[-1] = dict(revision=S, node=PARA, result="match")
            if FIGURES[mode]:
                result, why = FIGURES[mode]
                nodes.append(dict(revision=S, node=FIGURE, result=result, **(dict(reason=why) if why else {})))
        status = {"mismatch": "fail", "undetermined": "incomplete", "duplicate": "fail", "unknownNode": "fail",
                  "transcribed": "fail",
                  "unprocessable": "incomplete"}.get(outcome, "pass")
        expected = dict(results=[dict(check="L3", category="sourceMatch", result=status)],
                        sourceMatch=dict(nodes=nodes, matched=sum(n["result"] == "match" for n in nodes),
                                         confirmed=3 if mode == "human" else sum(n["result"] == "confirmed" for n in nodes), networkUsed=False))
        if mode in ("duplicate", "unknownNode", "unknownVersion", "figureTranscribed"):
            expected["diagnostics"] = [{"rule": "COLL-01", "schemaVersion": SUITE, "class": "error"}]
            if mode in ("duplicate", "unknownVersion"):
                expected["diagnostics"].append({"rule": "SRCM-01", "schemaVersion": COMMON, "class": "undetermined"})
        elif status != "pass":
            diag = {"rule": "SRCM-01", "schemaVersion": COMMON, "class": "error" if not ok else "undetermined"}
            if not ok and mode in RUBIES:
                # SRCM-04: a ruby is reported as a whole, at the offset and length of its base.
                diag["difference"] = dict(revision=S, node=PARA, field="ruby", offset=1, length=1, recorded="ざお",
                                          transcription=RUBIES[mode] or "", kind="replacement" if RUBIES[mode] else "deletion",
                                          evidence=[evidence("primary", PAGE)])
            elif not ok:
                start = 1 if i in (2, 13) else 0
                diag["difference"] = dict(revision=S, node=PARA, field="text", offset=start,
                                          length=len(text) - start, recorded=text[start:], transcription=reading[start:],
                                          kind=mode, evidence=[evidence("primary", PAGE)])
            expected["diagnostics"] = [diag]
        path = f"{base}/expected/{ident}.json"
        write(path, expected)
        # SRCM-02 (entries and artifacts) and SRCM-04 (the record) apply to every case; SRCM-03 (the comparison) to
        # the cases where a node is compared or confirmed by a person (#408).
        srcm = ["SRCM-01", "SRCM-02"] + ([] if mode in NOT_COMPARED else ["SRCM-03"]) + ["SRCM-04"]
        entry = dict(id=ident, title=title, requirements=srcm + ["COLL-01", "TYPE-02", "TYPE-03"],
                     check="L3", category="sourceMatch", normative=True, input=dict(kind="repository", path=folder),
                     expected=path, success=ok)
        if mode == "legacy":
            entry["requirements"] = srcm + ["TYPE-02", "TYPE-03"]
            found = [k for k, case in enumerate(common["cases"]) if case["id"] == ident]
            if found:
                common["cases"][found[0]] = entry
            else:
                common["cases"].append(entry)
            continue
        if mode in RUBIES:
            entry["requirements"].append("RUBY-02")
        if mode in FIGURES:
            entry["requirements"] += ["FIG-02"] + (["HIST-08"] if mode == "figureGap" else [])
        if mode == "unknownVersion":
            entry["requirements"] += ["CORE-02", "VAL-04"]
            entry["rejectedBy"] = "schema"
        index.append(entry)
    write(C + "/manifest.json", dict(suite=SUITE, cases=index))
    # TYPE-07: the number of the place of a figure matches the Figure below it, in a Scope of gaps. The input is coll-030's.
    title = "図のある項の番号で書き、図のノードを指す欠落範囲"
    known = {case["title"]: k for k, case in enumerate(common["cases"])}
    at = known.get(title, len(common["cases"]))
    ident = (common["cases"][at]["id"] if at < len(common["cases"])
             else f"common-{max(int(case['id'].split('-')[1]) for case in common['cases']) + 1:03}")
    path = f"conformance/{COMMON}/expected/{ident}.json"
    write(path, dict(results=[dict(check="L3", category="evidence", result="pass")]))
    common["cases"][at:at + 1] = [dict(id=ident, title=title, requirements=["TYPE-07", "HIST-08", "FIG-02"], check="L3",
        category="evidence", normative=True, input=dict(kind="repository", path=C + "/valid/coll-030/repo"),
        expected=path, success=True)]
    write(COMMON_INDEX, common)


def glyph_cases():
    base = "conformance/" + GLYPH
    index = []
    for i, (mode, title) in enumerate([
        ("fixed", "公布の資料と補った資料の実体を指定"),
        ("malformed", "補った資料のdigestが短い"),
        ("differentSource", "ほかのSourceだけにある実体を指定"),
    ], 1):
        ident = f"glyph-{i:03}"
        ok = i == 1
        folder = C + "/valid/coll-018/repo" if ok else base + "/invalid/" + ident + "/repo"
        if not ok:
            inputs(folder, mode, "神", "〓")
        expected = dict(results=[dict(check="L3", category="evidence", result="pass" if ok else "fail")])
        if not ok:
            expected["diagnostics"] = [{"rule": "TYPE-03", "schemaVersion": COMMON, "class": "error"}]
        path = f"{base}/expected/{ident}.json"
        write(path, expected)
        case = dict(id=ident, title=title, requirements=["GLYPH-05", "TYPE-03"], check="L3", category="evidence",
                    normative=True, input=dict(kind="repository", path=folder), expected=path, success=ok)
        if mode == "malformed":
            case["rejectedBy"] = "schema"
        index.append(case)
    # GLYPH-10 (#256): a verified Revision points to a promulgation Source, with or without glyphs.yaml.
    for i, (kinds, title) in enumerate([
        (["promulgation"], "公布の原典を指して字体を照合済みにする"),
        (["other"], "底本だけを指して字体を照合済みにする"),
        (["officialCorrection", "other"], "官報正誤と底本だけを指して字体を照合済みにする"),
    ], len(index) + 1):
        ident = f"glyph-{i:03}"
        ok = "promulgation" in kinds
        folder = base + ("/valid/" if ok else "/invalid/") + ident + "/repo"
        verified_inputs(folder, kinds)
        expected = dict(results=[dict(check="L3", category="evidence", result="pass" if ok else "fail")])
        if not ok:
            expected["diagnostics"] = [{"rule": "GLYPH-10", "schemaVersion": GLYPH, "class": "error"}]
        path = f"{base}/expected/{ident}.json"
        write(path, expected)
        index.append(dict(id=ident, title=title, requirements=["GLYPH-10", "GLYPH-07", "TYPE-02"], check="L3",
                          category="evidence", normative=True, input=dict(kind="repository", path=folder),
                          expected=path, success=ok))
    # GLYPH-05 (#269): the roles of the places of an illegible note supplied from another source.
    for i, (roles, title, rejected) in enumerate([
        ((None, None), "別資料で補った字の箇所の役割の欠落", True),
        (("readable", "illegible"), "別資料で補った字の箇所の役割の取り違え", False),
        (("readable", "readable"), "別資料で補った字の読めない箇所がない", False),
    ], len(index) + 1):
        ident = f"glyph-{i:03}"
        folder = base + "/invalid/" + ident + "/repo"
        inputs(folder, "supplement", "神", "〓", roles)
        expected = dict(results=[dict(check="L3", category="evidence", result="fail")],
                        diagnostics=[{"rule": "GLYPH-05", "schemaVersion": GLYPH, "class": "error"}])
        path = f"{base}/expected/{ident}.json"
        write(path, expected)
        case = dict(id=ident, title=title, requirements=["GLYPH-05", "TYPE-02"], check="L3", category="evidence",
                    normative=True, input=dict(kind="repository", path=folder), expected=path, success=False)
        if rejected:
            case["rejectedBy"] = "schema"
        index.append(case)
    # GLYPH-04 (#449): a note on a character of a ruby.
    first = dict(field="ruby", ruby=0)
    for i, (places, title, rule) in enumerate([
        ([first], "ルビの判読不能の字の注記", None),
        ([first, dict(field="ruby", ruby=1)], "ないルビを指す注記", "GLYPH-04"),
        ([dict(field="ruby")], "ルビの順序のないルビの注記", "GLYPH-04"),
        ([], "ルビの〓に注記がない", "GLYPH-02"),
    ], len(index) + 1):
        ident = f"glyph-{i:03}"
        folder = base + ("/invalid/" if rule else "/valid/") + ident + "/repo"
        ruby_inputs(folder, places)
        expected = dict(results=[dict(check="L3", category="evidence", result="fail" if rule else "pass")])
        if rule:
            expected["diagnostics"] = [{"rule": rule, "schemaVersion": GLYPH, "class": "error"}]
        path = f"{base}/expected/{ident}.json"
        write(path, expected)
        case = dict(id=ident, title=title, requirements=["GLYPH-02", "GLYPH-04", "RUBY-02"], check="L3", category="evidence",
                    normative=True, input=dict(kind="repository", path=folder), expected=path, success=not rule)
        if places == [dict(field="ruby")]:
            case["rejectedBy"] = "schema"
        index.append(case)
    write(base + "/manifest.json", dict(suite=GLYPH, cases=index))


def ruby_inputs(folder, places):
    """旗竿 with the ruby 〓お on 竿, whose first character is illegible, and one note for each place."""
    path = "versions/" + S
    package(folder + "/" + path, paragraph("旗<ruby>竿<rt>〓お</rt></ruby>"), SRC)
    cited = [dict(source="primary", locator="一頁")]
    notes = [dict(id=f"g{n}", node=PARA, **place, offset=0, recorded="〓", kind="illegible", basis="undetermined",
                  evidence=cited, verification=CONFIRMED) for n, place in enumerate(places, 1)]
    write(folder + "/" + path + "/glyphs.yaml", dict(schemaVersion=GLYPH, revision=S, notes=notes))
    content = dict(status="complete", sources=cited, glyphCheck="unverified", glyphNotes=path + "/glyphs.yaml")
    revision = dict(id=S, origin="enactment", status="active", effective=dict(date(1950), evidence=cited),
                    applicability=dict(state="unsurveyed"), text=content)
    write(folder + "/history.yaml", dict(schemaVersion="loj-history/v1alpha2", record=dict(id=SRC),
          sources=[dict(id="primary", kind="promulgation", title="架空官報 第一号", glyphPreservation="preserved")],
          relations=[], revisions=[revision], coverage=dict(state="unconfirmed", knownGaps=[dict(text="後の改正")])))


def verified_inputs(folder, kinds):
    """A verified Revision without glyphs.yaml whose text.sources point to Sources of the given kinds."""
    names = {"promulgation": "gazette", "officialCorrection": "correction", "other": "collection"}
    titles = {"promulgation": "架空官報 第一号", "officialCorrection": "架空官報 第五号 正誤", "other": "架空法令全書 第一巻"}
    package(folder + "/versions/" + S, paragraph("神"), SRC)
    sources = [dict(id=names[k], kind=k, title=titles[k], glyphPreservation="preserved") for k in kinds]
    cited = [dict(source=names[k], locator="一頁") for k in kinds]
    content = dict(status="complete", sources=cited, glyphCheck="verified")
    revision = dict(id=S, origin="enactment", status="active", effective=dict(date(1950), evidence=cited[-1:]),
                    applicability=dict(state="unsurveyed"), text=content)
    write(folder + "/history.yaml", dict(schemaVersion="loj-history/v1alpha2", record=dict(id=SRC), sources=sources,
          relations=[], revisions=[revision], coverage=dict(state="unconfirmed", knownGaps=[dict(text="後の改正")])))


if __name__ == "__main__":
    cases()
    glyph_cases()
