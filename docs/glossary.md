# 用語集

状態: 参考。規範ではない。

本仕様に出てくるプロジェクト固有の用語を、一か所にまとめた索引である。各用語の定義は「定義」の列の要件にあり、本書と規範が食い違う場合は規範を正とする（食い違いは仕様の欠陥として報告する）。対象は[組み合わせて使える版](../spec/README.md#組み合わせて使える版)の組1（`loj/v1alpha2`と、共通の型・4種類の`v1alpha1`）である。凍結した`loj/v1alpha1`の用語は含めない。

- 「表記」の列は、データやschemaに現れるフィールド名・値・型の名前である。
- 「定義」の列は、その用語を主に定める要件を先に置き、補う要件を後に続ける。
- 二語以上の列挙値はcamelCase、Markdownのマーカーの名前はkebab-caseで書く（[DDR-022](design-decisions/022-spec-structure.md)）。
- 似た語の区別は、末尾の[取り違えやすい用語](#取り違えやすい用語)にまとめた。

## データの全体像

| 用語 | 表記 | 意味 | 定義 |
|---|---|---|---|
| LoJ | Law of Japan | 日本法令をMarkdownとYAMLで記録するためのデータと、その規範仕様 | [規範仕様の入口](../spec/README.md) |
| 正本 | — | 正本ブランチのcommitで変更する規範的なデータ（登録台帳、履歴マニフェスト、版パッケージ、字体注記、再構築報告。common/v1alpha3では照合記録も含み、種類の正は[CORE-02](../spec/common/v1alpha3/01-overview.md#core-02-ファイルの種類とschemaversion)の表）と、そのGit履歴。適合の判定と固定参照の対象は正本だけである | [CORE-01](../spec/common/v1alpha1/01-overview.md#core-01-データの構成)、[VIEW-01](../spec/common/v1alpha1/09-views.md#view-01-定義と一方向性) |
| 派生ビュー | — | 正本から生成器が機械的に作る閲覧用の成果物（historyブランチ、版間差分等）。規範外で、判定の対象にも判断の根拠にもならない | [VIEW-01](../spec/common/v1alpha1/09-views.md#view-01-定義と一方向性) |
| 登録台帳 | registry | 法令を同定するRecordの集合。法令リポジトリとは別の一つのリポジトリに置く | [CORE-01](../spec/common/v1alpha1/01-overview.md#core-01-データの構成)、[REG-01](../spec/loj-registry/v1alpha1/01-registry.md#reg-01-置き場所と形式) |
| 登録空間 | `space` | Record IDを発行する名前空間。小文字の短い識別子（例: `loj`）で示す。本版では、検査器への入力で確定する。適合ケースの登録空間は`loj` | [RID-04](../spec/loj-registry/v1alpha1/02-record-ids.md#rid-04-登録空間の識別子)、[VAL-03](../spec/common/v1alpha1/03-validation.md#val-03-判定の入力と対象の記録版) |
| Record | Record | 登録台帳で同定する一つの法令。登録台帳の一つのファイルに当たり、登録空間とRecord IDの組で指す | [REG-02](../spec/loj-registry/v1alpha1/01-registry.md#reg-02-recordのファイル)、[TYPE-01](../spec/common/v1alpha1/05-types.md#type-01-recordref) |
| Record ID | `id` | Recordの永続的な識別子。新しいものはCrockford Base32の小文字10文字。既存の`law.id`はそのまま引き継ぐ | [RID-01](../spec/loj-registry/v1alpha1/02-record-ids.md#rid-01-新しいrecord-idの発行)、[RID-02](../spec/loj-registry/v1alpha1/02-record-ids.md#rid-02-idの文字種と長さ)、[REB-02](../spec/loj-rebuild/v1alpha1/01-rebuild.md#reb-02-idの維持) |
| 法令リポジトリ | — | 一つのRecordの履歴を置くGitリポジトリ。履歴マニフェスト、版ごとの版パッケージ・字体注記、再構築報告を置く（common/v1alpha3では照合記録も置き、置くファイルは[CORE-02](../spec/common/v1alpha3/01-overview.md#core-02-ファイルの種類とschemaversion)の表による）。所在は登録台帳のRecordの`repository`で解決し、名前を参照の解決に使わない | [CORE-01](../spec/common/v1alpha1/01-overview.md#core-01-データの構成)、[HIST-01](../spec/loj-history/v1alpha1/01-history.md#hist-01-ファイルと形式)、[RID-03](../spec/loj-registry/v1alpha1/02-record-ids.md#rid-03-リポジトリの名前と参照の解決) |
| 正本ブランチ | `canonicalBranch` | 正本を置くブランチ。その履歴をforce push等で書き換えてはならない | [CORE-01](../spec/common/v1alpha1/01-overview.md#core-01-データの構成)、[REG-02](../spec/loj-registry/v1alpha1/01-registry.md#reg-02-recordのファイル)、[FIXREF-04](../spec/common/v1alpha1/08-references.md#fixref-04-commitの条件) |
| 記録版 | — | 正本のあるcommitにおける記録の内容。同じRevisionでも、記録訂正や復元の進展で記録版は更新される。判定の結果には対象の記録版を記録する | [VAL-03](../spec/common/v1alpha1/03-validation.md#val-03-判定の入力と対象の記録版)、[FIXREF-01](../spec/common/v1alpha1/08-references.md#fixref-01-参照の種類と構造化形式) |
| 版、Revision | Revision | 法令の一つの状態。単位は「一つの施行時点 × 一つの改正法令」 | [REV-04](../spec/loj-history/v1alpha1/02-revision-ids.md#rev-04-版の粒度)、[HIST-04](../spec/loj-history/v1alpha1/01-history.md#hist-04-起点と基礎状態) |
| revision_id | `revision` | Revisionの識別子。Crockford Base32の小文字8文字の不透明な値で、一つのRecordの中で一意。施行日や順序を導かない | [REV-01](../spec/loj-history/v1alpha1/02-revision-ids.md#rev-01-revision_idの性質) |
| 不透明な識別子 | — | 意味を持たず、対象の情報や発行の順序を表さない識別子（revision_id、行のkey、Record ID等）。新しい値はランダムに発行し、衝突を確かめる。書式と衝突の範囲は各識別子の要件が定める | [CORE-06](../spec/common/v1alpha3/01-overview.md#core-06-不透明な識別子の発行) |
| 可読ラベル | `label` | 表示用の名前（例: `2007-01-01_H17-043`）。一意でなくてよく、訂正で変わる。参照の解決に使わない | [REV-02](../spec/loj-history/v1alpha1/02-revision-ids.md#rev-02-可読ラベル)、[REG-02](../spec/loj-registry/v1alpha1/01-registry.md#reg-02-recordのファイル) |
| 旧リポジトリ、旧形式 | `legacy` | 次期仕様より前の形式で法令を収めていたリポジトリ。凍結し、原典から再構築して移す | [REB-01](../spec/loj-rebuild/v1alpha1/01-rebuild.md#reb-01-対象と新しい版で書くこと)、[REB-08](../spec/loj-rebuild/v1alpha1/01-rebuild.md#reb-08-既存の参照の維持と旧形式) |

## ファイル

法令と、その版（Revision）を記録するファイルである。仕様の版（schemaVersion）は[次の表](#仕様の版とschema)にまとめた。

| 用語 | 表記 | 意味 | 定義 |
|---|---|---|---|
| ファイルの種類 | — | 版パッケージ、履歴マニフェスト、字体注記、再構築報告、登録台帳のRecordの5種類 | [CORE-02](../spec/common/v1alpha1/01-overview.md#core-02-ファイルの種類とschemaversion) |
| 版パッケージ | `law.yaml`と本文のMarkdown | 一つの法令の一つの版（Revision）の`law.yaml`と、そこに列挙したMarkdown。法令リポジトリの`versions/<revision_id>/`に置く。「版」は法令の版であり、仕様の版ではない | [BASIC-01](../spec/v1alpha2/01-overview.md#basic-01-入力とschemaversion)、[CORE-02](../spec/common/v1alpha1/01-overview.md#core-02-ファイルの種類とschemaversion) |
| Manifest | `law.yaml` | 版パッケージのメタデータ（`law`）と、本文のファイルの一覧（`documents`） | [MAN-01](../spec/v1alpha2/02-manifest.md#man-01-lawyamlの形) |
| 履歴マニフェスト | `history.yaml` | 一つのRecordの履歴（Revision、そのRecordを終点とする関係、収録範囲、効力の終了）。法令リポジトリの最上位に置く | [HIST-01](../spec/loj-history/v1alpha1/01-history.md#hist-01-ファイルと形式)、[HIST-02](../spec/loj-history/v1alpha1/01-history.md#hist-02-トップレベル) |
| 字体注記 | `glyphs.yaml` | 原典との対応を決められなかった字や、特に記録が要る字の注記。版ごとに一つ、版パッケージと同じディレクトリに置く | [GLYPH-01](../spec/loj-glyphs/v1alpha1/01-glyphs.md#glyph-01-ファイルと形式) |
| 再構築報告 | `rebuild.yaml` | 旧リポジトリから移したRecordの、再構築の進み具合と見つかった差の記録。正本に属するが、法令の状態のデータではない | [REBR-01](../spec/loj-rebuild/v1alpha1/02-report.md#rebr-01-置き場所と形式) |
| Recordのファイル | `records/<Record ID>.yaml` | 登録台帳の中の、Recordごとの一つのファイル | [REG-01](../spec/loj-registry/v1alpha1/01-registry.md#reg-01-置き場所と形式)、[REG-02](../spec/loj-registry/v1alpha1/01-registry.md#reg-02-recordのファイル) |

## 仕様の版とschema

各ファイルの形式を定める仕様とschemaの版である。法令の版（Revision）とは別の概念である。

| 用語 | 表記 | 意味 | 定義 |
|---|---|---|---|
| schemaVersion | `schemaVersion` | 各ファイルが最上位で宣言する、自身の種類と仕様の版。接頭辞は種類ごとに`loj/`（版パッケージ）、`loj-history/`、`loj-glyphs/`、`loj-rebuild/`、`loj-registry/`。知らない値のファイルは処理不能とする | [CORE-02](../spec/common/v1alpha1/01-overview.md#core-02-ファイルの種類とschemaversion)、[CORE-04](../spec/common/v1alpha1/01-overview.md#core-04-版番号) |
| 仕様の版、版番号 | `v1alpha2`、`v1alpha1`等 | 種類ごとに独立して上げる仕様の版。新しい種類は`v1alpha1`から始める。alphaの版は版の間の互換を保証しないが、一度公開した版の意味は変えない | [CORE-04](../spec/common/v1alpha1/01-overview.md#core-04-版番号)、[CORE-05](../spec/common/v1alpha1/01-overview.md#core-05-種類ごとの版と対応表) |
| 対応表 | — | 組み合わせて使える仕様の版の一覧。再構築報告と登録台帳の版は組の列にせず、組ごとに付けられる版、組の共通の型の版ごとに一緒に読める版として別の表で定める。表にない組み合わせは処理不能として報告してよい | [CORE-05](../spec/common/v1alpha1/01-overview.md#core-05-種類ごとの版と対応表)、[規範仕様の入口](../spec/README.md#組み合わせて使える版) |
| 版の状態 | 草案、公開、凍結 | 仕様の版が、変えてよい段階にあるかどうか。規範仕様の入口の表を正とする | [規範仕様の入口](../spec/README.md#版の状態) |
| 草案の版 | 草案 | `main`にあるが、公開していない仕様の版。版番号を上げずに意味を変えてよく、予告なく変わる | [規範仕様の入口](../spec/README.md#版の状態) |
| 公開した版 | 公開 | 規範仕様の入口の表の状態を「公開」とした変更が、`main`に入った仕様の版。意味を変えない。公開したcommitに、schemaVersionと同じ名前のタグを打つ | [規範仕様の入口](../spec/README.md#版の状態)、[CORE-04](../spec/common/v1alpha1/01-overview.md#core-04-版番号) |
| 意味を変える | — | いずれかの入力について、適合の結果、診断の規則、ASTのいずれかが変わること。schemaの`description`や参考の文書の変更は、これらを変えない限り含まない | [規範仕様の入口](../spec/README.md#版の状態) |
| 凍結した版 | `loj/v1alpha1` | 公開した版のうち、保守を止めた仕様の版。内容を変えない。検査器と適合データが対応し続けることを求めない。検査器が処理しない凍結した版は処理不能とする（common/v1alpha3） | [規範仕様の入口](../spec/README.md#凍結した版) |
| 共通の型 | `schemas/common/` | 各種類のschemaが参照する型（RecordRef、Source、Evidence、Verification、Scope、時点値等）。それを使う種類とは別に版を上げる | [共通の型](../spec/common/v1alpha1/05-types.md)、[CORE-04](../spec/common/v1alpha1/01-overview.md#core-04-版番号) |
| 閉じたschema | — | 未知のフィールドを拒否するschema。新しいフィールドは新しいschemaVersionでだけ定める | [CORE-02](../spec/common/v1alpha1/01-overview.md#core-02-ファイルの種類とschemaversion) |

## 版パッケージの構造

| 用語 | 表記 | 意味 | 定義 |
|---|---|---|---|
| scope | `main`、`supplement/<key>`、`appendix/<key>` | 本則・附則・附属資料のそれぞれの区間。`documents`の`parent`で指定し、この順に連続して置く | [MAN-01](../spec/v1alpha2/02-manifest.md#man-01-lawyamlの形)、[MAN-03](../spec/v1alpha2/02-manifest.md#man-03-読み込みの順序とファイルの分割) |
| 本則 | MainProvision | 法令の本則のscope。条の形式か項の形式のどちらか | [AST-01](../spec/v1alpha2/06-semantic-model.md#ast-01-意味astの形)、[ID-01](../spec/v1alpha2/07-identifiers.md#id-01-idの導出) |
| 附則 | SupplementaryProvision、`supplements` | `key`で区別する附則のscope。条の形式か直接の項の形式のどちらか。改正法の附則は収録しない | [HEAD-03](../spec/v1alpha2/04-headings.md#head-03-附則と附属資料のscope)、[BASIC-03](../spec/v1alpha2/01-overview.md#basic-03-対象とする構造と収録しないもの) |
| key | `key` | 附則・附属資料を区別する名前（小文字の英数字とハイフン）。位置による自動採番を禁止する。制定時の附則の推奨は`original` | [MAN-01](../spec/v1alpha2/02-manifest.md#man-01-lawyamlの形) |
| 附属資料 | AppendedMaterial、`appendices` | 別表等。v1alpha2では不透明な本文として保持する。[v1alpha3](../spec/v1alpha3/09-structures.md)では表の構造を記録することもできる | [HEAD-03](../spec/v1alpha2/04-headings.md#head-03-附則と附属資料のscope)、[BASIC-03](../spec/v1alpha2/01-overview.md#basic-03-対象とする構造と収録しないもの) |
| 分類 | Part、Chapter、Section、Subsection、Division | 編・章・節・款・目。rank（1〜5）で入れ子を決める | [HEAD-01](../spec/v1alpha2/04-headings.md#head-01-見出しの形)、[HEAD-02](../spec/v1alpha2/04-headings.md#head-02-分類と所属) |
| rank | — | 分類の深さ。Part=1〜Division=5、Article=6。見出しの`#`の数（Hレベル）ではなくrankで所属を決める | [HEAD-02](../spec/v1alpha2/04-headings.md#head-02-分類と所属) |
| 条 | Article | `第N条`・`第N條`の見出しで始まる単位。`status`は`active`か`deleted` | [HEAD-01](../spec/v1alpha2/04-headings.md#head-01-見出しの形)、[AST-01](../spec/v1alpha2/06-semantic-model.md#ast-01-意味astの形) |
| 削除条 | `status: deleted` | ラベルの直後の行に`削除`だけを置いた条。項を持たず、元の条のIDを保つ | [HEAD-04](../spec/v1alpha2/04-headings.md#head-04-削除条) |
| 範囲のラベル、範囲の削除条 | range label | 二つの条を`及び`・`及ヒ`・`乃至`・`から…まで`で結んだ削除条のラベル（例: `第九十條及ヒ第九十一條`）と、そのラベルを持つ一つの削除条。`number`は始めと終わりの番号を`:`で結んだ範囲の番号（例: `90:91`）で、範囲のすべての番号を持つものとして一意性を判定する | [HEAD-04](../spec/v1alpha2/04-headings.md#head-04-削除条)、[HEAD-02](../spec/v1alpha2/04-headings.md#head-02-分類と所属) |
| 項 | Paragraph、`paragraph` | 条（または直接の項の形式の附則、項の形式の本則）の下の単位 | [DIR-01](../spec/v1alpha2/05-directives.md#dir-01-マーカーの字句)、[DIR-02](../spec/v1alpha2/05-directives.md#dir-02-対応入れ子空の禁止) |
| 項の形式の本則 | MainProvisionの子のParagraph | 条を持たない本則。本則のscopeの直下に項を書く。原典にない条・項の番号を補わない | [PARA-03](../spec/v1alpha2/09-structures.md#para-03-項の形式の本則) |
| 改正規定 | Amendment、`amendment` | 改正の指示と、それに続く改正内容の組。改正内容を持つものだけをマーカーで囲み、改正の指示は本文として保持する。改正の指示の文を置かずに改正内容だけを掲げるものは`instruction=implicit`を書く（ASTの`instruction`） | [AMEND-01](../spec/v1alpha2/09-structures.md#amend-01-改正規定と改正内容)、[AMEND-03](../spec/v1alpha2/09-structures.md#amend-03-改正規定の範囲) |
| 改正内容 | AmendmentContent、`amendment-content` | 改正の指示の「次のように」等の後に置く、加え・改める規定や表。改正法自身の条・項・表ではなく、その中の分類・条の一つのscopeになる | [AMEND-01](../spec/v1alpha2/09-structures.md#amend-01-改正規定と改正内容)、[AMEND-02](../spec/v1alpha2/09-structures.md#amend-02-改正内容の中身) |
| 無番号の項 | `numbering=implicit` | 原典に項番号がない項。`number`は原典上の順序で明示する。省略時は`explicit` | [PARA-01](../spec/v1alpha2/09-structures.md#para-01-無番号の項) |
| 項の見出し | `caption=present`、Paragraphの`caption` | 項の前に置く括弧書きの見出し（附則の`（施行期日）`等）。属性で示し、項の本文の最初の行（見出しの行）に書く。条の見出しとは別に、Paragraphの`caption`に写す | [PARA-02](../spec/v1alpha2/09-structures.md#para-02-項の見出し) |
| 号 | Item、`item` | 項の下の単位 | [DIR-01](../spec/v1alpha2/05-directives.md#dir-01-マーカーの字句)、[DIR-02](../spec/v1alpha2/05-directives.md#dir-02-対応入れ子空の禁止) |
| 列記 | List、`list` | 項・号・細分の柱書に続けて、番号を付けずに一行ずつ掲げる名称・事項の一つの行。号ではない。`number`は同じ親の中の列記の順序で、表示番号を持たない | [LIST-01](../spec/v1alpha2/09-structures.md#list-01-列記)、[LIST-02](../spec/v1alpha2/09-structures.md#list-02-列記の範囲) |
| 細分 | Subitem、`subitem`、`level` | 号の下の単位。`level`は1〜10で、飛び越せない | [DIR-02](../spec/v1alpha2/05-directives.md#dir-02-対応入れ子空の禁止) |
| 表、行、セル | Table、Row、Cell | 項・号・細分の本文の中の法令の表。マーカーで書き、GFMの表は使わない | [TABLE-01](../spec/v1alpha2/09-structures.md#table-01-表の構造)、[TABLE-03](../spec/v1alpha2/09-structures.md#table-03-セル)、[TABLE-04](../spec/v1alpha2/09-structures.md#table-04-表の矩形) |
| 行のkey | `row key=…` | 表の行の不透明な識別子（Crockford Base32の小文字4文字）。同じ表の中で、版をまたいで同じ行であることを入力者が主張する。改正・訂正で変えず、削った行のkeyも再使用しない。付け方の誤りは記録訂正で直せる | [TABLE-02](../spec/v1alpha2/09-structures.md#table-02-行のkey)、[HIST-13](../spec/loj-history/v1alpha1/01-history.md#hist-13-表の行のkeyの再使用) |
| 前文 | Preamble、`preamble` | 本則の前に置く前文。項として型付けしない | [PRE-01](../spec/v1alpha2/09-structures.md#pre-01-前文) |
| 制定文 | EnactStatement、`enact-statement` | 「……この政令を制定する。」等の文。Lawの最初の子 | [PRE-02](../spec/v1alpha2/09-structures.md#pre-02-制定文) |
| マーカー | `<!-- loj:… -->` | 項・号・表等の始まりと終わりを示す、文書の直下の単独のHTMLコメント。`loj:`で始まるコメントは予約の候補として検査する | [MD-01](../spec/v1alpha2/03-markdown.md#md-01-構造マーカーの候補)、[DIR-01](../spec/v1alpha2/05-directives.md#dir-01-マーカーの字句) |
| 構造の見出し | — | 分類・条・附則・附属資料を示すATX見出し。Setextや装飾を禁止する | [HEAD-01](../spec/v1alpha2/04-headings.md#head-01-見出しの形)、[HEAD-03](../spec/v1alpha2/04-headings.md#head-03-附則と附属資料のscope) |
| 番号、枝番号 | `number` | 番号の成分は1〜9999。枝番号は`の`・`ノ`で連ねる（第十二条の二） | [NUM-01](../spec/v1alpha2/04-headings.md#num-01-番号) |
| 正規の番号 | `number`（例: `12-2-3`） | 各成分をASCIIの十進にしてハイフンで連ねた形。区切りの字によらず同じ | [NUM-01](../spec/v1alpha2/04-headings.md#num-01-番号) |
| 表示番号、display | `display` | 原文のラベルや番号のtokenをそのまま保持した値。番号の比較には使わない | [DISP-01](../spec/v1alpha2/05-directives.md#disp-01-表示番号)、[HEAD-01](../spec/v1alpha2/04-headings.md#head-01-見出しの形)、[AST-01](../spec/v1alpha2/06-semantic-model.md#ast-01-意味astの形) |
| 目次 | Toc、`toc` | 本則の前に置く目次。中身を解析しない不透明な本文として保持する | [TOC-01](../spec/v1alpha2/09-structures.md#toc-01-目次) |
| ルビ、親字 | `<ruby>…<rt>…</rt></ruby>`、`rubies` | 本文の字に付く振り仮名と、それが付く字。意味ASTでは`text`に親字だけを残し、ルビをノードの`rubies`に位置付きで置く。`loj/v1alpha4`で加えた | [RUBY-01](../spec/v1alpha4/11-ruby.md#ruby-01-ルビの記法)、[RUBY-02](../spec/v1alpha4/11-ruby.md#ruby-02-ルビの意味ast) |
| 図 | Figure、`figure` | 原典で法令の内容として掲げられた図形、楽譜、地図等。本文には位置だけをマーカーで書き、内容は資料の実体で示す。改正内容の中の図は未対応。図の中の字は本文に起こさない。`loj/v1alpha4`で加えた | [FIG-01](../spec/v1alpha4/12-figures.md#fig-01-図の位置)、[FIG-02](../spec/v1alpha4/12-figures.md#fig-02-図の意味astと内容) |
| 未対応の構造 | `unsupportedFeatures` | 本版が型付けしない構造（入れ子の表等）。本文に書いた入力は申告し、L1は不合格となる。本文から除いた場合は申告せず、本文の状態（`partial`と`gaps`）で示す。ほかのL1の診断は参考の集計として報告できる | [BASIC-03](../spec/v1alpha2/01-overview.md#basic-03-対象とする構造と収録しないもの)、[BASIC-03（v1alpha4）](../spec/v1alpha4/01-overview.md#basic-03-対象とする構造と収録しないもの) |
| 意味AST | `root` | 版パッケージから導く規範のJSON表現。ノードは`kind`、`id`、`number`、`display`、`content`を持つ | [AST-01](../spec/v1alpha2/06-semantic-model.md#ast-01-意味astの形)、[AST-02](../spec/v1alpha2/06-semantic-model.md#ast-02-意味の検査) |
| ソースの位置 | `{path, start, end}` | 元のファイルのUTF-8のバイト数による半開区間。行・列はその代わりにならない | [SRC-01](../spec/v1alpha2/06-semantic-model.md#src-01-ソースの位置) |
| 元の入力の保持 | — | 版パッケージのファイルを損失なく書き出す実装が、元の入力の全バイトとソースの対応を保つこと。検査の結果だけを返す実装には適用しない | [SRC-02](../spec/v1alpha2/06-semantic-model.md#src-02-元の入力の保持) |
| Manifestの意味の違反 | — | Markdownの本文によらず、`law.yaml`と`documents`のファイルで判定するManifestの違反（`law.yaml`の中の重複を含む）。診断の位置を定めない | [SRC-01](../spec/v1alpha2/06-semantic-model.md#src-01-ソースの位置) |
| ノードID（論理ID） | `id`（例: `…/main/article/2/paragraph/1`） | 版の中の位置を示すID。scope・番号・keyから導き、ファイル名や出現順を含めない。条の歴史的同一性を主張しない | [ID-01](../spec/v1alpha2/07-identifiers.md#id-01-idの導出)、[ID-02](../spec/v1alpha2/07-identifiers.md#id-02-idの安定性) |
| 不透明な本文 | — | 意味を型付けせず、原文のまま保持する本文（附属資料の中身等） | [HEAD-03](../spec/v1alpha2/04-headings.md#head-03-附則と附属資料のscope)、[MD-02](../spec/v1alpha2/03-markdown.md#md-02-本文に保持するもの) |
| 字間、組版 | — | 表記の慣行として定まった空白は本文に書き、行の幅に合わせて生じた空白・改行（均等割付等）は組版として書かない | [MD-04](../spec/v1alpha2/03-markdown.md#md-04-字間と改行) |
| 二行割り | — | 一行の幅の中に、半分の幅の行を二つ並べて組んだもの（割注を含む）。二つの行の区切りは、二行割りであることからではなく、ほかの組版で組んでも残るかで、本文の改行か組版かを決める | [MD-04](../spec/v1alpha2/03-markdown.md#md-04-字間と改行) |

## 履歴

| 用語 | 表記 | 意味 | 定義 |
|---|---|---|---|
| 関係 | `relations` | Record間の法的な関係。種別は`amends`（改正）、`totallyRevises`（全部改正）、`repeals`（廃止）、`succeeds`（後継）。終点のRecordの履歴マニフェストに置く | [HIST-03](../spec/loj-history/v1alpha1/01-history.md#hist-03-関係と内訳) |
| 関係の起点・終点 | `from`／履歴マニフェストの`record` | 起点は関係を定める側（改正法令等）、終点は関係を受ける側（被改正法令等） | [HIST-03](../spec/loj-history/v1alpha1/01-history.md#hist-03-関係と内訳) |
| 内訳 | `items` | 関係を対象範囲ごとに分けた項目。各項目は`scope`と施行時点`effective`を持つ | [HIST-03](../spec/loj-history/v1alpha1/01-history.md#hist-03-関係と内訳) |
| 改正法令、被改正法令 | — | 改正を定める法令（関係の起点）と、改正される法令（関係の終点） | [HIST-03](../spec/loj-history/v1alpha1/01-history.md#hist-03-関係と内訳)、[BASIC-03](../spec/v1alpha2/01-overview.md#basic-03-対象とする構造と収録しないもの) |
| 起点（Revisionの） | `origin` | `basedOn`を持たないRevision。`enactment`（制定）、`totalRevision`（全部改正による最初の状態）、`coverageStart`（収録の開始） | [HIST-04](../spec/loj-history/v1alpha1/01-history.md#hist-04-起点と基礎状態) |
| 基礎状態 | `basedOn` | 直前の状態のrevision_id。版の順序は施行日の比較ではなくこの参照で表す。分岐を許す | [HIST-04](../spec/loj-history/v1alpha1/01-history.md#hist-04-起点と基礎状態) |
| 成立根拠 | `basis` | Revisionを成立させた関係の`id`と内訳の`id`の組。段階施行では`enactment` | [HIST-05](../spec/loj-history/v1alpha1/01-history.md#hist-05-成立根拠) |
| 段階施行 | `basis: enactment` | 制定時に施行時点が複数ある法令。起点に続くRevisionで表す。各版の本文は公布された本文の全体であり、後の施行時点を待つ規定（未施行の規定）を含む。未施行の範囲は後のRevisionの`basis`の`scope`で表す | [HIST-05](../spec/loj-history/v1alpha1/01-history.md#hist-05-成立根拠) |
| 施行時点 | `effective` | Revisionの施行の時点値。すべてのRevisionが持つ | [HIST-06](../spec/loj-history/v1alpha1/01-history.md#hist-06-版の時間の情報と順序) |
| 適用関係 | `applicability` | 適用の条件の調査結果。`noneConfirmed`（定めた範囲にないことを確認）、`unsurveyed`（未調査）、`conditions`（条件あり） | [HIST-07](../spec/loj-history/v1alpha2/01-history.md#hist-07-適用関係) |
| 適用の条件 | `conditions` | 施行された版の全部又は一部の規定が、特定の対象に適用されるかどうかを定める規定。「なお従前の例による」、適用の除外等。内容の特例・読替えと、効力の発生の条件（施行時点）は含まない。条件が関わる規定は`provisions`で示す（loj-history/v1alpha2） | [HIST-07](../spec/loj-history/v1alpha2/01-history.md#hist-07-適用関係) |
| 時点照会 | — | 指定した日・対象・条件に適用されるRevisionを求めること。本版では規範にしない | [HIST-07](../spec/loj-history/v1alpha1/01-history.md#hist-07-適用関係) |
| 経過措置による併存 | — | 新旧の状態が同時に適用される状態。`basedOn`の分岐と適用関係で表す | [HIST-04](../spec/loj-history/v1alpha1/01-history.md#hist-04-起点と基礎状態)、[HIST-07](../spec/loj-history/v1alpha1/01-history.md#hist-07-適用関係) |
| 本文の状態 | `text.status` | `complete`（そろっている）、`partial`（一部欠ける。欠落は`gaps`）、`absent`（本文がない） | [HIST-08](../spec/loj-history/v1alpha1/01-history.md#hist-08-本文の状態) |
| 字体の照合状態 | `text.glyphCheck` | `verified`（原典の字体と照合した）、`unverified`（照合していない）。`verified`には、字体を保持するSourceを`text.sources`で指す。字体注記v1alpha3では、公布の原典（`kind: promulgation`）のSourceも指す | [HIST-08](../spec/loj-history/v1alpha1/01-history.md#hist-08-本文の状態)、[GLYPH-10](../spec/loj-glyphs/v1alpha1/01-glyphs.md#glyph-10-照合状態との関係)、[GLYPH-10（v1alpha3）](../spec/loj-glyphs/v1alpha3/01-glyphs.md#glyph-10-照合状態との関係) |
| 資料の間の食い違い | `text.variances` | 原典資料の間で文言が違い、官報正誤で解けていないもの。資料ごとの文言を並べ、`disputed`として記録する | [HIST-08](../spec/loj-history/v1alpha1/01-history.md#hist-08-本文の状態)、[GLYPH-07](../spec/loj-glyphs/v1alpha1/01-glyphs.md#glyph-07-字体の根拠とする資料) |
| 官報正誤の確認 | `text.correctionsSurveyed` | 版の本文について官報正誤を確かめたか。`surveyed`、`unsurveyed` | [HIST-08](../spec/loj-history/v1alpha1/01-history.md#hist-08-本文の状態)、[REB-05](../spec/loj-rebuild/v1alpha1/01-rebuild.md#reb-05-原典の入手経路と記録) |
| 収録範囲 | `coverage` | 収録の網羅性の確認状態（`confirmed`／`unconfirmed`）と既知の欠落。Revisionの数を網羅性の根拠にしない | [HIST-11](../spec/loj-history/v1alpha1/01-history.md#hist-11-収録範囲) |
| 効力の終了 | `termination` | `repealed`、`totallyRevised`、`expired`（自身の規定による失効）。登録台帳には写さない | [HIST-12](../spec/loj-history/v1alpha1/01-history.md#hist-12-効力の終了) |
| Revisionの状態 | `status` | `active`、`retracted`（撤回）、`merged`（統合）、`split`（分割）。撤回等をしても削除しない | [HIST-10](../spec/loj-history/v1alpha1/01-history.md#hist-10-revisionの状態) |
| 外部識別子 | `externalIds` | e-Govの法令ID・法令履歴ID等。版を対象とするものは履歴マニフェスト、Recordを対象とするものは登録台帳に置く | [HIST-09](../spec/loj-history/v1alpha1/01-history.md#hist-09-外部識別子)、[REG-05](../spec/loj-registry/v1alpha1/01-registry.md#reg-05-外部識別子) |

## 時点値

| 用語 | 表記 | 意味 | 定義 |
|---|---|---|---|
| 時点値 | TimePoint | 公布・施行・失効等の法的な時点。日付の文字列やnullを直接置かない | [TIME-01](../spec/common/v1alpha1/06-time.md#time-01-時点値の状態)、[CORE-02](../spec/common/v1alpha1/01-overview.md#core-02-ファイルの種類とschemaversion) |
| 時点値の状態 | `state` | `date`（日が確定）、`derived`（規則で計算できる）、`pending`（法令上まだ定まっていない）、`unknown`（調査上不明）、`notApplicable`（該当しない） | [TIME-01](../spec/common/v1alpha1/06-time.md#time-01-時点値の状態) |
| 原表記 | `raw` | 原典の表記（和暦・漢数字等）。正規化した値で置き換えない | [TIME-02](../spec/common/v1alpha1/06-time.md#time-02-date)、[REG-03](../spec/loj-registry/v1alpha1/01-registry.md#reg-03-番号主張) |
| 精度 | `precision` | `date`の値の精度（`day`／`month`／`year`）。日に満たない値は、確定日として順序の比較に使わない。loj-history/v1alpha2のHIST-06・HIST-12とcommon/v1alpha3のCLREF-02は、時点の区間として順序の比較に使う | [TIME-02](../spec/common/v1alpha1/06-time.md#time-02-date) |
| 確定日 | — | 精度が日の`date`、または`base`が確定日である`derived`。確定日でない時点値は、確定日として順序の比較に使わない。loj-history/v1alpha2のHIST-06・HIST-12とcommon/v1alpha3のCLREF-02は、精度が月・年の`date`を時点の区間として順序の比較に使う | [TIME-03](../spec/common/v1alpha1/06-time.md#time-03-derivedとcalc) |
| 時点の区間 | — | 精度が月の`date`はその月の最初の日から最後の日まで、年の`date`はその年の1月1日から12月31日まで、確定日はその日だけの日付の範囲。区間が重ならなければ順序が決まり、重なれば決まらない。確定日の定義は変えない。common/v1alpha3で定める | [TIME-03](../spec/common/v1alpha3/06-time.md#time-03-derivedとcalc) |
| 計算規則 | `rule`、`base`、`calc` | `derived`の規則の原文、基準の時点、機械が読める計算（`sameDay`、`nextDay`、`afterElapsed`） | [TIME-03](../spec/common/v1alpha1/06-time.md#time-03-derivedとcalc) |
| 委任、確定 | `delegation`、`determinedBy` | `pending`の委任先・条件と、確定させた根拠（施行期日政令等）。確定しても委任の記録を消さない | [TIME-04](../spec/common/v1alpha1/06-time.md#time-04-pendingと確定) |
| 公布の時点 | `promulgated` | 関係の起点の法令（改正法令等）の公布の時点（TimePoint）。終点の履歴マニフェストの関係に記録する。同じ起点の関係どうしの一致をL4の時点の整合で検査する | [HIST-03](../spec/loj-history/v1alpha1/01-history.md#hist-03-関係と内訳)、[XREF-06](../spec/common/v1alpha1/10-cross-record.md#xref-06-公布の時点の整合) |
| 遡及の根拠 | `retroactive` | 関係の内訳が、公布・基礎状態より前の施行時点を持つことの根拠（規定の原文と箇所）。あれば順序の警告を出さない | [HIST-03](../spec/loj-history/v1alpha1/01-history.md#hist-03-関係と内訳)、[HIST-06](../spec/loj-history/v1alpha1/01-history.md#hist-06-版の時間の情報と順序) |
| sameAs | `sameAs` | 同じ時点を定める他のRecordのRevisionを指す補助。L4の時点の整合で検査する | [TIME-07](../spec/common/v1alpha1/06-time.md#time-07-sameas)、[XREF-03](../spec/common/v1alpha1/10-cross-record.md#xref-03-時点の整合) |

## 根拠と同定

| 用語 | 表記 | 意味 | 定義 |
|---|---|---|---|
| 原典、原典資料 | — | 本文や判断の根拠となる資料。版の本文の字体の根拠は公布された本文。官報と官報正誤のほか、v1alpha2では公布に用いた布告等の配布本・指定別冊を含む | [GLYPH-07（v1alpha2）](../spec/loj-glyphs/v1alpha2/01-glyphs.md#glyph-07-字体の根拠とする資料)、[GLYPH-07（v1alpha1）](../spec/loj-glyphs/v1alpha1/01-glyphs.md#glyph-07-字体の根拠とする資料)、[REB-05](../spec/loj-rebuild/v1alpha1/01-rebuild.md#reb-05-原典の入手経路と記録) |
| 官報、御署名原本 | — | 官報への掲載で公布された法令では官報が公布された本文。御署名原本は官報を入手できないときに本文を起こせる資料で、字体の照合には使えない | [GLYPH-07（v1alpha2）](../spec/loj-glyphs/v1alpha2/01-glyphs.md#glyph-07-字体の根拠とする資料)、[GLYPH-07（v1alpha1）](../spec/loj-glyphs/v1alpha1/01-glyphs.md#glyph-07-字体の根拠とする資料)、[REB-05](../spec/loj-rebuild/v1alpha1/01-rebuild.md#reb-05-原典の入手経路と記録) |
| Source | `sources`、`kind` | 出典の資料。種類は`promulgation`、`officialCorrection`、`index`、`egov`、`other`。履歴v1alpha2では外部資料を`artifacts`で固定する | [TYPE-02](../spec/common/v1alpha1/05-types.md#type-02-source) |
| 資料の実体 | Artifact、`digest` | 資料の全部または一部のバイト列。保存先によらずSHA-256で識別する。出典から同じ資料の実体を指せる | [TYPE-02・03](../spec/common/v1alpha3/05-types.md) |
| 照合記録 | `collation.yaml` | ノードと資料の箇所を対応付け、人の確認と任意の翻字を記録する版ごとの正本 | [COLL-01](../spec/loj-collation/v1alpha1/01-collation.md) |
| Evidence | `evidence`、`locator` | 主張の出典。Sourceの`id`と、資料の中の箇所の原文表記の組。組13の[字体注記](../spec/loj-glyphs/v1alpha3/01-glyphs.md)では、`artifacts`でそのSourceの実体も指定できる | [TYPE-03](../spec/common/v1alpha1/05-types.md#type-03-evidence) |
| 確認状態 | Verification、`verification.state` | `unverified`（未確認）、`confirmed`（確認済み）、`disputed`（疑義あり）、`retracted`（撤回） | [TYPE-04](../spec/common/v1alpha1/05-types.md#type-04-verification) |
| 確認済みの主張 | — | `verification.state: confirmed`の主張。箇所付きのEvidenceを一つ以上持つ。出典の内容が裏付けるかは機械で判定しない | [TYPE-05](../spec/common/v1alpha1/05-types.md#type-05-確認済みの主張の根拠) |
| 対象範囲 | Scope、`text`、`nodes` | 関係・条件が及ぶ範囲。`text`は改め文等の原文のまま、`nodes`は同じcommitの版のノードIDの補助 | [TYPE-06](../spec/common/v1alpha1/05-types.md#type-06-scope)、[TYPE-07](../spec/common/v1alpha1/05-types.md#type-07-scopeとノードの照合)、[TYPE-08](../spec/common/v1alpha1/05-types.md#type-08-scopeのノードの記録版) |
| 表示用の値 | `law.number`、`law.promulgatedAt`、`label`、`names`、`supplements[].title`等 | 各種類の要件が表示用と定める値（CORE-02の一覧は例示）。根拠・参照の解決・同一性の判断（同定）・順序の決定に使わない。common/v1alpha2までは版パッケージの`law`に置く法令番号と公布日だけを指し、common/v1alpha3でRecordRef・履歴マニフェスト・登録台帳の`label`と名称を含めて[CORE-02](../spec/common/v1alpha3/01-overview.md#core-02-ファイルの種類とschemaversion)にまとめた。正は採用中の番号主張と関係の`promulgated`。番号の食い違いはL4の表示の整合で警告とする | [CORE-02](../spec/common/v1alpha1/01-overview.md#core-02-ファイルの種類とschemaversion)（common/v1alpha3は[CORE-02](../spec/common/v1alpha3/01-overview.md#core-02-ファイルの種類とschemaversion)）、[MAN-01](../spec/v1alpha2/02-manifest.md#man-01-lawyamlの形)（`loj/v1alpha4`は[MAN-01](../spec/v1alpha4/02-manifest.md#man-01-lawyamlの形)）、[XREF-05](../spec/common/v1alpha1/10-cross-record.md#xref-05-表示の整合) |
| 番号主張 | `numbers` | 法令番号についての、出典付きの主張。`state`（`exists`等）、原表記、構造化した値、`decision`を持つ | [REG-03](../spec/loj-registry/v1alpha1/01-registry.md#reg-03-番号主張) |
| 採否 | `decision` | 番号主張の`adopted`（採用）、`pending`（保留）、`retracted`（撤回）。採用は同時に一つまで | [REG-03](../spec/loj-registry/v1alpha1/01-registry.md#reg-03-番号主張) |
| supersedes | `supersedes` | 訂正後の番号主張から訂正前の主張を指す。訂正前の主張は削除しない | [REG-04](../spec/loj-registry/v1alpha1/01-registry.md#reg-04-訂正と履歴) |
| 名称 | `names`、`kind` | 題名と別に法令を指して使われる名前。`abbreviation`（法令略称）と`commonName`（通称）。出典付きで登録台帳のRecordに置き、参照の解決に使わない。`loj-registry/v1alpha2`で定める | [REG-06](../spec/loj-registry/v1alpha2/01-registry.md#reg-06-名称) |
| 同一性 | `identity` | Recordが指す対象の確認。資料・調査の記録と確認状態 | [REG-02](../spec/loj-registry/v1alpha1/01-registry.md#reg-02-recordのファイル) |
| 仮登録 | `status: provisional` | 同一性が未確定の登録。IDはこの段階で発行し、確定しても変えない | [REG-02](../spec/loj-registry/v1alpha1/01-registry.md#reg-02-recordのファイル)、[RID-01](../spec/loj-registry/v1alpha1/02-record-ids.md#rid-01-新しいrecord-idの発行) |
| Recordの状態 | `status` | `provisional`、`active`、`merged`（統合）、`split`（分割）、`withdrawn`（撤回）。登録の状態であり、効力の終了ではない | [REG-02](../spec/loj-registry/v1alpha1/01-registry.md#reg-02-recordのファイル)、[RID-05](../spec/loj-registry/v1alpha1/02-record-ids.md#rid-05-統合分割撤回) |
| 本文の取得状況 | `collection.state`（登録台帳） | `collected`（法令リポジトリに本文がある）、`notCollected`（取得していない）、`nonexistentConfirmed`（本文が存在しないことを確認した） | [REG-02](../spec/loj-registry/v1alpha1/01-registry.md#reg-02-recordのファイル) |
| 別名 | `aliases` | 旧リポジトリの以前の名前。旧リポジトリの名前を含む値（旧本文のリンク等）をRecord IDに読み替えることにだけ使う。共通の型のv1alpha3では、本仕様のデータの参照の値（RecordRef、固定参照、条項参照の印）の解決に使わない（VAL-03） | [REG-02](../spec/loj-registry/v1alpha1/01-registry.md#reg-02-recordのファイル)、[REB-02](../spec/loj-rebuild/v1alpha1/01-rebuild.md#reb-02-idの維持) |

## 文字

| 用語 | 表記 | 意味 | 定義 |
|---|---|---|---|
| コードポイント列の保持 | — | 原典から選んだ字をUnicodeのコードポイント列のまま保持すること。正規化（NFC等）を正本に適用しない | [CHAR-01](../spec/common/v1alpha1/02-characters.md#char-01-コードポイント列の保持) |
| 統合漢字、CJK互換漢字 | U+F900〜U+FAFF、U+2F800〜U+2FA1F | 互換漢字は正規化で統合漢字に変わるため、特に注意する。本文の互換漢字には字体注記が要る。本仕様の互換漢字は、この範囲の字のうち正規分解を持つもの（Unicode 15.1）である。範囲にあって正規分解を持たない12字は、統合漢字として扱う（GLYPH-11に一覧がある） | [CHAR-01](../spec/common/v1alpha1/02-characters.md#char-01-コードポイント列の保持)、[GLYPH-11](../spec/loj-glyphs/v1alpha1/01-glyphs.md#glyph-11-互換漢字と異体字セレクタの注記)、[VAL-08](../spec/common/v1alpha1/03-validation.md#val-08-unicodeの版) |
| 異体字セレクタ、IVS | Variation Selector、`ivd`（字体注記） | 字形を指定する符号。原典に対応して記録したものを保持し、自動で付け外ししない。付けた字の注記には、使ったIVDのコレクションと並びを`ivd`に書く | [CHAR-03](../spec/common/v1alpha1/02-characters.md#char-03-異体字セレクタ)、[GLYPH-06](../spec/loj-glyphs/v1alpha1/01-glyphs.md#glyph-06-コードポイントの選択基準) |
| 踊り字 | 々、〻、ゝ、〳〵等 | 原典に印刷された記号のまま転記し、展開しない | [CHAR-02](../spec/common/v1alpha1/02-characters.md#char-02-字体の自動変換の禁止)、[GLYPH-08](../spec/loj-glyphs/v1alpha1/01-glyphs.md#glyph-08-踊り字) |
| 〓（ゲタ） | U+3013 | 判読困難・符号化不能の字の代わりに本文に置く字。本文の〓にはすべて注記が要る | [GLYPH-03](../spec/loj-glyphs/v1alpha1/01-glyphs.md#glyph-03-本文に置く字)、[GLYPH-02](../spec/loj-glyphs/v1alpha1/01-glyphs.md#glyph-02-注記する場合) |
| 字体注記の種類 | `kind` | `ambiguous`、`illegible`、`unencodable`、`literal`、`spacing`、`variance`、`sourceEdit`、`selected` | [GLYPH-02](../spec/loj-glyphs/v1alpha1/01-glyphs.md#glyph-02-注記する場合) |
| 字の決め方 | `basis`（字体注記） | `ambiguous`の字の選び方と、`illegible`の字をほかの原典資料で読めた字で置いたか（`otherSource`）。`unifiedDefault`、`otherSource`、`sameSource`、`provisional`、`undetermined` | [GLYPH-05](../spec/loj-glyphs/v1alpha1/01-glyphs.md#glyph-05-注記の内容)、[GLYPH-06](../spec/loj-glyphs/v1alpha1/01-glyphs.md#glyph-06-コードポイントの選択基準) |
| 注記の位置 | `node`、`field`、`offset`、`recorded` | ノードIDと、そのノード自身の本文の中のコードポイント単位の位置で字を指す | [GLYPH-04](../spec/loj-glyphs/v1alpha1/01-glyphs.md#glyph-04-注記の位置) |
| 見え消し | `kind: sourceEdit` | 原典の中で印刷を消して書き直した箇所。訂正後の字句を本文に置く | [GLYPH-09](../spec/loj-glyphs/v1alpha1/01-glyphs.md#glyph-09-原典の中の訂正) |
| 下書きの資料 | — | 本文の下書きに使った機械可読の資料（e-Gov等）。字体を決められないときの仮の字に使う | [GLYPH-06](../spec/loj-glyphs/v1alpha1/01-glyphs.md#glyph-06-コードポイントの選択基準) |
| 派生処理 | — | 新字体への統一、正規化、検索用の統合等、正本とは独立した処理。結果を正本に書き戻さない | [CHAR-05](../spec/common/v1alpha1/02-characters.md#char-05-派生処理の分離) |

## 変更

| 用語 | 表記 | 意味 | 定義 |
|---|---|---|---|
| 正本のデータのファイル | — | 法令リポジトリの`history.yaml`、`rebuild.yaml`、`versions/`の下のファイルと、登録台帳のリポジトリの`space.yaml`、`records/`の下のファイル。正本ブランチのそれ以外のファイル（CIの設定、生成器、文書等）は正本のデータの外のファイルで、どの種類の変更検査の対象にもならない。正本のデータのファイルを変えないcommitは`auxiliary`と宣言する。正本のデータのファイルのGitのモードは`100644`（実行可能でない通常のファイル）に限り、モードだけの変更もファイルの変更に当たる | [CHG-01](../spec/common/v1alpha1/07-changes.md#chg-01-変更の種類)、[CHG-02](../spec/common/v1alpha1/07-changes.md#chg-02-種類ごとの検査) |
| 変更の種類 | `LoJ-Change` | 正本の各commitが宣言する種類。`format`、`correction`、`officialCorrection`、`restoration`、`metadata`、`revisionAdd`、`revisionFix`、`migration`、`auxiliary` | [CHG-01](../spec/common/v1alpha1/07-changes.md#chg-01-変更の種類) |
| 書式変更 | `format` | ASTが変わらない表現の変更（書式・マーカー・ファイル分割） | [CHG-01](../spec/common/v1alpha1/07-changes.md#chg-01-変更の種類)、[CHG-02](../spec/common/v1alpha1/07-changes.md#chg-02-種類ごとの検査) |
| 記録訂正 | `correction` | LoJの転記・復元の誤りを原典に照らして直す。Revisionは変わらない | [CHG-01](../spec/common/v1alpha1/07-changes.md#chg-01-変更の種類) |
| 官報正誤 | `officialCorrection` | 官報正誤による公布本文の訂正の反映。法令の改正ではない | [CHG-01](../spec/common/v1alpha1/07-changes.md#chg-01-変更の種類) |
| 復元の進展 | `restoration` | 欠落していた本文を補う | [CHG-01](../spec/common/v1alpha1/07-changes.md#chg-01-変更の種類) |
| 状態の追加、状態の訂正 | `revisionAdd`、`revisionFix` | 新しい改正による版の追加と、状態の取り違えの訂正（撤回・統合・分割）。法令の改正に当たるのは`revisionAdd`だけ | [CHG-01](../spec/common/v1alpha1/07-changes.md#chg-01-変更の種類) |
| 仕様の版の移行 | `migration` | すべての版パッケージを同じcommitで別のschemaVersionへ変換する。v1alpha4の対応は意味ASTの版名だけを変える | [AST-03](../spec/v1alpha4/06-semantic-model.md#ast-03-旧版からのastの対応表)、[CHG-01・02](../spec/common/v1alpha3/07-changes.md) |
| 変更検査 | — | 変更前後の二つの記録版を比べ、宣言した種類のとおりかを確かめる検査。適合レベルとは別に報告する | [CHG-02](../spec/common/v1alpha1/07-changes.md#chg-02-種類ごとの検査)、[CHG-05](../spec/common/v1alpha1/07-changes.md#chg-05-適合との関係) |
| 旧履歴の境界、旧履歴のcommit | `legacyBoundary`（適合ケースの索引） | 旧リポジトリのcommitの上に始めた正本ブランチで、最初のcommitの親である旧リポジトリのcommit。変更検査が任意の入力として受け取り、ファイルやtrailerの有無から推定しない。境界と、境界から親を辿って到達できるcommitが旧履歴のcommitで、正本のcommitではなく、変更検査の対象にならない。境界を親とするcommitが正本ブランチの最初のcommitである。再構築報告の`legacy.frozenAt`と同じとは限らない | [CHG-03](../spec/common/v1alpha1/07-changes.md#chg-03-種類の宣言)（common/v1alpha3では[CHG-07](../spec/common/v1alpha3/07-changes.md#chg-07-変更検査の入力と範囲)）、[REB-08](../spec/loj-rebuild/v1alpha1/01-rebuild.md#reb-08-既存の参照の維持と旧形式) |
| trailer | `LoJ-Change`、`LoJ-Revisions`、`LoJ-Reviewed` | commitメッセージの末尾に置く種類と対象の版の宣言と、人のレビューの記録 | [CHG-03](../spec/common/v1alpha1/07-changes.md#chg-03-種類の宣言) |
| 人のレビューの記録 | `LoJ-Reviewed` | ASTを生成できない版の書式の変換を、人がレビューしたことの記録のtrailer。値はレビューの所在 | [CHG-04](../spec/common/v1alpha1/07-changes.md#chg-04-astを生成できない版) |

## 参照

| 用語 | 表記 | 意味 | 定義 |
|---|---|---|---|
| Record参照 | RecordRef | Recordを登録空間とRecord IDの組で指す。URLでは指さない | [TYPE-01](../spec/common/v1alpha1/05-types.md#type-01-recordref)、[FIXREF-01](../spec/common/v1alpha1/08-references.md#fixref-01-参照の種類と構造化形式) |
| Revision参照 | RevisionRef、`loj:<space>/<record>/<revision>` | 「この法令のこの状態」を指す。記録訂正等で指す内容は変わり得る。ノードを付けられない | [FIXREF-01](../spec/common/v1alpha1/08-references.md#fixref-01-参照の種類と構造化形式)、[FIXREF-05](../spec/common/v1alpha1/08-references.md#fixref-05-revision参照の解決) |
| 固定参照 | FixedRef、`…@<commit>`、`…@<commit>#<node>` | 正本のcommitまで固定した参照。指す記録版は変わらない。ノードを指せるのは固定参照だけ | [FIXREF-01](../spec/common/v1alpha1/08-references.md#fixref-01-参照の種類と構造化形式)、[FIXREF-03](../spec/common/v1alpha1/08-references.md#fixref-03-固定参照の解決)、[FIXREF-07](../spec/common/v1alpha1/08-references.md#fixref-07-ノードの指定) |
| 文字列表記 | `loj:` | データの外で参照を引用する表記（Record参照は`loj:<space>/<record>`）。URIスキームの登録を前提にしない。適合ケースの期待結果の参照もこの表記で書く | [FIXREF-02](../spec/common/v1alpha1/08-references.md#fixref-02-文字列表記) |
| 印（L2の参照の印） | `[語句](lojref:…)` | 本文の語句に付けて、同じ版パッケージのノードを指すインラインのMarkdownリンク。リンク先は`law.id`を除いたノードID（相対形）で、範囲は`..`で両端をつなぐ。意味ASTの`text`では、リンクのテキストだけを残す。印を付けるかは任意で、L2の合格は印を付けた参照の解決だけを示す | [REF-02](../spec/v1alpha3/08-references.md#ref-02-印の構文)、[AST-01](../spec/v1alpha3/06-semantic-model.md#ast-01-意味astの形) |
| 条項参照 | `lojxref:`、`clauseReferences` | 同じ登録空間のRecord、版、ノードまたは範囲を指す本文の印。版の指定がなければ、ノードは参照元の施行時点の候補で調べる | [REF-09](../spec/v1alpha4/08-references.md)、[XREF-04・07〜09](../spec/common/v1alpha3/10-cross-record.md) |
| 表示語句 | — | 印のリンクのテキスト。法文の語句であり、印を除いた`text`に残る。L2の参照の位置（`from`）は、表示語句の位置と長さで示す | [REF-07](../spec/v1alpha3/08-references.md#ref-07-l2の判定と結果) |
| L2の参照の結果 | `nodeReferences`、`resolved`・`error`・`undetermined` | 印ごとの結果。L1が合格でないときは、参照先を判定できず`undetermined`とする。法令リポジトリを入力とするときは、印のある版を`revision`で示す（common/v1alpha3の[VAL-04](../spec/common/v1alpha3/03-validation.md#val-04-結果の値)）。固定参照の解決の結果（`references`）とは別に報告する | [REF-07](../spec/v1alpha3/08-references.md#ref-07-l2の判定と結果)、[CONF-01](../spec/common/v1alpha2/04-conformance.md#conf-01-適合ケース) |
| 解決の結果 | 解決済み、未取得、解決の誤り | 参照を解決した結果。未取得を不存在とみなさない | [FIXREF-06](../spec/common/v1alpha1/08-references.md#fixref-06-解決できない場合) |
| 不存在確認済み | `nonexistentConfirmed` | Record間の参照の結果の一つ。参照先のRecordが登録台帳で`status: withdrawn`（法令として存在しないことを確認して登録を撤回した）である。登録台帳にないIDは未取得とし、不存在確認済みにしない | [VAL-06](../spec/common/v1alpha1/03-validation.md#val-06-l4の区分)、[XREF-01](../spec/common/v1alpha1/10-cross-record.md#xref-01-関係の解決)、[REG-02](../spec/loj-registry/v1alpha1/01-registry.md#reg-02-recordのファイル) |
| 候補 | `candidates` | Record間の参照の結果の一つ。参照先のRecordが登録台帳で`status: split`（分割した）であり、`replacedBy`の各項目のRecordを候補として挙げる。解決済みにせず、判定不能として数える | [VAL-06](../spec/common/v1alpha1/03-validation.md#val-06-l4の区分)、[XREF-01](../spec/common/v1alpha1/10-cross-record.md#xref-01-関係の解決)、[REG-02](../spec/loj-registry/v1alpha1/01-registry.md#reg-02-recordのファイル) |
| 確定した関係 | — | `status: active`で、`verification.state`が`confirmed`の関係 | [XREF-01](../spec/common/v1alpha1/10-cross-record.md#xref-01-関係の解決) |
| 関係の整合 | `relationConsistency` | L4の区分の一つ。全部改正後のRecordの`totallyRevises`が指す関係が、旧Recordの履歴マニフェストにあり、種類・状態・起点が合うか | [XREF-02](../spec/common/v1alpha1/10-cross-record.md#xref-02-関係の整合) |

## 派生ビュー

| 用語 | 表記 | 意味 | 定義 |
|---|---|---|---|
| historyブランチ | `history` | 選択規則で選んだ版を施行日の順にcommitとして積む派生ビューの一例 | [VIEW-01](../spec/common/v1alpha1/09-views.md#view-01-定義と一方向性)、[付録A（参考）](../spec/common/v1alpha1/appendix-a-history-branch.md) |
| 生成器 | — | 正本の記録版から派生ビューを機械的に作るプログラム。同じ入力から同じビューを作る | [VIEW-01](../spec/common/v1alpha1/09-views.md#view-01-定義と一方向性)、[VIEW-03](../spec/common/v1alpha1/09-views.md#view-03-決定性と生成元の記録) |
| ビューの単位 | — | 派生ビューの形式で個々に参照できるまとまり（Gitの形式ではcommit、Webの表示ではページ等）。生成元を記録し、固定参照として案内しない | [VIEW-03](../spec/common/v1alpha1/09-views.md#view-03-決定性と生成元の記録)、[VIEW-04](../spec/common/v1alpha1/09-views.md#view-04-参照の区別) |
| 選択規則 | `LoJ-View-Rule`（付録Aの形式） | 版を一本の列に並べるときの明示した規則。除いた版と、列に含めた版の未確定の施行条件・適用の条件・併存する版は、ビューで示す | [VIEW-02](../spec/common/v1alpha1/09-views.md#view-02-選択規則と主張の限界)、[付録A（参考）](../spec/common/v1alpha1/appendix-a-history-branch.md) |
| 索引ファイル | `INDEX.md` | historyブランチの形式（付録A）で、ビューの選択規則、除いた版と理由、列に含めた版の注記、ビューに含まれない情報を書くファイル。規範ではない | [付録A（参考）](../spec/common/v1alpha1/appendix-a-history-branch.md)、[VIEW-02](../spec/common/v1alpha1/09-views.md#view-02-選択規則と主張の限界) |
| 版間差分 | — | 二つの版の本文の変化。改正関係（どの改正がどこを改正したか）とは一致しないことがある | [VIEW-05](../spec/common/v1alpha1/09-views.md#view-05-版間差分) |

## 再構築

再構築報告の項目は両版で共通である。[v1alpha1](../spec/loj-rebuild/v1alpha1/01-rebuild.md)は版パッケージを`loj/v1alpha2`に指定し、[v1alpha2](../spec/loj-rebuild/v1alpha2/01-rebuild.md)は、組1・4を除くどの組にも付けられ、その組の版を使う（[再構築報告の版](../spec/README.md#再構築報告の版)）。

| 用語 | 表記 | 意味 | 定義 |
|---|---|---|---|
| 再構築 | — | 旧リポジトリのRecordを、原典から履歴マニフェスト・版パッケージ・字体注記へ作り直して移す作業。旧本文は本文の根拠にせず、下書きにだけ使える | [REB-01](../spec/loj-rebuild/v1alpha1/01-rebuild.md#reb-01-対象と新しい版で書くこと)、[REB-03](../spec/loj-rebuild/v1alpha1/01-rebuild.md#reb-03-本文の出どころ) |
| 凍結 | `legacy.frozenAt` | 旧リポジトリの規定のブランチをその時点で止め、以後pushしないこと。旧commitは到達できるように保つ | [REB-02](../spec/loj-rebuild/v1alpha1/01-rebuild.md#reb-02-idの維持)、[REB-08](../spec/loj-rebuild/v1alpha1/01-rebuild.md#reb-08-既存の参照の維持と旧形式)、[REBR-02](../spec/loj-rebuild/v1alpha1/02-report.md#rebr-02-項目) |
| 資料の確認結果 | `sourceChecks`、`glyphPreservation` | 旧リポジトリから移したときに、使った資料が旧字体・異体字を保持しているかを確かめた記録。loj-rebuild/v1alpha1では各項目が`glyphPreservation`（`preserved`、`normalized`、`unknown`）を持つ。v1alpha2では値をSourceの`glyphPreservation`にだけ置き、項目は確かめた根拠だけを持つ（[REBR-03](../spec/loj-rebuild/v1alpha2/02-report.md#rebr-03-資料の確認結果)） | [REBR-03](../spec/loj-rebuild/v1alpha1/02-report.md#rebr-03-資料の確認結果) |
| 字体の保持 | `glyphPreservation`（Source） | 資料が旧字体・異体字を保持しているか。`preserved`、`normalized`、`unknown`。GLYPH-10の条件はこれで確かめる | [TYPE-02](../spec/common/v1alpha1/05-types.md#type-02-source)、[GLYPH-10](../spec/loj-glyphs/v1alpha1/01-glyphs.md#glyph-10-照合状態との関係) |
| 旧commitとの対応 | `mappings` | 旧リポジトリの各commitと、対応するRevisionの一覧。対応しないcommitも省略しない | [REBR-04](../spec/loj-rebuild/v1alpha1/02-report.md#rebr-04-旧commitとの対応と未再構築の改正) |
| 未再構築の改正 | `pending`（再構築報告） | 旧リポジトリにあるが、まだ再構築していない改正 | [REBR-04](../spec/loj-rebuild/v1alpha1/02-report.md#rebr-04-旧commitとの対応と未再構築の改正) |
| 原典と旧本文の差 | `differences`、`class` | `wording`（文言）、`structure`（構造）、`omission`（欠落）、`glyph`（字体だけ） | [REBR-05](../spec/loj-rebuild/v1alpha1/02-report.md#rebr-05-原典と旧本文の差) |

## 適合と検査

| 用語 | 表記 | 意味 | 定義 |
|---|---|---|---|
| 要求レベル | MUST、MUST NOT、SHOULD、MAY | 必須、禁止、推奨、任意。示さない文は定義または説明 | [規範仕様の入口](../spec/README.md#要求レベル) |
| 要件ID、系列 | `## <ID> <名前>`、例: `HIST-04` | 要件ごとのID。接頭辞（系列）は一つのディレクトリに属する。版ごとに意味を持つ | [規範仕様の入口](../spec/README.md#要件id) |
| 規則 | `rule` | 診断で報告する要件ID。実装固有の`code`・`message`・`severity`とは区別する | [VAL-07](../spec/common/v1alpha1/03-validation.md#val-07-規則と診断) |
| 診断 | — | 検査器が報告する違反等。規則と、規則を定める版のschemaVersion（共通の要件は`common/<版>`）を示す | [VAL-07](../spec/common/v1alpha1/03-validation.md#val-07-規則と診断) |
| 検査器 | validator | 正本を規範に照らして検査する実装。このリポジトリのCIは検査器ではない | [CONTRIBUTING](../CONTRIBUTING.md#検査)、[実装ガイド](implementation-guide.md) |
| 適合レベル | L0〜L4 | L0 ファイル形式・Manifest・Markdown構文、L1 法令の構造、L2 法令内の参照（`loj/v1alpha3`以降で正式。`loj/v1alpha2`の組では予約）、L3 原典・履歴、L4 他法令との整合。各レベルを独立に判定し、上位の合格から下位の合格を推論しない | [VAL-01](../spec/common/v1alpha1/03-validation.md#val-01-適合レベルの定義)、[VAL-02](../spec/common/v1alpha1/03-validation.md#val-02-独立した判定) |
| 区分 | `category` | L3・L4を分けた検査の単位。L3は`historyStructure`（履歴構造）、`evidence`（根拠）、`sourceMatch`（原典照合）。L4は`relationResolution`（関係の解決）、`relationConsistency`（関係の整合）、`timeConsistency`（時点の整合）、`displayConsistency`（表示の整合）、`clauseReference`（条項参照の解決） | [VAL-05](../spec/common/v1alpha1/03-validation.md#val-05-l3の区分と主張)、[VAL-06](../spec/common/v1alpha1/03-validation.md#val-06-l4の区分) |
| 要件の適用対象 | — | 要件を適用する対象（データ、入力者、実装）。特定の機能を対象とする要件は、その機能を提供する実装にだけ適用する。法令リポジトリの運用の手順と仕様の資料の管理は、規範ではない | [規範仕様の入口](../spec/README.md#要件の適用対象) |
| 名宛人、確かめ方 | — | 要求を満たす者（データ、入力者、実装、仕様の資料）と、確かめる方法（機械検査、原典照合、レビュー、適合ケース、実装の試験）。合格は機械検査の要求だけを示す | [CONF-02](../spec/common/v1alpha1/04-conformance.md#conf-02-レベルごとの適合の主張)、[VAL-07](../spec/common/v1alpha1/03-validation.md#val-07-規則と診断)、[要件との対応表](coverage.md#要件の名宛人と確かめ方) |
| 正式、予約 | — | 正式は本版で合格を宣言できるもの。予約は将来の版で定めるもので、合格を主張できない（原典照合と条項参照の解決は`common/v1alpha3`で正式。L2は`common/v1alpha1`の組で予約、`common/v1alpha2`以降で正式。`common/v1alpha3`には予約の区分がなく、VAL-05・VAL-06の表は「本版での扱い」の列を持たない） | [VAL-01](../spec/common/v1alpha1/03-validation.md#val-01-適合レベルの定義)、[VAL-05](../spec/common/v1alpha1/03-validation.md#val-05-l3の区分と主張)、[VAL-06](../spec/common/v1alpha1/03-validation.md#val-06-l4の区分) |
| 原典照合 | `sourceMatch` | 版の本文と固定した原典資料の一致を確かめるL3の区分。翻字との一致と人の確認だけの件数を分けて示す | [SRCM-01](../spec/common/v1alpha3/12-source-match.md#srcm-01-l3の原典照合) |
| 結果の値 | 合格、不合格、対象なし、未完了（`pass`、`fail`、`notApplicable`、`incomplete`） | 各レベル・区分の結果。対象なし・未完了を合格とみなさない | [VAL-04](../spec/common/v1alpha1/03-validation.md#val-04-結果の値) |
| 処理不能 | — | 読めない入力（ファイルのバイトを得られない入力。厳密なUTF-8でないバイトは違反であり、これに当たらない）、知らないschemaVersion（知っている種類の知らない版と、バイトやYAMLのデータモデルの違反のあるファイルで`schemaVersion`の行から版を読めないものを含む。後者はcommon/v1alpha3）、対応表にない組み合わせ。検査器が処理しない凍結した版は、知らないschemaVersionとして扱う（common/v1alpha3）。変更検査では、内容を読む判定だけを処理不能とする（common/v1alpha3のCHG-04）。結果は未完了とし、不合格にしない。理由はschemaVersionの規則の診断で示す。ファイルから版を決められないときは、置き場所の種類の、共通の型の版と組む最も新しい版の規則とする | [VAL-04](../spec/common/v1alpha1/03-validation.md#val-04-結果の値)、[CORE-05](../spec/common/v1alpha1/01-overview.md#core-05-種類ごとの版と対応表)、[CHG-04](../spec/common/v1alpha3/07-changes.md#chg-04-astを生成できない版) |
| 警告、判定不能、保留 | `warning`、`undetermined`、`pending` | 不合格の診断と区別して報告するもの。警告・保留だけなら合格。判定不能があれば未完了（警告しか出さない検査の判定不能を除く） | [VAL-04](../spec/common/v1alpha1/03-validation.md#val-04-結果の値)、[HIST-06](../spec/loj-history/v1alpha1/01-history.md#hist-06-版の時間の情報と順序) |
| 適合ケース、適合データ | `conformance/` | 索引を入口とする固定の入力と期待結果。期待結果は規範から人が書き、検査器の出力を写さない | [CONF-01](../spec/common/v1alpha1/04-conformance.md#conf-01-適合ケース) |
| スイート | `suite` | 索引ごとの適合ケースの集まり（例: `loj-history/v1alpha1`）。スイートごとに、期待結果が前提とする対応表の組を定める。common/v1alpha3では、ケースをその組だけを処理するものとして判定する | [適合ケースが前提とする組](../spec/README.md#適合ケースが前提とする組)、[CONF-05](../spec/common/v1alpha3/04-conformance.md#conf-05-適合ケースが前提とする組) |
| 正例、負例 | `valid/`、`invalid/` | 成功するケースと失敗するケース。負例の期待結果は期待する規則の診断の集合で、位置の定まる診断は位置も持てる。版パッケージのL0の正例は意味ASTを持たず、L0の合格を挙げる | [CONF-01](../spec/common/v1alpha1/04-conformance.md#conf-01-適合ケース)、common/v1alpha3では[CONF-03](../spec/common/v1alpha3/04-conformance.md#conf-03-期待結果の形) |
| 規範のケース、参考のケース | normative、informative | 参考のケースの成否を、正式なレベルの結果に混ぜない | [CONF-01](../spec/common/v1alpha1/04-conformance.md#conf-01-適合ケース)、[CONF-02](../spec/common/v1alpha1/04-conformance.md#conf-02-レベルごとの適合の主張) |
| DDR | Design Decision Record | 設計判断の記録。規範ではないが、判断の理由を引くときに参照する | [設計判断](design-decisions/README.md) |

## 取り違えやすい用語

同じ語や似た語が、別の意味で使われる箇所がある。

| 語 | 区別 |
|---|---|
| 版 | 「版」「Revision」は法令の一つの状態で、「版パッケージ」の「版」もこれに当たる。「仕様の版」はschemaVersion（`loj/v1alpha2`等）。「記録版」は正本のcommitにおける記録の内容。一つのRevisionに、記録訂正のたびに新しい記録版ができる |
| 起点 | Revisionの起点（`origin`。`basedOn`を持たない最初の状態）と、関係の起点（`from`。改正法令等の関係を定める側）は別の概念である |
| 記録訂正と官報正誤 | 記録訂正（`correction`）はLoJの記録の誤りを直す。官報正誤（`officialCorrection`）は公布された本文の訂正を反映する。どちらも法令の改正ではなく、新しいRevisionを作らない |
| Revision参照と固定参照 | Revision参照は正本ブランチの最新の記録版に解決し、指す内容が変わり得る。固定参照は指定のcommitの記録版に解決し、変わらない。ノードを指せるのは固定参照だけ |
| ノードIDと条の同一性 | ノードIDは番号から作る版の中の位置であり、「同じ条」であることを主張しない。番号の訂正や繰上げで、同じIDが別の規定を指すことがある |
| 撤回 | 関係・Revision・番号主張・確認状態の`retracted`は撤回。登録台帳のRecordの撤回は`withdrawn` |
| 登録台帳の状態と効力の終了 | 登録台帳の`status`は登録の状態。廃止・失効は履歴マニフェストの`termination`で表し、登録台帳には写さない |
| `pending` | 時点値では「法令上まだ定まっていない」。番号主張の`decision`では「保留」。再構築報告では「未再構築の改正」。診断の`class`では「保留」 |
| `unknown` | 時点値では「調査上不明」。番号主張の`state`、`basedOn`、資料の性質（Sourceの`glyphPreservation`、loj-rebuild/v1alpha1の`sourceChecks.glyphPreservation`）でもそれぞれ「不明」を表す。いずれも推測で値を補わない |
| `glyphs`と`glyph`で始まる名前 | `glyphs.yaml`は字体注記のファイル、番号主張の`glyphs`は`raw`の字体注記（注記の配列）。履歴マニフェストの`text.glyphCheck`は字体の照合状態、`text.glyphNotes`は字体注記のファイルのパス。`glyphPreservation`は資料が字体を保持しているかで、Sourceに置く（GLYPH-10の条件はSourceの値で確かめる）。loj-rebuild/v1alpha1の再構築報告の`sourceChecks`でも同じ値を使うが、v1alpha2の`sourceChecks`には置かない |
| `basis` | Revisionの`basis`は成立根拠（関係と内訳）。字体注記の`basis`は曖昧な字・判読困難な字の本文の字の決め方 |
| `text` | 版パッケージのASTの`text`は本文。履歴マニフェストの`text`は本文の状態。Scopeの`text`は対象範囲の原文、適用条件の`text`は条件の原文。登録台帳の本文の取得状況は`collection`であり、字体注記の`ivd.collection`（IVDのコレクションの名前）とは別である |
| `sources` | 履歴マニフェストと登録台帳の`sources`はSourceの一覧（資料の定義）。Revisionの`text.sources`はEvidenceの一覧（定義した資料の箇所）。版パッケージの`law.yaml`の出典のURIは`sourceUris`であり、資料の定義ではない（凍結した`loj/v1alpha1`の`law.yaml`では`sources`）|
| `state`と`status` | `state`は知識・判断の状態（時点値、適用関係、収録範囲、番号主張、確認状態、本文の取得状況）、`status`は記録の生存の状態（Revision、関係、Record、条の`active`・`retracted`・`deleted`等）。例外として、Revisionの`text.status`は本文の状態（`complete`等）を表す（[DDR-022](design-decisions/022-spec-structure.md)）。番号主張の`decision`は採否で、別の軸である |
| `evidence` | フィールドの`evidence`は根拠（Evidenceの一覧）。L3の区分の`evidence`は、根拠を検査する区分の名前 |
| 未取得と不存在 | 未取得（`notFetched`）はリポジトリ・commit・Recordを取得できなかったこと。不存在確認済み（`nonexistentConfirmed`）は存在しないことを確かめたこと。未取得を不存在とみなさない。登録台帳の`notCollected`（本文を取得していない）からも本文の不存在を推論しない |
| 未完了、判定不能、処理不能 | 未完了はレベル・区分の結果の値。判定不能は個々の検査の結論が出ないことで、違反がなければ区分の結果を未完了にする（警告しか出さない検査の判定不能を除く）。処理不能は入力を扱えないことで、結果は未完了になる |
| 確認状態と適合 | `verification.state: confirmed`は主張の出典を記録したことであり、L3の合格は判断の正しさを保証しない |
| 適合レベルの外の検査 | 変更検査、登録台帳の検査、再構築報告の検査、自身のRecordへの参照の解決は、L0〜L4とは別に報告する |
| ラベル | 可読ラベル・`label`は表示用であり、参照の解決・同一性・順序の決定に使わない |
