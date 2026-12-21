"""Append the common/v1alpha3 change cases of a base that does not meet its conditions (CHG-07, law-of-japan/loj-spec#351).

A base is a commit reachable from head by its parents, other than head (CHG-07). A check given another base cannot
decide the range of commits to check, so it checks no commit and fails by CHG-07, as with a legacy boundary that
does not meet its conditions (common/v1alpha1 common-068). The record is the combination 11 record of the migration
cases (author_migration_cases.files(4)); the history would pass with a base on its first commit (as common-061). A
branch side, which main does not reach, gives a commit outside the history of head. The inputs and the expected
results are written here by hand; nothing is parsed or judged. Cases already in the index (matched by title) keep
their IDs; new ones are appended, so run this after the cases before them are in the index.

The last case gives head both as the legacy boundary and as base, so both inputs fail their conditions. CHG-07 leaves
the number of its diagnostics open (one or more, law-of-japan/loj-spec#354), and cases compare diagnostics by rule
(CONF-01), so the expected result names CHG-07 once.
"""
import hashlib
import json

from author_migration_cases import files
from author_next_cases import BRANCH, CHECKOUT, ROOT, build_bundle, diag, rel, write_json

SUITE = "common/v1alpha3"
BASE = ROOT / "conformance" / SUITE
# A value in the form of a commit hash that names no object of the bundle (checked below).
MISSING = hashlib.sha1(b"law-of-japan/loj-spec#351").hexdigest()


def record(readme):
    data = files(4)
    data["README.md"] = readme
    return data


# The first commit, a commit on the branch side, and head on main. The branch is in the bundle but not merged.
STEPS = [
    ("版を加える", "revisionAdd", False, files(4)),
    (BRANCH, "side"),
    ("別の枝で説明の文書を加える", "auxiliary", False, record("# 国民の祝日に関する法律\n\n別の枝の説明である。\n")),
    (CHECKOUT, "main"),
    ("説明の文書を加える", "auxiliary", False, record("# 国民の祝日に関する法律\n\nこのリポジトリの説明である。\n")),
]


# (title, base from the hashes (first, side, head), legacy boundary from the hashes or None)
CASES = [
    ("headそのものをbaseとして与える", lambda first, side, head: head, None),
    ("リポジトリにないcommitをbaseとして与える", lambda first, side, head: MISSING, None),
    ("headから親を辿って到達できないcommitをbaseとして与える", lambda first, side, head: side, None),
    ("headそのものを旧履歴の境界とbaseの両方として与える", lambda first, side, head: head,
     lambda first, side, head: head),
]


def base_change_cases():
    index = BASE / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known_ids = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for title, pick, boundary in CASES:
        if title in known_ids:
            ident = known_ids[title]
        else:
            last += 1
            ident = f"common-{last:03}"
        bundle = BASE / "invalid" / ident / "repo.bundle"
        hashes = build_bundle(bundle, STEPS, branches=("side",))
        assert MISSING not in hashes
        path = BASE / "expected" / (ident + ".json")
        write_json(path, {"results": [{"check": "change", "result": "fail"}], "diagnostics": [diag("CHG-07", SUITE)]})
        source = dict(kind="change", bundle=rel(bundle), base=pick(*hashes), head=hashes[2])
        if boundary is not None:
            source["legacyBoundary"] = boundary(*hashes)
        entry = dict(id=ident, title=title, requirements=["CHG-07"], check="change", normative=True,
                     input=source, expected=rel(path), success=False)
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write_json(index, manifest)


if __name__ == "__main__":
    base_change_cases()
