"""Append the common/v1alpha3 cases of L0 to L2 over a law repository: no list of Revisions (VAL-04,
law-of-japan/loj-spec#440) and the revision of each L2 reference result (VAL-04, law-of-japan/loj-spec#441).

The inputs and the expected results are written here by hand; nothing is parsed or judged. The repository is that of
author_missing_package_cases.py with two whole version packages, so that a checker that guesses the versions from
versions/ reports a pass. The violations of history.yaml (L3) are not listed: these cases fix the results of L0 to L2
only. Cases already in the index (matched by title) keep their IDs; new ones are appended, so run this after
author_missing_package_cases.py.
"""
import json

from author_missing_package_cases import SECOND, files_of
from author_next_cases import diag, rel, write_json
from author_pair_common_cases import BASE, RECORD, REVISION, write_tree

V1, V2 = "loj-history/v1alpha1", "loj-history/v1alpha2"
COVERAGE = "coverage: {state: unconfirmed}\n"
PARAGRAPH = "<!-- loj:paragraph number=1 -->\n{}\n<!-- loj:end-paragraph -->\n"
MARKED = "# 第一条\n" + PARAGRAPH.format("[第二条](lojref:main/article/2)の雲を保管する。")
SECOND_ARTICLE = "\n# 第二条\n" + PARAGRAPH.format("架空の雲をいう。")
WHERE = {"node": f"{RECORD}/main/article/1/paragraph/1", "offset": 0, "length": 3}


def packages(version="v1alpha2"):
    """Two Revisions, each with a whole version package without marks."""
    files = files_of(version, True)
    files[f"versions/{SECOND}/law.yaml"] = files[f"versions/{REVISION}/law.yaml"]
    return files


def edited(old, new, version="v1alpha2"):
    files = packages(version)
    assert files["history.yaml"].count(old) == 1, old
    files["history.yaml"] = files["history.yaml"].replace(old, new)
    return files


def without_history():
    files = packages()
    del files["history.yaml"]
    return files


def without_revisions():
    files = packages()
    head, rest = files["history.yaml"].split("revisions:\n")
    assert rest.endswith(COVERAGE)
    files["history.yaml"] = head + COVERAGE
    return files


def marked(second):
    files = packages()
    files[f"versions/{REVISION}/main.md"] = MARKED + SECOND_ARTICLE
    files[f"versions/{SECOND}/main.md"] = second
    return files


def reference(revision, result):
    return {"revision": revision, "from": WHERE, "target": "main/article/2", "result": result}


def unlisted(version):
    return lambda check: {"results": [{"check": check, "result": "incomplete"}],
                          "diagnostics": [diag("HIST-01", version)]}


LIST = ["VAL-04", "HIST-01"]
MARKS = ["VAL-04", "CONF-04", "REF-04", "REF-07"]
# (title, files, checks: one case for each, requirements, expected result by check, success, rejected by a schema)
CASES = [
    ("history.yamlのない法令リポジトリに版パッケージがある", without_history(), ("L0", "L1", "L2"), LIST,
     unlisted(V2), False, False),
    ("知らない版のhistory.yamlのある法令リポジトリに版パッケージがある",
     edited(V2, "loj-history/v1alpha9"), ("L0",), LIST, unlisted(V2), False, True),
    ("重複キーのあるhistory.yamlからRevisionの一覧を得ない",
     edited(COVERAGE, COVERAGE * 2), ("L0",), LIST + ["CORE-03"], unlisted(V2), False, True),
    ("YAMLの構文エラーのあるv1alpha1のhistory.yamlからRevisionの一覧を得ない",
     edited("relations: []\n", "relations: [\n", "v1alpha1"), ("L0",), LIST + ["CORE-03"], unlisted(V1), False, True),
    ("revisionsのないhistory.yamlのある法令リポジトリに版パッケージがある",
     without_revisions(), ("L0",), LIST, unlisted(V2), False, True),
    ("二つの版の同じ位置の印の結果を、版ごとに報告する", marked(MARKED + SECOND_ARTICLE), ("L2",), MARKS,
     lambda check: {"results": [{"check": check, "result": "pass"}],
                    "nodeReferences": [reference(REVISION, "resolved"), reference(SECOND, "resolved")]}, True, False),
    ("二つの版の同じ印のうち、一方の版だけ参照先がない", marked(MARKED), ("L2",), MARKS,
     lambda check: {"results": [{"check": check, "result": "fail"}], "diagnostics": [diag("REF-04", "loj/v1alpha4")],
                    "nodeReferences": [reference(REVISION, "resolved"), reference(SECOND, "error")]}, False, False),
]


def repository_package_cases():
    index = BASE / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for name, files, checks, requirements, expected, success, rejected in CASES:
        for check in checks:
            title = f"{name}（{check}）"
            if title in known:
                ident = known[title]
            else:
                last += 1
                ident = f"common-{last:03}"
            folder = BASE / ("valid" if success else "invalid") / ident / "repo"
            write_tree(folder, files)
            path = BASE / "expected" / (ident + ".json")
            write_json(path, expected(check))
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
    repository_package_cases()
