"""Expand the hand-written clause reference cases. No parser or validator is used."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
PKG = "loj/v1alpha4"
COMMON = "common/v1alpha3"
P = "conformance/v1alpha4"
C = "conformance/common/v1alpha3"
SRC, DST = "8ab2m4d9cd", "7qx2m4d9ab"
S, NEXT, A, B, BASE = "6w3k9q2p", "9c7jbw2a", "98mj5vgx", "zwgmz1rt", "hkf45qw2"
LAW = "20990101-act-1"
PATH = "/main/article/1/paragraph/1"
NODE = "#main/article/4"
EVIDENCE = [{"source": "sample", "locator": "一頁"}]
CONFIRMED = {"state": "confirmed"}
SOURCES = [{"id": "sample", "kind": "other", "title": "架空資料", "glyphPreservation": "preserved"}]


def write(path, data):
    dest = ROOT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not isinstance(data, str):
        data = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    dest.write_bytes(data.encode())


def package(folder, body, law=LAW):
    meta = dict(id=law, title="架空の法令", type="act", number="架空法律第一号", promulgatedAt="1940-01-01", language="ja")
    write(folder + "/law.yaml", dict(schemaVersion=PKG, law=meta, documents=[dict(path="main.md", parent="main")]))
    write(folder + "/main.md", body)
    return meta


def paragraph(text, number="一"):
    return f"# 第{number}条\n<!-- loj:paragraph number=1 -->\n{text}\n<!-- loj:end-paragraph -->\n"


def ast(meta, text):
    def node(kind, suffix, display, child, number=None, **fields):
        return dict(kind=kind, id=LAW + suffix, number=number, display=display, content=[child], **fields)
    para = node("Paragraph", PATH, "", {"text": text + "\n"}, "1", numbering="explicit")
    article = node("Article", "/main/article/1", "第一条", para, "1", status="active")
    main = node("MainProvision", "/main", "", article)
    return dict(schemaVersion=PKG, law=meta, root=node("Law", "", meta["title"], main))


def packages():
    cases = []
    samples = [
        ("法令番号と括弧内の別の印", "[船舶安全法（昭和八年法律第十一号）第四條](lojxref:7qx2m4d9ab#main/article/4)（[同法第十四條](lojxref:7qx2m4d9ab#main/article/14)）",
         "船舶安全法（昭和八年法律第十一号）第四條（同法第十四條）"),
        ("号と列挙", "[同法第四條第一項第三号](lojxref:7qx2m4d9ab#main/article/4/paragraph/1/item/3)及び[第五條](lojxref:7qx2m4d9ab#main/article/5)", "同法第四條第一項第三号及び第五條"),
        ("範囲と版の指定", "[第二條から第四條まで](lojxref:7qx2m4d9ab#main/article/2..main/article/4)と[改正前の第四條](lojxref:7qx2m4d9ab/6w3k9q2p#main/article/4)", "第二條から第四條までと改正前の第四條"),
        ("法令全体とL2の併記", "[旧法](lojxref:8ab2m4d9cd)及び[第一条](lojref:main/article/1)", "旧法及び第一条"),
        ("参照リンク", "[旧法][old]\n\n[old]: lojxref:8ab2m4d9cd", None),
        ("自動リンク", "<lojxref:8ab2m4d9cd>", None),
        ("空の表示語句", "[](lojxref:8ab2m4d9cd)を参照。", None),
        ("title付き", '[旧法](lojxref:8ab2m4d9cd "旧法")', None),
        ("完全形", "[第四条](lojxref:7qx2m4d9ab#19330315-law-11/main/article/4)", None),
        ("始点なし", "[第四条](lojxref:7qx2m4d9ab#..main/article/4)", None),
        ("終点なし", "[第四条](lojxref:7qx2m4d9ab#main/article/4..)", None),
        ("スキームの大小文字", "[旧法](LOJXREF:8ab2m4d9cd)", None),
        ("改正の指示", "次のように改正する。\n<!-- loj:amendment number=1 -->\n[旧法](lojxref:8ab2m4d9cd)の第四条を次のように改める。\n<!-- loj:amendment-content -->\n# 第四条\n削除\n\n<!-- loj:end-amendment-content -->\n<!-- loj:end-amendment -->", None),
        ("見出しの装飾", "# [第一条](lojxref:8ab2m4d9cd)\n削除\n", None),
    ]
    for i, (title, text, display) in enumerate(samples, 1):
        ok = display is not None
        ident = f"pkg-{i:03}"
        folder = P + ("/valid/" if ok else "/invalid/") + ident
        meta = package(folder, text if i == 14 else paragraph(text))
        path = f"{P}/expected/{ident}.json"
        rule = {13: "REF-10", 14: "HEAD-01"}.get(i, "REF-09")
        expected = dict(ast=ast(meta, display)) if ok else dict(diagnostics=[{"rule": rule, "class": "error", "schemaVersion": PKG}])
        if i == 4:
            expected["nodeReferences"] = [{"from": dict(node=LAW + PATH, offset=4, length=3),
                                           "target": "main/article/1", "result": "resolved"}]
        write(path, expected)
        cases.append(dict(id=ident, title=title, requirements=[rule, "AST-01"] if ok else [rule],
                          check="L2" if i == 4 else "L1", normative=True, input=dict(kind="package", path=folder + "/law.yaml"),
                          expected=path, success=ok))
    write(P + "/manifest.json", dict(suite=PKG, cases=cases))


def date(year):
    return dict(state="date", value=f"{year}-01-01", precision="day", raw=f"{year}年一月一日",
                evidence=EVIDENCE, verification=CONFIRMED)


def registry(folder, split):
    for record in ([SRC, DST, "k5wczjdb28", "6p7zsd5qtg"] if split else [SRC, DST]):
        data = dict(schemaVersion="loj-registry/v1alpha3", id=record, status="active",
                    identity=dict(evidence=EVIDENCE, verification=CONFIRMED), collection=dict(state="collected"),
                    repository=dict(location="https://example.org/" + record, canonicalBranch="main"),
                    sources=SOURCES, numbers=[], externalIds=[], names=[])
        if record == DST and split:
            data["status"] = "split"
            data["replacedBy"] = [dict(record=dict(id=r), evidence=EVIDENCE, verification=CONFIRMED)
                                  for r in ("k5wczjdb28", "6p7zsd5qtg")]
        write(f"{folder}/records/{record}.yaml", data)


def repo(folder, record, states, repealed=False):
    versions, relations = [], []
    for rid, year, base, body, status in states:
        text = dict(status="absent")
        if body:
            package(f"{folder}/versions/{rid}", body, record)
            text = dict(status="complete", sources=EVIDENCE, glyphCheck="unverified")
        rev = dict(id=rid, status=status, effective=date(year), applicability=dict(state="unsurveyed"), text=text)
        if base:
            key = "rel-" + rid
            relations.append({"id": key, "type": "amends", "from": {"id": "amending-" + rid},
                              "status": "active", "promulgated": date(year), "evidence": EVIDENCE,
                              "verification": CONFIRMED, "items": [dict(id="part", scope=dict(text="本則"),
                              effective=date(year), evidence=EVIDENCE, verification=CONFIRMED)]})
            rev.update(basedOn=base, basis=[dict(relation=key, items=["part"])])
        else:
            rev.update(origin="enactment")
        versions.append(rev)
    history = dict(schemaVersion="loj-history/v1alpha1", record=dict(id=record), sources=SOURCES,
                   relations=relations, revisions=versions, coverage=dict(state="unconfirmed", knownGaps=[dict(text="後の改正")]))
    if repealed:
        history["termination"] = [dict(type="expired", effective=date(1949), evidence=EVIDENCE, verification=CONFIRMED)]
    write(folder + "/history.yaml", history)


def clauses():
    cases = []
    live, missing, deleted = paragraph("対象。", "四"), paragraph("別の条。"), "# 第四条\n削除\n"
    first = (A, 1948, None, live, "active")
    # title, later text or special setup, spelling, result, candidates, check, diagnostic
    rows = [
        ("改正の前後で存在", live, DST + NODE, "resolved", [A], "pass", None),
        ("期間中に消失", missing, DST + NODE, "resolved", [A], "pass", ("CLREF-03", "warning")),
        ("期間中に削除条", deleted, DST + NODE, "resolved", [A], "pass", ("CLREF-03", "warning")),
        ("施行時に不存在", "missing", DST + NODE, "missing", [A], "fail", ("CLREF-03", "error")),
        ("参照先を未取得", "unavailable", DST + NODE, "unavailable", [], "incomplete", ("CLREF-01", "undetermined")),
        ("本文なし", "absent", DST + NODE, "noText", [A], "incomplete", ("CLREF-03", "undetermined")),
        ("系列の先端で結果が分かれる", "branch", DST + NODE, "candidates", [A, B], "incomplete", ("CLREF-02", "undetermined")),
        ("撤回した版を指定", "withdrawn", DST + "/" + B + NODE, "withdrawn", [], "fail", ("CLREF-01", "error")),
        ("失効した法令全体", "whole", DST, "resolved", [], "pass", None),
        ("Recordの分割", "split", DST + NODE, "candidates", [], "incomplete", ("CLREF-01", "undetermined")),
        ("施行時の削除条", "deleted", DST + NODE, "resolved", [A], "pass", ("CLREF-03", "warning")),
        ("自Recordの版を省略", "self", SRC + NODE, "self", [], "fail", ("CLREF-01", "error")),
        ("範囲の削除条の一条", "range", DST + NODE, "missing", [A], "fail", ("CLREF-03", "error")),
    ]
    for i, (title, mode, target, result, revisions, outcome, diagnostic) in enumerate(rows, 1):
        ident = f"common-{i:03}"
        ok = outcome != "fail"
        folder = C + ("/valid/" if ok else "/invalid/") + ident
        reg, src, dst = [folder + "/" + name for name in ("registry", "source", "target")]
        registry(reg, mode == "split")
        label = "旧法" if mode == "whole" else "第四条"
        repo(src, SRC, [(S, 1950, None, paragraph(f"[{label}](lojxref:{target})を参照。"), "active"),
                        (NEXT, 1960, S, missing, "active")])
        repos = [src]
        if mode not in ("unavailable", "split"):
            states = [first]
            if mode in (live, missing, deleted, "withdrawn"):
                states.append((B, 1955, A, live if mode == "withdrawn" else mode,
                               "retracted" if mode == "withdrawn" else "active"))
            elif mode == "branch":
                states = [(BASE, 1940, None, live, "active"), (A, 1949, BASE, live, "active"),
                          (B, 1949, BASE, missing, "active")]
            elif mode in ("missing", "absent", "deleted", "range"):
                body = {"missing": missing, "absent": None, "deleted": deleted, "range": "# 第三条から第五条まで\n削除\n"}[mode]
                states = [(A, 1948, None, body, "active")]
            repo(dst, DST, states, mode == "whole")
            repos.append(dst)
        path = f"{C}/expected/{ident}.json"
        records = [SRC] if mode == "self" else [DST]
        if mode == "split":
            records += ["k5wczjdb28", "6p7zsd5qtg"]
        mark = {"from": dict(space="loj", record=SRC, revision=S, node=SRC + PATH, offset=0, length=len(label)),
                "target": target, "result": result, "records": records, "revisions": revisions}
        expected = dict(results=[dict(check="L4", category="clauseReference", result=outcome)], clauseReferences=[mark])
        if diagnostic:
            expected["diagnostics"] = [{"rule": diagnostic[0], "class": diagnostic[1], "schemaVersion": COMMON}]
        write(path, expected)
        rules = ["XREF-04", "CLREF-01"]
        if revisions:
            rules += ["CLREF-02", "CLREF-03"]
        cases.append(dict(id=ident, title=title, requirements=rules, check="L4", category="clauseReference",
                          normative=True, input=dict(kind="records", registry=reg, repositories=repos),
                          expected=path, success=ok))
    index = ROOT / C / "manifest.json"
    if index.exists():
        cases.extend(json.loads(index.read_bytes())["cases"][13:])
    write(C + "/manifest.json", dict(suite=COMMON, cases=cases))


if __name__ == "__main__":
    packages()
    clauses()
