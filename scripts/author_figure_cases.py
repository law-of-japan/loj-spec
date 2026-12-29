"""Expand the hand-written figure cases (FIG-01, FIG-02 of loj/v1alpha4).

The inputs and the expected results are written here by hand; nothing is parsed or judged. Run after author_ruby_cases.py.
Cases already in the index (matched by title) keep their IDs; new ones are appended.
The change case (CHG-01, HIST-08) reads the files of coll-030; run author_collation_cases.py before it.
"""
import json

import author_ruby_cases as ruby
from author_ruby_cases import A, LAW, P, PKG, article, node, para, paragraph, write


def figure(number):
    return f"<!-- loj:figure number={number} -->\n"


def drawn(parent, number):
    return node("Figure", f"{parent}/figure/{number}", str(number), "", [])


def item(body):
    return f"<!-- loj:item number=1 -->\n{body}<!-- loj:end-item -->\n"


def law(appendices):
    """appendices: (key, title, bodies); each body is one file of the scope of the appendix."""
    meta = dict(id=LAW, title="架空雲旗法", type="act", number="架空法律第一号", promulgatedAt="2099-01-01", language="ja")
    manifest = dict(schemaVersion=PKG, law=meta, documents=[dict(path="main.md", parent="main")])
    for key, _, bodies in appendices:
        manifest["documents"] += [dict(path=file_name(key, i), parent="appendix/" + key) for i in range(len(bodies))]
    if appendices:
        manifest["appendices"] = [dict(key=key, title=title) for key, title, _ in appendices]
    return manifest


def file_name(key, i):
    return f"{key}-{i + 1}.md" if i else f"{key}.md"


def tree(paragraphs, *appendices):
    top = [node("MainProvision", "/main", None, "", [
        node("Article", "/main/article/1", "1", "第一条", paragraphs, status="active")])]
    return dict(schemaVersion=PKG, law=law([])["law"], root=node("Law", "", None, "架空雲旗法", top + list(appendices)))


def appendix(key, title, content):
    return node("AppendedMaterial", "/appendix/" + key, None, title, content)


TABLE = "<!-- loj:table number=1 -->\n<!-- loj:row key=a001 -->\n<!-- loj:cell -->\n{}<!-- loj:end-cell -->\n<!-- loj:end-row -->\n<!-- loj:end-table -->\n"
CODE = "```html\n<!-- loj:figure number=1 -->\n```\n"

# (title, main.md after the heading of the article, appendices, AST)
POSITIVE = [
    ("字の後に図のある附属資料と、図だけの附属資料",
     paragraph("雲旗の制式は、別記第一及び別記第二のとおりとする。\n"),
     [("flag", "別記第一", ["# 別記第一\n雲旗の図\n\n" + figure(1) + "備考　雲の色は、白とする。\n"]),
      ("map", "別記第二", ["# 別記第二\n" + figure(1)])],
     tree([para(1, "", [{"text": "雲旗の制式は、別記第一及び別記第二のとおりとする。\n"}])],
          appendix("flag", "別記第一", [{"text": "雲旗の図\n\n"}, drawn("/appendix/flag", 1), {"text": "備考　雲の色は、白とする。\n"}]),
          appendix("map", "別記第二", [drawn("/appendix/map", 1)]))),
    ("項・号・細分の本文の図",
     paragraph("雲旗の形は、次の図のとおりとする。\n" + figure(1) + "旗竿の形は、次の図のとおりとする。\n" + figure(2)
               + item("一　雲の形は、次の図による。\n" + figure(1)
                      + "<!-- loj:subitem level=1 number=1 -->\nイ　積雲の形は、次の図による。\n" + figure(1)
                      + "<!-- loj:end-subitem -->\n")), [],
     tree([para(1, "", [
         {"text": "雲旗の形は、次の図のとおりとする。\n"}, drawn(A + "1", 1),
         {"text": "旗竿の形は、次の図のとおりとする。\n"}, drawn(A + "1", 2),
         node("Item", A + "1/item/1", "1", "一", [
             {"text": "一　雲の形は、次の図による。\n"}, drawn(A + "1/item/1", 1),
             node("Subitem", A + "1/item/1/subitem/1/1", "1", "イ", [
                 {"text": "イ　積雲の形は、次の図による。\n"}, drawn(A + "1/item/1/subitem/1/1", 1)], level=1)])])])),
    ("表と図のある附属資料と、図だけの後続のファイル",
     paragraph("雲旗の寸法は、別記のとおりとする。\n"),
     [("flag", "別記", ["# 別記\n" + TABLE.format("旗の縦\n") + figure(1), figure(2)])],
     tree([para(1, "", [{"text": "雲旗の寸法は、別記のとおりとする。\n"}])],
          appendix("flag", "別記", [
              node("Table", "/appendix/flag/table/1", "1", "", [
                  node("Row", "/appendix/flag/table/1/row/a001", None, "", [
                      node("Cell", "/appendix/flag/table/1/row/a001/cell/1", "1", "", [{"text": "旗の縦\n"}])], key="a001")]),
              drawn("/appendix/flag", 1), drawn("/appendix/flag", 2)]))),
    # The words and the name of the composer inside the score are not in the text; the lyrics printed apart are.
    ("図の中の字を起こさない楽譜と、マーカーに当たらないコードの中の字列",
     paragraph("雲の歌は、別記のとおりとする。\n" + CODE),
     [("song", "別記", ["# 別記\n一　歌詞\n雲は流れる\n\n二　楽曲\n\n" + figure(1)])],
     tree([para(1, "", [{"text": "雲の歌は、別記のとおりとする。\n" + CODE}])],
          appendix("song", "別記", [{"text": "一　歌詞\n雲は流れる\n\n二　楽曲\n\n"}, drawn("/appendix/song", 1)]))),
]

