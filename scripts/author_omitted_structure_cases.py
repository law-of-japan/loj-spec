"""Write the cases of unsupported structures without a declaration: an opaque appendix whose characters are all in the
text (loj/v1alpha4, law-of-japan/loj-spec#452) and a partial version that leaves a figure and a ruby out
(common/v1alpha3, law-of-japan/loj-spec#453).

The inputs and the expected results are written here by hand; nothing is parsed or judged. Cases already in the index
(matched by title) keep their IDs; new ones are appended, so run this after author_yaml_model_cases.py and
author_repository_revision_cases.py.
"""
import json

from author_next_cases import ROOT, write_json
from author_pair_common_cases import RECORD, REVISION, write_tree

PACKAGES, COMMON = "conformance/v1alpha4", "conformance/common/v1alpha3"

# The cells of the second row hold items, and the table is inside an opaque appendix: every character is in the text.
TABLE = "| 保管庫 | 雲の種類 |\n| --- | --- |\n| 第一保管庫 | 一　積雲　二　巻雲 |\n| 第二保管庫 | 層雲 |\n"
BODY = "雲の保管庫は、別表に定める。\n"
LAW = {"id": "20990101-act-1", "title": "架空雲保管法", "type": "act", "number": "架空法律第一号",
       "promulgatedAt": "2099-01-01", "language": "ja"}


def paragraph(body, number=1):
    return f"<!-- loj:paragraph number={number} -->\n{body}<!-- loj:end-paragraph -->\n"


def opaque_files():
    law = {"schemaVersion": "loj/v1alpha4", "law": LAW,
           "documents": [{"path": "main.md", "parent": "main"}, {"path": "table.md", "parent": "appendix/table"}],
           "appendices": [{"key": "table", "title": "別表"}]}
    return {"law.yaml": json.dumps(law, indent=2, ensure_ascii=False) + "\n",
            "main.md": "# 第一条\n" + paragraph(BODY), "table.md": "# 別表\n" + TABLE}


def node(kind, ident, number, display, content, **more):
    return dict(kind=kind, id=LAW["id"] + ident, number=number, display=display, content=content, **more)


OPAQUE_AST = {"schemaVersion": "loj/v1alpha4", "law": LAW, "root": node("Law", "", None, LAW["title"], [
    node("MainProvision", "/main", None, "", [
        node("Article", "/main/article/1", "1", "第一条", [
            node("Paragraph", "/main/article/1/paragraph/1", "1", "", [{"text": BODY}], numbering="explicit"),
        ], status="active")]),
    node("AppendedMaterial", "/appendix/table", None, "別表", [{"text": TABLE}])])}


def partial_files():
    """The original has a ruby in the third paragraph of the supplementary provision and a score after 二　楽曲."""
    return {
        "history.yaml": f"""schemaVersion: loj-history/v1alpha2
record: {{id: {RECORD}}}
sources:
  - {{id: sample, kind: promulgation, title: 架空の官報, glyphPreservation: preserved}}
relations: []
revisions:
  - id: {REVISION}
    origin: enactment
    effective: {{state: unknown, reason: 架空の資料}}
    applicability: {{state: unsurveyed}}
    text:
      status: partial
      gaps:
        - {{text: 附則第三項, nodes: [{RECORD}/supplement/original/paragraph/3]}}
        - {{text: 二　楽曲, nodes: [{RECORD}/appendix/song]}}
      sources: [{{source: sample, locator: 一頁}}]
      glyphCheck: unverified
    status: active
coverage: {{state: unconfirmed}}
""",
        f"versions/{REVISION}/law.yaml": f"""schemaVersion: loj/v1alpha4
law:
  id: {RECORD}
  title: 架空雲歌法
  type: act
  number: 架空法律第一号
  promulgatedAt: "2099-01-01"
  language: ja
documents:
  - {{path: main.md, parent: main}}
  - {{path: supplement.md, parent: supplement/original}}
  - {{path: song.md, parent: appendix/song}}
supplements:
  - {{key: original, title: 制定附則}}
appendices:
  - {{key: song, title: 別記}}
""",
        f"versions/{REVISION}/main.md": "# 第一条\n" + paragraph("雲の歌は、別記のとおりとする。\n"),
        f"versions/{REVISION}/supplement.md": "# 附　則\n" + paragraph("この法律は、公布の日から施行する。\n")
        + paragraph("２　従前の雲の歌は、廃止する。\n", 2) + paragraph("３　雲の旗竿は、当分の間、従前のものを用いる。\n", 3),
        f"versions/{REVISION}/song.md": "# 別記\n一　歌詞\n雲は流れる\n\n二　楽曲\n",
    }


def put(suite, prefix, title, requirements, files, folder_name, kind, target, expected):
    base = ROOT / suite
    index = base / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    ident = known.get(title) or f"{prefix}-{max(int(case['id'].split('-')[1]) for case in cases) + 1:03}"
    folder = base / "valid" / ident / folder_name
    write_tree(folder, files)
    path = base / "expected" / (ident + ".json")
    write_json(path, expected)
    entry = dict(id=ident, title=title, requirements=requirements, check="L1", normative=True,
                 input=dict(kind=kind, path=(folder / target).relative_to(ROOT).as_posix()),
                 expected=path.relative_to(ROOT).as_posix(), success=True)
    found = [i for i, case in enumerate(cases) if case["id"] == ident]
    if found:
        cases[found[0]] = entry
    else:
        cases.append(entry)
    write_json(index, manifest)


def package_case():
    put(PACKAGES, "pkg", "申告のない、不透明な別表のセルの中の号", ["BASIC-03", "MD-02", "TABLE-01"], opaque_files(), "",
        "package", "law.yaml", {"ast": OPAQUE_AST})


def repository_case():
    put(COMMON, "common", "図とルビを除いてgapsに示し、申告しないpartialの版（L1）", ["BASIC-03", "HIST-08", "VAL-04"],
        partial_files(), "repo", "repository", "", {"results": [{"check": "L1", "result": "pass"}]})


if __name__ == "__main__":
    package_case()
    repository_case()
