# Design Decision Records

2026-11-06採用。実装コードから逆算せず、明示的な限定プロファイルとして判断した。

- [001 見出しと階層](001-headings.md)
- [002 コメントの厳密性](002-markers.md)
- [003 表示番号](003-display.md)
- [004 混在本文](004-content.md)
- [005 枝番号と削除](005-numbers.md)
- [006 附則キー](006-supplements.md)
- [007 ファイル統合](007-files.md)
- [008 XML対応](008-xml.md)
- [009 対応範囲](009-scope.md)
- [010 互換性と適合](010-versioning.md)
- [011 文字同一性とUnicode文字保存（2026-11-07）](011-character-preservation.md)

2026-11-09採用（次期仕様。[規範仕様の入口](../../spec/README.md)）。

- [012 版パッケージloj/v1alpha2](012-version-package-v1alpha2.md)
- [013 正本と派生ビュー](013-derived-views.md)
- [014 版の識別と時点値](014-revisions-and-time.md)
- [015 変更の種類と変更検査](015-change-kinds.md)
- [016 L3・L4の区分と結果の報告](016-l3-l4.md)
- [017 履歴マニフェストと関係の置き場所](017-history-manifest.md)
- [018 登録台帳とRecord ID](018-registry-and-record-ids.md)
- [019 固定参照](019-fixed-references.md)
- [020 原典からの再構築](020-rebuild.md)
- [021 字体注記](021-glyph-notes.md)
- [022 仕様の構成とschemaの書き方](022-spec-structure.md)

DDR-003・004・005・006・009・010・011には、2026-11-09にv1alpha2での扱いを追記した。

2026-11-11採用。

- [023 版の状態と公開](023-version-states.md)

DDR-010には、2026-11-11にDDR-023への参照を追記した。DDR-023には、2026-11-12に公開の条件と期待結果の確かめ方を追記した。DDR-016には、2026-11-12に版パッケージのL0の正例と診断の位置を追記した。

2026-11-15採用。

- [024 規範の適用対象と、運用・資料の管理の境界](024-scope-of-requirements.md)

DDR-023の公開の条件に書いた`rejectedBy: schema`の印の付け方の正は、DDR-024により、CONF-01からCONTRIBUTINGへ移った。

2026-11-16採用。

- [025 条を持たない本則](025-main-provision-paragraphs.md)
- [026 改正規定と改正内容](026-amendments.md)

DDR-012の制約で未対応とした条のない本則は、DDR-025で型付けした。

2026-11-20採用。

- [027 番号のない列挙（列記）](027-lists.md)
- [028 改正の指示の文のない改正規定](028-implicit-amendment-instructions.md)

DDR-026の制約とした、原典で番号のない項を改正内容に置くことのうち、条の全文の中の項は、DDR-028で書けることを明記した。

2026-11-24採用。

- [029 二つ以上の条をまとめた削除条](029-range-deleted-articles.md)
- [030 二行割りの行の区切り](030-two-line-setting.md)
- [031 旧リポジトリのcommitの上に始めた正本ブランチの変更検査](031-legacy-boundary.md)

DDR-005の制約とした範囲削除のうち、二つの条を結ぶ範囲のラベルの削除条は、DDR-029で型付けした。

2026-11-26採用（草案）。

- [032 登録台帳の名称（法令略称・通称）](032-record-names.md)

2026-12-01採用（草案）。

- [033 号の順位表示](033-ranked-items.md)
- [034 K0単独出典の互換漢字](034-k0-glyphs.md)

2026-12-03採用（草案）。

- [035 L2の参照の構文・解決・対象の版](035-l2-references.md)
- [036 別表の構造と見出しの行](036-appendix-tables.md)
- [037 L4の条項参照の印と解決への引き渡し](037-cross-record-marks.md)
- [038 再構築報告を残して版パッケージの版を上げる](038-rebuild-versions.md)（再構築報告と登録台帳の版を組の列から外す判断を含む）
- [039 版パッケージの移行と意味ASTの対応](039-migration.md)
- [040 原典資料の実体と保存先](040-artifacts.md)
- [041 原典照合の単位と文字比較](041-source-match.md)

DDR-016とDDR-019には、2026-12-03に、DDR-035で再検討の条件に答えたことを追記した。

2026-12-10採用（草案）。

- [042 別表を指すScopeの部分の照合](042-appendix-scope-labels.md)
- [044 Scopeのtextから番号で指す部分を切り出す規則](044-scope-label-extraction.md)
- [045 L4でRecordごとに組を決める](045-l4-record-combinations.md)

2026-12-10採用。

- [043 仕様の正本と機械可読な索引](043-source-of-truth.md)

2026-12-16採用（草案）。

- [046 適合ケースのスイートが前提とする組](046-suite-groups.md)

2026-12-29採用（草案）。

- [047 本文のルビ](047-ruby.md)
- [048 図の位置と内容](048-figures.md)