BODY = "雲旗の形は、次の図のとおりとする。\n"


def amended(instruction, content):
    return article("架空雲法の一部を次のように改正する。\n<!-- loj:amendment number=1 -->\n" + instruction
                   + "<!-- loj:amendment-content -->\n" + content
                   + "<!-- loj:end-amendment-content -->\n<!-- loj:end-amendment -->\n")


NEGATIVE = [
    ("連番でない図の番号", article(BODY + figure(1) + "旗竿の形は、次の図のとおりとする。\n" + figure(3)), "FIG-01"),
    ("重複した図の番号", article(BODY + figure(1) + "旗竿の形は、次の図のとおりとする。\n" + figure(1)), "FIG-01"),
    ("numberのない図のマーカー", article(BODY + "<!-- loj:figure -->\n"), "DIR-01"),
    ("図の終了のマーカー", article(BODY + figure(1) + "<!-- loj:end-figure -->\n"), "DIR-01"),
    ("表のセルの中の図", article("雲旗の形は、次の表のとおりとする。\n" + TABLE.format("旗の図\n" + figure(1))), "DIR-02"),
    ("改正内容の中の図", amended("別図を次のように改める。\n", "旗の図\n" + figure(1)), "DIR-02"),
    ("列記の中の図", article("雲旗の色は、次のとおりとする。\n<!-- loj:list number=1 -->\n白\n" + figure(1) + "<!-- loj:end-list -->\n"), "DIR-02"),
    ("条の直下の図", "# 第一条\n" + figure(1) + paragraph("雲旗の形は、前の図のとおりとする。\n"), "DIR-02"),
    ("図だけで本文のない項", article(figure(1)), "DIR-02"),
    ("改正内容の中の項の図", amended("第二条に次の一項を加える。\n", "<!-- loj:paragraph number=2 -->\n２　雲旗の形は、次の図のとおりとする。\n"
                           + figure(1) + "<!-- loj:end-paragraph -->\n"), "DIR-02"),
    ("改正内容の中の条の項の図", amended("第二条を次のように改める。\n", "# 第二条\n" + paragraph(BODY + figure(1))), "DIR-02"),
    ("改正内容の中の号の図", amended("第二条に次の一号を加える。\n", item("一　雲の形は、次の図による。\n" + figure(1))), "DIR-02"),
    ("改正内容の中の細分の図", amended("第二条第一号に次のように加える。\n", "<!-- loj:subitem level=1 number=1 -->\nイ　積雲の形は、次の図による。\n"
                            + figure(1) + "<!-- loj:end-subitem -->\n"), "DIR-02"),
]


