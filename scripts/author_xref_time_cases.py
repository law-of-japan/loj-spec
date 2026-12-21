"""Append the common/v1alpha3 cases of the time comparison of clause reference marks without a version (CLREF-02,
law-of-japan/loj-spec#285).

The inputs and the expected results are written here by hand; nothing is parsed or judged. The source Record and
the registry are those of author_clause_cases.py: the mark is in the version S (in force 1950-01-01, T). The target
Record holds the versions listed in each case. Cases already in the index (matched by title) keep their IDs; new
ones are appended, so run this after the cases before them are in the index.
"""
import json

from author_clause_cases import (A, B, BASE, C, COMMON, CONFIRMED, DST, EVIDENCE, NEXT, NODE, PATH, ROOT, S,
                                 SOURCES, SRC, date, package, paragraph, registry, write)

LIVE, GONE = paragraph("対象。", "四"), paragraph("別の条。")


def unknown():
    return dict(state="unknown", reason="未調査")


def month(value):
    return dict(state="date", value=value, precision="month", raw="架空の月", evidence=EVIDENCE, verification=CONFIRMED)


def pending():
    return dict(state="pending", raw="政令で定める日", delegation=dict(raw="政令で定める日", evidence=EVIDENCE),
                evidence=EVIDENCE, verification=CONFIRMED)


def repo(folder, record, states):
    """states: (revision, effective, base revision or origin, body)."""
    versions, relations = [], []
    for rid, effective, base, body in states:
        package(f"{folder}/versions/{rid}", body, record)
        rev = dict(id=rid, status="active", effective=effective, applicability=dict(state="unsurveyed"),
                   text=dict(status="complete", sources=EVIDENCE, glyphCheck="unverified"))
        if base in ("enactment", "coverageStart"):
            rev["origin"] = base
        else:
            key = "rel-" + rid
            relations.append({"id": key, "type": "amends", "from": {"id": "amending-" + rid}, "status": "active",
                              "promulgated": date(1949), "evidence": EVIDENCE, "verification": CONFIRMED,
                              "items": [dict(id="part", scope=dict(text="本則"), effective=effective,
                                             evidence=EVIDENCE, verification=CONFIRMED)]})
            rev.update(basedOn=base, basis=[dict(relation=key, items=["part"])])
        versions.append(rev)
    write(folder + "/history.yaml", dict(schemaVersion="loj-history/v1alpha1", record=dict(id=record), sources=SOURCES,
                                         relations=relations, revisions=versions,
                                         coverage=dict(state="unconfirmed", knownGaps=[dict(text="後の改正")])))


# (title, target versions, result, candidates, check result, diagnostic)
CASES = [
    ("施行時点が不明な収録開始の起点の後の版が施行済み",
     [(BASE, unknown(), "coverageStart", LIVE), (A, date(1949), BASE, LIVE)], "resolved", [A], "pass", None),
    ("施行日が未定の改正の版がある",
     [(A, date(1948), "enactment", LIVE), (B, pending(), A, GONE)], "resolved", [A], "pass", None),
    ("精度が月の施行時点の版がTより後",
     [(A, date(1948), "enactment", LIVE), (B, month("1950-02"), A, GONE)], "resolved", [A], "pass", None),
    ("精度が月の施行時点の版の区間がTを含む",
     [(A, date(1948), "enactment", LIVE), (B, month("1950-01"), A, GONE)], "uncertainTime", [], "incomplete",
     ("CLREF-02", "undetermined")),
    ("施行時点が不明な改正の版がある",
     [(A, date(1948), "enactment", LIVE), (B, unknown(), A, GONE)], "uncertainTime", [], "incomplete",
     ("CLREF-02", "undetermined")),
]


def xref_time_cases():
    index = ROOT / C / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for title, states, result, revisions, outcome, diagnostic in CASES:
        if title in known:
            ident = known[title]
        else:
            last += 1
            ident = f"common-{last:03}"
        folder = f"{C}/valid/{ident}"
        reg, src, dst = [folder + "/" + name for name in ("registry", "source", "target")]
        registry(reg, False)
        repo(src, SRC, [(S, date(1950), "enactment", paragraph(f"[第四条](lojxref:{DST + NODE})を参照。")),
                        (NEXT, date(1960), S, GONE)])
        repo(dst, DST, states)
        mark = {"from": dict(space="loj", record=SRC, revision=S, node=SRC + PATH, offset=0, length=3),
                "target": DST + NODE, "result": result, "records": [DST], "revisions": revisions}
        path = f"{C}/expected/{ident}.json"
        expected = dict(results=[dict(check="L4", category="clauseReference", result=outcome)], clauseReferences=[mark])
        if diagnostic:
            expected["diagnostics"] = [{"rule": diagnostic[0], "class": diagnostic[1], "schemaVersion": COMMON}]
        write(path, expected)
        rules = ["XREF-04", "CLREF-01", "CLREF-02"] + (["CLREF-03"] if revisions else [])
        entry = dict(id=ident, title=title, requirements=rules, check="L4", category="clauseReference", normative=True,
                     input=dict(kind="records", registry=reg, repositories=[src, dst]), expected=path, success=True)
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write(C + "/manifest.json", manifest)


if __name__ == "__main__":
    xref_time_cases()
