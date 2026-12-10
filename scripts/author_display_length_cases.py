"""Expand the hand-written display-length cases (DISP-01 of loj/v1alpha4). No parser or validator is used.

Run after author_clause_cases.py, which rewrites the manifest. The cases are appended to it, matched by title.
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
PKG = "loj/v1alpha4"
P = "conformance/v1alpha4"
LAW = "20990101-act-1"
LEAD = "凡法律ニ於テ罰ス可キ罪別テ三種ト爲ス"
ITEMS = [("一", "重罪"), ("二", "輕罪"), ("三", "違警罪")]


def write(path, data):
    dest = ROOT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not isinstance(data, str):
        data = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    dest.write_bytes(data.encode())


def item(number, text, length=None):
    attr = f" display-length={length}" if length else ""
    return f"<!-- loj:item number={number}{attr} -->\n{text}\n<!-- loj:end-item -->\n"


def body(items, paragraph="number=1"):
    return f"# 第一条\n<!-- loj:paragraph {paragraph} -->\n{LEAD}\n{items}<!-- loj:end-paragraph -->\n"


def package(folder, text):
    meta = dict(id=LAW, title="架空の法令", type="act", number="架空法律第一号", promulgatedAt="1940-01-01", language="ja")
    write(folder + "/law.yaml", dict(schemaVersion=PKG, law=meta, documents=[dict(path="main.md", parent="main")]))
    write(folder + "/main.md", text)
    return meta


def ast(meta):
    para_id = LAW + "/main/article/1/paragraph/1"
    items = [dict(kind="Item", id=f"{para_id}/item/{i}", number=str(i), display=d, content=[{"text": d + t + "\n"}])
             for i, (d, t) in enumerate(ITEMS, 1)]
    para = dict(kind="Paragraph", id=para_id, number="1", display="", content=[{"text": LEAD + "\n"}] + items,
                numbering="explicit")
    article = dict(kind="Article", id=LAW + "/main/article/1", number="1", display="第一条", content=[para], status="active")
    main = dict(kind="MainProvision", id=LAW + "/main", number=None, display="", content=[article])
    return dict(schemaVersion=PKG, law=meta, root=dict(kind="Law", id=LAW, number=None, display=meta["title"], content=[main]))


GOOD = "".join(item(i, d + t, 1) for i, (d, t) in enumerate(ITEMS, 1))
CASES = [
    ("表示番号と本文の間に区切りのない号", body(GOOD), None),
    ("区切りのない号のdisplay-lengthの欠落", body(item(1, "一重罪")), "DISP-01"),
    ("区切りの空白のある号のdisplay-length", body(item(1, "一　重罪", 1)), "DISP-01"),
    ("display-lengthの字数と番号の不一致", body(item(11, "十一人ノ住居ニ侵入シタル罪", 1)), "DISP-01"),
    ("表示番号だけの号の行", body(item(1, "一", 1)), "DISP-01"),
    ("字種に当たらない第1項の表示番号のdisplay-length", body(GOOD, "number=1 display-length=1"), "DISP-01"),
    ("numbering=implicitの項のdisplay-length",
     "# 第一条\n<!-- loj:paragraph number=1 numbering=implicit -->\n甲ヲ罰ス\n<!-- loj:end-paragraph -->\n"
     "<!-- loj:paragraph number=2 numbering=implicit display-length=1 -->\n乙ヲ罰ス\n<!-- loj:end-paragraph -->\n", "DISP-01"),
]


def main():
    index = ROOT / P / "manifest.json"
    manifest = json.loads(index.read_text(encoding="utf-8"))
    ours = {title for title, *_ in CASES}
    manifest["cases"] = [c for c in manifest["cases"] if c["title"] not in ours]
    start = len(manifest["cases"]) + 1
    for n, (title, text, rule) in enumerate(CASES, start):
        ident = f"pkg-{n:03}"
        ok = rule is None
        folder = P + ("/valid/" if ok else "/invalid/") + ident
        meta = package(folder, text)
        path = f"{P}/expected/{ident}.json"
        write(path, dict(ast=ast(meta)) if ok else dict(diagnostics=[{"rule": rule, "class": "error", "schemaVersion": PKG}]))
        manifest["cases"].append(dict(id=ident, title=title, requirements=["DISP-01", "AST-01"] if ok else [rule],
                                      check="L1", normative=True, input=dict(kind="package", path=folder + "/law.yaml"),
                                      expected=path, success=ok))
    write(P + "/manifest.json", manifest)


if __name__ == "__main__":
    main()