def package_cases():
    index = ruby.ROOT / P / "manifest.json"
    manifest = json.loads(index.read_text(encoding="utf-8"))
    cases = manifest["cases"]
    known = {case["title"]: i for i, case in enumerate(cases)}
    rows = [(title, "# 第一条\n" + body, files, dict(ast=ast), ["FIG-01", "FIG-02", "AST-01"])
            for title, body, files, ast in POSITIVE]
    rows += [(title, body, [], dict(diagnostics=[{"rule": rule, "class": "error", "schemaVersion": PKG}]),
              ["FIG-01"] if rule == "FIG-01" else ["FIG-01", rule]) for title, body, rule in NEGATIVE]
    for title, body, appendices, expected, requirements in rows:
        at = known.get(title, len(cases))
        ident = f"pkg-{at + 1:03}"
        ok = "ast" in expected
        folder = P + ("/valid/" if ok else "/invalid/") + ident
        write(folder + "/law.yaml", law(appendices))
        write(folder + "/main.md", body)
        for key, _, bodies in appendices:
            for i, data in enumerate(bodies):
                write(f"{folder}/{file_name(key, i)}", data)
        path = f"{P}/expected/{ident}.json"
        write(path, expected)
        cases[at:at + 1] = [dict(id=ident, title=title, requirements=requirements, check="L1", normative=True,
                                 input=dict(kind="package", path=folder + "/law.yaml"), expected=path, success=ok)]
    write(P + "/manifest.json", manifest)


CHANGE = "図の実体を加えて欠落を解く"


def change_case():
    """CHG-01, CHG-02, HIST-08: the page of the figure (二頁) is recorded and cited later.

    text.status and gaps change and the AST does not. The change is a restoration, not metadata: the version before it
    is partial, so its AST could not be compared (CHG-04).
    """
    from author_collation_cases import OTHER, digest
    from author_next_cases import build_bundle

    source = ruby.ROOT / "conformance/loj-collation/v1alpha1/valid/coll-030/repo"
    old = {p.relative_to(source).as_posix(): p.read_bytes().decode() for p in sorted(source.rglob("*.*"))
           if p.is_file() and p.suffix != ".bin" and p.name != "collation.yaml"}
    history = json.loads(old["history.yaml"])
    text = history["revisions"][0]["text"]
    del text["gaps"]
    text["status"] = "complete"
    history["sources"][0]["artifacts"].append(
        dict(digest=digest(OTHER), mediaType="application/octet-stream", size=len(OTHER), part="二頁"))
    text["sources"].append(dict(source="primary", locator="二頁", artifacts=[digest(OTHER)]))
    new = dict(old, **{"history.yaml": json.dumps(history, indent=2, ensure_ascii=False) + "\n"})
    base = "conformance/" + ruby.COMMON
    index = ruby.ROOT / base / "manifest.json"
    manifest = json.loads(index.read_text(encoding="utf-8"))
    cases = manifest["cases"]
    known = {case["title"]: i for i, case in enumerate(cases)}
    at = known.get(CHANGE, len(cases))
    ident = cases[at]["id"] if at < len(cases) else f"common-{max(int(c['id'].split('-')[1]) for c in cases) + 1:03}"
    bundle = f"{base}/valid/{ident}/repo.bundle"
    hashes = build_bundle(ruby.ROOT / bundle, [("図の欠けた版を加える", "revisionAdd", False, old, "LoJ-Revisions: 6w3k9q2p\n"),
                                               ("図の実体を加える", "restoration", False, new, "LoJ-Revisions: 6w3k9q2p\n")])
    path = f"{base}/expected/{ident}.json"
    write(path, dict(results=[dict(check="change", result="pass")]))
    cases[at:at + 1] = [dict(id=ident, title=CHANGE, requirements=["CHG-01", "CHG-02", "HIST-08", "FIG-01"], check="change",
                             normative=True, input=dict(kind="change", bundle=bundle, base=hashes[0], head=hashes[-1]),
                             expected=path, success=True)]
    write(base + "/manifest.json", manifest)


if __name__ == "__main__":
    package_cases()
    change_case()
