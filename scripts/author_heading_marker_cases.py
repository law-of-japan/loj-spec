"""Expand the hand-written heading marker cases (HEAD-05 of loj/v1alpha4). No parser or validator is used.

Run after author_display_length_cases.py. The cases are appended to the manifest, matched by title.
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


def article(label, text, marker=None):
    head = f"<!-- loj:heading {marker} -->\n" if marker else ""
    return f"{head}# {label}\n<!-- loj:paragraph number=1 -->\n{text}\n<!-- loj:end-paragraph -->\n"


def node(kind, ident, number, display, content, **fields):
    return dict(kind=kind, id=LAW + ident, number=number, display=display, content=content, **fields)


def art(number, label, text):
    para = node("Paragraph", f"/main/article/{number}/paragraph/1", "1", "", [{"text": text + "\n"}], numbering="explicit")
    return node("Article", f"/main/article/{number}", str(number), label, [para], status="active")


# The sections of a chapter, the middle one misprinted as in the 『法令全書』 print of the old Penal Code.
SECTIONS = [("第三節　甲ノ罪", "第一條", "甲ヲ罰ス"), ("節四節　家資分散ニ關スル罪", "第二條", "乙ヲ罰ス"),
            ("第五節　丙ノ罪", "第三條", "丙ヲ罰ス")]


def sections(marker="kind=section number=4", middle="節四節　家資分散ニ關スル罪", gap=""):
    out = "# 第二章　架空ノ罪\n"
    for n, (label, art_label, text) in enumerate(SECTIONS, 3):
        if n == 4:
            label = middle
            out += (f"<!-- loj:heading {marker} -->\n{gap}" if marker else "")
        out += f"## {label}\n" + article(art_label, text)
    return out


def sections_ast(meta, middle=None):
    labels = [middle if middle and n == 4 else label for n, (label, _, _) in zip(range(3, 6), SECTIONS)]
    secs = [node("Section", f"/main/chapter/2/section/{n}", str(n), shown, [art(i, art_label, text)])
            for i, (n, shown, (_, art_label, text)) in enumerate(zip(range(3, 6), labels, SECTIONS), 1)]
    chapter = node("Chapter", "/main/chapter/2", "2", "第二章　架空ノ罪", secs)
    return root(meta, [chapter])


ARTICLES = [("第百十九條", "甲ヲ罰ス", None), ("第百二十條", "乙ヲ罰ス", None),
            ("第百二十條", "丙ヲ罰ス", "kind=article number=121"), ("第百二十二條", "丁ヲ罰ス", None)]


def articles_ast(meta):
    return root(meta, [art(n, label, text) for n, (label, text, _) in zip((119, 120, 121, 122), ARTICLES)])


def root(meta, content):
    main = node("MainProvision", "/main", None, "", content)
    return dict(schemaVersion=PKG, law=meta, root=dict(kind="Law", id=LAW, number=None, display=meta["title"], content=[main]))


def package(folder, text):
    meta = dict(id=LAW, title="架空の法令", type="act", number="架空法律第一号", promulgatedAt="1880-07-17", language="ja")
    write(folder + "/law.yaml", dict(schemaVersion=PKG, law=meta, documents=[dict(path="main.md", parent="main")]))
    write(folder + "/main.md", text)
    return meta


CASES = [
    ("底本の誤植で形に当たらない節の見出し", sections(), sections_ast, None),
    ("底本の誤植で番号が重なる条の見出し", "".join(article(*a) for a in ARTICLES), articles_ast, None),
    ("形に当たらない見出しのheadingの欠落", sections(marker=None), None, "HEAD-01"),
    ("形と番号の合う見出しのheading", sections(middle="第四節　家資分散ニ關スル罪"), None, "HEAD-05"),
    ("headingと見出しの間の空行", sections(gap="\n"), None, ["HEAD-05", "HEAD-01"]),
    ("headingで与えた番号の重複", sections(marker="kind=section number=3"), None, "HEAD-02"),
    ("底本の誤植で種類の違う形の節の見出し", sections(middle="第四章\u3000家資分散ニ關スル罪"),
     lambda meta: sections_ast(meta, "第四章\u3000家資分散ニ關スル罪"), None),
    ("範囲のラベルの見出しのheading",
     article("第百十九條", "甲ヲ罰ス") + "<!-- loj:heading kind=article number=120 -->\n# 第百二十條及ヒ第百二十一條\n削除\n",
     None, "HEAD-05"),
    ("項の中のheading",
     "# 第一條\n<!-- loj:paragraph number=1 -->\n甲ヲ罰ス\n<!-- loj:heading kind=article number=2 -->\n# 弟二條\n"
     "<!-- loj:end-paragraph -->\n<!-- loj:paragraph number=1 -->\n乙ヲ罰ス\n<!-- loj:end-paragraph -->\n",
     None, ["HEAD-05", "DIR-02"]),
]


def main():
    index = ROOT / P / "manifest.json"
    manifest = json.loads(index.read_text(encoding="utf-8"))
    ours = {title for title, *_ in CASES}
    manifest["cases"] = [c for c in manifest["cases"] if c["title"] not in ours]
    for n, (title, text, tree, rule) in enumerate(CASES, len(manifest["cases"]) + 1):
        ident = f"pkg-{n:03}"
        ok = rule is None
        folder = P + ("/valid/" if ok else "/invalid/") + ident
        meta = package(folder, text)
        path = f"{P}/expected/{ident}.json"
        rules = rule if isinstance(rule, list) else [rule]
        write(path, dict(ast=tree(meta)) if ok else dict(diagnostics=[{"rule": r, "class": "error", "schemaVersion": PKG} for r in rules]))
        manifest["cases"].append(dict(id=ident, title=title, requirements=["HEAD-05", "AST-01"] if ok else rules,
                                      check="L1", normative=True, input=dict(kind="package", path=folder + "/law.yaml"),
                                      expected=path, success=ok))
    write(P + "/manifest.json", manifest)


if __name__ == "__main__":
    main()
