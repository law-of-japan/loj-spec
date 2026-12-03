"""Hand-authored L2 reference and appendix table cases of loj/v1alpha3 (REF-02 to REF-07, DDR-035).

Authoring helper. Not a parser: every expected tree, text and reference result below is written by hand from
the spec text. The only computation is data assembly: node IDs joined from their parts as written here, the
code point offset of a phrase in a text written here, and the copies of positive inputs with the edits listed
in the index (derivedFrom). CI does not run this script; tests/test_artifacts.py imports it (which writes
nothing) and checks that the files main() would write match the checked-in files.

It keeps cases pkg-001 to pkg-007 of conformance/v1alpha3/manifest.json and replaces pkg-008 and later.
New cases go at the end: the case number follows the order of definition.
"""
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DST = ROOT / "conformance/v1alpha3"
FIRST = 8
VERSION = "loj/v1alpha3"
LAW = {"id": "20990101-act-1", "title": "架空雲保管法（実在しないサンプル）", "type": "act",
       "number": "架空法律第一号", "promulgatedAt": "2099-01-01", "language": "ja"}
LID = LAW["id"]
MAIN = LID + "/main"


def manifest(files, **extra):
    man = {"schemaVersion": VERSION, "law": LAW,
           "documents": [{"path": name, "parent": parent} for name, parent in files]}
    man.update(extra)
    return json.dumps(man, ensure_ascii=False, indent=2) + "\n"


def node(kind, ident, number=None, display="", content=None, **extra):
    value = {"kind": kind, "id": ident, "number": number, "display": display, "content": content or []}
    value.update(extra)
    return value


def text(value):
    return {"text": value}


def para(parent, number, body, display="", children=()):
    ident = parent + "/paragraph/" + number
    return node("Paragraph", ident, number, display, [text(body)] + [c(ident) for c in children], numbering="explicit")


def item(number, display, body):
    return lambda p: node("Item", p + "/item/" + number, number, display, [text(body)])


def article(number, display, paragraphs):
    ident = MAIN + "/article/" + number
    return node("Article", ident, number, display, [p(ident) for p in paragraphs], status="active")


def deleted(number, display):
    return node("Article", MAIN + "/article/" + number, number, display, [], status="deleted")


def ast(main_children, after=()):
    root = node("Law", LID, None, LAW["title"], [node("MainProvision", MAIN, None, "", main_children)] + list(after))
    return {"schemaVersion": VERSION, "law": LAW, "root": root}


def ref(node_id, body, phrase, target, result="resolved", nth=1):
    """One reference result: the phrase is looked up in the node's own text as written here (data assembly)."""
    at = -1
    for _ in range(nth):
        at = body.index(phrase, at + 1)
    return {"from": {"node": node_id, "offset": at, "length": len(phrase)}, "target": target, "result": result}


def l2(result):
    return [{"check": "L2", "result": result}]


def diag(rule, cls="error"):
    return {"rule": rule, "schemaVersion": VERSION, "class": cls}


CASES = []
FILES = {}  # path -> bytes of every file main() writes, except the index
FOLDERS = []  # the input folder of each case, replaced as a whole by main()


def emit(path, data):
    FILES[path] = data.encode("utf-8") if isinstance(data, str) else data


def add_case(title, requirements, success, expected, folder, derived=None, check="L2", repository=None):
    ident = "pkg-%03d" % (FIRST + len(CASES))
    exp_path = "conformance/v1alpha3/expected/" + ident + ".json"
    emit(ROOT / exp_path, json.dumps(expected, ensure_ascii=False, indent=2) + "\n")
    entry = {"id": ident, "title": title, "requirements": requirements, "check": check, "normative": True,
             "input": {"kind": "package", "path": (folder / "law.yaml").relative_to(ROOT).as_posix()},
             "expected": exp_path, "success": success}
    if repository is not None:
        entry.update(category="evidence", input={"kind": "repository", "path": repository.relative_to(ROOT).as_posix()})
    if derived:
        entry["derivedFrom"] = [derived]
    CASES.append(entry)
    return ident


def next_folder(success):
    return DST / ("valid" if success else "invalid") / ("pkg-%03d" % (FIRST + len(CASES)))


def positive(title, requirements, files, expected, man_extra=None):
    folder = next_folder(True)
    FOLDERS.append(folder)
    emit(folder / "law.yaml", manifest([(name, parent) for name, parent, _ in files], **(man_extra or {})))
    for name, _, body in files:
        emit(folder / name, body)
    return add_case(title, requirements, True, expected, folder)


