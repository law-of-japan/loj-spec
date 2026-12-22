"""Write the common/v1alpha3 case of a published kind's file judged by the pair's common version (CORE-05, #320).

The input and the expected result are written here by hand; nothing is parsed or judged. The repository has a
loj-history/v1alpha1 manifest (whose text cites common/v1alpha1) and a loj/v1alpha4 version package, so it is in
combination 11, whose common version is common/v1alpha3. Cases already in the index (matched by title) keep
their IDs; new ones are appended.
"""
import json

from author_next_cases import ROOT, diag, rel, write_json

SUITE = "common/v1alpha3"
BASE = ROOT / "conformance" / SUITE
RECORD, REVISION = "5jr8n3y2qe", "d5g8j3m6"


def repository(effective, shape="package"):
    """shape: "package" (combination 11 only), "history" (no version package: combinations 1, 3, 4, 5 and 11) or
    "glyphs" (a glyphs.yaml of an unknown schemaVersion beside the package, left out of the combination)."""
    if shape == "history":
        return {"history.yaml": f"""schemaVersion: loj-history/v1alpha1
record: {{id: {RECORD}}}
sources: []
relations: []
revisions:
  - id: {REVISION}
    origin: enactment
    effective: {effective}
    applicability: {{state: unsurveyed}}
    text: {{status: absent}}
    status: active
coverage: {{state: unconfirmed}}
"""}
    files = {
        "history.yaml": f"""schemaVersion: loj-history/v1alpha1
record: {{id: {RECORD}}}
sources:
  - {{id: sample, kind: other, title: 架空資料, glyphPreservation: preserved}}
relations: []
revisions:
  - id: {REVISION}
    origin: enactment
    effective: {effective}
    applicability: {{state: unsurveyed}}
    text:
      status: complete
      sources: [{{source: sample, locator: 一頁}}]
      glyphCheck: unverified
    status: active
coverage: {{state: unconfirmed}}
""",
        f"versions/{REVISION}/law.yaml": f"""schemaVersion: loj/v1alpha4
law:
  id: {RECORD}
  title: 架空雲保管法
  type: act
  number: 架空法律第一号
  promulgatedAt: "2099-01-01"
  language: ja
documents:
  - {{path: main.md, parent: main}}
""",
        f"versions/{REVISION}/main.md": "# 第一条\n<!-- loj:paragraph number=1 -->\n架空の雲を保管する。\n<!-- loj:end-paragraph -->\n",
    }
    if shape == "glyphs":
        # glyphNotes names the file, so HIST-08 holds and the case fails only by TIME-01.
        files[f"versions/{REVISION}/glyphs.yaml"] = "schemaVersion: loj-glyphs/v1alpha9\nnotes: []\n"
        files["history.yaml"] = files["history.yaml"].replace(
            "      glyphCheck: unverified\n",
            f"      glyphCheck: unverified\n      glyphNotes: versions/{REVISION}/glyphs.yaml\n", 1)
    return files


# (title, the revision's effective, result, diagnostics). The unknown time value without reason breaks TIME-01, which
# loj-history/v1alpha1 cites from common/v1alpha1; in combination 11 it is reported as common/v1alpha3 (CORE-05).
CASES = [
    ("組11の履歴マニフェストv1alpha1の時点値を共通の型v1alpha3の規則で判定する",
     "{state: unknown, reason: 架空の資料}", "pass", [], "package"),
    ("組11の履歴マニフェストv1alpha1の時点値の違反を共通の型v1alpha3の規則で報告する",
     "{state: unknown}", "fail", [diag("TIME-01", SUITE)], "package"),
    # A history-only repository fits combinations 1, 3, 4, 5 and 11; the one with the newest common version (11) is taken,
    # also in a check that reads one Record (CORE-05, #341).
    ("履歴だけの法令リポジトリの履歴マニフェストv1alpha1を組11の共通の型v1alpha3の規則で判定する",
     "{state: unknown, reason: 架空の資料}", "pass", [], "history"),
    ("履歴だけの法令リポジトリの履歴マニフェストv1alpha1の時点値の違反を共通の型v1alpha3の規則で報告する",
     "{state: unknown}", "fail", [diag("TIME-01", SUITE)], "history"),
    # The glyphs.yaml of an unknown schemaVersion is left out of the combination, so the Record is still in 11 and the
    # history is judged; only the glyph checks (another category) are unprocessable (CORE-05, VAL-04, #341).
    ("処理不能の字体注記を組の決定から除き、履歴マニフェストの時点値の違反を共通の型v1alpha3の規則で報告する",
     "{state: unknown}", "fail", [diag("TIME-01", SUITE)], "glyphs"),
]


def write_tree(folder, files):
    for name, body in files.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(body.encode("utf-8"))


def pair_common_cases():
    index = BASE / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for title, effective, result, diagnostics, shape in CASES:
        if title in known:
            ident = known[title]
        else:
            last += 1
            ident = f"common-{last:03}"
        ok = result == "pass"
        folder = BASE / ("valid" if ok else "invalid") / ident / "repo"
        write_tree(folder, repository(effective, shape))
        path = BASE / "expected" / (ident + ".json")
        expected = {"results": [{"check": "L3", "category": "historyStructure", "result": result}]}
        if diagnostics:
            expected["diagnostics"] = diagnostics
        write_json(path, expected)
        entry = dict(id=ident, title=title, requirements=["CORE-05", "TIME-01", "VAL-07"] + (["VAL-04"] if shape == "glyphs" else []), check="L3",
                     category="historyStructure", normative=True, input=dict(kind="repository", path=rel(folder)),
                     expected=rel(path), success=ok)
        if not ok:
            entry["rejectedBy"] = "schema"
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write_json(index, manifest)


if __name__ == "__main__":
    pair_common_cases()
