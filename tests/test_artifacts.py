"""Mutation/regression checks for the artifact auditor, not L1 conformance tests."""
import copy
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
import unittest
from unittest import mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import verify as v


class ArtifactAuditTests(unittest.TestCase):
    def setUp(self):
        self.path = v.ROOT / "conformance/v1alpha1/valid/T001/law.yaml"
        self.man = v.load_yaml(self.path.read_text(encoding="utf-8"))
        self.expected = v.read_json(v.ROOT / "conformance/v1alpha1/expected/T001.json")

    def test_split_appendix_expected_text_is_audited(self):
        path = v.ROOT / "conformance/v1alpha1/valid/T076/law.yaml"
        man = v.load_yaml(path.read_text(encoding="utf-8"))
        expected = v.read_json(v.ROOT / "conformance/v1alpha1/expected/T076.json")
        v.check_positive(path, man, expected)
        expected["ast"]["root"]["content"][1]["content"][0]["text"] = "本文。\n\n"
        with self.assertRaises(ValueError):
            v.check_positive(path, man, expected)

    def test_duplicate_yaml_keys_rejected(self):
        with self.assertRaises(ValueError):
            v.load_yaml("a: 1\na: 2\n")

    def test_yaml_extensions_rejected(self):
        for raw in ("a: &x 1\nb: *x\n", "a: !!str value\n", "a: 1\n---\nb: 2\n"):
            with self.subTest(raw=raw), self.assertRaises((ValueError, v.yaml.YAMLError)):
                v.load_yaml(raw)

    def test_yaml12_not_yaml11(self):
        self.assertEqual(v.load_yaml("a: yes\nb: on\nc: true\nd: 12\n"),
                         {"a": "yes", "b": "on", "c": True, "d": 12})

    def test_date_requires_quotes(self):
        with self.assertRaises(ValueError):
            v.load_yaml("a: 2099-01-01\n")

    def test_unsafe_paths(self):
        for name in ("../x.md", "/x.md", "C:/x.md", "x\\y.md", "./x.md", "CON.md", "dir./x.md", "x//y.md"):
            with self.subTest(path=name):
                self.assertFalse(v.path_ok(name))
        self.assertTrue(v.path_ok("provisions/chapter-1.md"))

    def test_input_bytes(self):
        for raw in (b"", b"\xef\xbb\xbftext", b"x\ry", b"x\x00y", b"\xff"):
            with self.subTest(raw=raw), self.assertRaises((ValueError, UnicodeError)):
                v.check_bytes(raw)
        self.assertEqual(v.check_bytes("雲\r\n".encode()), "雲\r\n")

    def test_duplicate_id_mutation(self):
        ast = copy.deepcopy(self.expected["ast"])
        main = ast["root"]["content"][0]
        main["content"].append(copy.deepcopy(main["content"][0]))
        with self.assertRaises(ValueError):
            v.check_tree(ast, self.man)

    def test_wrong_id_mutation(self):
        ast = copy.deepcopy(self.expected["ast"])
        ast["root"]["content"][0]["content"][0]["id"] += "-2"
        with self.assertRaises(ValueError):
            v.check_tree(ast, self.man)

    def test_wrong_parent_mutation(self):
        ast = copy.deepcopy(self.expected["ast"])
        article = ast["root"]["content"][0]["content"][0]
        article["content"][0]["kind"] = "Item"
        article["content"][0]["id"] = article["id"] + "/item/1"
        with self.assertRaises(ValueError):
            v.check_tree(ast, self.man)

    def test_expected_text_mutation(self):
        expected = copy.deepcopy(self.expected)
        expected["ast"]["root"]["content"][0]["content"][0]["content"][0]["content"][0]["text"] = "変更された本文。\n"
        with self.assertRaises(ValueError):
            v.check_positive(self.path, self.man, expected)

    def test_fixed_position_mutation(self):
        expected = v.read_json(v.ROOT / "conformance/v1alpha1/expected/T018.json")
        expected["positions"][0]["start"] += 1
        with self.assertRaises(ValueError):
            v.check_positive(self.path, self.man, expected)

    def test_source_mutation(self):
        build = v.ROOT / ".build"
        build.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=build) as folder:
            path = Path(folder) / "law.yaml"
            path.write_text(self.path.read_text(encoding="utf-8"), encoding="utf-8")
            (path.parent / "main.md").write_text("# 第一条\n本文だけ。\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                v.check_positive(path, self.man, self.expected)

    def test_heading_number_mutation(self):
        ast = copy.deepcopy(self.expected["ast"])
        ast["root"]["content"][0]["content"][0]["display"] = "第二条"
        with self.assertRaises(ValueError):
            v.check_tree(ast, self.man)

    def test_number_forms(self):
        self.assertEqual(v.normalized_display("十二の二の三", "Article"), "12-2-3")
        self.assertEqual(v.normalized_display("千十", "Article"), "1010")
        self.assertEqual(v.normalized_display("１２", "Paragraph"), "12")
        for value in ("一十", "一二", "０１", "１2", "10000", "零", "壱"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                v.normalized_display(value, "Article")

    def test_non_decimal_subitem_display(self):
        for value in ("イ", "一", "１", "(1)"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                v.normalized_display(value, "Subitem")

    def test_v1alpha2_subitem_display(self):
        for value, number in (("イ", "1"), ("ノ", "26"), ("ス", "47"), ("（１）", "1"), ("（12）", "12"), ("1の2", "1-2")):
            with self.subTest(value=value):
                self.assertEqual(v.normalized_display(value, "Subitem", v2=True), number)
        for value in ("い", "ｲ", "(1)", "（０１）", "（1２）", "イの二", "（ｉ）", "一"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                v.normalized_display(value, "Subitem", v2=True)
        with self.assertRaises(ValueError):
            v.normalized_display("イ", "Item", v2=True)

    def test_v1alpha2_subitem_display_kind(self):
        for value, kind in (("イ", "iroha"), ("（１）", "parenFullwidth"), ("（1）", "parenAscii"), ("1", None), ("(1)", None)):
            with self.subTest(value=value):
                self.assertEqual(v.subitem_display_kind(value), kind)

    def test_v1alpha2_sibling_subitem_kinds(self):
        path = v.ROOT / "conformance/v1alpha2/valid/pkg-130/law.yaml"
        man = v.load_yaml(path.read_bytes())
        ast = v.read_json(v.ROOT / "conformance/v1alpha2/expected/pkg-130.json")["ast"]
        v.check_tree(ast, man, v2=True)
        level2 = ast["root"]["content"][0]["content"][0]["content"][0]["content"][1]["content"][2]["content"][1]
        level2["display"], level2["content"][0]["text"] = "イ", "イ　小さな積雲\n"
        with self.assertRaises(ValueError):
            v.check_tree(ast, man, v2=True)

    def test_v1alpha2_amendment_shapes(self):
        # AMEND-01/02 in the positive-fixture audit: pkg-193 passes; breaking its tree must not.
        path = v.ROOT / "conformance/v1alpha2/valid/pkg-193/law.yaml"
        man = v.load_yaml(path.read_bytes())
        source = v.read_json(v.ROOT / "conformance/v1alpha2/expected/pkg-193.json")["ast"]
        v.check_tree(source, man, v2=True)

        def first_paragraph(ast):
            return ast["root"]["content"][0]["content"][0]["content"][0]

        def mixed_group(ast):
            amendment = first_paragraph(ast)["content"][1]
            content = amendment["content"][1]
            item = first_paragraph(ast)["content"][2]["content"][1]["content"][0]
            item = json.loads(json.dumps(item).replace(item["id"].rsplit("/item/", 1)[0], content["id"]))
            content["content"].append(item)

        def text_after_content(ast):
            first_paragraph(ast)["content"][1]["content"].append({"text": "同条第二項を削る。\n"})

        def amendment_in_content(ast):
            amendment = first_paragraph(ast)["content"][1]
            quoted = amendment["content"][1]["content"][0]
            nested = json.loads(json.dumps(first_paragraph(ast)["content"][4]).replace(
                first_paragraph(ast)["id"], quoted["id"]))
            quoted["content"].append(nested)

        def content_id(ast):
            first_paragraph(ast)["content"][1]["content"][1]["id"] += "s"

        for breaker, message in ((mixed_group, "Amendment content group"), (text_after_content, "Amendment shape"),
                                 (amendment_in_content, "Amendment shape"), (content_id, "Amendment content ID")):
            ast = json.loads(json.dumps(source))
            breaker(ast)
            with self.subTest(breaker=breaker.__name__), self.assertRaisesRegex(ValueError, message):
                v.check_tree(ast, man, v2=True)

    def test_v1alpha2_list_shapes(self):
        # LIST-01/02 in the positive-fixture audit: pkg-208 passes; breaking its tree must not.
        path = v.ROOT / "conformance/v1alpha2/valid/pkg-208/law.yaml"
        man = v.load_yaml(path.read_bytes())
        source = v.read_json(v.ROOT / "conformance/v1alpha2/expected/pkg-208.json")["ast"]
        v.check_tree(source, man, v2=True)

        def paragraph(ast, article):
            return ast["root"]["content"][0]["content"][article]["content"][0]

        def gap(ast):
            third = paragraph(ast, 0)["content"][3]
            third["number"], third["id"] = "4", third["id"][:-1] + "4"

        def display(ast):
            paragraph(ast, 2)["content"][1]["display"] = "一"

        def mixed(ast):
            item = paragraph(ast, 1)["content"][2]
            paragraph(ast, 1)["content"].append(json.loads(json.dumps(item["content"][1]).replace(item["id"], paragraph(ast, 1)["id"])))

        def child(ast):
            first = paragraph(ast, 0)["content"][1]
            first["content"].append(dict(paragraph(ast, 0)["content"][2], id=first["id"] + "/list/1", number="1"))

        for breaker, message in ((gap, "List order/display"), (display, "List order/display"),
                                 (mixed, "Items/subitems mixed with lists"), (child, "Text-only container")):
            ast = json.loads(json.dumps(source))
            breaker(ast)
            with self.subTest(breaker=breaker.__name__), self.assertRaisesRegex(ValueError, message):
                v.check_tree(ast, man, v2=True)

    def test_v1alpha2_implicit_amendment_shapes(self):
        # AMEND-01 instruction=implicit in the positive-fixture audit: pkg-217 passes; breaking its tree must not.
        path = v.ROOT / "conformance/v1alpha2/valid/pkg-217/law.yaml"
        man = v.load_yaml(path.read_bytes())
        source = v.read_json(v.ROOT / "conformance/v1alpha2/expected/pkg-217.json")["ast"]
        v.check_tree(source, man, v2=True)

        def paragraph(ast):
            return ast["root"]["content"][0]["content"][0]["content"][0]

        def with_text(ast):
            paragraph(ast)["content"][2]["content"].insert(0, {"text": "第七條を次のように改める。\n"})

        def adjacent(ast):
            del paragraph(ast)["content"][3]

        def missing(ast):
            del paragraph(ast)["content"][2]["instruction"]

        def unknown(ast):
            paragraph(ast)["content"][1]["instruction"] = "absent"

        for breaker, message in ((with_text, "Amendment shape"), (adjacent, "Adjacent implicit amendments"),
                                 (missing, "Empty body"), (unknown, "Amendment shape")):
            ast = json.loads(json.dumps(source))
            breaker(ast)
            with self.subTest(breaker=breaker.__name__), self.assertRaisesRegex(ValueError, message):
                v.check_tree(ast, man, v2=True)

    def test_v1alpha2_range_deleted_articles(self):
        # HEAD-02/HEAD-04 range labels in the positive-fixture audit: pkg-226 passes; breaking its tree must not.
        path = v.ROOT / "conformance/v1alpha2/valid/pkg-226/law.yaml"
        man = v.load_yaml(path.read_bytes())
        source = v.read_json(v.ROOT / "conformance/v1alpha2/expected/pkg-226.json")["ast"]
        v.check_tree(source, man, v2=True)

        def articles(ast):
            return ast["root"]["content"][0]["content"]

        def renumber(node, number):
            node["id"] = node["id"].rsplit("/", 1)[0] + "/" + number
            node["number"] = number

        def reversed_order(ast):
            articles(ast)[1]["display"] = "第四条から第二条まで"
            renumber(articles(ast)[1], "4:2")

        def active(ast):
            first, target = articles(ast)[0], articles(ast)[1]
            target["status"] = "active"
            target["content"] = json.loads(json.dumps(first["content"]).replace(first["id"], target["id"]))

        def overlap(ast):
            articles(ast)[2]["display"] = "第四条及び第五条"
            renumber(articles(ast)[2], "4:5")

        def no_made(ast):
            articles(ast)[1]["display"] = "第二条から第四条"

        def mismatch(ast):
            renumber(articles(ast)[1], "2:3")

        for breaker, message in ((reversed_order, "Range start must precede"), (active, "Range label on an active"),
                                 (overlap, "Overlapping article numbers"), (no_made, "Invalid range label"),
                                 (mismatch, "Range number mismatch")):
            ast = json.loads(json.dumps(source))
            breaker(ast)
            with self.subTest(breaker=breaker.__name__), self.assertRaisesRegex(ValueError, message):
                v.check_tree(ast, man, v2=True)
        for label in ("第二条及び第三条及び第四条", "第二条、第三条", "第二条の及び第三条"):
            with self.subTest(label=label), self.assertRaisesRegex(ValueError, "Invalid range label"):
                v.article_range(label, "2:3")
        self.assertLess(v.number_key("12"), v.number_key("12-2"))
        self.assertLess(v.number_key("12-2-1"), v.number_key("13"))

    def test_v1alpha2_caption_parentheses(self):
        for value in ("（定義）", "（雲（白雲を除く。）の保管）", "（a(b)）"):
            with self.subTest(value=value):
                self.assertTrue(v.caption_balanced(value))
        for value in ("（）", "（雲（白雲の保管）", "（定義）（略）", "（定義））", "（定義"):
            with self.subTest(value=value):
                self.assertFalse(v.caption_balanced(value))

    def test_v1alpha2_paragraph_caption(self):
        path = v.ROOT / "conformance/v1alpha2/valid/pkg-155/law.yaml"
        man = v.load_yaml(path.read_bytes())
        ast = v.read_json(v.ROOT / "conformance/v1alpha2/expected/pkg-155.json")["ast"]
        v.check_tree(ast, man, v2=True)
        first = ast["root"]["content"][1]["content"][0]
        for caption in ("（経過措置）", "（施行期日", "施行期日"):
            with self.subTest(caption=caption):
                changed = copy.deepcopy(ast)
                changed["root"]["content"][1]["content"][0]["caption"] = caption
                with self.assertRaises(ValueError):
                    v.check_tree(changed, man, v2=True)
        changed = copy.deepcopy(ast)
        # A caption line with no body line after it (PARA-02).
        changed["root"]["content"][1]["content"][0]["content"][0]["text"] = first["caption"] + "\n"
        with self.assertRaises(ValueError):
            v.check_tree(changed, man, v2=True)

    def test_v1alpha2_paragraph_caption_schema(self):
        validator = v.all_schemas()["v1alpha2/ast.schema.json"]
        ast = v.read_json(v.ROOT / "conformance/v1alpha2/expected/pkg-156.json")["ast"]
        validator.validate(ast)
        for on_item, value in ((False, "（保管の義務）\n"), (False, "（保管の\r\n義務）"), (True, "（白雲）")):
            with self.subTest(on_item=on_item, value=value):
                changed = copy.deepcopy(ast)
                paragraph = changed["root"]["content"][0]["content"][0]["content"][0]
                (paragraph["content"][1] if on_item else paragraph)["caption"] = value
                self.assertFalse(validator.is_valid(changed))

    def test_manifest_metadata_mutation(self):
        ast = copy.deepcopy(self.expected["ast"])
        ast["law"]["title"] = "別法令"
        with self.assertRaises(ValueError):
            v.check_tree(ast, self.man)


class ArchiveAuditTests(unittest.TestCase):
    """docs/archive must stay distinguishable from the normative spec/."""

    FILES = {
        "spec/a.md": "# A\n\n## VIEW-01 定義\n\n本文。\n",
        "docs/archive/old.md": "# 古い案\n\n状態: 経緯の記録。規範ではない。\n\n#### 案VIEW-01 定義\n",
        "docs/design-decisions/001.md": "# DDR-001 見出し\n",
        "README.md": "# R\n", "CONTRIBUTING.md": "# C\n", "CHANGELOG.md": "# L\n",
        "AGENTS.md": "# G\n",
    }

    def run_check(self, changes):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name, text in {**self.FILES, **changes}.items():
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_text(text, encoding="utf-8")
            saved = v.ROOT, v.ARCHIVE
            v.ROOT, v.ARCHIVE = root.resolve(), (root / "docs/archive").resolve()
            try:
                return v.check_archive()
            finally:
                v.ROOT, v.ARCHIVE = saved

    def test_valid_layout_passes(self):
        self.assertEqual(self.run_check({}), 1)

    def test_rejections(self):
        cases = {
            "missing status": {"docs/archive/old.md": "# 古い案\n\n本文。\n"},
            "spec links archive": {"spec/a.md": "# A\n\n[案](../docs/archive/old.md)\n"},
            "bare ID heading in archive": {"docs/archive/old.md": "# 古い案\n\n状態: 記録。\n\n#### VIEW-01 定義\n"},
            "ID heading in docs": {"docs/guide.md": "# ガイド\n\n### HIST-01 履歴\n"},
        }
        for label, change in cases.items():
            with self.subTest(label), self.assertRaises(ValueError):
                self.run_check(change)


class CodePointNotationTests(unittest.TestCase):
    """A character written next to its code point must be that code point (DDR-021: silent normalization)."""

    COMPAT, UNIFIED = chr(0xFA19), chr(0x795E)

    def test_matching_notations_pass(self):
        texts = [
            f"例: {self.COMPAT} U+FA19。",
            f"{self.COMPAT}（U+FA19）／{self.UNIFIED}（U+795E）",
            "〓（U+3013）を置く。",
            "全角空白（U+3000）を置く。",  # 白 ends the word 空白, not a character example
            "互換漢字（U+F900〜U+FAFF、U+2F800〜U+2FA1F）",
            "私用領域の文字、U+FFFD、画像",
            "例: 〜（U+FF5E）、＋（U+002B）",  # punctuation (〜 is Pd) and math symbols (Sm) are never checked
        ]
        for text in texts:
            with self.subTest(text):
                self.assertEqual(v.codepoint_mismatches(text), [])

    def test_mismatches_reported(self):
        cases = {
            f"例: {self.UNIFIED} U+FA19。": [(1, "U+795E", "FA19")],
            f"一行目\n{self.UNIFIED}（U+FA19）／{self.UNIFIED}（U+795E）": [(2, "U+795E", "FA19")],
            "髙（U+9AD8）": [(1, "U+9AD9", "9AD8")],
            "例: 〓（U+3012）": [(1, "U+3013", "3012")],  # other symbols (So) are checked
        }
        for text, wanted in cases.items():
            with self.subTest(text):
                self.assertEqual(v.codepoint_mismatches(text), wanted)

    def run_check(self, files):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name, text in {**{n: "# T\n" for n in v.ROOT_DOCS}, **files}.items():
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_text(text, encoding="utf-8")
            saved = v.ROOT, v.ARCHIVE
            v.ROOT, v.ARCHIVE = root.resolve(), (root / "docs/archive").resolve()
            try:
                return v.check_codepoints()
            finally:
                v.ROOT, v.ARCHIVE = saved

    def test_check_scope(self):
        bad = f"{self.UNIFIED} U+FA19\n"
        # ROOT_DOCS and spec/a/01.md are checked; docs/archive/old.md is skipped.
        self.assertEqual(self.run_check({"spec/a/01.md": f"{self.COMPAT} U+FA19\n", "docs/archive/old.md": bad}),
                         len(v.ROOT_DOCS) + 1)
        for name in ("spec/a/01.md", "docs/guide.md", "CHANGELOG.md"):
            with self.subTest(name), self.assertRaises(ValueError):
                self.run_check({name: bad})

    def test_repository_notations(self):
        self.assertGreater(v.check_codepoints(), 0)


class VersionStateTests(unittest.TestCase):
    """The state tables in spec/README.md are the source of truth for draft/published/frozen."""

    README = ("# 入口\n\n## 規範とするもの\n\n| ディレクトリ | 対象 | 状態 |\n|---|---|---|\n"
              "| [common/v1alpha1](common/v1alpha1/01.md) | 共通 | 草案 |\n"
              "| [v1alpha2](v1alpha2/01.md) | 版パッケージ | 公開 |\n\n- 注記。\n\n"
              "## 凍結した版\n\n| 版 | 状態 | 後継 |\n|---|---|---|\n"
              "| [v1alpha1](v1alpha1/01.md)（`loj/v1alpha1`） | 凍結。内容を変えない | `loj/v1alpha2` |\n")
    FOLDERS = ("common/v1alpha1", "v1alpha2", "v1alpha1")

    def run_check(self, readme=None, folders=None):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in self.FOLDERS if folders is None else folders:
                (root / "spec" / name).mkdir(parents=True)
                (root / "spec" / name / "01.md").write_text("# 本文\n", encoding="utf-8")
            (root / "spec/README.md").write_text(readme or self.README, encoding="utf-8")
            saved = v.ROOT
            v.ROOT = root.resolve()
            try:
                return v.check_states()
            finally:
                v.ROOT = saved

    def test_valid_tables_pass(self):
        self.assertEqual(self.run_check(), {"common/v1alpha1": "草案", "v1alpha2": "公開", "v1alpha1": "凍結"})

    def test_repository_states(self):
        states = v.check_states()
        self.assertEqual(states["v1alpha1"], "凍結")
        self.assertTrue(set(states.values()) <= {"草案", "公開", "凍結"})

    def test_rejections(self):
        cases = {
            "unknown state": {"readme": self.README.replace("| 草案 |", "| 未公開 |")},
            "frozen in active table": {"readme": self.README.replace("| 草案 |", "| 凍結 |")},
            "draft in frozen table": {"readme": self.README.replace("| 凍結。内容を変えない |", "| 草案 |")},
            "missing state column": {"readme": self.README.replace(" | 状態 |\n|---|---|---|\n| [common", " |\n|---|---|\n| [common")
                                     .replace(" | 草案 |", " |").replace(" | 公開 |", " |")},
            "listed twice": {"readme": self.README.replace("[v1alpha2](v1alpha2/01.md) | 版パッケージ | 公開",
                                                           "[v1alpha1](v1alpha1/01.md) | 版パッケージ | 公開"),
                             "folders": ("common/v1alpha1", "v1alpha1")},
            "row shorter than header": {"readme": self.README.replace("| [v1alpha2](v1alpha2/01.md) | 版パッケージ | 公開 |",
                                                                      "| [v1alpha2](v1alpha2/01.md) | 公開 |")},
            "missing section": {"readme": self.README.replace("## 凍結した版", "## 古い版")},
            "section without table": {"readme": self.README.split("## 凍結した版")[0] + "## 凍結した版\n\nなし。\n",
                                      "folders": ("common/v1alpha1", "v1alpha2")},
            "directory not listed": {"folders": self.FOLDERS + ("loj-history/v1alpha1",)},
            "listed directory missing": {"folders": ("common/v1alpha1", "v1alpha1")},
        }
        for label, change in cases.items():
            with self.subTest(label), self.assertRaises(ValueError):
                self.run_check(**change)


class ReportTargetTests(unittest.TestCase):
    """VAL-03 (common/v1alpha3): a change check report records its head, base and legacy boundary in target."""

    def test_change_target(self):
        validator = v.all_schemas()["common/v1alpha3/report.schema.json"]
        target = {"repository": "law", "commit": "b" * 40, "base": "a" * 40, "legacyBoundary": "c" * 40}
        report = {"target": target, "results": [{"check": "change", "result": "pass"}], "diagnostics": []}
        validator.validate(report)
        for key in ("base", "legacyBoundary"):
            with self.subTest(key), self.assertRaises(Exception):
                validator.validate({**report, "target": {**target, key: ""}})
        with self.assertRaises(Exception):
            validator.validate({**report, "target": {**target, "head": "b" * 40}})


class LineVersionTests(unittest.TestCase):
    """VAL-04 (common/v1alpha3): the version of a file that breaks CORE-03 is read from its schemaVersion lines."""

    def test_values(self):
        line = b"schemaVersion: loj/v1alpha4\n"
        for raw, version in [(line, "loj/v1alpha4"), (b"\xef\xbb\xbf" + line, "loj/v1alpha4"),
                             (line + line, "loj/v1alpha4"),
                             (line + b"schemaVersion: 'loj/v1alpha4'\n", "loj/v1alpha4"),
                             (line + b"schemaVersion: loj/v1alpha3\n", None),
                             (line + b"schemaVersion: loj/v1alpha4\xff\n", None),
                             (line + b"schemaVersion: loj/v1alpha4\x00\n", None),
                             (b"schemaVersion: loj/v1alpha4 # x\n", "loj/v1alpha4 # x"),
                             (b'{"schemaVersion": "loj/v1alpha4"}\n', None), (b"", None)]:
            with self.subTest(raw):
                self.assertEqual(v.line_version(raw), version)


class SuiteGroupTests(unittest.TestCase):
    """spec/README.md lists, for every conformance suite, the groups its expected results assume."""

    def run_check(self, text):
        readme = (v.ROOT / "spec/README.md").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "spec").mkdir()
            (root / "spec/README.md").write_text(text(readme), encoding="utf-8")
            saved = v.ROOT
            v.ROOT = root.resolve()
            try:
                return v.check_suite_groups()
            finally:
                v.ROOT = saved

    def test_repository_table(self):
        groups = v.check_suite_groups()
        self.assertEqual(set(groups), set(v.SUITES))
        self.assertEqual(groups["loj-history/v1alpha1"], [1, 4])
        self.assertEqual(groups["loj-rebuild/v1alpha2"], [3, 5, 11, 13])
        self.assertEqual(groups["loj-registry/v1alpha2"], [1, 4])

    def test_rejections(self):
        cases = {
            "group without the suite's version": lambda t: t.replace("| loj-history/v1alpha1 | 1・4 |",
                                                                      "| loj-history/v1alpha1 | 1・4・13 |"),
            "common column": lambda t: t.replace("| common/v1alpha1 | 1・4 |", "| common/v1alpha1 | 1・3 |"),
            "rebuild table": lambda t: t.replace("| loj-rebuild/v1alpha1 | 1・4 |",
                                                 "| loj-rebuild/v1alpha1 | 1・3 |"),
            "registry table": lambda t: t.replace("| v1alpha1 | `loj-registry/v1alpha1`、`loj-registry/v1alpha2`、",
                                                  "| v1alpha1 | `loj-registry/v1alpha1`、"),
            "registry common version": lambda t: t.replace("| v1alpha2 | `loj-registry/v1alpha1`、",
                                                           "| v1alpha9 | `loj-registry/v1alpha1`、"),
            "registry cell": lambda t: t.replace("| v1alpha2 | `loj-registry/v1alpha1`、",
                                                 "| v1alpha2 | `loj-registry/v1alpha1`・"),
            "unknown group": lambda t: t.replace("| loj-glyphs/v1alpha3 | 13 |", "| loj-glyphs/v1alpha3 | 12 |"),
            "missing suite": lambda t: t.replace("| loj-glyphs/v1alpha3 | 13 |\n", ""),
            "repeated suite": lambda t: t.replace("| loj-glyphs/v1alpha3 | 13 |", "| loj-collation/v1alpha1 | 13 |"),
            "bad cell": lambda t: t.replace("| loj-glyphs/v1alpha3 | 13 |", "| loj-glyphs/v1alpha3 | 13、11 |"),
        }
        for name, edit in cases.items():
            readme = (v.ROOT / "spec/README.md").read_text(encoding="utf-8")
            self.assertNotEqual(edit(readme), readme, name)
            with self.subTest(name), self.assertRaises(ValueError):
                self.run_check(edit)


class OwnResultTests(unittest.TestCase):
    """CONF-01: the expected result lists the case's own check (and category) once."""

    CASE = {"check": "L4", "category": "relationConsistency"}

    @staticmethod
    def result(category, value="pass"):
        return {"check": "L4", "category": category, "result": value}

    def test_own_result_with_others_passes(self):
        expected = {"results": [self.result("relationResolution"), self.result("relationConsistency")]}
        self.assertTrue(v.own_result_listed(self.CASE, expected))

    def test_missing_or_duplicated_own_result_rejected(self):
        for results in ([], [self.result("relationResolution")],
                        [self.result("relationConsistency"), self.result("relationConsistency", "fail")]):
            with self.subTest(results=results):
                self.assertFalse(v.own_result_listed(self.CASE, {"results": results}))

    def test_checks_match_index_schema(self):
        schema = json.loads((v.ROOT / "schemas/common/v1alpha1/conformance.schema.json").read_text(encoding="utf-8"))
        checks = set()

        def walk(node):
            if isinstance(node, dict):
                enum = node.get("properties", {}).get("check", {}).get("enum")
                if enum:
                    checks.update(enum)
                for value in node.values():
                    walk(value)
            elif isinstance(node, list):
                for value in node:
                    walk(value)

        walk(schema)
        self.assertEqual(checks, set(v.OWN_RESULT_CHECKS) | {"L0", "L1", "L2", "reference"})

    def test_every_listed_check_requires_its_result(self):
        for check in v.OWN_RESULT_CHECKS:
            with self.subTest(check=check):
                case = {"check": check}
                self.assertFalse(v.own_result_listed(case, {"results": []}))
                self.assertTrue(v.own_result_listed(case, {"results": [{"check": check, "result": "pass"}]}))

    def test_category_must_match_absence(self):
        case = {"check": "change"}
        stray = {"check": "change", "category": "historyStructure", "result": "pass"}
        self.assertFalse(v.own_result_listed(case, {"results": [stray]}))

    def test_package_and_reference_cases_exempt(self):
        for check in ("L0", "L1", "L2", "reference"):
            with self.subTest(check=check):
                self.assertTrue(v.own_result_listed({"check": check}, {}))


class CompatibilityIdeographTests(unittest.TestCase):
    """GLYPH-11 lists the code points in the compatibility blocks that have no canonical decomposition.

    VAL-08 fixes Unicode 15.1, but this test reads the running Python's unicodedata (14.0 on 3.10,
    17.0 on 3.15). No character was added to or changed in these blocks after Unicode 6.1, so any of
    those versions gives the same answer; the version actually used is in the failure message.
    """

    def test_listed_characters_match_unicode_data(self):
        blocks = list(range(0xF900, 0xFB00)) + list(range(0x2F800, 0x2FA20))
        expected = {c for c in blocks
                    if unicodedata.name(chr(c), None) and not unicodedata.decomposition(chr(c))}
        text = (v.ROOT / "spec/loj-glyphs/v1alpha1/01-glyphs.md").read_text(encoding="utf-8")
        sentence = text[text.index("12字は、"):].split("である。")[0]
        listed = {int(h, 16) for h in re.findall(r"U\+([0-9A-F]{4,6})", sentence)}
        self.assertEqual(len(listed), 12)
        self.assertEqual(listed, expected, "unicodedata " + unicodedata.unidata_version)


class RestatementTests(unittest.TestCase):
    """DDR-022: a requirement word next to another requirement's ID is reported as a warning."""

    TEXTS = {
        "a.md": "# A\n\n## AAA-01 正\n\n- 項は表示番号を置いてはならない（MUST NOT）。\n\n"
                "## AAA-02 要約\n\n- 項は表示番号を置かない（[AAA-01](a.md)）。\n"
                "- 項は表示番号を置いてはならない（MUST NOT。AAA-01）。\n"
                "- 別の規則がある（MAY）。番号はAAA-01による。\n"
                "- 自身の番号AAA-02を引く（MUST）。未知のZZZ-09を引く（MUST）。\n\n"
                "## 要件の外\n\n- AAA-01を引く（MUST）。\n",
    }

    def test_restatement_reported(self):
        found = v.restated_requirement_words(self.TEXTS)
        self.assertEqual(found, [("a.md", 10, "AAA-02", ["AAA-01"])])

    def test_parenthesized_period_stays_in_sentence(self):
        text = {"b.md": "## BBB-01 x\n\nx\n\n## BBB-02 y\n\n- 写さない（MUST NOT。BBB-01）。次の文。\n"}
        self.assertEqual(v.restated_requirement_words(text), [("b.md", 7, "BBB-02", ["BBB-01"])])

    def test_sentence_split_by_parenthesis_depth(self):
        self.assertEqual(v.sentences("甲（乙。丙）。丁。"), ["甲（乙。丙）。", "丁。"])
        # An unpaired ） does not join the following sentences.
        self.assertEqual(v.sentences("甲）。乙（MUST）。丙"), ["甲）。", "乙（MUST）。", "丙"])

    def test_requirement_word_boundary(self):
        self.assertTrue(v.REQUIREMENT_WORD.search("要求の語（MUST等）"))
        self.assertFalse(v.REQUIREMENT_WORD.search("MUSTARD、MAYBE、XMAY"))

    def test_addressee_table_ids(self):
        text = ("## 要件の名宛人と確かめ方\n\n| 要件 | 対象 |\n|---|---|\n"
                "| CHAR-02〜CHAR-04 | 全体 |\n| VAL-01、VAL-06 | 定義 |\n| REB-01〜08 | x |\n\n## 次\n\n| CORE-09 | y |\n")
        expected = {"CHAR-02", "CHAR-03", "CHAR-04", "VAL-01", "VAL-06"} | {"REB-%02d" % n for n in range(1, 9)}
        self.assertEqual(v.addressee_table_ids(text), expected)
        with self.assertRaises(ValueError):
            v.addressee_table_ids("## 別の節\n")

    def test_addressee_mismatch_rejected(self):
        v.compare_addressees({"AAA-01"}, {"AAA-01"})
        with self.assertRaisesRegex(ValueError, "missing AAA-02; unknown $"):
            v.compare_addressees({"AAA-01"}, {"AAA-01", "AAA-02"})
        with self.assertRaisesRegex(ValueError, "missing ; unknown ZZZ-01"):
            v.compare_addressees({"AAA-01", "ZZZ-01"}, {"AAA-01"})

    def test_expand_ids(self):
        self.assertEqual(v.expand_ids("CONF-01・02、VAL-01、REB-01（一部）・REB-02〜04、CHAR-02〜CHAR-03"),
                         {"CONF-01", "CONF-02", "VAL-01", "REB-01", "REB-02", "REB-03", "REB-04", "CHAR-02", "CHAR-03"})

    def test_uncovered_table_ids(self):
        text = ("## 次期仕様\n\n### ケースのない要件\n\n次の要件。\n\n| 要件 | 理由 |\n|---|---|\n"
                "| CORE-01〜03、CONF-01・02 | x |\n| CHG-01の一部（y） | z |\n\n| VAL-09 | 後の表 |\n\n### 次\n\n| TIME-01 | w |\n")
        self.assertEqual(v.uncovered_table_ids(text),
                         {"CORE-01", "CORE-02", "CORE-03", "CONF-01", "CONF-02", "CHG-01"})
        with self.assertRaises(ValueError):
            v.uncovered_table_ids("### ケースのない要件\n\nなし。\n")

    def test_uncovered_requirement_rejected(self):
        v.compare_uncovered(["AAA-01"], {"AAA-01", "AAA-02"}, {"AAA-01", "AAA-02"})
        with self.assertRaisesRegex(ValueError, "without a reason in docs/coverage.md.*: AAA-03$"):
            v.compare_uncovered(["AAA-01", "AAA-03"], {"AAA-01"}, {"AAA-01", "AAA-03"})
        with self.assertRaisesRegex(ValueError, "names unknown requirement IDs: ZZZ-01$"):
            v.compare_uncovered([], {"ZZZ-01"}, {"AAA-01"})

    def test_case_table_ranges(self):
        text = ("## 次期仕様（loj/v1alpha2と新しい4種類）\n\n| ディレクトリ | ケース | 内容 |\n|---|---|---|\n"
                "| [a](../conformance/a/manifest.json) | a-001〜012 | x |\n\n### 次の表\n\n| 要件 | 理由 |\n|---|---|\n| X | y |\n")
        self.assertEqual(v.case_table_ranges(text), {"conformance/a/manifest.json": ("a-001", "a-012")})
        with self.assertRaises(ValueError):
            v.case_table_ranges(text.replace("a-001〜012", "a-001〜a-012"))
        with self.assertRaises(ValueError):
            v.case_table_ranges(text.replace("](../conformance/a/manifest.json)", "]"))

    def test_case_range_mismatch_rejected(self):
        v.compare_case_ranges({"m": ("a-001", "a-002")}, {"m": ("a-001", "a-002")})
        with self.assertRaisesRegex(ValueError, "range of m is a-001〜a-002, the manifest has a-001〜a-003"):
            v.compare_case_ranges({"m": ("a-001", "a-002")}, {"m": ("a-001", "a-003")})
        with self.assertRaisesRegex(ValueError, "missing n; unknown $"):
            v.compare_case_ranges({"m": ("a-001", "a-002")}, {"m": ("a-001", "a-002"), "n": ("b-001", "b-001")})

    def test_repository_case_table(self):
        self.assertEqual(v.check_case_ranges(), len(v.SUITES))

    def test_repository_addressee_table(self):
        self.assertGreater(v.check_addressees(), 100)

    def test_conditional_prohibitions_read(self):
        schema = {"properties": {"a/b": {"allOf": [
            {"if": {"properties": {"s": {"const": "x"}}},
             "then": {"required": ["p"], "not": {"anyOf": [{"required": ["q"]}, {"required": ["r"]}]}},
             "else": {"allOf": [{"not": {"required": ["p"]}}, {"properties": {"t": False, "u": {"not": {}}}}]}},
            {"if": {"required": ["s"]}, "then": {"required": ["p"]}}]}}}
        self.assertEqual(v.conditional_prohibitions(schema), {
            "/properties/a~1b/allOf/0/then": {"q", "r"}, "/properties/a~1b/allOf/0/else": {"p", "t", "u"}})
        for negated in ({"required": ["p", "q"]}, {"properties": {"p": {"const": 1}}}, {"anyOf": [{"type": "string"}]}):
            with self.subTest(negated=negated), self.assertRaises(ValueError):
                v.conditional_prohibitions({"if": {}, "then": {"not": negated}})

    TABLE = ("## 条件の外で禁止するフィールド\n\n| schema | 位置 | 条件 | 禁止するフィールド | 本文の要件 | 本文になし |\n"
             "|---|---|---|---|---|---|\n"
             "| `s.json` | `/a/then` | x | `p`、`q` | AAA-01 | `q` |\n"
             "| `s.json` | `/a/else` | y | `r` | — | `r` |\n"
             "| `s.json` | `/b/then` | z | `t` | AAA-02 | — |\n")

    def test_prohibition_table_matched(self):
        rows = v.prohibition_rows(self.TABLE)
        schemas = {("s.json", "/a/then"): {"p", "q"}, ("s.json", "/a/else"): {"r"}, ("s.json", "/b/then"): {"t"}}
        sections = {"AAA-01": "## AAA-01 x\n\n- `p`を持ってはならない。\n", "AAA-02": "## AAA-02 y\n"}
        cited = {"s.json": sections}
        self.assertEqual(v.compare_prohibitions(rows, schemas, cited), [
            ("s.json", "/a/else", "r", "no text"), ("s.json", "/a/then", "q", "no text"),
            ("s.json", "/b/then", "t", "not named in AAA-02")])
        with self.assertRaisesRegex(ValueError, "/b/then u / listed t"):
            v.compare_prohibitions(rows, {**schemas, ("s.json", "/b/then"): {"u"}}, cited)
        with self.assertRaisesRegex(ValueError, "/c/then x / listed $"):
            v.compare_prohibitions(rows, {**schemas, ("s.json", "/c/then"): {"x"}}, cited)
        with self.assertRaisesRegex(ValueError, "unknown requirement: AAA-02"):
            v.compare_prohibitions(rows, schemas, {"s.json": {"AAA-01": sections["AAA-01"]}})

    def test_prohibition_table_rows_rejected(self):
        for old, new in (("| AAA-01 | `q` |", "| — | `q` |"), ("| AAA-01 | `q` |", "| AAA-01 | `z` |"),
                         ("`/b/then`", "`/a/then`")):
            with self.subTest(new=new), self.assertRaises(ValueError):
                v.prohibition_rows(self.TABLE.replace(old, new))

    def test_requirement_sections(self):
        sections = v.requirement_sections(["# 題\n\n## AAA-01 x\n\n本文\n\n## AAA-02 y\n\n二\n# 次\n\n三\n"])
        self.assertEqual(sections, {"AAA-01": "## AAA-01 x\n\n本文\n\n", "AAA-02": "## AAA-02 y\n\n二\n"})
        with self.assertRaisesRegex(ValueError, "AAA-01"):
            v.requirement_sections(["## AAA-01 x\n", "## AAA-01 y\n"])

    def test_copied_restatements_reported_once(self):
        texts = {"spec/k/v1/a.md": "## AAA-01 x\n\n- MUST BBB-01\n", "spec/k/v2/a.md": "## AAA-01 x\n\n- MUST BBB-01\n",
                 "spec/m/v1/a.md": "## AAA-01 x\n\n- MUST BBB-01\n", "spec/k/v3/a.md": "## AAA-01 x\n\n- MUST BBB-01 changed\n"}
        found = [("spec/k/v1/a.md", 3, "AAA-01", ["BBB-01"]), ("spec/k/v2/a.md", 3, "AAA-01", ["BBB-01"]),
                 ("spec/m/v1/a.md", 3, "AAA-01", ["BBB-01"]), ("spec/k/v3/a.md", 3, "AAA-01", ["BBB-01"])]
        self.assertEqual(v.drop_copied_restatements(found, texts),
                         [found[0], found[2], found[3]])
        # A file directly under spec/ (spec/README.md) has the empty kind and does not fail.
        top = {"spec/README.md": "## AAA-01 x\n\n- MUST BBB-01\n"}
        self.assertEqual(v.drop_copied_restatements([("spec/README.md", 3, "AAA-01", ["BBB-01"])], top),
                         [("spec/README.md", 3, "AAA-01", ["BBB-01"])])

    def test_schema_sections_keep_versions_apart(self):
        by_dir = {"k/v1": {"AAA-01": "old", "AAA-02": "old two"}, "k/v2": {"AAA-01": "new", "AAA-03": "new three"},
                  "c/v1": {"BBB-01": "common"}}
        self.assertEqual(v.schema_sections(by_dir, "k/v2/s.json"),
                         {"AAA-01": "new", "AAA-03": "new three", "BBB-01": "common"})
        self.assertEqual(v.schema_sections(by_dir, "k/v1/s.json")["AAA-01"], "old")
        # A shared ID is never taken from another directory.
        self.assertNotIn("AAA-01", v.schema_sections(by_dir, "c/v1/s.json"))

    def test_repository_prohibition_table(self):
        count, warnings = v.check_prohibitions()
        self.assertGreater(count, 20)
        self.assertTrue(all(len(warning) == 4 for warning in warnings))

    def test_repository_check_runs(self):
        for name, number, own, cited in v.check_restatements():
            self.assertNotIn(own, cited)
            self.assertFalse(name.startswith("spec/v1alpha1/"), name)


class SchemaMarkTests(unittest.TestCase):
    """CONF-01 (management info; see CONTRIBUTING): rejectedBy: schema matches whether an input YAML file breaks its schema."""

    @classmethod
    def setUpClass(cls):
        cls.validators = v.all_schemas()
        cls.good = v.ROOT / "conformance/loj-history/v1alpha1/valid/hist-001/repo"
        cls.bad = v.ROOT / "conformance/loj-history/v1alpha1/invalid/hist-005/repo"

    def test_marked_case_needs_schema_failure(self):
        marked = {"rejectedBy": "schema"}
        self.assertGreater(v.check_schema_mark("x", marked, [self.bad], self.validators), 0)
        with self.assertRaisesRegex(ValueError, "marked rejectedBy: schema"):
            v.check_schema_mark("x", marked, [self.good], self.validators)

    def test_unmarked_case_must_fit_schema(self):
        self.assertGreater(v.check_schema_mark("x", {}, [self.good], self.validators), 0)
        with self.assertRaisesRegex(ValueError, "without rejectedBy: schema"):
            v.check_schema_mark("x", {}, [self.bad], self.validators)

    def test_unknown_schema_version_counts_as_failure(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            (base / "good.yaml").write_bytes((self.good / "history.yaml").read_bytes())
            (base / "bare.yaml").write_bytes(b"record: x\n")
            count, failures = v.schema_failures(base, self.validators)
            self.assertEqual(count, 2)
            self.assertEqual([path.name for path, _ in failures], ["bare.yaml"])
            self.assertIn("unknown schemaVersion", failures[0][1])
            self.assertGreater(v.check_schema_mark("x", {"rejectedBy": "schema"}, [base], self.validators), 0)

    def test_index_schema_limits_mark(self):
        index = v.read_json(v.ROOT / "conformance/loj-history/v1alpha1/manifest.json")
        validator = self.validators["common/v1alpha1/conformance.schema.json"]
        validator.validate(index)
        positive = copy.deepcopy(index)
        positive["cases"][0]["rejectedBy"] = "schema"
        self.assertFalse(validator.is_valid(positive))
        package = copy.deepcopy(index)
        case = next(c for c in package["cases"] if c.get("rejectedBy"))
        case["input"] = {"kind": "package", "path": "x/law.yaml"}
        self.assertFalse(validator.is_valid(package))


class DiagnosticLocationTests(unittest.TestCase):
    """CONF-01/SRC-01: the shape of expected diagnostic locations (not which line a rule points at)."""

    def setUp(self):
        self.path = v.ROOT / "conformance/v1alpha2/invalid/pkg-146/law.yaml"
        self.man = v.load_yaml(self.path.read_text(encoding="utf-8"))

    def at(self, start, end, path="main.md", rule=None):
        return v.location_problem(self.path, self.man, {"path": path, "start": start, "end": end}, rule)

    def test_whole_line_with_crlf_passes(self):
        self.assertIsNone(self.at(139, 160))
        self.assertIsNone(self.at(0, 13))

    def test_manifest_location_rejected(self):
        # SRC-01 does not fix the location of Manifest violations, so CONF-01 lists none in law.yaml.
        self.assertIn("no fixed location", self.at(0, self.path.stat().st_size, "law.yaml"))
        self.assertIn("no fixed location", self.at(0, 2, "law.yaml"))

    def test_partial_or_multiple_lines_rejected(self):
        for start, end, reason in [(139, 159, "boundaries"), (139, 158, "boundaries"), (140, 160, "boundaries"),
                                   (106, 160, "more than one line"), (160, 160, "out of range"), (0, 999, "out of range")]:
            with self.subTest(start=start, end=end):
                self.assertIn(reason, self.at(start, end))

    def test_whole_file_passes(self):
        # SRC-01: a blank follow-up file is located by the whole file, which may span lines (law-of-japan/loj-spec#81).
        raw = (self.path.parent / "main.md").read_bytes()
        size, first = len(raw), raw.index(b"\n") + 1
        self.assertIsNone(self.at(0, size, rule="MAN-03"))
        self.assertIn("more than one line", self.at(0, size, rule="DIR-02"))  # only MAN-03 is located by a whole file
        self.assertIsNotNone(self.at(0, size - 1, rule="MAN-03"))  # not the whole file, and not one line
        self.assertIn("more than one line", self.at(first, size, rule="MAN-03"))

    def test_unknown_path_rejected(self):
        self.assertIn("unknown path", self.at(0, 13, "other.md"))

    def test_expected_schema_requires_full_location(self):
        validator = v.all_schemas()["common/v1alpha1/expected.schema.json"]
        diagnostic = {"rule": "DISP-01", "schemaVersion": "loj/v1alpha2", "class": "error",
                      "location": {"path": "main.md", "start": 139, "end": 160}}
        self.assertTrue(validator.is_valid({"diagnostics": [diagnostic]}))
        for drop in ("path", "start", "end"):
            broken = copy.deepcopy(diagnostic)
            del broken["location"][drop]
            with self.subTest(drop=drop):
                self.assertFalse(validator.is_valid({"diagnostics": [broken]}))
        extra = copy.deepcopy(diagnostic)
        extra["location"]["line"] = 6
        self.assertFalse(validator.is_valid({"diagnostics": [extra]}))


class DerivationTests(unittest.TestCase):
    """CONF-01 (management info; see CONTRIBUTING): a copied input listed in derivedFrom is its source with the listed edits, byte for byte."""

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        base = Path(self.folder.name)
        self.source, self.copy = base / "source", base / "copy"
        for folder, body in ((self.source, b"a: 1\r\nb: 2\r\n"), (self.copy, b"a: 1\r\nb: 3\r\n")):
            (folder / "sub").mkdir(parents=True)
            (folder / "sub/data.yaml").write_bytes(body)
            (folder / "same.md").write_bytes("雲\n".encode("utf-8"))
        self.entry = {"path": self.copy.as_posix(), "from": self.source.as_posix(),
                      "edits": [{"file": "sub/data.yaml", "old": "b: 2", "new": "b: 3"}]}

    def tearDown(self):
        self.folder.cleanup()

    def test_matching_copy_passes(self):
        self.assertIsNone(v.derivation_problem(self.entry))
        (self.copy / "new.yaml").write_bytes(b"c: 4\n")
        entry = dict(self.entry, edits=self.entry["edits"] + [{"file": "new.yaml", "content": "c: 4\n"}])
        self.assertIsNone(v.derivation_problem(entry))

    def test_changed_source_rejected(self):
        # The source was edited after the copy was made, and the copy was not made again.
        (self.source / "same.md").write_bytes("雲。\n".encode("utf-8"))
        self.assertIn("content differs", v.derivation_problem(self.entry))

    def test_unlisted_change_or_file_rejected(self):
        self.assertIn("content differs", v.derivation_problem(dict(self.entry, edits=[])))
        (self.copy / "extra.yaml").write_bytes(b"x: 1\n")
        self.assertIn("file set differs", v.derivation_problem(self.entry))

    def test_missing_old_text_rejected(self):
        for file, old in (("sub/data.yaml", "b: 9"), ("none.yaml", "b: 2")):
            entry = dict(self.entry, edits=[{"file": file, "old": old, "new": "b: 3"}])
            with self.subTest(file=file):
                self.assertIn("old text not found", v.derivation_problem(entry))

    def test_line_endings_compared_as_bytes(self):
        (self.copy / "sub/data.yaml").write_bytes(b"a: 1\nb: 3\n")
        self.assertIn("content differs", v.derivation_problem(self.entry))

    def test_file_source(self):
        source, target = (self.source / "same.md").as_posix(), (self.copy / "same.md").as_posix()
        self.assertIsNone(v.derivation_problem({"path": target, "from": source, "edits": []}))
        edits = [{"file": "", "old": "雲", "new": "雨"}]
        self.assertIn("edits on a file", v.derivation_problem({"path": target, "from": source, "edits": edits}))
        self.assertIn("missing source", v.derivation_problem({"path": target, "from": "none.md", "edits": []}))

    def test_path_must_be_own_input(self):
        index = v.read_json(v.ROOT / "conformance/loj-glyphs/v1alpha1/manifest.json")
        case = copy.deepcopy(next(c for c in index["cases"] if c["id"] == "glyph-002"))
        self.assertEqual(v.check_derivations("glyph-002", case), 1)
        # The shared positive is an input of other cases too, not a copy owned by this case.
        case["derivedFrom"][0]["path"] = "conformance/loj-history/v1alpha1/valid/hist-001/repo"
        with self.assertRaisesRegex(ValueError, "not an own input"):
            v.check_derivations("glyph-002", case)

    def test_expected_path_shape_required(self):
        index = v.read_json(v.ROOT / "conformance/loj-glyphs/v1alpha1/manifest.json")
        case = copy.deepcopy(next(c for c in index["cases"] if c["id"] == "glyph-002"))
        case["expected"] = "conformance/loj-glyphs/v1alpha1/results/glyph-002.json"
        with self.assertRaisesRegex(ValueError, "expected path"):
            v.check_derivations("glyph-002", case)

    def test_symbolic_link_rejected(self):
        try:
            (self.copy / "link.md").symlink_to(self.copy / "same.md")
        except (OSError, NotImplementedError):
            self.skipTest("symbolic links are not available")
        with self.assertRaisesRegex(ValueError, "symbolic link"):
            v.derivation_problem(self.entry)

    def test_duplicate_or_broken_entry_rejected(self):
        index = v.read_json(v.ROOT / "conformance/loj-glyphs/v1alpha1/manifest.json")
        case = copy.deepcopy(next(c for c in index["cases"] if c["id"] == "glyph-002"))
        twice = copy.deepcopy(case)
        twice["derivedFrom"].append(copy.deepcopy(case["derivedFrom"][0]))
        with self.assertRaisesRegex(ValueError, "not an own input"):
            v.check_derivations("glyph-002", twice)
        case["derivedFrom"][0]["edits"] = []
        with self.assertRaisesRegex(ValueError, "content differs"):
            v.check_derivations("glyph-002", case)

    def test_dot_segments_rejected(self):
        for key, value in (("from", "conformance/../../x"), ("path", "./copy"), ("file", "../x.yaml")):
            entry = copy.deepcopy(self.entry)
            if key == "file":
                entry["edits"][0]["file"] = value
            else:
                entry[key] = value
            with self.subTest(key=key):
                self.assertIn(". or .. segment", v.derivation_problem(entry))
        validator = v.all_schemas()["common/v1alpha1/conformance.schema.json"]
        index = v.read_json(v.ROOT / "conformance/loj-glyphs/v1alpha1/manifest.json")
        self.assertTrue(validator.is_valid(index))
        case = next(c for c in index["cases"] if "derivedFrom" in c)
        for value in ("../x", "a/../x", "a/./x", ".", "a/.."):
            case["derivedFrom"][0]["from"] = value
            with self.subTest(value=value):
                self.assertFalse(validator.is_valid(index))
        case["derivedFrom"][0]["from"] = "a/.hidden/x..y"
        self.assertTrue(validator.is_valid(index))

    def test_repository_copies_match(self):
        count = 0
        for folder, _ in v.SUITES.values():
            index = v.read_json(v.ROOT / "conformance" / folder / "manifest.json")
            count += sum(v.check_derivations(case["id"], case) for case in index["cases"])
        self.assertGreater(count, 0)


class NextSuiteAuditTests(unittest.TestCase):
    """audit_suite detects a broken index or expected result of each next-spec suite (law-of-japan/loj-spec#8).

    Each mutation changes one place of the checked-in data in memory: the index or one expected result is
    replaced while audit_suite reads it, so the files on disk stay as they are."""

    @classmethod
    def setUpClass(cls):
        cls.validators = v.all_schemas()
        cls.rules = v.next_rules()
        cls.indexes = {name: v.read_json(v.ROOT / "conformance" / folder / "manifest.json")
                       for name, (folder, _) in v.SUITES.items()}

    def audit(self, name, index=None, expected=None):
        """Run audit_suite with the index, and the expected results by their path, replaced."""
        folder = v.SUITES[name][0]
        overrides = {(v.ROOT / "conformance" / folder / "manifest.json").resolve(): index}
        overrides.update({(v.ROOT / path).resolve(): value for path, value in (expected or {}).items()})
        original = v.read_json

        def read(path):
            value = overrides.get(Path(path).resolve())
            return copy.deepcopy(value) if value is not None else original(path)
        with mock.patch.object(v, "read_json", read):
            return v.audit_suite(name, self.validators, self.rules)

    def case(self, name, success):
        case = next((c for c in self.indexes[name]["cases"] if c["success"] == success), None)
        self.assertIsNotNone(case, "%s has no %s case" % (name, "positive" if success else "negative"))
        return case

    def assert_rejected(self, pattern, name, index=None, expected=None):
        with self.assertRaisesRegex(ValueError, pattern):
            self.audit(name, index, expected)

    def test_node_references_name_the_revision_of_a_repository_input_only(self):
        for name, kind in (("common/v1alpha3", "repository"), ("loj/v1alpha4", "package")):
            with self.subTest(kind=kind):
                path = next(c["expected"] for c in self.indexes[name]["cases"] if c["input"]["kind"] == kind
                            and "nodeReferences" in v.read_json(v.ROOT / c["expected"]))
                expected = v.read_json(v.ROOT / path)
                if kind == "repository":
                    del expected["nodeReferences"][0]["revision"]
                else:
                    expected["nodeReferences"][0]["revision"] = "d5g8j3m6"
                self.assert_rejected("nodeReferences revision presence", name, expected={path: expected})

    def test_a_diagnostic_names_a_revision_only_where_val_04_allows_it(self):
        for name, kind, rule in (("common/v1alpha3", "repository", "HIST-01"), ("loj/v1alpha4", "package", None)):
            with self.subTest(kind=kind):
                path, expected = next(
                    (c["expected"], e) for c in self.indexes[name]["cases"]
                    if c["input"]["kind"] == kind and c["check"] == "L0" and not c["success"]
                    for e in [v.read_json(v.ROOT / c["expected"])] if rule in (None, e["diagnostics"][0]["rule"]))
                expected["diagnostics"][0]["revision"] = "d5g8j3m6"
                self.assert_rejected("diagnostic revision presence", name, expected={path: expected})

    def test_every_suite_passes_with_its_files(self):
        self.assertEqual(set(self.indexes), {"loj-glyphs/v1alpha3", "loj-collation/v1alpha1", "loj/v1alpha4", "common/v1alpha3", "loj/v1alpha3", "loj/v1alpha2", "common/v1alpha1", "loj-history/v1alpha1",
                                             "loj-glyphs/v1alpha1", "loj-glyphs/v1alpha2", "loj-registry/v1alpha1", "loj-registry/v1alpha2", "loj-registry/v1alpha3",
                                             "loj-rebuild/v1alpha1", "loj-rebuild/v1alpha2"})
        for name, index in self.indexes.items():
            with self.subTest(suite=name):
                count, covered, stats = self.audit(name)
                folder = v.ROOT / "conformance" / v.SUITES[name][0]
                self.assertEqual(count, len(index["cases"]))
                self.assertEqual(count, stats["positive"] + stats["negative"])
                self.assertEqual(count, len(list((folder / "expected").glob("*.json"))))
                self.assertGreater(stats["positive"], 0)
                self.assertGreater(stats["negative"], 0)
                self.assertTrue(covered <= self.rules)
                for case in index["cases"]:
                    self.assertTrue((v.ROOT / case["expected"]).is_file(), case["id"])
                    for path in v.input_files(case):
                        self.assertTrue(path.exists(), case["id"])

    def test_suite_name_must_match_folder(self):
        # The index pattern admits suites that do not exist (loj-rebuild/v9); audit_suite pins the suite
        # name to its folder, so an index naming another suite fails.
        for name, index in self.indexes.items():
            broken = copy.deepcopy(index)
            broken["suite"] = "loj-rebuild/v9"
            with self.subTest(suite=name):
                self.assert_rejected("Suite mismatch", name, broken)

    def test_orphan_expected_file(self):
        for name, index in self.indexes.items():
            broken = copy.deepcopy(index)
            del broken["cases"][-1]
            with self.subTest(suite=name):
                self.assert_rejected("orphan expected file", name, broken)

    def test_missing_input(self):
        for name, index in self.indexes.items():
            broken = copy.deepcopy(index)
            case = broken["cases"][0]
            key = next((k for k in ("path", "registry", "bundle") if k in case["input"]), None)
            self.assertIsNotNone(key, "%s: no input path key in %s" % (case["id"], case["input"]))
            case["input"][key] += "-missing"
            with self.subTest(suite=name):
                self.assert_rejected("missing input", name, broken)

    def test_unknown_requirement(self):
        for name, index in self.indexes.items():
            broken = copy.deepcopy(index)
            broken["cases"][0]["requirements"].append("ZZZ-99")
            with self.subTest(suite=name):
                self.assert_rejected("unknown requirement", name, broken)

    def test_unknown_diagnostic_rule(self):
        for name in self.indexes:
            case = self.case(name, False)
            expected = v.read_json(v.ROOT / case["expected"])
            expected["diagnostics"][0].pop("difference", None)  # only allowed on SRCM-01 errors
            expected["diagnostics"][0]["rule"] = "ZZZ-99"
            with self.subTest(suite=name):
                self.assert_rejected("unknown diagnostic rule", name, expected={case["expected"]: expected})

    def test_positive_expecting_failure(self):
        for name in self.indexes:
            case = self.case(name, True)
            expected = v.read_json(v.ROOT / case["expected"])
            error = {"rule": case["requirements"][0], "schemaVersion": name, "class": "error"}
            with_error = dict(expected, diagnostics=expected.get("diagnostics", []) + [error])
            with self.subTest(suite=name, change="error diagnostic"):
                self.assert_rejected("positive case expects failure", name, expected={case["expected"]: with_error})
            if expected.get("results"):
                failed = copy.deepcopy(expected)
                failed["results"][0]["result"] = "fail"
                with self.subTest(suite=name, change="failed result"):
                    self.assert_rejected("positive case expects failure", name, expected={case["expected"]: failed})

    def test_negative_without_error(self):
        for name in self.indexes:
            case = self.case(name, False)
            expected = v.read_json(v.ROOT / case["expected"])
            for diagnostic in expected["diagnostics"]:
                diagnostic.pop("difference", None)  # keep the mutation schema-valid
                diagnostic["class"] = "warning"
            with self.subTest(suite=name):
                self.assert_rejected("needs an error diagnostic", name, expected={case["expected"]: expected})

    def test_duplicate_case_id(self):
        for name, index in self.indexes.items():
            broken = copy.deepcopy(index)
            broken["cases"][1]["id"] = broken["cases"][0]["id"]
            with self.subTest(suite=name):
                self.assert_rejected("duplicate case ID", name, broken)

    def test_case_in_wrong_group(self):
        for name, index in self.indexes.items():
            broken = copy.deepcopy(index)
            # A negative read as a positive: its input sits in invalid/. The schema mark and the copy record would
            # fail first, so the case is taken without the mark and its copy record is dropped. A case that also
            # reads a shared positive input (common-002) has an input in valid/, so one with only its own input is taken.
            case = next((c for c in broken["cases"] if not c["success"] and "rejectedBy" not in c
                         and all("/invalid/" in path.as_posix() for path in v.input_files(c))), None)
            self.assertIsNotNone(case, name + ": no negative reads only its own input outside rejectedBy")
            case["success"] = True
            case.pop("derivedFrom", None)
            with self.subTest(suite=name):
                self.assert_rejected("case directory mismatch", name, broken)

    def test_negative_with_shared_positive_in_wrong_group(self):
        """common-002 reads the shared valid/hist-003 and its own invalid/common-002/hist-004 (law-of-japan/loj-spec#78)."""
        broken = copy.deepcopy(self.indexes["common/v1alpha1"])
        case = next(c for c in broken["cases"] if c["id"] == "common-002")
        self.assertTrue(any("/valid/" in p.as_posix() for p in v.input_files(case)))
        case["success"] = True
        case.pop("derivedFrom", None)
        self.assert_rejected("case directory mismatch$", "common/v1alpha1", broken)

    def test_shared_input_from_another_negative(self):
        """A case may not read the input of another negative as a shared input."""
        broken = copy.deepcopy(self.indexes["common/v1alpha1"])
        case = next(c for c in broken["cases"] if c["id"] == "common-003")
        case["input"]["repositories"] = ["conformance/common/v1alpha1/invalid/common-002/hist-004"]
        self.assert_rejected("shared input", "common/v1alpha1", broken)

    def test_shared_only_case_read_as_negative(self):
        """A case that reads only shared positive inputs (common-003) cannot be a negative."""
        broken = copy.deepcopy(self.indexes["common/v1alpha1"])
        case = next(c for c in broken["cases"] if c["id"] == "common-003")
        case["success"] = False
        self.assert_rejected("negative without its own input", "common/v1alpha1", broken)


class V1alpha2AuthoringTests(unittest.TestCase):
    """author_v1alpha2_cases.py defines every case from pkg-107 on, as checked in (#180).

    CI does not run the authoring script. Importing it builds the files in memory and writes nothing, so this
    catches a case added or changed by hand without the script, which a later run of the script would overwrite.
    """

    @classmethod
    def setUpClass(cls):
        import author_v1alpha2_cases as a
        cls.a = a
        cls.index = v.read_json(a.DST / "manifest.json")

    def test_index_matches_script(self):
        self.assertEqual(self.a.index_cases(self.index), self.index["cases"])

    def test_files_match_script(self):
        for path, data in self.a.FILES.items():
            with self.subTest(path=path.relative_to(v.ROOT).as_posix()):
                self.assertTrue(path.is_file())
                self.assertEqual(path.read_bytes(), data)

    def test_case_folders_have_no_other_files(self):
        written = set(self.a.FILES)
        for folder in self.a.FOLDERS:
            for path in folder.rglob("*"):
                if path.is_file():
                    with self.subTest(path=path.relative_to(v.ROOT).as_posix()):
                        self.assertIn(path, written)

    def test_no_expected_result_outside_script(self):
        defined = {c["id"] for c in self.a.CASES}
        for path in (self.a.DST / "expected").glob("pkg-*.json"):
            if int(path.stem[4:]) >= self.a.FIRST:
                with self.subTest(case=path.stem):
                    self.assertIn(path.stem, defined)

    def test_no_input_folder_outside_script(self):
        defined = set(self.a.FOLDERS)
        for group in ("valid", "invalid"):
            for path in (self.a.DST / group).glob("pkg-*"):
                if int(path.name[4:]) >= self.a.FIRST:
                    with self.subTest(folder=path.relative_to(v.ROOT).as_posix()):
                        self.assertIn(path, defined)


class L2AuthoringTests(unittest.TestCase):
    """author_l2_cases.py defines every loj/v1alpha3 case from pkg-008 on, as checked in (law-of-japan/loj-spec#216)."""

    @classmethod
    def setUpClass(cls):
        import author_l2_cases as a
        cls.a = a

    def test_index_matches_script(self):
        self.assertEqual((self.a.DST / "manifest.json").read_text(encoding="utf-8"), self.a.index())

    def test_files_match_script(self):
        for path, data in self.a.FILES.items():
            with self.subTest(path=path.relative_to(v.ROOT).as_posix()):
                self.assertTrue(path.is_file())
                self.assertEqual(path.read_bytes(), data)

    def test_no_case_outside_script(self):
        defined = {c["id"] for c in self.a.CASES}
        folders = set(self.a.FOLDERS)
        for path in (self.a.DST / "expected").glob("pkg-*.json"):
            if int(path.stem[4:]) >= self.a.FIRST:
                with self.subTest(case=path.stem):
                    self.assertIn(path.stem, defined)
        for group in ("valid", "invalid"):
            for path in (self.a.DST / group).glob("pkg-*"):
                if int(path.name[4:]) >= self.a.FIRST:
                    with self.subTest(folder=path.relative_to(v.ROOT).as_posix()):
                        self.assertIn(path, folders)
                        for file in path.rglob("*"):
                            if file.is_file():
                                self.assertIn(file, self.a.FILES)


class CollationFixtureTests(unittest.TestCase):
    def test_offline_bytes(self):
        import hashlib
        import author_collation_cases as a

        root = v.ROOT / a.C
        mismatches = []
        for path in root.rglob("*.bin"):
            if hashlib.sha256(path.read_bytes()).hexdigest() != path.stem:
                mismatches.append(path.parents[2].name)
        self.assertEqual(mismatches, ["coll-011"])
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(a, "ROOT", Path(tmp)), \
                mock.patch("author_clause_cases.ROOT", Path(tmp)):
            # common-066 is written into the common/v1alpha3 index, which other scripts also write (#400).
            index = Path(tmp) / a.COMMON_INDEX
            index.parent.mkdir(parents=True)
            index.write_bytes((v.ROOT / a.COMMON_INDEX).read_bytes())
            a.cases()
            a.glyph_cases()
            for path in (Path(tmp) / "conformance").rglob("*"):
                if path.is_file():
                    self.assertEqual(path.read_bytes(), (v.ROOT / path.relative_to(tmp)).read_bytes(), path)


class ChangeBundleFixtureTests(unittest.TestCase):
    def test_bundles_follow_their_sources(self):
        """The change cases built from the rebuild-001 record are its current copy (law-of-japan/loj-spec#421).

        The bundles hold a copy of conformance/loj-rebuild/v1alpha2/valid/rebuild-001, so a change to that record
        leaves them stale unless they are built again; build them in a temporary folder and compare the bytes.
        """
        import author_base_change_cases as base
        import author_chg_shape_cases as shape
        import author_collation_change_cases as collation
        import author_frozen_change_cases as frozen
        import author_migration_cases as migration
        import author_next_cases as n

        index = Path("conformance") / migration.SUITE / "manifest.json"
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "conformance" / migration.SUITE
            (Path(tmp) / index).parent.mkdir(parents=True)
            (Path(tmp) / index).write_bytes((v.ROOT / index).read_bytes())
            with mock.patch.object(n, "ROOT", Path(tmp)), mock.patch.object(migration, "BASE", target), \
                    mock.patch.object(base, "BASE", target), mock.patch.object(shape, "BASE", target), \
                    mock.patch.object(frozen, "BASE", target), mock.patch.object(collation, "BASE", target):
                migration.migrations()
                frozen.frozen_change_cases()
                base.base_change_cases()
                shape.chg_shape_cases()
                collation.collation_change_cases()
            built = sorted(path for path in Path(tmp).rglob("*") if path.is_file())
            self.assertGreater(len(built), 20)
            # The bytes of a bundle depend on how Git packs it; its commits (and so their trees) do not.
            heads = lambda path: subprocess.run(["git", "bundle", "list-heads", str(path)], check=True,
                                                capture_output=True).stdout
            for path in built:
                checked_in = v.ROOT / path.relative_to(tmp)
                if path.suffix == ".bundle":
                    self.assertEqual(heads(path), heads(checked_in), path)
                else:
                    self.assertEqual(path.read_bytes(), checked_in.read_bytes(), path)


class ClauseFixtureTests(unittest.TestCase):
    def test_authored_cases_match(self):
        import author_clause_cases as a
        import author_display_length_cases as d
        import author_heading_marker_cases as h
        import author_byte_cases as b
        import author_child_count_cases as c
        import author_single_file_cases as s
        import author_manifest_cases as m
        import author_yaml_model_cases as y
        import author_omitted_structure_cases as o
        import author_ruby_cases as r
        import author_figure_cases as f

        def files(root, folder):
            return {p.relative_to(root): p.read_bytes() for p in (root / folder).rglob("*") if p.is_file()}

        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(a, "ROOT", Path(tmp)), \
                mock.patch.object(d, "ROOT", Path(tmp)), mock.patch.object(h, "ROOT", Path(tmp)), mock.patch.object(b, "ROOT", Path(tmp)), \
                mock.patch.object(c, "ROOT", Path(tmp)), mock.patch.object(s, "ROOT", Path(tmp)), \
                mock.patch.object(m, "ROOT", Path(tmp)), mock.patch.object(y, "ROOT", Path(tmp)), \
                mock.patch.object(o, "ROOT", Path(tmp)), mock.patch.object(r, "ROOT", Path(tmp)):
            a.packages()
            d.main()
            h.main()
            b.main()
            c.main()
            s.main()
            m.main()
            y.yaml_model_cases()
            o.package_case()
            r.package_cases()
            f.package_cases()
            a.clauses()
            for folder in (a.P, a.C):
                generated = files(a.ROOT, folder)
                stored = files(v.ROOT, folder)
                if folder == a.C:
                    index = Path(folder) / "manifest.json"
                    cases = json.loads(stored.pop(index))
                    cases["cases"] = cases["cases"][:13]
                    self.assertEqual(json.loads(generated.pop(index)), cases)
                    stored = {p: data for p, data in stored.items() if any(
                        c["id"] in p.parts or p.stem == c["id"] for c in cases["cases"])}
                self.assertEqual(generated, stored)


class FigureTests(unittest.TestCase):
    """FIG-01, FIG-02 of loj/v1alpha4 as audited for positives."""

    def setUp(self):
        folder = v.ROOT / "conformance/v1alpha4"
        self.path = folder / "valid/pkg-074/law.yaml"
        self.man = v.read_json(self.path)
        self.expected = v.read_json(folder / "expected/pkg-074.json")
        self.paragraph = self.expected["ast"]["root"]["content"][0]["content"][0]["content"][0]
        self.figures = [c for c in self.paragraph["content"] if c.get("kind") == "Figure"]

    def check(self, message):
        with self.assertRaisesRegex(ValueError, message):
            v.check_positive(self.path, self.man, self.expected, v2=True, marks=True)

    def test_order(self):
        self.figures[1].update(number="3", id=self.figures[1]["id"][:-1] + "3")
        self.check("Figure order")

    def test_display(self):
        self.figures[0]["display"] = "図"
        self.check("Figure with content or display")

    def test_missing_figure(self):
        self.paragraph["content"].remove(self.figures[1])
        self.check("trace mismatch")

    def test_parent(self):
        article = self.expected["ast"]["root"]["content"][0]["content"][0]
        article["content"].append(dict(self.figures[0], id=article["id"] + "/figure/1"))
        self.check("Figure parent")

    def test_parent_in_amendment_content(self):
        parent = self.paragraph["id"] + "/amendment/1/content/paragraph/2"
        fields = dict(number=None, display="")
        figure = dict(self.figures[0], id=parent + "/figure/1")
        quoted = dict(kind="Paragraph", id=parent, number="2", display="２", numbering="explicit",
                      content=[{"text": "２　雲旗の形は、次の図のとおりとする。\n"}, figure])
        content = dict(fields, kind="AmendmentContent", id=self.paragraph["id"] + "/amendment/1/content", content=[quoted])
        self.paragraph["content"].append(dict(kind="Amendment", id=self.paragraph["id"] + "/amendment/1", number="1", display="",
                                              instruction="explicit", content=[{"text": "第二条に次の一項を加える。\n"}, content]))
        self.check("Figure parent: " + parent)


class ApplicabilityFixtureTests(unittest.TestCase):
    def test_authored_cases_match(self):
        import author_applicability_cases as a

        index = Path("conformance") / a.SUITE / "manifest.json"
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(a, "ROOT", Path(tmp)):
            (Path(tmp) / index).parent.mkdir(parents=True)
            (Path(tmp) / index).write_bytes((v.ROOT / index).read_bytes())
            a.applicability_cases()
            built = [path for path in Path(tmp).rglob("*") if path.is_file()]
            self.assertGreater(len(built), 1 + len(a.CASES))
            for path in built:
                self.assertEqual(path.read_bytes(), (v.ROOT / path.relative_to(tmp)).read_bytes(), path)


class L2MarkTests(unittest.TestCase):
    """AST-01/REF-02 of loj/v1alpha3 as audited for positives: inline marks leave their link text in text."""

    def test_inline_marks_are_replaced_by_their_link_text(self):
        line = "[第一条](lojref:main/article/1)及び[第二条](LOJREF:main/article/2)の例による。\n"
        self.assertEqual(v.strip_marks(line), "第一条及び第二条の例による。\n")

    def test_clause_marks_are_version_specific(self):
        line = "[旧法](lojxref:Ab-1)と[第一条](lojref:main/article/1)と![図](lojxref:x)"
        self.assertEqual(v.strip_marks(line), "[旧法](lojxref:Ab-1)と第一条と![図](lojxref:x)")
        self.assertEqual(v.strip_marks(line, clauses=True), "旧法と第一条と![図](lojxref:x)")

    def test_other_links_stay(self):
        line = "[資料](https://example.com)、[記録](loj:loj/20990101-act-1/abcdefgh)、[第一条](#article-1)\n"
        self.assertEqual(v.strip_marks(line), line)

    def test_node_references_must_match_the_marks(self):
        ast = {"root": {"kind": "Law", "id": "x", "content": [
            {"kind": "Paragraph", "id": "x/main/paragraph/1", "content": [{"text": "第一条による。\n"}]}]}}
        with tempfile.TemporaryDirectory() as folder:
            law = Path(folder) / "law.yaml"
            (Path(folder) / "main.md").write_text("[第一条](lojref:main/paragraph/1)による。\n", encoding="utf-8")
            man = {"documents": [{"path": "main.md", "parent": "main"}]}
            good = {"ast": ast, "results": [{"check": "L2", "result": "pass"}], "nodeReferences": [
                {"from": {"node": "x/main/paragraph/1", "offset": 0, "length": 3}, "target": "main/paragraph/1",
                 "result": "resolved"}]}
            v.check_node_references("t", law, man, good)
            shifted = copy.deepcopy(good)
            shifted["nodeReferences"][0]["from"]["offset"] = 1
            with self.assertRaises(ValueError):
                v.check_node_references("t", law, man, shifted)
            not_applicable = copy.deepcopy(good)
            not_applicable["results"] = [{"check": "L2", "result": "notApplicable"}]
            with self.assertRaises(ValueError):
                v.check_node_references("t", law, man, not_applicable)


if __name__ == "__main__":
    unittest.main()

