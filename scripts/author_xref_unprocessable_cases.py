"""Append the common/v1alpha3 cases of clause reference marks whose target files are unprocessable (CORE-05, XREF-04,
law-of-japan/loj-spec#401).

The inputs and the expected results are written here by hand; nothing is parsed or judged. The source Record and
the registry (loj-registry/v1alpha3) are those of author_clause_cases.py: the mark is in the version S of the source
Record (combination 11). The target Record either holds a loj/v1alpha3 version package, so that with the
loj-registry/v1alpha3 registry it is in no combination, or holds a history manifest of an unknown schemaVersion, so
that its combination is decided from the other files. A target in a combination whose version package differs from
the loj column of the source's combination cannot be written with the combinations of now (combinations 11 and 13
both have loj/v1alpha4); docs/coverage.md says so. Cases already in the index (matched by title) keep their IDs; new
ones are appended, so run this after the cases before them are in the index.
"""
import json

from author_clause_cases import A, C, COMMON, DST, NODE, PATH, ROOT, S, SRC, date, paragraph, registry, write
from author_xref_time_cases import LIVE, repo

MARK_NODE = f"[第四条](lojxref:{DST + NODE})を参照。"
MARK_RECORD = f"[旧法](lojxref:{DST})を参照。"

# (title, mark text, length of the display text, target shape, mark result, diagnostic)
CASES = [
    ("組に当たらない参照先のノードを指す印", MARK_NODE, 3, "oldPackage", "unprocessable",
     {"rule": "CORE-05", "schemaVersion": COMMON, "class": "error"}),
    ("組に当たらない参照先のRecordだけを指す印", MARK_RECORD, 2, "oldPackage", "resolved",
     {"rule": "CORE-05", "schemaVersion": COMMON, "class": "error"}),
    ("処理不能の履歴マニフェストを持つ参照先のノードを指す印", MARK_NODE, 3, "unknownHistory", "unprocessable",
     {"rule": "HIST-01", "schemaVersion": "loj-history/v1alpha2", "class": "error"}),
]


def target(folder, shape):
    repo(folder, DST, [(A, date(1948), "enactment", LIVE)])
    if shape == "oldPackage":
        # loj/v1alpha3 is in combinations 3, 5 and 6 only, none of which has loj-registry/v1alpha3 (CORE-05).
        law = ROOT / folder / "versions" / A / "law.yaml"
        data = json.loads(law.read_bytes())
        data["schemaVersion"] = "loj/v1alpha3"
        write(f"{folder}/versions/{A}/law.yaml", data)
    else:
        # An unknown schemaVersion (VAL-04): the file is left out of the combination, which is decided from the
        # version package (loj/v1alpha4) and the registry (combinations 11 and 13; the smaller number, 11).
        history = ROOT / folder / "history.yaml"
        data = json.loads(history.read_bytes())
        data["schemaVersion"] = "loj-history/v9alpha9"
        write(f"{folder}/history.yaml", data)


def xref_unprocessable_cases():
    index = ROOT / C / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for title, text, length, shape, result, diagnostic in CASES:
        if title in known:
            ident = known[title]
        else:
            last += 1
            ident = f"common-{last:03}"
        # The reason of an unprocessable file or record is an error diagnostic (VAL-04): a negative case.
        folder = f"{C}/invalid/{ident}"
        reg, src, dst = [folder + "/" + name for name in ("registry", "source", "target")]
        registry(reg, False)
        repo(src, SRC, [(S, date(1950), "enactment", paragraph(text))])
        target(dst, shape)
        mark = {"from": dict(space="loj", record=SRC, revision=S, node=SRC + PATH, offset=0, length=length),
                "target": DST + (NODE if text == MARK_NODE else ""), "result": result, "records": [DST],
                "revisions": []}
        path = f"{C}/expected/{ident}.json"
        # The target's own version packages are also sources of marks (XREF-04); reading them is unprocessable too,
        # so the category is incomplete whatever the result of the mark is.
        expected = dict(results=[dict(check="L4", category="clauseReference", result="incomplete")],
                        clauseReferences=[mark], diagnostics=[diagnostic])
        write(path, expected)
        rules = ["CORE-05", "XREF-04", "CLREF-01", "VAL-04"] + (["CLREF-02"] if text == MARK_NODE else [])
        entry = dict(id=ident, title=title, requirements=rules, check="L4", category="clauseReference", normative=True,
                     input=dict(kind="records", registry=reg, repositories=[src, dst]), expected=path, success=False)
        if shape == "unknownHistory":
            entry["rejectedBy"] = "schema"
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write(C + "/manifest.json", manifest)


if __name__ == "__main__":
    xref_unprocessable_cases()
