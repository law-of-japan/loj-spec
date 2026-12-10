"""Write the common/v1alpha3 L4 cases of records read with different combinations (CORE-05, law-of-japan/loj-spec#267).

The inputs and the expected results are written here by hand; nothing is parsed or judged. Record A (combination 13:
loj-history/v1alpha2) records relations; record B has a version package. Cases already in the index (matched by
title) keep their IDs; new ones are appended after the cases before them.
"""
import json

from author_next_cases import ROOT, diag, rel, write_json

SUITE = "common/v1alpha3"
BASE = ROOT / "conformance" / SUITE
A, B, C = "4hq7m2x9pd", "5jr8n3y2qe", "6ks9p4z3rf"


def registry_record(ident, status="active"):
    return f"""schemaVersion: loj-registry/v1alpha2
id: {ident}
status: {status}
identity:
  evidence: [{{source: sample, locator: 一頁}}]
  verification: {{state: confirmed}}
collection: {{state: {"collected" if status == "active" else "notCollected"}}}
repository: {{location: "https://example.org/{ident}", canonicalBranch: main}}
sources:
  - {{id: sample, kind: other, title: 架空資料, glyphPreservation: preserved}}
numbers: []
externalIds: []
names: []
"""


def relation(rel_id, origin, state):
    verification = "{state: confirmed}" if state == "confirmed" else "{state: unverified, reason: 架空の資料}"
    return f"""  - id: {rel_id}
    type: amends
    from: {{id: {origin}, label: 架空の改正法}}
    evidence: [{{source: sample, locator: 一頁}}]
    verification: {verification}
    status: active
    items:
      - id: i1
        scope: {{text: 全部}}
        effective: {{state: unknown, reason: 架空の資料}}
        evidence: [{{source: sample, locator: 一頁}}]
        verification: {{state: unverified, reason: 架空の資料}}
"""


def history_a(relations):
    return f"""schemaVersion: loj-history/v1alpha2
record: {{id: {A}}}
sources:
  - {{id: sample, kind: other, title: 架空資料, glyphPreservation: preserved}}
relations:
{relations}revisions:
  - id: c4f7h2k9
    origin: enactment
    effective: {{state: unknown, reason: 架空の資料}}
    applicability: {{state: unsurveyed}}
    text: {{status: absent}}
    status: active
coverage: {{state: unconfirmed}}
"""


def repository_b(history, loj):
    return {
        "history.yaml": f"""schemaVersion: {history}
record: {{id: {B}}}
sources:
  - {{id: sample, kind: other, title: 架空資料, glyphPreservation: preserved}}
relations: []
revisions:
  - id: d5g8j3m6
    origin: enactment
    effective: {{state: unknown, reason: 架空の資料}}
    applicability: {{state: unsurveyed}}
    text:
      status: complete
      sources: [{{source: sample, locator: 一頁}}]
      glyphCheck: unverified
    status: active
coverage: {{state: unconfirmed}}
""",
        "versions/d5g8j3m6/law.yaml": f"""schemaVersion: {loj}
law:
  id: {B}
  title: 架空雲改正法
  type: act
  number: 架空法律第二号
  promulgatedAt: "2099-02-01"
  language: ja
documents:
  - {{path: main.md, parent: main}}
""",
        "versions/d5g8j3m6/main.md": "# 第一条\n<!-- loj:paragraph number=1 -->\n架空雲保管法の一部を改正する。\n<!-- loj:end-paragraph -->\n",
    }


# (title, B's history and package versions, register C as withdrawn and add a confirmed relation from it, result, diagnostics)
CASES = [
    ("組13のRecordが組11・12のRecordを起点とする関係を記録する",
     ("loj-history/v1alpha1", "loj/v1alpha4"), False, "pass", []),
    ("組に当たらないRecordを読まない判定を続ける",
     ("loj-history/v1alpha2", "loj/v1alpha3"), False, "incomplete", [diag("CORE-05", SUITE)]),
    ("組に当たらないRecordがあっても、ほかの関係の違反で不合格",
     ("loj-history/v1alpha2", "loj/v1alpha3"), True, "fail", [diag("XREF-01", SUITE), diag("CORE-05", SUITE)]),
]


def write_tree(folder, files):
    for name, body in files.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(body.encode("utf-8"))


def l4_combination_cases():
    index = BASE / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for title, (history, loj), withdrawn, result, diagnostics in CASES:
        if title in known:
            ident = known[title]
        else:
            last += 1
            ident = f"common-{last:03}"
        # An expected error diagnostic (here the reason of an unprocessable Record, VAL-04) makes a negative case,
        # as for the other unprocessable inputs.
        ok = not any(d["class"] == "error" for d in diagnostics)
        folder = BASE / ("valid" if ok else "invalid") / ident
        records = {f"records/{A}.yaml": registry_record(A), f"records/{B}.yaml": registry_record(B)}
        relations = relation("rel-b", B, "unverified")
        if withdrawn:
            records[f"records/{C}.yaml"] = registry_record(C, "withdrawn")
            relations += relation("rel-c", C, "confirmed")
        write_tree(folder / "registry", records)
        write_tree(folder / "a", {"history.yaml": history_a(relations)})
        write_tree(folder / "b", repository_b(history, loj))
        path = BASE / "expected" / (ident + ".json")
        expected = {"results": [{"check": "L4", "category": "relationResolution", "result": result}]}
        if diagnostics:
            expected["diagnostics"] = diagnostics
        write_json(path, expected)
        entry = dict(id=ident, title=title, requirements=["CORE-05", "XREF-01", "VAL-03", "VAL-04"], check="L4",
                     category="relationResolution", normative=True,
                     input=dict(kind="records", registry=rel(folder / "registry"),
                                repositories=[rel(folder / "a"), rel(folder / "b")]),
                     expected=rel(path), success=ok)
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write_json(index, manifest)


if __name__ == "__main__":
    l4_combination_cases()
