"""Append the common/v1alpha3 cases of a glyphNotes whose glyphs.yaml does not exist (HIST-08, VAL-04,
law-of-japan/loj-spec#436).

The inputs and the expected results are written here by hand; nothing is parsed or judged. The repository is that of
author_pair_common_cases.py (shape "glyphs") without the glyphs.yaml. Its loj-history/v1alpha1 manifest makes it a
Record of combination 11; with loj-history/v1alpha2 it is of combination 13. Cases already in the index (matched by
title) keep their IDs; new ones are appended, so run this after author_registry_version_cases.py.
"""
import json

from author_next_cases import diag, rel, write_json
from author_pair_common_cases import BASE, REVISION, repository, write_tree

EFFECTIVE = "{state: unknown, reason: 架空の資料}"
REASON = diag("GLYPH-01", "loj-glyphs/v1alpha3")
# (title, history version, category, result, diagnostics). The history structure of combination 11 is not fixed by a
# case: the published HIST-08 of loj-history/v1alpha1 does not say what a missing file is (DDR-021).
CASES = [
    ("glyphNotesの指すglyphs.yamlがない（履歴構造）", "v1alpha2", "historyStructure", "fail",
     [diag("HIST-08", "loj-history/v1alpha2")]),
    ("glyphNotesの指すglyphs.yamlがない（根拠）", "v1alpha2", "evidence", "incomplete", [REASON]),
    ("組11の法令リポジトリで、glyphNotesの指すglyphs.yamlがない（根拠）", "v1alpha1", "evidence", "incomplete", [REASON]),
]


def missing_glyphs_cases():
    index = BASE / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for title, version, category, result, diagnostics in CASES:
        if title in known:
            ident = known[title]
        else:
            last += 1
            ident = f"common-{last:03}"
        files = repository(EFFECTIVE, "glyphs")
        del files[f"versions/{REVISION}/glyphs.yaml"]
        old = "schemaVersion: loj-history/v1alpha1\n"
        assert old in files["history.yaml"]
        files["history.yaml"] = files["history.yaml"].replace(old, f"schemaVersion: loj-history/{version}\n", 1)
        folder = BASE / "invalid" / ident / "repo"
        write_tree(folder, files)
        path = BASE / "expected" / (ident + ".json")
        write_json(path, {"results": [{"check": "L3", "category": category, "result": result}],
                          "diagnostics": diagnostics})
        rules = ["HIST-08"] if category == "historyStructure" else ["VAL-04", "GLYPH-01", "HIST-08"]
        entry = dict(id=ident, title=title, requirements=rules, check="L3", category=category, normative=True,
                     input=dict(kind="repository", path=rel(folder)), expected=rel(path), success=False)
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write_json(index, manifest)


if __name__ == "__main__":
    missing_glyphs_cases()
