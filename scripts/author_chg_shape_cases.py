"""Append the common/v1alpha3 change cases of a merge commit (CHG-06) and of an executable file (CHG-08).

common/v1alpha3 splits the shape of the canonical branch out of CHG-03 into CHG-06, and the files and modes of the
canonical data out of CHG-02 into CHG-08 (law-of-japan/loj-spec#406). These cases carry common/v1alpha1 common-046
(a merge commit) and common-057 (format makes a file of a version package executable) to the rules of
common/v1alpha3, on the combination 11 record of the migration cases (author_migration_cases.files(4)).

The merge commit merges a branch whose only commit is an auxiliary change of README.md, which alone passes, so
only the merge commit fails; it is failed without the checks of its kind (CHG-06). The format commit changes no byte,
so the AST of every version is the same and the change is in the range of format; only the mode 100755 fails
(CHG-08). The inputs and the expected results are written here by hand; nothing is parsed or judged. Cases already
in the index (matched by title) keep their IDs; new ones are appended, so run this after the cases before them are
in the index.
"""
import json

from author_migration_cases import files
from author_next_cases import BRANCH, CHECKOUT, EXECUTABLE, ROOT, Merge, build_bundle, diag, rel, write_json

SUITE = "common/v1alpha3"
BASE = ROOT / "conformance" / SUITE
TEXT = "versions/98mj5vgx/main.md"


def record(readme=None, executable=()):
    data = files(4)
    if readme is not None:
        data["README.md"] = readme
    if executable:
        assert all(name in data for name in executable)
        data[EXECUTABLE] = list(executable)
    return data


# (title, rule, steps, which of the hashes is base and head)
CASES = [
    ("正本ブランチにmergeのcommitを置く", "CHG-06", [
        ("版を加える", "revisionAdd", False, record()),
        (BRANCH, "side"),
        ("別の枝で説明の文書を加える", "auxiliary", False, record("# 国民の祝日に関する法律\n\n別の枝の説明である。\n")),
        (CHECKOUT, "main"),
        ("別の枝の説明の文書をmergeする", "auxiliary", False, Merge("side")),
    ], lambda hashes: (hashes[0], hashes[2])),
    ("書式変更と宣言して、版パッケージのファイルを実行可能にする", "CHG-08", [
        ("版を加える", "revisionAdd", False, record()),
        ("本文のファイルを実行可能にする（書式変更と宣言）", "format", False, record(executable=[TEXT])),
    ], lambda hashes: (hashes[0], hashes[1])),
]


def chg_shape_cases():
    index = BASE / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known_ids = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for title, rule, steps, pick in CASES:
        if title in known_ids:
            ident = known_ids[title]
        else:
            last += 1
            ident = f"common-{last:03}"
        bundle = BASE / "invalid" / ident / "repo.bundle"
        base, head = pick(build_bundle(bundle, steps))
        path = BASE / "expected" / (ident + ".json")
        write_json(path, {"results": [{"check": "change", "result": "fail"}], "diagnostics": [diag(rule, SUITE)]})
        entry = dict(id=ident, title=title, requirements=[rule], check="change", normative=True,
                     input=dict(kind="change", bundle=rel(bundle), base=base, head=head), expected=rel(path),
                     success=False)
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write_json(index, manifest)


if __name__ == "__main__":
    chg_shape_cases()
