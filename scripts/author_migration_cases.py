"""Append fixed migration cases to the common/v1alpha3 index after author_clause_cases.py."""
import json

from author_next_cases import ROOT, build_bundle, diag, rel, write_json

SUITE = "common/v1alpha3"
BASE = ROOT / "conformance" / SUITE
SOURCE = ROOT / "conformance/loj-rebuild/v1alpha2/valid/rebuild-001/repo"
BODY = "versions/98mj5vgx/main.md"


def files(version):
    data = {p.relative_to(SOURCE).as_posix(): p.read_bytes().decode() for p in sorted(SOURCE.rglob("*")) if p.is_file()}
    for name in data:
        if name.endswith("/law.yaml"):
            data[name] = data[name].replace("loj/v1alpha3", f"loj/v1alpha{version}")
        if name.endswith("/glyphs.yaml"):
            data[name] = data[name].replace("loj-glyphs/v1alpha1", "loj-glyphs/v1alpha2")
    if version == 2:
        data["rebuild.yaml"] = data["rebuild.yaml"].replace("loj-rebuild/v1alpha2", "loj-rebuild/v1alpha1")
    data["history.yaml"] = data["history.yaml"].replace(
        "scope: {text: 第二条成人の日の項の次に建国記念の日の項を加える}",
        "scope: {text: 第二条, nodes: [19480720-law-178/main/article/2]}")
    assert "nodes:" in data["history.yaml"]
    return data


def migrations():
    index = BASE / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    additions = []
    for i, (title, version, result) in enumerate([
        ("組7から組11へ報告と両版を同時に移す", 2, "pass"),
        ("再構築報告を持つ組5・6から組11へ両版を移す", 3, "pass"),
        ("移す前の項の終了がなくL1不合格", 2, "incomplete"),
        ("移す前に大文字のlojrefリンクがある", 2, "fail"),
        ("報告だけを先に移し途中の組が表にない", 2, "fail"),
        ("範囲外の履歴マニフェストを変更", 3, "fail"),
        ("再構築報告の版以外の値を変更", 2, "fail"),
    ], 14):
        ident = f"common-{i:03}"
        old, new = files(version), files(4)
        if i == 16:
            old[BODY] = old[BODY].replace("<!-- loj:end-paragraph -->", "", 1)
        elif i == 17:
            old[BODY] = old[BODY].replace("自由", "[自由](LOJREF:main/article/1)", 1)
        elif i == 19:
            new["history.yaml"] = new["history.yaml"].replace("label: 制定", "label: 制定時", 1)
        elif i == 20:
            new["rebuild.yaml"] = new["rebuild.yaml"].replace("note: ", "note: 補足 ", 1)
        steps = [("移行前", "revisionAdd", False, old)]
        if i == 18:
            steps.append(("報告だけを移す", "migration", False, dict(old, **{"rebuild.yaml": new["rebuild.yaml"]})))
        steps.append(("版パッケージを移す", "migration", False, new))
        ok = result != "fail"
        bundle = BASE / ("valid" if ok else "invalid") / ident / "repo.bundle"
        hashes = build_bundle(bundle, steps)
        path = BASE / "expected" / (ident + ".json")
        expected = {"results": [{"check": "change", "result": result}]}
        if not ok:
            # common/v1alpha3 (#406): the migration checks are CHG-09; a file outside the range (the history
            # manifest of 019) is a change outside the range of CHG-02.
            expected["diagnostics"] = [diag("CHG-02" if i == 19 else "CHG-09", SUITE)]
        if result == "incomplete":
            expected["diagnostics"] = [diag("CHG-04", SUITE, "undetermined")]
        write_json(path, expected)
        additions.append(dict(id=ident, title=title, requirements=["AST-03", "CHG-01", "CHG-02", "CHG-09"] +
                              (["CHG-04"] if i == 16 else []), check="change", normative=True,
                              input=dict(kind="change", bundle=rel(bundle), base=hashes[0], head=hashes[-1]),
                              expected=rel(path), success=ok))
    assert cases[12]["id"] == "common-013"
    cases[13:20] = additions
    write_json(index, manifest)


if __name__ == "__main__":
    migrations()
