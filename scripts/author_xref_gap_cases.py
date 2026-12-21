"""Append the common/v1alpha3 cases of clause reference marks to a partial version whose gaps list nodes (CLREF-03,
law-of-japan/loj-spec#403).

The inputs and the expected results are written here by hand; nothing is parsed or judged. The source Record and
the registry are those of author_clause_cases.py: the mark omits the version and is in the version S (in force
1950-01-01, T). The target has one version A (1948), recorded as partial: its body has the articles 4 to 8 (the
article 5 has two paragraphs), and its gaps list one node (or, in the last case, a Scope without nodes), which stays in the body as a node whose text is recorded
only in part. Cases already in the index (matched by title) keep their IDs; new ones are appended, so run this after
the cases before them are in the index.
"""
import json

from author_clause_cases import (A, C, COMMON, DST, EVIDENCE, NEXT, PATH, ROOT, S, SOURCES, SRC, date,
                                 package, paragraph, registry, repo, write)

BODY = "".join(paragraph(f"第{n}条の本文。", n) for n in "四") + (
    "# 第五条\n<!-- loj:paragraph number=1 -->\n第五条の第一項。\n<!-- loj:end-paragraph -->\n"
    "<!-- loj:paragraph number=2 -->\n2　第五条の第二項。\n<!-- loj:end-paragraph -->\n") + "".join(
    paragraph(f"第{n}条の本文。", n) for n in "六七八")

# (title, display text, target after the record ID, gap node, mark result, check result)
CASES = [
    ("partialの欠落のノードの子孫を指す印", "第五条第二項", "#main/article/5/paragraph/2", "/main/article/5",
     "noText", "incomplete"),
    ("partialの欠落のノードの祖先を指す印", "第五条", "#main/article/5", "/main/article/5/paragraph/2",
     "resolved", "pass"),
    ("partialの欠落のノードを範囲の途中に含む印", "第四条から第八条まで", "#main/article/4..main/article/8",
     "/main/article/6", "resolved", "pass"),
    ("partialの欠落のノードを範囲の端とする印", "第四条から第八条まで", "#main/article/4..main/article/8",
     "/main/article/8", "noText", "incomplete"),
    ("nodesのないpartialの欠落で重なりを決められない印", "第五条", "#main/article/5", None, "noText", "incomplete"),
]


def target(folder, gap):
    package(f"{folder}/versions/{A}", BODY, DST)
    revision = dict(id=A, origin="enactment", status="active", effective=date(1948),
                    applicability=dict(state="unsurveyed"),
                    text=dict(status="partial", sources=EVIDENCE, glyphCheck="unverified",
                              gaps=[dict(text="一部の字句", nodes=[DST + gap]) if gap else dict(text="第五条の一部の字句")]))
    write(folder + "/history.yaml", dict(schemaVersion="loj-history/v1alpha1", record=dict(id=DST), sources=SOURCES,
          relations=[], revisions=[revision], coverage=dict(state="unconfirmed", knownGaps=[dict(text="後の改正")])))


def xref_gap_cases():
    index = ROOT / C / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for title, label, spelling, gap, result, outcome in CASES:
        if title in known:
            ident = known[title]
        else:
            last += 1
            ident = f"common-{last:03}"
        folder = f"{C}/valid/{ident}"
        reg, src, dst = [folder + "/" + name for name in ("registry", "source", "target")]
        registry(reg, False)
        repo(src, SRC, [(S, 1950, None, paragraph(f"[{label}](lojxref:{DST + spelling})を参照。"), "active"),
                        (NEXT, 1960, S, paragraph("別の条。"), "active")])
        target(dst, gap)
        mark = {"from": dict(space="loj", record=SRC, revision=S, node=SRC + PATH, offset=0, length=len(label)),
                "target": DST + spelling, "result": result, "records": [DST], "revisions": [A]}
        path = f"{C}/expected/{ident}.json"
        expected = dict(results=[dict(check="L4", category="clauseReference", result=outcome)], clauseReferences=[mark])
        if result == "noText":
            expected["diagnostics"] = [{"rule": "CLREF-03", "class": "undetermined", "schemaVersion": COMMON}]
        write(path, expected)
        entry = dict(id=ident, title=title, requirements=["XREF-04", "CLREF-01", "CLREF-02", "CLREF-03"], check="L4",
                     category="clauseReference", normative=True,
                     input=dict(kind="records", registry=reg, repositories=[src, dst]), expected=path, success=True)
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write(C + "/manifest.json", manifest)


if __name__ == "__main__":
    xref_gap_cases()
