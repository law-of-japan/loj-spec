"""Append the common/v1alpha3 change cases of collation records as files that follow a change (CHG-02, law-of-japan/loj-spec#283).

The inputs (the files of each commit) and the expected results are written here by hand; nothing is parsed or
judged. The record is the two versions of rebuild-001 (loj-rebuild/v1alpha2) put in combination 13
(loj/v1alpha4, loj-history/v1alpha2, loj-glyphs/v1alpha3, loj-collation/v1alpha1) without the rebuild report, with
one collation record for each version. Cases already in the index (matched by title) keep their IDs; new ones are
appended, so run this after the cases before them are in the index.
"""
import json

from author_next_cases import ROOT, build_bundle, diag, rel, write_json

SUITE = "common/v1alpha3"
BASE = ROOT / "conformance" / SUITE
SOURCE = ROOT / "conformance/loj-rebuild/v1alpha2/valid/rebuild-001/repo"
FIRST, SECOND = "98mj5vgx", "zwgmz1rt"
RECORD = "19480720-law-178"
TYPO, FIXED = "「國民の祝日」は、休日とすろ。", "「國民の祝日」は、休日とする。"
# The second version's history entry, cut out when the first commit holds the first version only.
SECOND_ENTRY = f"  - id: {SECOND}\n"


def collation(source, locator):
    return f"""schemaVersion: loj-collation/v1alpha1
entries:
  - nodes: [{RECORD}/main/article/3/paragraph/1]
    evidence: [{{source: {source}, locator: {locator}}}]
    verification: {{state: confirmed}}
"""


COLLATIONS = {FIRST: collation("src-kanpo-19480720", "1コマ 第三條"),
              SECOND: collation("src-goshomei-s41-86", "2画像 本則")}


def files(*, second=True, typo=False, first_locator=None, second_locator=None):
    """The files of one commit in combination 13."""
    data = {p.relative_to(SOURCE).as_posix(): p.read_bytes().decode() for p in sorted(SOURCE.rglob("*")) if p.is_file()}
    del data["rebuild.yaml"]
    for name in list(data):
        if name.endswith("/law.yaml"):
            data[name] = data[name].replace("schemaVersion: loj/v1alpha3", "schemaVersion: loj/v1alpha4")
        if name.endswith("/glyphs.yaml"):
            data[name] = data[name].replace("schemaVersion: loj-glyphs/v1alpha1", "schemaVersion: loj-glyphs/v1alpha3")
    data["history.yaml"] = data["history.yaml"].replace("schemaVersion: loj-history/v1alpha1",
                                                        "schemaVersion: loj-history/v1alpha2")
    assert all("v1alpha1" not in text.split("\n", 1)[0] for text in data.values())
    data[f"versions/{FIRST}/collation.yaml"] = COLLATIONS[FIRST]
    data[f"versions/{SECOND}/collation.yaml"] = COLLATIONS[SECOND]
    if first_locator:
        data[f"versions/{FIRST}/collation.yaml"] = collation("src-kanpo-19480720", first_locator)
    if second_locator:
        data[f"versions/{SECOND}/collation.yaml"] = collation("src-goshomei-s41-86", second_locator)
    main = f"versions/{FIRST}/main.md"
    assert data[main].count(FIXED) == 1
    if typo:
        data[main] = data[main].replace(FIXED, TYPO)
    if not second:
        history = data["history.yaml"]
        start, end = history.index(SECOND_ENTRY), history.index("coverage:")
        data["history.yaml"] = history[:start] + history[end:]
        data = {name: text for name, text in data.items() if not name.startswith(f"versions/{SECOND}/")}
    return data


def trailer(*revisions):
    return "LoJ-Revisions: " + ", ".join(revisions) + "\n"


# (title, steps, expected result, diagnostics)
CASES = [
    ("訂正と同じcommitで、宣言した版の照合記録を直す",
     [("制定時と改正後の版を加える", "revisionAdd", False, files(typo=True), trailer(FIRST, SECOND)),
      ("第三条の誤転記を直す", "correction", False, files(first_locator="1コマ 第三條（訂正後に照合）"), trailer(FIRST))],
     "pass", []),
    ("版を加えるcommitで、加えた版の照合記録を加える",
     [("制定時の版を加える", "revisionAdd", False, files(second=False), trailer(FIRST)),
      ("改正後の版を加える", "revisionAdd", False, files(), trailer(SECOND))],
     "pass", []),
    ("訂正で、宣言していない版の照合記録を変える",
     [("制定時と改正後の版を加える", "revisionAdd", False, files(typo=True), trailer(FIRST, SECOND)),
      ("第三条の誤転記を直す", "correction", False, files(second_locator="2画像 本則（改正の内容）"), trailer(FIRST))],
     "fail", [diag("CHG-02", SUITE)]),
]


def collation_change_cases():
    index = BASE / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for title, steps, result, diagnostics in CASES:
        if title in known:
            ident = known[title]
        else:
            last += 1
            ident = f"common-{last:03}"
        ok = result != "fail"
        bundle = BASE / ("valid" if ok else "invalid") / ident / "repo.bundle"
        hashes = build_bundle(bundle, steps)
        path = BASE / "expected" / (ident + ".json")
        expected = {"results": [{"check": "change", "result": result}]}
        if diagnostics:
            expected["diagnostics"] = diagnostics
        write_json(path, expected)
        entry = dict(id=ident, title=title, requirements=["CHG-02", "COLL-01"], check="change", normative=True,
                     input=dict(kind="change", bundle=rel(bundle), base=hashes[0], head=hashes[1]),
                     expected=rel(path), success=ok)
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write_json(index, manifest)


if __name__ == "__main__":
    collation_change_cases()