def source_files(source):
    """The files of a checked-in positive input directory, or of one written above."""
    found = {path.relative_to(source).as_posix(): data for path, data in FILES.items()
             if source in path.parents}
    if found:
        return found
    return {path.relative_to(source).as_posix(): path.read_bytes() for path in sorted(source.rglob("*")) if path.is_file()}


def negative(title, requirements, source, edits, expected, check="L2"):
    """A copy of a positive input directory with the edits applied in order (each replaces the first match)."""
    folder = next_folder(False)
    FOLDERS.append(folder)
    built = source_files(source)
    for edit in edits:
        body = built[edit["file"]].decode("utf-8")
        assert edit["old"] in body, (title, edit)
        built[edit["file"]] = body.replace(edit["old"], edit["new"], 1).encode("utf-8")
    for name, data in built.items():
        emit(folder / name, data)
    derived = {"path": folder.relative_to(ROOT).as_posix(), "from": source.relative_to(ROOT).as_posix(), "edits": edits}
    return add_case(title, requirements, False, expected, folder, derived, check)


def edit(old, new, file="main.md"):
    return {"file": file, "old": old, "new": new}


def fail(*rules, refs=None, result="fail"):
    value = {"results": l2(result), "diagnostics": [diag(r) if isinstance(r, str) else diag(*r) for r in rules]}
    if refs:
        value["nodeReferences"] = refs
    return value


# --- pkg-008: one file -------------------------------------------------------------------------------
A1P1 = "この法律は、雲の保管について定める。保管の方法は、第七条による。\n"
A2P1 = "保管所は、次に掲げる雲を保管する。\n"
A2P2 = ("２　前項第一号の雲の記録は、[架空の資料](https://example.com/clouds)及び"
        "[架空の記録](loj:loj/20990101-act-1/abcdefgh)を参考にする。[第一条](#article-1)も同じとする。\n")
A7P1 = "第二条から第六条までの規定により保管した雲は、第一条及び第二条第二項の定めにかかわらず、第一条から第五条までの例による。\n"
A7P2 = "２　第三条から第五条まで及び第六条は、削除されている。\n"
ONE_FILE = (
    "# 第一条\n<!-- loj:paragraph number=1 -->\n"
    "この法律は、雲の保管について定める。保管の方法は、[第七条](lojref:main/article/7)による。\n"
    "<!-- loj:end-paragraph -->\n"
    "# 第二条\n<!-- loj:paragraph number=1 -->\n" + A2P1 +
    "<!-- loj:item number=1 -->\n一　積雲\n<!-- loj:end-item -->\n"
    "<!-- loj:item number=2 -->\n二　層雲\n<!-- loj:end-item -->\n"
    "<!-- loj:end-paragraph -->\n<!-- loj:paragraph number=2 -->\n"
    "２　[前項第一号](lojref:main/article/2/paragraph/1/item/1)の雲の記録は、[架空の資料](https://example.com/clouds)及び"
    "[架空の記録](loj:loj/20990101-act-1/abcdefgh)を参考にする。[第一条](#article-1)も同じとする。\n"
    "<!-- loj:end-paragraph -->\n"
    "# 第三条から第五条まで\n削除\n\n"
    "# 第六条\n削除\n\n"
    "# 第七条\n<!-- loj:paragraph number=1 -->\n"
    "[第二条から第六条まで](lojref:main/article/2..main/article/6)の規定により保管した雲は、"
    "[第一条](lojref:main/article/1)及び[第二条第二項](lojref:main/article/2/paragraph/2)の定めにかかわらず、"
    "[第一条から第五条まで](lojref:main/article/1..main/article/3:5)の例による。\n"
    "<!-- loj:end-paragraph -->\n<!-- loj:paragraph number=2 -->\n"
    "２　[第三条から第五条まで](lojref:main/article/3:5)及び[第六条](lojref:main/article/6)は、削除されている。\n"
    "<!-- loj:end-paragraph -->\n")
ONE_AST = ast([
    article("1", "第一条", [lambda a: para(a, "1", A1P1)]),
    article("2", "第二条", [lambda a: para(a, "1", A2P1, children=[item("1", "一", "一　積雲\n"), item("2", "二", "二　層雲\n")]),
                          lambda a: para(a, "2", A2P2, display="２")]),
    deleted("3:5", "第三条から第五条まで"),
    deleted("6", "第六条"),
    article("7", "第七条", [lambda a: para(a, "1", A7P1), lambda a: para(a, "2", A7P2, display="２")])])
