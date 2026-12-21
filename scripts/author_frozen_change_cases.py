"""Append the common/v1alpha3 change cases of a version the validator does not process (CHG-04, law-of-japan/loj-spec#299).

A frozen version that a validator stops processing is handled as an unknown schemaVersion (CORE-05, VAL-04). A
frozen version cannot be put in an input, since a validator may still process it, so the cases use the unknown
version loj/v9alpha9 in the version packages instead. The inputs (the files of each commit) and the expected results
are written here by hand; nothing is parsed or judged. The record is the combination 11 record of the migration
cases (author_migration_cases.files(4)). Cases already in the index (matched by title) keep their IDs; new ones are
appended, so run this after the cases before them are in the index.
"""
import json

from author_migration_cases import files
from author_next_cases import ROOT, build_bundle, diag, rel, write_json

SUITE = "common/v1alpha3"
BASE = ROOT / "conformance" / SUITE
UNKNOWN = "loj/v9alpha9"
# The reason of an unknown schemaVersion of a version package: BASIC-01 of the newest loj version paired with
# common/v1alpha3 (VAL-04).
REASON = diag("BASIC-01", "loj/v1alpha4")


def known(history_label=None):
    """The files of combination 11, with the version packages in loj/v1alpha4."""
    data = files(4)
    if history_label:
        assert data["history.yaml"].count("label: 制定") == 1
        data["history.yaml"] = data["history.yaml"].replace("label: 制定", "label: " + history_label, 1)
    return data


def unknown(history_label=None, readme=False):
    """The same files with every version package in the unknown version."""
    data = known(history_label)
    laws = [name for name in data if name.endswith("/law.yaml")]
    assert len(laws) == 2
    for name in laws:
        assert data[name].count("schemaVersion: loj/v1alpha4") == 1
        data[name] = data[name].replace("schemaVersion: loj/v1alpha4", "schemaVersion: " + UNKNOWN)
    if readme:
        data["README.md"] = "# 国民の祝日に関する法律\n\nこのリポジトリの説明である。\n"
    return data


# (title, steps, expected result, diagnostics)
CASES = [
    ("処理しない版へ移すmigrationのASTの比較が処理不能",
     [("移行前", "revisionAdd", False, known()),
      ("版パッケージを移す", "migration", False, unknown())],
     "incomplete", [REASON]),
    ("処理しない版へ移すmigrationで、範囲の外の履歴マニフェストを変える",
     [("移行前", "revisionAdd", False, known()),
      ("版パッケージを移す", "migration", False, unknown(history_label="制定時"))],
     "fail", [diag("CHG-02", SUITE), REASON]),
    ("処理しない版の版パッケージを持つリポジトリに、正本のデータの外のファイルを加える",
     [("処理しない版で版を加える", "revisionAdd", False, unknown()),
      ("説明の文書を加える", "auxiliary", False, unknown(readme=True))],
     "pass", []),
]


def frozen_change_cases():
    index = BASE / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known_ids = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for title, steps, result, diagnostics in CASES:
        if title in known_ids:
            ident = known_ids[title]
        else:
            last += 1
            ident = f"common-{last:03}"
        # A case that lists the reason of an unprocessable input is a failing case even if incomplete (CONTRIBUTING).
        ok = not diagnostics
        bundle = BASE / ("valid" if ok else "invalid") / ident / "repo.bundle"
        hashes = build_bundle(bundle, steps)
        path = BASE / "expected" / (ident + ".json")
        expected = {"results": [{"check": "change", "result": result}]}
        if diagnostics:
            expected["diagnostics"] = diagnostics
        write_json(path, expected)
        entry = dict(id=ident, title=title, requirements=["CHG-02", "CHG-04", "CHG-09", "VAL-04"] if "migration" in title else ["CHG-02", "CHG-04", "VAL-04"], check="change",
                     normative=True,
                     input=dict(kind="change", bundle=rel(bundle), base=hashes[0], head=hashes[1]),
                     expected=rel(path), success=ok)
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write_json(index, manifest)


if __name__ == "__main__":
    frozen_change_cases()
