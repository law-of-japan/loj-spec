"""Append the common/v1alpha3 cases of L0 to L2 over a law repository whose versions differ (VAL-04): Revisions that
cannot be judged (law-of-japan/loj-spec#443), versions with and without marks (law-of-japan/loj-spec#444), the revision
of a diagnostic (law-of-japan/loj-spec#445) and a retracted Revision (law-of-japan/loj-spec#446).

The inputs and the expected results are written here by hand; nothing is parsed or judged. The repository is that of
author_repository_package_cases.py. The violations of history.yaml (L3) are not listed: these cases fix the results of
L0 to L2 only. Cases already in the index (matched by title) keep their IDs; new ones are appended, so run this after
author_repository_package_cases.py.
"""
import json

from author_missing_package_cases import SECOND
from author_next_cases import diag, rel, write_json
from author_pair_common_cases import BASE, REVISION, write_tree
from author_repository_package_cases import COVERAGE, MARKED, SECOND_ARTICLE, packages, reference

HISTORY, PACKAGE = "loj-history/v1alpha2", "loj/v1alpha4"
WITH_MARK = MARKED + SECOND_ARTICLE
LAW = f"versions/{SECOND}/law.yaml"


def second(files, old, new):
    """Edit the item of the second Revision only."""
    head, item = files["history.yaml"].split(f"  - id: {SECOND}\n")
    item = f"  - id: {SECOND}\n" + item
    assert item.count(old) == 1, old
    files["history.yaml"] = head + item.replace(old, new)
    return files


def without_language(files, revision=SECOND):
    """MAN-01: a required field of law.yaml is missing."""
    path = f"versions/{revision}/law.yaml"
    assert files[path].count("  language: ja\n") == 1
    files[path] = files[path].replace("  language: ja\n", "")
    return files


def empty():
    files = packages()
    head, rest = files["history.yaml"].split("revisions:\n")
    assert rest.endswith(COVERAGE)
    files["history.yaml"] = head + "revisions: []\n" + COVERAGE
    return files


def texts(first, last):
    files = packages()
    if first:
        files[f"versions/{REVISION}/main.md"] = first
    if last:
        files[f"versions/{SECOND}/main.md"] = last
    return files


def no_second_law(files):
    del files[LAW]
    return files


def bad_id(files):
    return second(files, f"id: {SECOND}", f"id: {SECOND.upper()}")


def about(rule, revision):
    return dict(diag(rule, PACKAGE), revision=revision)


UNJUDGED = diag("HIST-01", HISTORY)
RESOLVED = reference(REVISION, "resolved")
ITEMS, MARKS = ["VAL-04", "HIST-01"], ["VAL-04", "REF-07"]
# (title, files, check, requirements, result, diagnostics, L2 reference results, rejected by a schema)
CASES = [
    ("revisionsが空のhistory.yamlのある法令リポジトリに版パッケージがある", empty(), "L0", ITEMS, "incomplete",
     [UNJUDGED], [], True),
    ("二つの版の一方のidがrevision_idの書式に合わない", bad_id(packages()), "L0", ITEMS + ["REV-01"], "incomplete",
     [UNJUDGED], [], True),
    ("二つの版の一方のtext.statusが定めのない値である",
     second(packages(), "      status: complete\n", "      status: full\n"), "L0", ITEMS + ["HIST-08"], "incomplete",
     [UNJUDGED], [], True),
    ("一方の版のidが書式に合わず、もう一方の版のlaw.yamlに違反がある",
     without_language(bad_id(packages()), REVISION), "L0", ITEMS + ["REV-01", "MAN-01"], "fail",
     [UNJUDGED, about("MAN-01", REVISION)], [], True),
    ("二つの版の一方にだけ印があり、参照先がある", texts(WITH_MARK, None), "L2", MARKS, "pass", [], [RESOLVED], False),
    ("二つの版のどちらにも印がない", packages(), "L2", MARKS, "notApplicable", [], [], False),
    ("印のある版の参照先はあり、もう一方の版のlaw.yamlがない", no_second_law(texts(WITH_MARK, None)), "L2",
     MARKS + ["BASIC-01", "CONF-04"], "incomplete", [about("BASIC-01", SECOND)], [RESOLVED], False),
    ("二つの版の同じ印のうち、参照先がない版を診断のrevisionで示す", texts(WITH_MARK, MARKED), "L2",
     MARKS + ["REF-04", "CONF-04"], "fail", [about("REF-04", SECOND)], [RESOLVED, reference(SECOND, "error")], False),
    ("撤回した版のlaw.yamlに違反がある",
     without_language(second(packages(), "    status: active\n", "    status: retracted\n")), "L0",
     ["VAL-04", "HIST-10", "MAN-01"], "fail", [about("MAN-01", SECOND)], [], True),
]


def repository_revision_cases():
    index = BASE / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for name, files, check, requirements, result, diagnostics, references, rejected in CASES:
        title = f"{name}（{check}）"
        if title in known:
            ident = known[title]
        else:
            last += 1
            ident = f"common-{last:03}"
        success = not diagnostics
        folder = BASE / ("valid" if success else "invalid") / ident / "repo"
        write_tree(folder, files)
        expected = {"results": [{"check": check, "result": result}]}
        if diagnostics:
            expected["diagnostics"] = diagnostics
        if references:
            expected["nodeReferences"] = references
        path = BASE / "expected" / (ident + ".json")
        write_json(path, expected)
        entry = dict(id=ident, title=title, requirements=requirements, check=check, normative=True,
                     input=dict(kind="repository", path=rel(folder)), expected=rel(path), success=success)
        if rejected:
            entry["rejectedBy"] = "schema"
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write_json(index, manifest)


if __name__ == "__main__":
    repository_revision_cases()
