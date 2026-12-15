"""Expand the hand-written child count cases of AST-01 (loj/v1alpha4). No parser or validator is used.

A classification (Part to Division) and a supplementary provision have one or more children (AST-01,
law-of-japan/loj-spec#365). A chapter heading with no article under it, and a supplementary provision with only its
heading, break this. The main provision of the first case has a classification, so PARA-03 (a main provision with
no classification, article or paragraph) does not apply; the violation is reported by AST-01 alone.

Run after author_byte_cases.py. The cases are appended to the manifest, matched by title.
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
PKG = "loj/v1alpha4"
P = "conformance/v1alpha4"
LAW = "20990101-act-1"


def write(path, data):
    dest = ROOT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not isinstance(data, str):
        data = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    dest.write_bytes(data.encode())


ARTICLE = "# 第一条\n<!-- loj:paragraph number=1 -->\nこの法律は、架空の事項を定める。\n<!-- loj:end-paragraph -->\n"

# (title, files as (path, parent, text), supplements)
CASES = [
    ("条のない章", [("main.md", "main", "# 第一章　総則\n" + ARTICLE + "\n# 第二章　雑則\n")], []),
    ("本文のない附則", [("main.md", "main", ARTICLE), ("supplement.md", "supplement/original", "# 附　則\n")],
     [dict(key="original", title="制定附則")]),
]


def main():
    index = ROOT / P / "manifest.json"
    manifest = json.loads(index.read_text(encoding="utf-8"))
    ours = {title for title, *_ in CASES}
    manifest["cases"] = [c for c in manifest["cases"] if c["title"] not in ours]
    for n, (title, files, supplements) in enumerate(CASES, len(manifest["cases"]) + 1):
        ident = f"pkg-{n:03}"
        folder = f"{P}/invalid/{ident}"
        meta = dict(id=LAW, title="架空の法令", type="act", number="架空法律第一号", promulgatedAt="2099-01-01",
                    language="ja")
        law = dict(schemaVersion=PKG, law=meta, documents=[dict(path=p, parent=parent) for p, parent, _ in files])
        if supplements:
            law["supplements"] = supplements
        write(folder + "/law.yaml", law)
        for p, _, text in files:
            write(f"{folder}/{p}", text)
        path = f"{P}/expected/{ident}.json"
        write(path, dict(diagnostics=[{"rule": "AST-01", "class": "error", "schemaVersion": PKG}]))
        manifest["cases"].append(dict(id=ident, title=title, requirements=["AST-01"], check="L1", normative=True,
                                      input=dict(kind="package", path=folder + "/law.yaml"), expected=path,
                                      success=False))
    write(P + "/manifest.json", manifest)


if __name__ == "__main__":
    main()