P11 = MAIN + "/article/1/paragraph/1"
P22 = MAIN + "/article/2/paragraph/2"
P71 = MAIN + "/article/7/paragraph/1"
P72 = MAIN + "/article/7/paragraph/2"
R_ART7 = ref(P11, A1P1, "第七条", "main/article/7")
R_RANGE = ref(P71, A7P1, "第二条から第六条まで", "main/article/2..main/article/6")
R_RANGE_DELETED_END = ref(P71, A7P1, "第一条から第五条まで", "main/article/1..main/article/3:5")
R_RANGE_DELETED = ref(P72, A7P2, "第三条から第五条まで", "main/article/3:5")
ONE_REFS = [
    R_ART7,
    ref(P22, A2P2, "前項第一号", "main/article/2/paragraph/1/item/1"),
    R_RANGE,
    ref(P71, A7P1, "第一条", "main/article/1", nth=1),
    ref(P71, A7P1, "第二条第二項", "main/article/2/paragraph/2"),
    R_RANGE_DELETED_END,
    R_RANGE_DELETED,
    ref(P72, A7P2, "第六条", "main/article/6")]
positive("一つのファイルの中の参照（条・項・号、削除条、範囲の削除条、範囲、通常のリンクと固定参照の表記のリンク）",
         ["REF-01", "REF-02", "REF-04", "REF-05", "REF-06", "REF-07", "AST-01"],
         [("main.md", "main", ONE_FILE)], {"ast": ONE_AST, "results": l2("pass"), "nodeReferences": ONE_REFS})
ONE = DST / "valid/pkg-008"

# --- pkg-009: split files --------------------------------------------------------------------------
S_P1 = "保管する雲の種類は、別表第一に掲げる。\n"
S_P2 = "２　この法律の施行の期日は、附則で定める。\n"
S_SUPP = "この法律は、公布の日から施行する。ただし、第一条第二項の規定は、別に定める日から施行する。\n"
S_TABLE = "| 雲 | 根拠 |\n| --- | --- |\n| 積雲 | 第一条第一項 |\n"
SUPP = LID + "/supplement/original"
APPX = LID + "/appendix/table-1"
SPLIT_AST = ast(
    [article("1", "第一条", [lambda a: para(a, "1", S_P1), lambda a: para(a, "2", S_P2, display="２")])],
    after=[node("SupplementaryProvision", SUPP, None, "附　則", [para(SUPP, "1", S_SUPP)]),
           node("AppendedMaterial", APPX, None, "別表第一", [text(S_TABLE)])])
positive("分割したファイルの間の参照（本則から附則・附属資料、附則から本則、附属資料の本文から本則）",
         ["REF-04", "REF-05", "REF-07", "AST-01"],
         [("main.md", "main", "# 第一条\n<!-- loj:paragraph number=1 -->\n"
           "保管する雲の種類は、[別表第一](lojref:appendix/table-1)に掲げる。\n<!-- loj:end-paragraph -->\n"
           "<!-- loj:paragraph number=2 -->\n２　この法律の施行の期日は、[附則](lojref:supplement/original)で定める。\n"
           "<!-- loj:end-paragraph -->\n"),
          ("supp.md", "supplement/original", "# 附　則\n<!-- loj:paragraph number=1 -->\n"
           "この法律は、公布の日から施行する。ただし、[第一条第二項](lojref:main/article/1/paragraph/2)の規定は、"
           "別に定める日から施行する。\n<!-- loj:end-paragraph -->\n"),
          ("table.md", "appendix/table-1", "# 別表第一\n| 雲 | 根拠 |\n| --- | --- |\n"
           "| 積雲 | [第一条第一項](lojref:main/article/1/paragraph/1) |\n")],
         {"ast": SPLIT_AST, "results": l2("pass"), "nodeReferences": [
             ref(MAIN + "/article/1/paragraph/1", S_P1, "別表第一", "appendix/table-1"),
             ref(MAIN + "/article/1/paragraph/2", S_P2, "附則", "supplement/original"),
             ref(SUPP + "/paragraph/1", S_SUPP, "第一条第二項", "main/article/1/paragraph/2"),
             ref(APPX, S_TABLE, "第一条第一項", "main/article/1/paragraph/1")]},
         man_extra={"supplements": [{"key": "original", "title": "制定附則"}],
                    "appendices": [{"key": "table-1", "title": "別表第一"}]})
SPLIT = DST / "valid/pkg-009"

