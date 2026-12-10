"""Append the common/v1alpha3 change cases of glyph note positions after a correction (CHG-02, law-of-japan/loj-spec#266).

The inputs (the files of each commit) and the expected results are written here by hand; nothing is parsed or
judged. Each case is a revisionAdd commit and a correction commit of combination 13 (loj/v1alpha4,
loj-history/v1alpha2, loj-glyphs/v1alpha3). Cases already in the index (matched by title) keep their IDs; new ones
are appended, so run this after the cases before them are in the index.
"""
import json

from author_next_cases import ROOT, build_bundle, diag, rel, write_json

SUITE = "common/v1alpha3"
BASE = ROOT / "conformance" / SUITE
RECORD = "8ab2m4d9cd"
REVISION = "6w3k9q2p"
NODE = RECORD + "/main/article/1/paragraph/1"

LAW = f"""schemaVersion: loj/v1alpha4
law:
  id: {RECORD}
  title: 架空雲保管法
  type: act
  number: 架空法律第一号
  promulgatedAt: "2099-01-01"
  language: ja
documents:
  - {{path: main.md, parent: main}}
"""

HISTORY = f"""schemaVersion: loj-history/v1alpha2
record: {{id: {RECORD}}}
sources:
  - {{id: src-fiction, kind: promulgation, title: 架空の官報, glyphPreservation: preserved}}
relations: []
revisions:
  - id: {REVISION}
    origin: enactment
    status: active
    effective: {{state: unknown, reason: 架空の資料}}
    applicability: {{state: unsurveyed}}
    text:
      status: complete
      sources: [{{source: src-fiction, locator: 本則}}]
      glyphCheck: unverified
      glyphNotes: versions/{REVISION}/glyphs.yaml
coverage: {{state: unconfirmed}}
"""


def files(body, offset):
    """The files of one commit: the body of article 1 paragraph 1, and one note (g1) on 雲 at offset."""
    assert body[offset] == "雲", (body, offset)
    glyphs = f"""schemaVersion: loj-glyphs/v1alpha3
revision: {REVISION}
notes:
  - id: g1
    node: {NODE}
    offset: {offset}
    recorded: 雲
    kind: selected
    evidence: [{{source: src-fiction, locator: 第一条の雲の字形}}]
    verification: {{state: confirmed}}
"""
    main = f"# 第一条\n<!-- loj:paragraph number=1 -->\n{body}\n<!-- loj:end-paragraph -->\n"
    return {"history.yaml": HISTORY, f"versions/{REVISION}/law.yaml": LAW,
            f"versions/{REVISION}/main.md": main, f"versions/{REVISION}/glyphs.yaml": glyphs}


BEFORE = "雲と雲を保管する。"  # g1 is the second 雲 (offset 2)
# (title, body after the correction, offset of g1 after it, expected diagnostics)
CASES = [
    ("訂正で前に字を加え、後ろの注記の位置を直し忘れる", "白い雲と雲を保管する。", 2, [diag("CHG-02", SUITE, "warning")]),
    ("訂正で前に字を加え、後ろの注記の位置を直す", "白い雲と雲を保管する。", 4, []),
    ("訂正で変わった部分にかかる注記を付け替える", "雲と霧を保管する。", 0, []),
    ("訂正で後ろに字を加え、前の注記の位置を誤って動かす", "雲と雲を雲に保管する。", 4, [diag("CHG-02", SUITE, "warning")]),
]


def glyph_shift_cases():
    index = BASE / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for title, after, offset, diagnostics in CASES:
        if title in known:
            ident = known[title]
        else:
            last += 1
            ident = f"common-{last:03}"
        steps = [("制定時の版を加える", "revisionAdd", False, files(BEFORE, 2), "LoJ-Revisions: " + REVISION + "\n"),
                 ("第一条の誤転記を直す", "correction", False, files(after, offset), "LoJ-Revisions: " + REVISION + "\n")]
        bundle = BASE / "valid" / ident / "repo.bundle"
        hashes = build_bundle(bundle, steps)
        path = BASE / "expected" / (ident + ".json")
        expected = {"results": [{"check": "change", "result": "pass"}]}
        if diagnostics:
            expected["diagnostics"] = diagnostics
        write_json(path, expected)
        entry = dict(id=ident, title=title, requirements=["CHG-02", "GLYPH-04"], check="change", normative=True,
                     input=dict(kind="change", bundle=rel(bundle), base=hashes[0], head=hashes[1]),
                     expected=rel(path), success=True)
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write_json(index, manifest)


if __name__ == "__main__":
    glyph_shift_cases()
