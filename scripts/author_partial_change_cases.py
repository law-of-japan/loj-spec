"""Expand the change cases on a version with a gap in its text (CHG-01, CHG-02, CHG-04 of common/v1alpha3).

One fictional history is built from the files of coll-030; each case is one commit of it. The commits and the expected
results are written here by hand; nothing is compared or judged. Run after author_figure_cases.py. Cases already in the
index (matched by title) keep their IDs; new ones are appended.
"""
import json

import author_ruby_cases as ruby
from author_next_cases import build_bundle
from author_ruby_cases import COMMON, write

REVISION = "6w3k9q2p"
MAIN = f"versions/{REVISION}/main.md"
LAW = f"versions/{REVISION}/law.yaml"

# (title, requirements, index of the commit in the history below, rule of the error or None)
CASES = [
    ("本文を補わずに、本文の状態と欠落範囲の宣言だけを直す", ["CHG-01", "CHG-02", "HIST-08"], 1, None),
    ("本文の一部が欠けた版を含む属性の更新", ["CHG-04", "CHG-02"], 2, None),
    ("本文の一部が欠けた版のファイルの名前を書式変更で変える", ["CHG-04", "CHG-02"], 3, None),
    ("本文の一部が欠けた版の本文を、書式変更と宣言して変える", ["CHG-04", "CHG-02"], 4, "CHG-02"),
]


def replaced(files, name, old, new):
    assert files[name].count(old) == 1, old
    return dict(files, **{name: files[name].replace(old, new)})


def steps():
    source = ruby.ROOT / "conformance/loj-collation/v1alpha1/valid/coll-030/repo"
    partial = {name: (source / name).read_bytes().decode() for name in ("history.yaml", LAW, MAIN)}
    history = json.loads(partial["history.yaml"])
    text = history["revisions"][0]["text"]
    del text["gaps"]
    text["status"] = "complete"
    # The gap (the figure whose page is not recorded) is noticed only in the second commit.
    complete = dict(partial, **{"history.yaml": json.dumps(history, indent=2, ensure_ascii=False) + "\n"})
    noted = replaced(partial, "history.yaml", "後の改正", "昭和後期の改正")
    renamed = replaced(noted, LAW, '"main.md"', '"one.md"')
    renamed[f"versions/{REVISION}/one.md"] = renamed.pop(MAIN)
    changed = replaced(renamed, f"versions/{REVISION}/one.md", "次の図", "左の図")
    return [
        ("制定時の版を加える", "revisionAdd", False, complete, f"LoJ-Revisions: {REVISION}\n"),
        ("図の欠落を記録する", "metadata", False, partial),
        ("既知の欠落の書き方を直す", "metadata", False, noted),
        ("ファイルの名前を改める", "format", False, renamed),
        ("書式変更と宣言して本文を変える", "format", False, changed),
    ]


def partial_change_cases():
    base = "conformance/" + COMMON
    manifest = json.loads((ruby.ROOT / base / "manifest.json").read_text(encoding="utf-8"))
    cases = manifest["cases"]
    known = {case["title"]: i for i, case in enumerate(cases)}
    history = steps()
    for title, requirements, commit, rule in CASES:
        at = known.get(title, len(cases))
        ident = cases[at]["id"] if at < len(cases) else f"common-{max(int(c['id'].split('-')[1]) for c in cases) + 1:03}"
        bundle = f"{base}/{'invalid' if rule else 'valid'}/{ident}/repo.bundle"
        # Each bundle ends at the commit of its case.
        hashes = build_bundle(ruby.ROOT / bundle, history[:commit + 1])
        expected = dict(results=[dict(check="change", result="fail" if rule else "pass")])
        if rule:
            expected["diagnostics"] = [{"rule": rule, "schemaVersion": COMMON, "class": "error"}]
        path = f"{base}/expected/{ident}.json"
        write(path, expected)
        cases[at:at + 1] = [dict(id=ident, title=title, requirements=requirements, check="change", normative=True,
                                 input=dict(kind="change", bundle=bundle, base=hashes[commit - 1], head=hashes[commit]),
                                 expected=path, success=not rule)]
    write(base + "/manifest.json", manifest)


if __name__ == "__main__":
    partial_change_cases()