# --- pkg-010: no marks -----------------------------------------------------------------------------
N_P1 = ("雲の記録は、[架空の資料](https://example.com/clouds)及び[架空の記録](loj:loj/20990101-act-1/abcdefgh)による。"
        "[雲の図](figures/cloud.md)と[第一条](#article-1)を参照する。\n")
positive("印のない版（通常のリンク、固定参照の表記、相対パス、フラグメントのリンクだけ）", ["REF-01", "REF-07"],
         [("main.md", "main", "# 第一条\n<!-- loj:paragraph number=1 -->\n" + N_P1 + "<!-- loj:end-paragraph -->\n")],
         {"ast": ast([article("1", "第一条", [lambda a: para(a, "1", N_P1)])]), "results": l2("notApplicable")})

# --- negatives: the target ----------------------------------------------------------------------------
negative("存在しない条を指す印", ["REF-04"], ONE, [edit("lojref:main/article/7)", "lojref:main/article/999)")],
         fail("REF-04", refs=[dict(R_ART7, target="main/article/999", result="error")]))
negative("範囲の削除条に含まれる一つの条のIDを指す印", ["REF-04"], ONE,
         [edit("lojref:main/article/3:5)", "lojref:main/article/4)")],
         fail("REF-04", refs=[dict(R_RANGE_DELETED, target="main/article/4", result="error")]))
negative("終点が存在しない範囲", ["REF-04", "REF-06"], ONE,
         [edit("lojref:main/article/2..main/article/6)", "lojref:main/article/2..main/article/99)")],
         fail("REF-04", refs=[dict(R_RANGE, target="main/article/2..main/article/99", result="error")]))
negative("始点が終点より後の範囲", ["REF-06"], ONE,
         [edit("lojref:main/article/2..main/article/6)", "lojref:main/article/6..main/article/2)")],
         fail("REF-06", refs=[dict(R_RANGE, target="main/article/6..main/article/2", result="error")]))
negative("始点と終点が同じ範囲", ["REF-06"], ONE,
         [edit("lojref:main/article/2..main/article/6)", "lojref:main/article/6..main/article/6)")],
         fail("REF-06", refs=[dict(R_RANGE, target="main/article/6..main/article/6", result="error")]))
negative("親が異なる項の範囲", ["REF-06"], ONE,
         [edit("lojref:main/article/2..main/article/6)", "lojref:main/article/2/paragraph/2..main/article/7/paragraph/1)")],
         fail("REF-06", refs=[dict(R_RANGE, target="main/article/2/paragraph/2..main/article/7/paragraph/1", result="error")]))
negative("kindが異なる範囲（本則から附則まで）", ["REF-06"], SPLIT,
         [edit("lojref:supplement/original)", "lojref:main..supplement/original)")],
         fail("REF-06", refs=[ref(MAIN + "/article/1/paragraph/2", S_P2, "附則", "main..supplement/original", "error")]))
CELL_TEXT = "前項の表の一号倉庫は、白雲を保管する。\n"
negative("表のセルを指す印", ["REF-05"], ROOT / "conformance/v1alpha2/valid/pkg-110",
         [edit("loj/v1alpha2", VERSION, "law.yaml"),
          edit("前項の表は、保管の場所を定める。", "前項の表の[一号倉庫](lojref:main/article/1/paragraph/1/table/1/row/k3v9/cell/2)は、白雲を保管する。")],
         fail("REF-05"))
negative("改正内容の中の印", ["REF-03"], ROOT / "conformance/v1alpha2/valid/pkg-192",
         [edit("loj/v1alpha2", VERSION, "law.yaml"),
          edit("高い空の雲を観る。", "高い空の[雲](lojref:main/paragraph/1)を観る。")],
         fail("REF-03"))

# --- negatives: the syntax ------------------------------------------------------------------------------
negative("文法に合わないリンク先（空の区間）", ["REF-02"], ONE, [edit("lojref:main/article/7)", "lojref:main//article/7)")],
         fail("REF-02"))
negative("law.idを含む完全な形のリンク先", ["REF-02"], ONE,
         [edit("lojref:main/article/7)", "lojref:20990101-act-1/main/article/7)")], fail("REF-02"))
negative("参照リンクの印", ["REF-02"], ONE,
         [edit("[第七条](lojref:main/article/7)による。\n", "[第七条][art7]による。\n\n[art7]: lojref:main/article/7\n")],
         fail("REF-02"))
negative("自動リンクの印", ["REF-02"], ONE,
         [edit("[第七条](lojref:main/article/7)", "第七条（<lojref:main/article/7>）")], fail("REF-02"))
