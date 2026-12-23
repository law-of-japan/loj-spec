"""Append the common/v1alpha3 cases of a law repository without the law.yaml of a complete Revision (VAL-04,
law-of-japan/loj-spec#438).

The inputs and the expected results are written here by hand; nothing is parsed or judged. The repository is that of
author_pair_common_cases.py (shape "package") without files of the version package. The history structure (HIST-08) is
not listed: these cases fix the results of L0 to L2 only. Cases already in the index (matched by title) keep their
IDs; new ones are appended, so run this after author_missing_glyphs_cases.py.
"""
import json

from author_next_cases import diag, rel, write_json
from author_pair_common_cases import BASE, RECORD, REVISION, repository, write_tree

SECOND = "zwgmz1rt"
REASON = diag("BASIC-01", "loj/v1alpha4")
# A second Revision of a law put in force in stages (HIST-05): its basis is the enactment.
SECOND_REVISION = f"""  - id: {SECOND}
    basedOn: {REVISION}
    basis: [{{enactment: {{scope: {{text: 第一条}}, evidence: [{{source: sample, locator: 附則}}]}}}}]
    effective: {{state: unknown, reason: 架空の資料}}
    applicability: {{state: unsurveyed}}
    text:
      status: complete
      sources: [{{source: sample, locator: 一頁}}]
      glyphCheck: unverified
    status: active
"""
# (title, history version, two Revisions, checks: one case for each)
CASES = [
    ("completeのRevisionの版パッケージがない", "v1alpha2", False, ("L0", "L1", "L2")),
    ("二つの版の一方だけlaw.yamlがない", "v1alpha2", True, ("L0", "L1")),
    ("組11の法令リポジトリで、completeのRevisionの版パッケージがない", "v1alpha1", False, ("L0",)),
]


def files_of(version, two):
    files = repository("{state: unknown, reason: 架空の資料}")
    old = "schemaVersion: loj-history/v1alpha1\n"
    assert old in files["history.yaml"] and f"id: {RECORD}" in files["history.yaml"]
    history = files["history.yaml"].replace(old, f"schemaVersion: loj-history/{version}\n", 1)
    if two:
        # The first package is whole; the second directory has its Markdown but no law.yaml.
        end = "coverage: {state: unconfirmed}\n"
        assert end in history
        history = history.replace(end, SECOND_REVISION + end, 1)
        files[f"versions/{SECOND}/main.md"] = files[f"versions/{REVISION}/main.md"]
    else:
        files = {}
    files["history.yaml"] = history
    return files


def missing_package_cases():
    index = BASE / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for name, version, two, checks in CASES:
        for check in checks:
            title = f"{name}（{check}）"
            if title in known:
                ident = known[title]
            else:
                last += 1
                ident = f"common-{last:03}"
            folder = BASE / "invalid" / ident / "repo"
            write_tree(folder, files_of(version, two))
            path = BASE / "expected" / (ident + ".json")
            write_json(path, {"results": [{"check": check, "result": "incomplete"}], "diagnostics": [REASON]})
            entry = dict(id=ident, title=title, requirements=["VAL-04", "BASIC-01", "HIST-08"], check=check,
                         normative=True, input=dict(kind="repository", path=rel(folder)), expected=rel(path),
                         success=False)
            found = [i for i, case in enumerate(cases) if case["id"] == ident]
            if found:
                cases[found[0]] = entry
            else:
                cases.append(entry)
    write_json(index, manifest)


if __name__ == "__main__":
    missing_package_cases()
