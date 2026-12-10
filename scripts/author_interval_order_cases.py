"""Write the common/v1alpha3 cases of the order of month-precision dates (HIST-06 of loj-history/v1alpha2,
law-of-japan/loj-spec#268).

The inputs and the expected results are written here by hand; nothing is parsed or judged. The repository holds
two Revisions without text: the enactment and an amendment based on it. Cases already in the index (matched by
title) keep their IDs; new ones are appended after the cases before them.
"""
import json

from author_next_cases import ROOT, diag, rel, write_json

SUITE = "common/v1alpha3"
BASE = ROOT / "conformance" / SUITE
HISTORY = "loj-history/v1alpha2"


def history(enacted, amended, ends=None):
    termination = ("termination:\n  - type: expired\n    effective: " + ends + "\n"
                   "    evidence: [{source: src-fiction, locator: 附則}]\n"
                   "    verification: {state: unverified, reason: 架空の資料}\n") if ends else ""
    return f"""schemaVersion: {HISTORY}
record: {{id: 8ab2m4d9cd}}
{termination}sources:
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
        scope: {{text: 第一条}}
        effective: {amended}
        evidence: [{{source: src-fiction, locator: 附則}}]
        verification: {{state: unverified, reason: 架空の資料}}
revisions:
  - id: c4f7h2k9
    origin: enactment
    effective: {enacted}
    applicability: {{state: unsurveyed}}
    text: {{status: absent}}
    status: active
  - id: d5g8j3m6
    basedOn: c4f7h2k9
    basis: [{{relation: rel-amend, items: [i1]}}]
    effective: {amended}
    applicability: {{state: unsurveyed}}
    text: {{status: absent}}
    status: active
coverage: {{state: unconfirmed}}
"""


def day(value, raw):
    return f'{{state: date, value: "{value}", raw: {raw}, precision: day, evidence: [{{source: src-fiction, locator: 附則}}], verification: {{state: unverified, reason: 架空の資料}}}}'


def month(value, raw):
    return f'{{state: date, value: "{value}", raw: {raw}, precision: month, evidence: [{{source: src-fiction, locator: 附則}}], verification: {{state: unverified, reason: 架空の資料}}}}'


# (title, enactment, amendment, diagnostics, termination, requirement). The termination is an expiry (HIST-12).
CASES = [
    ("月の精度の施行時点が基礎状態の確定日より前の月", day("2099-05-01", "令和八十一年五月一日"),
     month("2099-03", "令和八十一年三月"), [diag("HIST-06", HISTORY, "warning")]),
    ("月の精度の施行時点が基礎状態の確定日と同じ月", day("2099-03-15", "令和八十一年三月十五日"),
     month("2099-03", "令和八十一年三月"), [diag("HIST-06", HISTORY, "undetermined")]),
    ("月の精度の終了の時点より後の月に施行される版", day("2098-01-01", "令和八十年一月一日"),
     day("2099-05-01", "令和八十一年五月一日"), [diag("HIST-12", HISTORY, "warning")],
     month("2099-03", "令和八十一年三月"), "HIST-12"),
]


def interval_order_cases():
    index = BASE / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for title, enacted, amended, diagnostics, *more in CASES:
        ends, requirement = more if more else (None, "HIST-06")
        if title in known:
            ident = known[title]
        else:
            last += 1
            ident = f"common-{last:03}"
        folder = BASE / "valid" / ident / "repo"
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "history.yaml").write_bytes(history(enacted, amended, ends).encode("utf-8"))
        path = BASE / "expected" / (ident + ".json")
        write_json(path, {"results": [{"check": "L3", "category": "historyStructure", "result": "pass"}],
                          "diagnostics": diagnostics})
        entry = dict(id=ident, title=title, requirements=[requirement, "TIME-03", "VAL-04"], check="L3",
                     category="historyStructure", normative=True, input=dict(kind="repository", path=rel(folder)),
                     expected=rel(path), success=True)
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write_json(index, manifest)


if __name__ == "__main__":
    interval_order_cases()