negative("titleを持つ印", ["REF-02"], ONE,
         [edit("[第七条](lojref:main/article/7)", "[第七条](lojref:main/article/7 \"第七条\")")], fail("REF-02"))
negative("表示語句が空の印", ["REF-02"], ONE,
         [edit("[第七条](lojref:main/article/7)", "第七条[](lojref:main/article/7)")], fail("REF-02"))

# --- negatives: L1 does not pass ---------------------------------------------------------------------
UNCLOSED = edit("削除されている。\n<!-- loj:end-paragraph -->\n", "削除されている。\n")
negative("L1が不合格で、印に構文の違反がない（L2は未完了）", ["REF-07", "DIR-02"], ONE, [UNCLOSED],
         fail("DIR-02", ("REF-07", "undetermined"), result="incomplete"))
negative("L1が不合格で、印に構文の違反がある（L2は不合格）", ["REF-02", "REF-07", "DIR-02"], ONE,
         [edit("lojref:main/article/7)", "lojref:main//article/7)"), UNCLOSED], fail("DIR-02", "REF-02", ("REF-07", "undetermined")))


# DDR-036. Row order and spans in the expected tree are specified independently of the Markdown.
def appendix_row(table, key, cells, header=False):
    ident = APPX + "/table/" + table + "/row/" + key
    return node("Row", ident, key=key, content=[
        node("Cell", ident + "/cell/" + str(i), str(i), content=[text(body + "\n")], **attrs)
        for i, (body, attrs) in enumerate(cells, 1)
    ], **({"role": "header"} if header else {}))


TABLES = next_folder(True)
TABLE_BODY = "別表の積雲の項による。\n"
TARGET = "appendix/table-1/table/1"
ROW_TARGET = TARGET + "/row/m4d9"
TABLE_AST = ast([article("1", "第一条", [lambda a: para(a, "1", TABLE_BODY)])], after=[
    node("AppendedMaterial", APPX, display="別表第一", content=[
        node("Table", APPX + "/table/1", "1", content=[
            appendix_row("1", "7qx2", [("種類", {"rowspan": 2}), ("保管", {"colspan": 2})], header=True),
            appendix_row("1", "a2b3", [("場所", {}), ("期間", {})], header=True),
            appendix_row("1", "m4d9", [("積雲", {}), ("倉庫", {}), ("一年", {})])]),
        text("備考　期間は入庫の日から数える。\n"),
        node("Table", APPX + "/table/2", "2", content=[
            appendix_row("2", "7qx2", [("例外", {})], header=True),
            appendix_row("2", "b3c4", [("雨雲", {})])])])])
positive("別表の二つの表と備考、先頭二行と一行の見出し、縦横の結合、表と行への参照",
         ["TABLE-01", "TABLE-02", "TABLE-03", "TABLE-04", "HEAD-03", "AST-01", "ID-01", "REF-05"],
         [("main.md", "main", "# 第一条\n<!-- loj:paragraph number=1 -->\n"
           "[別表](lojref:appendix/table-1/table/1)の[積雲](lojref:appendix/table-1/table/1/row/m4d9)の項による。\n"
           "<!-- loj:end-paragraph -->\n"),
          ("table.md", "appendix/table-1", """# 別表第一
<!-- loj:table number=1 -->
<!-- loj:row key=7qx2 role=header -->
<!-- loj:cell rowspan=2 -->
種類
<!-- loj:end-cell -->
<!-- loj:cell colspan=2 -->
保管
<!-- loj:end-cell -->
<!-- loj:end-row -->
<!-- loj:row key=a2b3 role=header -->
<!-- loj:cell -->
場所
<!-- loj:end-cell -->
<!-- loj:cell -->
期間
<!-- loj:end-cell -->
<!-- loj:end-row -->
<!-- loj:row key=m4d9 -->
<!-- loj:cell -->
積雲
<!-- loj:end-cell -->
<!-- loj:cell -->
倉庫
<!-- loj:end-cell -->
<!-- loj:cell -->
一年
<!-- loj:end-cell -->
<!-- loj:end-row -->
<!-- loj:end-table -->
備考　期間は入庫の日から数える。
<!-- loj:table number=2 -->
<!-- loj:row key=7qx2 role=header -->
<!-- loj:cell -->
例外
<!-- loj:end-cell -->
<!-- loj:end-row -->
<!-- loj:row key=b3c4 -->
<!-- loj:cell -->
雨雲
<!-- loj:end-cell -->
<!-- loj:end-row -->
<!-- loj:end-table -->
""")], {"ast": TABLE_AST, "results": l2("pass"), "nodeReferences": [
             ref(MAIN + "/article/1/paragraph/1", TABLE_BODY, "別表", TARGET),
             ref(MAIN + "/article/1/paragraph/1", TABLE_BODY, "積雲", ROW_TARGET)]},
         man_extra={"appendices": [{"key": "table-1", "title": "別表第一"}]})


