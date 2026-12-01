# DDR-034 K0単独出典の互換漢字

2026-12-01採用（草案）。

民法制定時の「連」「廉」では、書体を変えると互換漢字に対応する字形が変わり、紙面の字体だけでは候補を再現可能な形で選べなかった。[民法での照合結果](https://github.com/law-of-japan/loj-spec/issues/198)

本版で例外にしたのは、互換漢字自身のIRG出典がKS X 1001だけに由来する場合である。日本の出典の有無を一律の選択条件にすると、K0だけの用例から他の規格の文字まで扱いを変えることになる。K0とJ3を併せ持つ字やUTC由来のIBM拡張漢字には既存の判断基準を使う。出典の区分はUnicode 15.1の[UAX #38](https://www.unicode.org/reports/tr38/tr38-35.html)による。

統合漢字を本文に置き、両候補と判断理由を注記することで、後の照合でも紙面と候補の関係をたどれる。紙面で気付いた字形の特徴は理由に記せる。選択の規則は[GLYPH-06](../../spec/loj-glyphs/v1alpha2/01-glyphs.md)に定める。

Unicode 15.1の `Unihan_IRGSources.txt` で、互換漢字自身に付くIRG出典を抜き出すと次のとおりである。[Unihan 15.1.0](https://www.unicode.org/Public/15.1.0/ucd/Unihan.zip)

| 候補 | kIRG_KSource | kIRG_JSource | kIRG_USource |
|---|---|---|---|
| U+F99A（連） | K0-6666 | — | — |
| U+F9A2（廉） | K0-6675 | — | — |
| U+F970（殺） | K0-616D | J3-7649 | — |
| U+F9D0（類） | K0-6B3A | J3-7E24 | — |
| U+FA17（益） | — | — | UTC-00921 |
| U+FA2B（飼） | — | — | UTC-00934 |
