"""Append the common/v1alpha3 cases of the re-check of later versions within the period of a mark (CLREF-03,
law-of-japan/loj-spec#402).

The inputs and the expected results are written here by hand; nothing is parsed or judged. The source Record and
the registry are those of author_clause_cases.py: the mark omits the version and is in the version S (in force
1950-01-01, T); the next source version NEXT (1960-01-01) gives the upper bound. The target candidate is A (1948);
the later version B (1955) is based on A. A later version whose package is unprocessable or fails L1 is not used:
its package is also a source of marks (XREF-04), which would make the category incomplete on its own. Cases already
in the index (matched by title) keep their IDs; new ones are appended, so run this after the cases before them are
in the index.
"""
import json

from author_clause_cases import A, B, C, COMMON, DST, NEXT, NODE, PATH, ROOT, S, SRC, paragraph, registry, repo, write

LIVE, GONE = paragraph("対象。", "四"), paragraph("別の条。")

# (title, body of B, check result, diagnostic)
CASES = [
    ("期間中の後続版の本文なし", None, "pass", ("CLREF-03", "undetermined")),
]


def xref_successor_cases():
    index = ROOT / C / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for title, body, outcome, diagnostic in CASES:
        if title in known:
            ident = known[title]
        else:
            last += 1
            ident = f"common-{last:03}"
        folder = f"{C}/valid/{ident}"
        reg, src, dst = [folder + "/" + name for name in ("registry", "source", "target")]
        registry(reg, False)
        repo(src, SRC, [(S, 1950, None, paragraph(f"[第四条](lojxref:{DST + NODE})を参照。"), "active"),
                        (NEXT, 1960, S, GONE, "active")])
        repo(dst, DST, [(A, 1948, None, LIVE, "active"), (B, 1955, A, body, "active")])
        mark = {"from": dict(space="loj", record=SRC, revision=S, node=SRC + PATH, offset=0, length=3),
                "target": DST + NODE, "result": "resolved", "records": [DST], "revisions": [A]}
        path = f"{C}/expected/{ident}.json"
        # The undetermined re-check of a later version is not counted (VAL-04): the category passes.
        expected = dict(results=[dict(check="L4", category="clauseReference", result=outcome)], clauseReferences=[mark],
                        diagnostics=[{"rule": diagnostic[0], "class": diagnostic[1], "schemaVersion": COMMON}])
        write(path, expected)
        entry = dict(id=ident, title=title, requirements=["XREF-04", "CLREF-01", "CLREF-02", "CLREF-03", "VAL-04"],
                     check="L4", category="clauseReference", normative=True,
                     input=dict(kind="records", registry=reg, repositories=[src, dst]), expected=path, success=True)
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write(C + "/manifest.json", manifest)


if __name__ == "__main__":
    xref_successor_cases()
