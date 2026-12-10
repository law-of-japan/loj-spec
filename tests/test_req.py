"""Checks for scripts/req.py, the requirement lookup aid (not a conformance test)."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import req
import verify as v


README = ("# 入口\n\n## 規範とするもの\n\n| ディレクトリ | 対象 | 状態 |\n|---|---|---|\n"
          "| [common/v1alpha1](common/v1alpha1/01.md) | 共通 | 公開 |\n"
          "| [common/v1alpha2](common/v1alpha2/01.md) | 共通 | 草案 |\n"
          "| [v1alpha2](v1alpha2/01.md) | 版パッケージ | 公開 |\n\n"
          "## 凍結した版\n\n| 版 | 状態 | 後継 |\n|---|---|---|\n"
          "| [v1alpha1](v1alpha1/01.md)（`loj/v1alpha1`） | 凍結。内容を変えない | `loj/v1alpha2` |\n")

FILES = {
    "common/v1alpha1/01.md": "# common/v1alpha1\n\n前置き。\n\n## CORE-01 構成\n\n- [型](../../schemas/common/v1alpha1/x.json)による。\n\n"
                             "## CORE-02 文字\n\n- 古い文。\n\n## CORE-03 廃止\n\n- 消える。\n\n## 付録\n\n参考。\n",
    "common/v1alpha2/01.md": "# common/v1alpha2\n\n前置き。\n\n## CORE-01 構成\n\n- [型](../../schemas/common/v1alpha2/x.json)による。\n\n"
                             "## CORE-02 文字\n\n- 新しい文。\n\n## CORE-04 追加\n\n- MUST NOTとMAYを使い、CORE-02とXX-09を引く。例:\n\n```markdown\n# 第一章\n## 第一条\n```\n\n"
                             "## 付録\n\n参考。\n",
    "v1alpha1/01.md": "# v1alpha1\n\n## BASIC-01\n\n- 古い入力。\n",
    "v1alpha2/01.md": "# v1alpha2\n\n## BASIC-01 入力\n\n- 入力。\n",
}


class ReqLookupTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        for name, text in FILES.items():
            (root / "spec" / name).parent.mkdir(parents=True, exist_ok=True)
            (root / "spec" / name).write_text(text, encoding="utf-8")
        (root / "spec/README.md").write_text(README, encoding="utf-8")
        manifest = root / "conformance/common/v1alpha1/manifest.json"
        manifest.parent.mkdir(parents=True)
        manifest.write_text(json.dumps({"cases": [{"id": "common-001", "requirements": ["CORE-02", "CORE-04"]}]}),
                            encoding="utf-8")
        self.saved = v.ROOT
        v.ROOT = root.resolve()

    def tearDown(self):
        v.ROOT = self.saved
        self.tmp.cleanup()

    def test_versions_are_ordered_and_frozen_is_not_current(self):
        self.assertEqual(req.versions()["common"], [("common/v1alpha1", "公開"), ("common/v1alpha2", "草案")])
        self.assertEqual(req.current(), {"common": ("common/v1alpha2", "草案"), "": ("v1alpha2", "公開")})
        self.assertEqual(req.previous("common/v1alpha2"), "common/v1alpha1")
        self.assertIsNone(req.previous("common/v1alpha1"))
        self.assertLess(req.version_key("v1alpha9"), req.version_key("v1alpha10"))
        self.assertLess(req.version_key("v1alpha3"), req.version_key("v1beta1"))
        self.assertLess(req.version_key("v1beta1"), req.version_key("v1"))

    def test_sections_skip_headings_in_code_blocks(self):
        found = req.sections("common/v1alpha2")
        self.assertEqual(list(found), ["01.md", "CORE-01", "CORE-02", "CORE-04", "01.md#付録"])
        self.assertIn("# 第一章\n## 第一条\n", found["CORE-04"])
        self.assertEqual("".join(found.values()), FILES["common/v1alpha2/01.md"])

    def test_bare_id_heading_of_the_frozen_version(self):
        self.assertEqual(list(req.sections("v1alpha1")), ["01.md", "BASIC-01"])

    def test_compare_separates_version_token_changes(self):
        self.assertEqual(req.compare("common/v1alpha1", "common/v1alpha2"), {
            "added": ["CORE-04"], "removed": ["CORE-03"], "changed": ["CORE-02"], "renamed": ["01.md", "CORE-01"]})

    def test_lookup_prefers_the_current_version(self):
        having, folder, text = req.lookup("CORE-02")
        self.assertEqual((having, folder), (["common/v1alpha1", "common/v1alpha2"], "common/v1alpha2"))
        self.assertIn("新しい文", text)
        self.assertEqual(req.lookup("CORE-03")[1], "common/v1alpha1")  # only in an older version
        self.assertEqual(req.lookup("BASIC-01", "v1alpha1")[1], "v1alpha1")
        for args in (("XX-01",), ("CORE-03", "common/v1alpha2")):
            with self.subTest(args), self.assertRaises(ValueError):
                req.lookup(*args)

    def test_index(self):
        found = req.index()
        self.assertEqual([(item["directory"], item["kind"], item["state"]) for item in found["versions"]], [
            ("v1alpha1", "loj", "凍結"), ("v1alpha2", "loj", "公開"),
            ("common/v1alpha1", "common", "公開"), ("common/v1alpha2", "common", "草案")])
        listed = found["versions"][3]["requirements"]
        self.assertEqual([item["id"] for item in listed], ["CORE-01", "CORE-02", "CORE-04"])
        self.assertEqual(listed[2], {"id": "CORE-04", "name": "追加", "file": "spec/common/v1alpha2/01.md", "line": 13,
                                     "words": ["MAY", "MUST NOT"], "cites": ["CORE-02"]})
        self.assertEqual(found["versions"][0]["requirements"][0]["name"], "")  # bare heading of the frozen version
        self.assertEqual(found["cases"], {
            "CORE-02": [{"manifest": "conformance/common/v1alpha1/manifest.json", "case": "common-001"}],
            "CORE-04": [{"manifest": "conformance/common/v1alpha1/manifest.json", "case": "common-001"}]})
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            req.main(["--index"])
        self.assertEqual(json.loads(out.getvalue()), found)
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            req.main(["--index", "--current"])

    def test_command_line(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            req.main(["--current", "--diff", "common/v1alpha2", "--brief", "CORE-02"])
        text = out.getvalue()
        self.assertIn("common/v1alpha2\t草案", text)
        self.assertIn("変更（1）: CORE-02", text)
        self.assertIn("注意: 版の表記だけの変更でも", text)
        self.assertIn("CORE-02: common/v1alpha1, common/v1alpha2（表示: spec/common/v1alpha2）", text)
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as raised:
            req.main(["--diff", "v1alpha1"])
        self.assertEqual(raised.exception.code, 1)


class ReqRepositoryTests(unittest.TestCase):
    def test_every_version_splits_and_has_one_current_per_kind(self):
        kinds = req.versions()
        for listed in kinds.values():
            for folder, _ in listed:
                with self.subTest(folder):
                    found = req.sections(folder)
                    text = "".join(path.read_text(encoding="utf-8")
                                   for path in sorted((v.ROOT / "spec" / folder).glob("*.md")))
                    self.assertEqual("".join(found.values()), text)
        self.assertTrue(set(req.current()) <= set(kinds))

    def test_index_lines_point_at_headings(self):
        for item in req.index()["versions"]:
            for found in item["requirements"]:
                with self.subTest(found["file"] + " " + found["id"]):
                    line = (v.ROOT / found["file"]).read_text(encoding="utf-8").splitlines()[found["line"] - 1]
                    self.assertTrue(line.startswith("## " + found["id"]))


if __name__ == "__main__":
    unittest.main()