def appendix_error(title, rule, change):
    negative(title, [rule], TABLES, [change], {"diagnostics": [diag(rule)]}, check="L1")


appendix_error("通常の行の後に見出しの行", "TABLE-02", edit("7qx2 role=header", "7qx2", "table.md"))
appendix_error("別表にマーカーとGFMの表を併記", "TABLE-01",
               edit("備考", "\n| 雲 |\n| --- |\n| 積雲 |\n\n備考", "table.md"))
appendix_error("別表の表の外に行", "DIR-02",
               edit("備考", "<!-- loj:row key=c4d5 -->\n<!-- loj:cell -->\n霧\n<!-- loj:end-cell -->\n"
                    "<!-- loj:end-row -->\n備考", "table.md"))
appendix_error("別表の斜線で分けた欄を申告", "BASIC-03",
               edit('"documents":', '"unsupportedFeatures": ["斜線で分けた欄"],\n  "documents":', "law.yaml"))
negative("別表のセルを指す印", ["REF-05"], TABLES,
         [edit(ROW_TARGET + ")", ROW_TARGET + "/cell/1)")], fail("REF-05", refs=[
             ref(MAIN + "/article/1/paragraph/1", TABLE_BODY, "別表", TARGET),
             ref(MAIN + "/article/1/paragraph/1", TABLE_BODY, "積雲", ROW_TARGET + "/cell/1", "error")]))


# REF-08: the reservation is independent of the L2 mark next to the ordinary link.
LINKS = next_folder(True)
ORDINARY = "[記録](loj:loj/20990101-act-1/6w3k9q2p)"
LINK_TEXT = ORDINARY + "は第一条による。\n"
positive("loj:のリンクを保持し、lojref:の印だけを解決する", ["REF-01", "REF-08", "REF-07"],
         [("main.md", "main", "# 第一条\n<!-- loj:paragraph number=1 -->\n" + ORDINARY +
           "は[第一条](lojref:main/article/1)による。\n<!-- loj:end-paragraph -->\n")],
         {"ast": ast([article("1", "第一条", [lambda a: para(a, "1", LINK_TEXT)])]), "results": l2("pass"),
          "nodeReferences": [ref(MAIN + "/article/1/paragraph/1", LINK_TEXT, "第一条", "main/article/1")]})

RESERVED = edit(ORDINARY, "[記録](lojxref:7qx2m4d9ab)")
for title, change in [
        ("インラインリンク", RESERVED),
        ("参照リンク", edit(ORDINARY, "[記録][old]\n\n[old]: lojxref:7qx2m4d9ab\n\n")),
        ("自動リンク", edit(ORDINARY, "<lojxref:7qx2m4d9ab>")),
        ("大文字のスキーム", edit(ORDINARY, "[記録](LOJXREF:7qx2m4d9ab)"))]:
    negative("予約したlojxref:の" + title, ["REF-08"], LINKS, [change],
             {"diagnostics": [diag("REF-08")]}, check="L1")

for rule, title, change in [
        ("DIR-02", "項が閉じていない", edit("<!-- loj:end-paragraph -->\n", "")),
        ("BASIC-03", "未対応の構造を申告した",
         edit('"documents":', '"unsupportedFeatures": ["図"],\n  "documents":', "law.yaml"))]:
    negative(title + "場合も予約したリンクを報告する", ["REF-08", rule], LINKS, [RESERVED, change],
             {"diagnostics": [diag("REF-08"), diag(rule)]}, check="L1")


# The reservation applies to the parsed destination, not a substring of the input.
for title, link in [
        ("エスケープしたコロン", r"[記録](lojxref\:x)"),
        ("文字参照で書いたコロン", "[記録](lojxref&#58;x)"),
        ("省略形の参照リンク", "[記録]\n\n[記録]: lojxref:x\n\n")]:
    negative("予約したリンク先を持つ" + title, ["REF-08"], LINKS, [edit(ORDINARY, link)],
             {"diagnostics": [diag("REF-08")]}, check="L1")

