"""Expand the hand-written ruby cases (RUBY-01, RUBY-02 of loj/v1alpha4) and the migration case of AST-03 (common/v1alpha3).

The inputs and the expected results are written here by hand; nothing is parsed or judged. Run the package cases after
author_omitted_structure_cases.py. Cases already in an index (matched by title) keep their IDs; new ones are appended.
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
PKG = "loj/v1alpha4"
P = "conformance/v1alpha4"
COMMON = "common/v1alpha3"
LAW = "20990101-act-1"
MIGRATION = "ルビのタグを持つ版をv1alpha4へ移す"


def write(path, data):
    dest = ROOT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not isinstance(data, str):
        data = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    dest.write_bytes(data.encode())


def ruby(base, reading):
    return f"<ruby>{base}<rt>{reading}</rt></ruby>"


def note(offset, base, text):
    return dict(offset=offset, base=base, text=text)


def paragraph(body, number=1, attrs=""):
    return f"<!-- loj:paragraph number={number}{attrs} -->\n{body}<!-- loj:end-paragraph -->\n"


def node(kind, ident, number, display, content, **fields):
    return dict(kind=kind, id=LAW + ident, number=number, display=display, content=content, **fields)


def law(appendix, name="別記"):
    meta = dict(id=LAW, title="架空雲旗法", type="act", number="架空法律第一号", promulgatedAt="2099-01-01", language="ja")
    manifest = dict(schemaVersion=PKG, law=meta, documents=[dict(path="main.md", parent="main")])
    if appendix:
        manifest["documents"].append(dict(path="flag.md", parent="appendix/flag"))
        manifest["appendices"] = [dict(key="flag", title=name)]
    return manifest


def tree(paragraphs, appendix=None):
    top = [node("MainProvision", "/main", None, "", [
        node("Article", "/main/article/1", "1", "第一条", paragraphs, status="active")])]
    if appendix:
        top.append(appendix)
    return dict(schemaVersion=PKG, law=law(appendix)["law"], root=node("Law", "", None, "架空雲旗法", top))


A = "/main/article/1/paragraph/"


def para(number, display, content, **fields):
    return node("Paragraph", A + str(number), str(number), display, content, numbering="explicit", **fields)


# Offsets are counted by hand in code points of the node's own text (RUBY-02).
POSITIVE = [
    ("項の二つのルビと、コードの中のルビの字列",
     # 雲0 の1 旗2 竿3 側4 に5 梯6 子7
     paragraph(f"雲の旗{ruby('竿', 'ざお')}側に{ruby('梯子', 'はしご')}を置く。\n")
     + paragraph(f"２　前項の旗竿は、`{ruby('竿', 'ざお')}`と書かない。\n", 2), None,
     tree([para(1, "", [{"text": "雲の旗竿側に梯子を置く。\n"}],
                rubies=[note(3, "竿", "ざお"), note(6, "梯子", "はしご")]),
           para(2, "２", [{"text": f"２　前項の旗竿は、`{ruby('竿', 'ざお')}`と書かない。\n"}])])),
    ("子の前後の本文のルビと、表示番号のルビ、参照の印の中のルビ",
     # The own text is 次の雲を除く。 LF 本条の旗竿を除く。 LF: 雲 is at 2, the second piece begins at 8, 竿 is at 12.
     paragraph(f"次の{ruby('雲', 'くも')}を除く。\n<!-- loj:item number=1 -->\n{ruby('一', 'ひと')}　{ruby('積雲', 'せきうん')}\n"
               f"<!-- loj:end-item -->\n[本条の旗{ruby('竿', 'ざお')}](lojref:main/article/1)を除く。\n"), None,
     tree([para(1, "", [{"text": "次の雲を除く。\n"},
                        node("Item", A + "1/item/1", "1", "一", [{"text": "一　積雲\n"}],
                             rubies=[note(0, "一", "ひと"), note(2, "積雲", "せきうん")]),
                        {"text": "本条の旗竿を除く。\n"}],
                rubies=[note(2, "雲", "くも"), note(12, "竿", "ざお")])])),
    ("表のセル、改正の指示と改正内容、不透明な附属資料のルビ",
     paragraph("次の表のとおりとする。\n<!-- loj:table number=1 -->\n<!-- loj:row key=a001 -->\n<!-- loj:cell -->\n"
               f"旗{ruby('竿', 'ざお')}\n<!-- loj:end-cell -->\n<!-- loj:end-row -->\n<!-- loj:end-table -->\n")
     + paragraph("２　架空雲法の一部を次のように改正する。\n<!-- loj:amendment number=1 -->\n"
                 f"「{ruby('竿', 'さお')}」を次のように改める。\n<!-- loj:amendment-content -->\n旗{ruby('竿', 'ざお')}\n"
                 "<!-- loj:end-amendment-content -->\n<!-- loj:end-amendment -->\n", 2),
     f"# 別記\n旗の寸法\n\n- {ruby('竿', 'さお')}の長さ\n",
     tree([para(1, "", [{"text": "次の表のとおりとする。\n"}, node("Table", A + "1/table/1", "1", "", [
         node("Row", A + "1/table/1/row/a001", None, "", [
             node("Cell", A + "1/table/1/row/a001/cell/1", "1", "", [{"text": "旗竿\n"}], rubies=[note(1, "竿", "ざお")])],
              key="a001")])]),
           para(2, "２", [{"text": "２　架空雲法の一部を次のように改正する。\n"}, node("Amendment", A + "2/amendment/1", "1", "", [
               {"text": "「竿」を次のように改める。\n"},
               node("AmendmentContent", A + "2/amendment/1/content", None, "", [{"text": "旗竿\n"}],
                    rubies=[note(1, "竿", "ざお")])], instruction="explicit", rubies=[note(1, "竿", "さお")])])],
          # 旗0 の1 寸2 法3 LF4 LF5 -6 SP7 竿8
          node("AppendedMaterial", "/appendix/flag", None, "別記", [{"text": "旗の寸法\n\n- 竿の長さ\n"}],
               rubies=[note(8, "竿", "さお")]))),
]


def article(body):
    return "# 第一条\n" + paragraph(body)


NEGATIVE = [
    ("属性のあるルビのタグ", article('旗<ruby lang="ja">竿<rt>ざお</rt></ruby>を置く。\n'), "RUBY-01"),
    ("大文字のルビのタグ", article("旗<RUBY>竿<RT>ざお</RT></RUBY>を置く。\n"), "RUBY-01"),
    ("rpのあるルビ", article("旗<ruby>竿<rp>（</rp><rt>ざお</rt><rp>）</rp></ruby>を置く。\n"), "RUBY-01"),
    ("入れ子のルビ", article("<ruby>旗<ruby>竿<rt>ざお</rt></ruby><rt>はたざお</rt></ruby>を置く。\n"), "RUBY-01"),
    ("一つのrubyの二組の親字とルビ", article("<ruby>旗<rt>はた</rt>竿<rt>ざお</rt></ruby>を置く。\n"), "RUBY-01"),
    ("空の親字のルビ", article("旗竿<ruby><rt>ざお</rt></ruby>を置く。\n"), "RUBY-01"),
    ("空のルビ", article("旗<ruby>竿<rt></rt></ruby>を置く。\n"), "RUBY-01"),
    ("行をまたぐルビ", article("旗<ruby>竿\n<rt>ざお</rt></ruby>を置く。\n"), "RUBY-01"),
    ("終了タグを省いたルビ", article("旗<ruby>竿<rt>ざお</ruby>を置く。\n"), "RUBY-01"),
    ("親字に強調のあるルビ", article("旗<ruby>**竿**<rt>ざお</rt></ruby>を置く。\n"), "RUBY-01"),
    ("HTMLブロックの中のルビのタグ", article(f"次のとおりとする。\n\n<div>\n旗{ruby('竿', 'ざお')}\n</div>\n\n"), "RUBY-01"),
    ("条の見出しのルビ", f"# 第一条（旗{ruby('竿', 'ざお')}）\n" + paragraph("旗竿を置く。\n"), "HEAD-01"),
    ("項の見出しのルビ", "# 第一条\n" + paragraph(f"（旗{ruby('竿', 'ざお')}）\n旗竿を置く。\n", 1, " caption=present"), "PARA-02"),
    # 別記 with the ruby しるし on 記, written both in the heading and in appendices[].title, so that the two agree.
    ("附属資料の見出しと表題のルビ", article("旗の寸法は、別記のとおりとする。\n"), "RUBY-01", f"別{ruby('記', 'しるし')}"),
    ("headingのマーカーを付けた見出しのルビ", f"<!-- loj:heading kind=article number=1 -->\n# 弟一条（旗{ruby('竿', 'ざお')}）\n"
     + paragraph("旗竿を置く。\n"), "RUBY-01"),
]


def package_cases():
    manifest = json.loads((ROOT / P / "manifest.json").read_text(encoding="utf-8"))
    cases = manifest["cases"]
    known = {case["title"]: i for i, case in enumerate(cases)}
    rows = [(title, "# 第一条\n" + body, flag, dict(ast=ast), ["RUBY-01", "RUBY-02", "AST-01"])
            for title, body, flag, ast in POSITIVE]
    rows += [(title, body, f"# {name[0]}\n旗の寸法\n" if name else None, dict(diagnostics=[{"rule": rule, "class": "error", "schemaVersion": PKG}]),
              [rule] if rule == "RUBY-01" else ["RUBY-01", rule]) for title, body, rule, *name in NEGATIVE]
    names = {title: name[0] for title, _, _, *name in NEGATIVE if name}
    for title, body, flag, expected, requirements in rows:
        at = known.get(title, len(cases))
        ident = f"pkg-{at + 1:03}"
        ok = "ast" in expected
        folder = P + ("/valid/" if ok else "/invalid/") + ident
        write(folder + "/law.yaml", law(flag, names.get(title, "別記")))
        write(folder + "/main.md", body)
        if flag:
            write(folder + "/flag.md", flag)
        path = f"{P}/expected/{ident}.json"
        write(path, expected)
        cases[at:at + 1] = [dict(id=ident, title=title, requirements=requirements, check="L1", normative=True,
                                 input=dict(kind="package", path=folder + "/law.yaml"), expected=path, success=ok)]
    write(P + "/manifest.json", manifest)


def migration_case():
    """AST-03: a v1alpha3 version with a ruby tag, which stays in its text, has no corresponding v1alpha4 AST."""
    from author_migration_cases import BODY, files
    from author_next_cases import build_bundle

    old, new = files(3), files(4)
    for data in (old, new):
        assert "自由" in data[BODY]
        data[BODY] = data[BODY].replace("自由", ruby("自由", "じゆう"), 1)
    base = "conformance/" + COMMON
    manifest = json.loads((ROOT / base / "manifest.json").read_text(encoding="utf-8"))
    cases = manifest["cases"]
    known = {case["title"]: i for i, case in enumerate(cases)}
    at = known.get(MIGRATION, len(cases))
    ident = cases[at]["id"] if at < len(cases) else f"common-{max(int(c['id'].split('-')[1]) for c in cases) + 1:03}"
    bundle = f"{base}/invalid/{ident}/repo.bundle"
    hashes = build_bundle(ROOT / bundle, [("移行前", "revisionAdd", False, old), ("版パッケージを移す", "migration", False, new)])
    path = f"{base}/expected/{ident}.json"
    write(path, dict(results=[dict(check="change", result="fail")],
                     diagnostics=[{"rule": "CHG-09", "schemaVersion": COMMON, "class": "error"}]))
    cases[at:at + 1] = [dict(id=ident, title=MIGRATION, requirements=["AST-03", "RUBY-01", "CHG-02", "CHG-09"], check="change",
                             normative=True, input=dict(kind="change", bundle=bundle, base=hashes[0], head=hashes[-1]),
                             expected=path, success=False)]
    write(base + "/manifest.json", manifest)


if __name__ == "__main__":
    package_cases()
    migration_case()
