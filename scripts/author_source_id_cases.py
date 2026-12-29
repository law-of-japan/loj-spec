"""Write the common/v1alpha3 case of a repeated Source id in a history manifest (TYPE-02).

The input is common-125 with one more Source; the expected result is written here by hand, and nothing is parsed or
judged. The case of a registry Record is in author_registry_v3_cases.py. A case already in the index (matched by
title) keeps its ID; a new one is appended, so run this after author_range_scope_cases.py.
"""
import json

from author_next_cases import ROOT, diag, rel, write_json
from author_registry_v3_cases import copy

SUITE = "common/v1alpha3"
SOURCE = f"conformance/{SUITE}/valid/common-125/repo"
TITLE = "履歴マニフェストの中で重複するSourceのid"
FIRST = "  - {id: src-fiction, kind: other, title: 架空の資料}\n"
SECOND = "  - {id: src-fiction, kind: other, title: 同じidの別の資料（架空）}\n"


def source_id_cases():
    base = ROOT / "conformance" / SUITE
    index = base / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: i for i, case in enumerate(cases)}
    ident = (cases[known[TITLE]]["id"] if TITLE in known
             else f"common-{max(int(case['id'].split('-')[1]) for case in cases) + 1:03}")
    folder = base / "invalid" / ident / "repo"
    derived = copy(folder, SOURCE, [("history.yaml", FIRST, FIRST + SECOND)])
    expected = base / "expected" / (ident + ".json")
    # VAL-07: the rules of TYPE belong to L3 evidence, not to historyStructure.
    write_json(expected, {"results": [{"check": "L3", "category": "evidence", "result": "fail"}],
                          "diagnostics": [diag("TYPE-02", SUITE)]})
    entry = dict(id=ident, title=TITLE, requirements=["TYPE-02", "HIST-02"], check="L3", category="evidence",
                 normative=True, input=dict(kind="repository", path=rel(folder)), expected=rel(expected),
                 success=False, derivedFrom=[derived])
    if TITLE in known:
        cases[known[TITLE]] = entry
    else:
        cases.append(entry)
    write_json(index, manifest)


if __name__ == "__main__":
    source_id_cases()