EXCLUDED = "`[記録](lojxref:x)`と![図](lojxref:y)\n\n[未使用]: lojxref:z\n"
positive("コード、画像、未使用の参照定義は予約に当たらない", ["REF-08", "REF-07"],
         [("main.md", "main", "# 第一条\n<!-- loj:paragraph number=1 -->\n" + EXCLUDED + "<!-- loj:end-paragraph -->\n")],
         {"ast": ast([article("1", "第一条", [lambda a: para(a, "1", EXCLUDED)])]), "results": l2("notApplicable")})


def port_package_cases():
    """Keep the published L0/L1 fixtures byte-for-byte except for the version token in law.yaml.

    These are copies of hand-authored expectations, not results of parsing. Unknown versions stay unknown.
    The old, informative pkg-026 uses a provisional L2 notation; the new REF-04 cases supersede it.
    """
    old = ROOT / "conformance/v1alpha2"
    cases = json.loads((old / "manifest.json").read_text(encoding="utf-8"))["cases"]
    assert len(cases) == 233
    for case in cases:
        if case["id"] == "pkg-026":
            assert not case["normative"]
            continue
        assert case["normative"] and case["check"] in ("L0", "L1")
        folder = next_folder(case["success"])
        FOLDERS.append(folder)
        source = (ROOT / case["input"]["path"]).parent
        data = source_files(source)
        edits = []
        if case["id"] not in ("pkg-058", "pkg-124"):
            count = 2 if case["id"] == "pkg-059" else 1  # duplicate YAML key
            assert data["law.yaml"].count(b"loj/v1alpha2") == count
            data["law.yaml"] = data["law.yaml"].replace(b"loj/v1alpha2", VERSION.encode())
            edits = [edit("loj/v1alpha2", VERSION, "law.yaml")] * count
        for name, body in data.items():
            emit(folder / name, body)
        expected = json.loads((ROOT / case["expected"]).read_text(encoding="utf-8"))
        if "ast" in expected:
            expected["ast"]["schemaVersion"] = VERSION
        for d in expected.get("diagnostics", []):
            assert d["schemaVersion"] == "loj/v1alpha2"
            d["schemaVersion"] = VERSION
        derived = {"path": folder.relative_to(ROOT).as_posix(), "from": source.relative_to(ROOT).as_posix(),
                   "edits": edits}
        add_case(case["title"], case["requirements"], case["success"], expected, folder, derived, case["check"])


port_package_cases()


# A split appendix. Its second file consists only of a table. The image uses a reference definition.
SPLIT_TABLE = next_folder(True)
IMAGE = "![図][img]\n\n[img]: lojxref:x\n"
APPENDIX_TEXT = "# 別表第一\n" + IMAGE
SHORT_TABLE = """<!-- loj:table number=1 -->
<!-- loj:row role=header key=7qx2 -->
<!-- loj:cell -->
種類
<!-- loj:end-cell -->
<!-- loj:end-row -->
<!-- loj:row key=m4d9 -->
<!-- loj:cell -->
積雲
<!-- loj:end-cell -->
<!-- loj:end-row -->
<!-- loj:end-table -->
"""


def short_table(parent):
    ident = parent + "/table/1"
    return node("Table", ident, "1", content=[
        node("Row", ident + "/row/7qx2", key="7qx2", role="header", content=[
            node("Cell", ident + "/row/7qx2/cell/1", "1", content=[text("種類\n")])]),
        node("Row", ident + "/row/m4d9", key="m4d9", content=[
            node("Cell", ident + "/row/m4d9/cell/1", "1", content=[text("積雲\n")])])])


positive("本文と分割した別表の見出し行、参照形式の画像、表だけの後続ファイル",
         ["MAN-03", "REF-08", "TABLE-01", "TABLE-02", "AST-01", "DIR-01"],
         [("main.md", "main", "# 第一条\n<!-- loj:paragraph number=1 -->\n次の表による。\n" +
           SHORT_TABLE + "<!-- loj:end-paragraph -->\n"),
          ("title.md", "appendix/table-1", APPENDIX_TEXT), ("second.md", "appendix/table-1", SHORT_TABLE)],
         {"ast": ast([article("1", "第一条", [lambda a: para(a, "1", "次の表による。\n", children=[short_table])])],
                     after=[node("AppendedMaterial", APPX, display="別表第一", content=[text(IMAGE), short_table(APPX)])]),
          "results": l2("notApplicable")}, man_extra={"appendices": [{"key": "table-1", "title": "別表第一"}]})

