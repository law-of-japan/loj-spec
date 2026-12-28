"""Write the common/v1alpha3 cases of the applicability conditions (loj-history/v1alpha2 HIST-07,
law-of-japan/loj-spec#448).

The inputs and the expected results are written here by hand; nothing is parsed or judged. Whether a provision is an
applicability condition at all is a human judgement, so the cases fix only the shape and the nodes of provisions. A
negative input is a positive one with the listed changes (derivedFrom). Cases already in the index (matched by title)
keep their IDs; new ones are appended, so run this after author_ruby_cases.py.
"""
import json

from author_next_cases import ROOT, diag, write_json
from author_pair_common_cases import write_tree

SUITE = "common/v1alpha3"
RECORD, OLD, NEW = "8ab2m4d9cd", "c4f7h2k9", "d5g8j3m6"

# (a) The former law keeps applying to a class of events.
FORMER = """      conditions:
        - scope: {text: この法律の施行前にした雲の保管}
          text: この法律の施行前にした雲の保管については、なお従前の例による。
          evidence: [{source: src-fiction, locator: 附則第二項}]
          verification: {state: unverified, reason: 架空の資料}
"""
# (b) One provision of the new version does not apply to a class of things.
PROVISIONS = f"          provisions: [{{text: 第二条, nodes: [{RECORD}/main/article/2]}}]\n"
EXCLUDED = f"""      conditions:
        - scope: {{text: この法律の施行の際現に保管している雲}}
{PROVISIONS}          text: 新法第二条の規定は、この法律の施行の際現に保管している雲については、適用しない。
          evidence: [{{source: src-fiction, locator: 附則第二項}}]
          verification: {{state: unverified, reason: 架空の資料}}
"""


def article(label, body):
    return f"# 第{label}条\n<!-- loj:paragraph number=1 -->\n{body}<!-- loj:end-paragraph -->\n"


def law():
    return f"""schemaVersion: loj/v1alpha4
law:
  id: {RECORD}
  title: 架空雲保管法
  type: act
  number: 架空法律第一号
  promulgatedAt: "2099-01-01"
  language: ja
documents:
  - {{path: main.md, parent: main}}
"""


def repository(conditions):
    """The former version has articles 1 to 3; the amendment rewrites article 2 and drops article 3."""
    first = article("一", "雲を保管する。\n")
    return {
        "history.yaml": f"""schemaVersion: loj-history/v1alpha2
record: {{id: {RECORD}}}
sources:
  - {{id: src-fiction, kind: other, title: 架空の資料}}
relations:
  - id: rel-amend
    type: amends
    from: {{id: 3kq7w2x9pd, label: 架空の改正法}}
    evidence: [{{source: src-fiction, locator: 本則}}]
    verification: {{state: unverified, reason: 架空の資料}}
    status: active
    items:
      - id: i1
        scope: {{text: 第二条を次のように改める。, nodes: [{RECORD}/main/article/2]}}
        effective: {{state: unknown, reason: 架空の資料}}
        evidence: [{{source: src-fiction, locator: 本則}}]
        verification: {{state: unverified, reason: 架空の資料}}
      - id: i2
        scope: {{text: 第三条を削る。}}
        effective: {{state: unknown, reason: 架空の資料}}
        evidence: [{{source: src-fiction, locator: 本則}}]
        verification: {{state: unverified, reason: 架空の資料}}
revisions:
  - id: {OLD}
    origin: enactment
    effective: {{state: unknown, reason: 架空の資料}}
    applicability: {{state: unsurveyed}}
    text:
      status: complete
      sources: [{{source: src-fiction, locator: 本則}}]
      glyphCheck: unverified
    status: active
  - id: {NEW}
    basedOn: {OLD}
    basis: [{{relation: rel-amend, items: [i1, i2]}}]
    effective: {{state: unknown, reason: 架空の資料}}
    applicability:
      state: conditions
{conditions}    text:
      status: complete
      sources: [{{source: src-fiction, locator: 本則}}]
      glyphCheck: unverified
    status: active
coverage: {{state: unconfirmed}}
""",
        f"versions/{OLD}/law.yaml": law(),
        f"versions/{OLD}/main.md": first + article("二", "雲は、棚に置く。\n") + article("三", "雲は、毎日数える。\n"),
        f"versions/{NEW}/law.yaml": law(),
        f"versions/{NEW}/main.md": first + article("二", "雲は、箱に入れる。\n"),
    }


EXCLUDED_TITLE = "一部の規定の適用除外で、条件が関わる規定をprovisionsのノードで指す"
TYPE07 = [diag("TYPE-07", SUITE)]
# (title, requirements, category, conditions, changes to the EXCLUDED input or None, diagnostics, rejected by the schema)
CASES = [
    ("従前の例による旨の適用の条件を持つ版", ["HIST-07"], "historyStructure", FORMER, None, [], False),
    (EXCLUDED_TITLE, ["HIST-07", "TYPE-07", "TYPE-08"], "evidence", EXCLUDED, None, [], False),
    # Article 3 exists in the former version only; the nodes are those of the version that has the condition (TYPE-08).
    ("provisionsのノードが、条件を持つ版になく、基礎状態の版にだけある", ["HIST-07", "TYPE-07", "TYPE-08"], "evidence", EXCLUDED,
     [(PROVISIONS, PROVISIONS.replace("第二条", "第三条").replace("article/2", "article/3")),
      ("新法第二条の規定は", "新法第三条の規定は")], TYPE07, False),
    ("provisionsの番号とノードの番号が一致しない", ["HIST-07", "TYPE-07", "TYPE-08"], "evidence", EXCLUDED,
     [(PROVISIONS, PROVISIONS.replace("article/2", "article/1"))], TYPE07, False),
    ("適用の条件のprovisionsが空", ["HIST-07"], "historyStructure", EXCLUDED,
     [(PROVISIONS, "          provisions: []\n")], [diag("HIST-07", "loj-history/v1alpha2")], True),
]


def applicability_cases():
    base = ROOT / "conformance" / SUITE
    index = base / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    for title, requirements, category, conditions, changes, diagnostics, by_schema in CASES:
        ident = known.get(title) or f"common-{max(int(case['id'].split('-')[1]) for case in cases) + 1:03}"
        known[title] = ident
        ok = changes is None
        folder = base / ("valid" if ok else "invalid") / ident / "repo"
        files, edits = repository(conditions), []
        for old, new in changes or []:
            assert old in files["history.yaml"], (title, old)
            files["history.yaml"] = files["history.yaml"].replace(old, new, 1)
            edits.append({"file": "history.yaml", "old": old, "new": new})
        write_tree(folder, files)
        expected = {"results": [{"check": "L3", "category": category, "result": "pass" if ok else "fail"}]}
        if diagnostics:
            expected["diagnostics"] = diagnostics
        target = base / "expected" / (ident + ".json")
        write_json(target, expected)
        path = folder.relative_to(ROOT).as_posix()
        entry = dict(id=ident, title=title, requirements=requirements, check="L3", category=category, normative=True,
                     input=dict(kind="repository", path=path), expected=target.relative_to(ROOT).as_posix(), success=ok)
        if by_schema:
            entry["rejectedBy"] = "schema"
        if edits:
            source = f"conformance/{SUITE}/valid/{known[EXCLUDED_TITLE]}/repo"
            entry["derivedFrom"] = [{"path": path, "from": source, "edits": edits}]
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write_json(index, manifest)


if __name__ == "__main__":
    applicability_cases()
