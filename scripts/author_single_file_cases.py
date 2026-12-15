"""Expand the hand-written single file cases of MAN-03 (loj/v1alpha4). No parser or validator is used.

A main provision in paragraph form and a supplementary provision in the direct paragraph form are written in one
file (MAN-03, law-of-japan/loj-spec#367). Each case splits one of them into two files whose paragraphs are otherwise
valid: the numbers run on, the second file does not repeat the heading (HEAD-03), and no paragraph crosses the file
boundary. The violation is reported by MAN-03 alone; up to loj/v1alpha3 the main provision case was PARA-03.

Run after author_child_count_cases.py. The cases are appended to the manifest, matched by title.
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


def paragraph(number, text):
    return f"<!-- loj:paragraph number={number} -->\n{text}\n<!-- loj:end-paragraph -->\n"


ARTICLE = "# 第一条\n" + paragraph(1, "この法律は、架空の事項を定める。")
SUPPLEMENT = [dict(key="original", title="制定附則")]

# (title, files as (path, parent, text), supplements)
CASES = [
    ("二つのファイルに分けた項の形式の本則",
     [("one.md", "main", paragraph(1, "１　雲の名前は、政令で定める。")),
      ("two.md", "main", paragraph(2, "２　雲の名前は、新しい雲が見つかつた場合に限り改める。"))], []),
    ("二つのファイルに分けた直接の項の形式の附則",
     [("main.md", "main", ARTICLE),
      ("supplement-1.md", "supplement/original", "# 附　則\n" + paragraph(1, "１　この法律は、公布の日から施行する。")),
      ("supplement-2.md", "supplement/original", paragraph(2, "２　この法律の施行に関し必要な事項は、政令で定める。"))],
     SUPPLEMENT),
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
        write(path, dict(diagnostics=[{"rule": "MAN-03", "class": "error", "schemaVersion": PKG}]))
        manifest["cases"].append(dict(id=ident, title=title, requirements=["MAN-03"], check="L1", normative=True,
                                      input=dict(kind="package", path=folder + "/law.yaml"), expected=path,
                                      success=False))
    write(P + "/manifest.json", manifest)


if __name__ == "__main__":
    main()