for title, rule, change in [
        ("後続の別表のセルに予約したリンク", "REF-08", edit("積雲", "[積雲](lojxref:x)", "second.md")),
        ("別のファイルにあるGFMの表も混在になる", "TABLE-01", edit(IMAGE, IMAGE + "\n| 雲 |\n| --- |\n| 雨雲 |\n", "title.md")),
        ("本文の表で通常の行の後に見出しの行", "TABLE-02",
         edit(SHORT_TABLE, SHORT_TABLE.replace("role=header ", "").replace("key=m4d9", "key=m4d9 role=header"))),
        ("行の未知のrole", "DIR-01", edit("role=header", "role=body"))]:
    negative(title, [rule], SPLIT_TABLE, [change], {"diagnostics": [diag(rule)]}, check="L1")


# TYPE-07: the same range label in different scripts, an individual number in it, and a different existing node.
RANGE_HISTORY = """schemaVersion: loj-history/v1alpha1
record: {id: 20990101-act-1, label: 架空雲保管法}
sources:
  - {id: src-fiction, kind: other, title: 架空の資料}
relations:
  - id: rel-amend
    type: amends
    from: {id: 20990301-act-2, label: 架空の改正法}
    evidence: [{source: src-fiction, locator: 本則}]
    verification: {state: unverified, reason: 架空の資料}
    status: active
    items:
      - id: i1
        scope: {text: 第二條及ヒ第三條, nodes: ["20990101-act-1/main/article/2:3"]}
        effective: {state: unknown, reason: 架空の資料}
        evidence: [{source: src-fiction, locator: 本則}]
        verification: {state: unverified, reason: 架空の資料}
revisions:
  - id: c4f7h2k9
    origin: enactment
    effective: {state: unknown, reason: 架空の資料}
    applicability: {state: unsurveyed}
    text: {status: absent}
    status: active
  - id: d5g8j3m6
    basedOn: c4f7h2k9
    basis: [{relation: rel-amend, items: [i1]}]
    effective: {state: unknown, reason: 架空の資料}
    applicability: {state: unsurveyed}
    text:
      status: complete
      sources: [{source: src-fiction, locator: 本則}]
      glyphCheck: unverified
    status: active
coverage: {state: unconfirmed}
"""
SCOPE_SOURCE = next_folder(True) / "repo"
for title, result, change in [
        ("範囲の削除条を異なる字体の範囲で指す", "pass", None),
        ("範囲の削除条の中の一条だけを指す", "incomplete", edit("第二條及ヒ第三條", "第二條", "history.yaml")),
        ("範囲の削除条を指す語句に存在する別の条のID", "fail", edit("article/2:3", "article/1", "history.yaml"))]:
    success = result != "fail"
    folder = next_folder(success)
    FOLDERS.append(folder)
    repo = folder / "repo"
    derived = None
    if change is None:
        emit(repo / "history.yaml", RANGE_HISTORY)
        emit(repo / "versions/d5g8j3m6/law.yaml", manifest([("main.md", "main")]))
        emit(repo / "versions/d5g8j3m6/main.md", "# 第一条\n<!-- loj:paragraph number=1 -->\n雲を保管する。\n"
             "<!-- loj:end-paragraph -->\n# 第二条及び第三条\n削除\n")
    else:
        for name, data in source_files(SCOPE_SOURCE).items():
            if name == change["file"]:
                data = data.replace(change["old"].encode(), change["new"].encode(), 1)
            emit(repo / name, data)
        derived = {"path": repo.relative_to(ROOT).as_posix(), "from": SCOPE_SOURCE.relative_to(ROOT).as_posix(),
                   "edits": [change]}
    outcome = {"results": [{"check": "L3", "category": "evidence", "result": result}]}
    if result != "pass":
        outcome["diagnostics"] = [{"rule": "TYPE-07", "schemaVersion": "common/v1alpha2",
                                   "class": "undetermined" if success else "error"}]
    add_case(title, ["TYPE-07", "TYPE-08", "HEAD-04"], success, outcome, folder, derived, check="L3",
             repository=repo)


def index():
    data = json.loads((DST / "manifest.json").read_text(encoding="utf-8"))
    kept = [case for case in data["cases"] if int(case["id"].split("-")[1]) < FIRST]
    data["cases"] = kept + CASES
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def main():
    for folder in FOLDERS:
        if folder.exists():
            shutil.rmtree(folder)
    for path in (DST / "expected").glob("pkg-*.json"):
        if int(path.stem.split("-")[1]) >= FIRST:
            path.unlink()
    for path, data in FILES.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    (DST / "manifest.json").write_bytes(index().encode("utf-8"))


if __name__ == "__main__":
    main()
