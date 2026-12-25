# 検査器の実装者向けガイド

次期仕様の検査器（loj-validator等）を作る人向けの参考である。正解は[規範](../spec/README.md)と固定の適合データであり、`scripts/verify.py`や試作のスクリプトではない。特定の言語の型や整数の上限を、規範に持ち込まない。

## 読む順

1. [規範仕様の入口](../spec/README.md): 規範の範囲、要件IDの付け方、組み合わせて使える版の対応表（CORE-05）。
2. [共通](../spec/common/v1alpha1/01-overview.md): ファイルの種類とschemaVersion、YAMLのデータモデル（CORE-03）、文字（CHAR）、適合レベルと結果（VAL）、共通の型（TYPE）、時点値（TIME）、変更の種類（CHG）、固定参照（FIXREF）、派生ビュー（VIEW）、Record間の検査（XREF）。
3. 種類ごとの要件: [版パッケージ](../spec/v1alpha2/01-overview.md)、[履歴マニフェスト](../spec/loj-history/v1alpha1/01-history.md)、[字体注記](../spec/loj-glyphs/v1alpha1/01-glyphs.md)、[登録台帳](../spec/loj-registry/v1alpha1/01-registry.md)、[再構築](../spec/loj-rebuild/v1alpha1/01-rebuild.md)。
4. 各種類の[JSON Schema](../schemas/)。schemaは閉じており、未知のフィールドを拒否する。schemaで表せない制約は本文の要件にある。

設計の理由は[DDR](design-decisions/README.md)（特にDDR-012〜022）にある。

## 検査と入力

| 検査 | 入力 | 結果の単位 |
|---|---|---|
| L0・L1 | 一つの版パッケージ（`law.yaml`とMarkdown） | 版ごと |
| L2 | 同上 | 版ごと。`loj/v1alpha3`と`common/v1alpha2`の組で正式（REF-02〜REF-07）。印ごとの結果を`nodeReferences`で報告する。`loj/v1alpha2`の組では予約 |
| L3 | 一つのRecordの正本の記録版（`history.yaml`、`versions/`、`glyphs.yaml`） | 区分ごと（`historyStructure`、`evidence`。`sourceMatch`は予約） |
| L4 | 登録台帳と、照合する複数のRecordの履歴マニフェスト | 区分ごと（`relationResolution`、`relationConsistency`、`timeConsistency`。`clauseReference`は予約） |
| 登録台帳の検査 | 登録台帳のリポジトリ | 適合レベルとは別（REG-01） |
| 再構築報告の検査 | `rebuild.yaml`と履歴マニフェスト | 適合レベルとは別 |
| 変更の検査 | 正本の二つのcommitの間の履歴 | commitごと（CHG-02、CHG-03。common/v1alpha3ではCHG-06〜CHG-09も） |
| 参照の解決 | 固定参照・Revision参照と、法令リポジトリ・登録台帳 | 参照ごと（FIXREF-03〜07） |

- 各判定は独立している（VAL-02）。履歴構造の検査は、版パッケージのL1の合格を前提にしない。数字の大きいレベルの合格で、小さいレベルの合格を代用しない。
- 読めない入力、知らないschemaVersion、対応表にない組み合わせは、未完了（`incomplete`）とする。対象なし・未完了を合格とみなさない（VAL-04）。
- 法令リポジトリを入力とするL0〜L2で、`history.yaml`からRevisionの一覧を得られないときは、対象なしとせず未完了とし、`versions/`の下から版を推し量らない（common/v1alpha3の[VAL-04](../spec/common/v1alpha3/03-validation.md#val-04-結果の値)）。`id`や`text.status`が不正な版は、除かずに未完了とし、ほかの版の検査は続ける。版パッケージについての診断には、対象の版を`revision`で示す（同じくVAL-04）。
- 判定の結果には、対象とした記録版（リポジトリと正本のcommit）を記録する（VAL-03）。

## 処理の流れ

1. ファイルのバイトを読み、厳密なUTF-8、BOMなし、NULなし、単独のCRなしを確かめる。
2. YAMLは、JSON互換のデータモデルだけを受け付ける安全な読み込みで読む（CORE-03）。重複キー、タグ、アンカー、エイリアス、merge key、複数文書を拒否する。
3. `schemaVersion`で種類を決め、そのschemaで検査する。知らない値は推測で読み替えない。
4. 種類ごとの意味の検査を行う。版パッケージは、v1alpha1と同じく、CommonMarkの領域、予約コメント、見出しのrankスタック、明示マーカーのスタックから意味ASTを作り、ID・番号・構造を検査する。
5. 履歴マニフェストは、revision_id、時点値、版の順序、成立根拠が参照する関係、版パッケージの配置、本文の状態、効力の終了を検査する（HIST、REV、TIME）。
6. L4では、登録台帳でRecordを解決し、関係・時点の整合を確かめる。解決の結果は、解決済み・未取得・不存在確認済みの三つで報告する。未取得は不合格にしない。
7. 結果を検査の報告の形で出す。報告のschemaは、組の共通の型の版のものを使う（例: [common/v1alpha1](../schemas/common/v1alpha1/report.schema.json)、[common/v1alpha3](../schemas/common/v1alpha3/report.schema.json)。common/v1alpha3では、変更検査の`base`と旧履歴の境界も`target`に記録できる）。

## 検査の報告

- `results`は、検査（`check`）ごと、L3・L4では区分（`category`）ごとに、`pass`・`fail`・`notApplicable`・`incomplete`のいずれかを持つ。
- `diagnostics`の各項目は、`rule`（要件ID）、`schemaVersion`（その規則を定める種類と版。共通の規則は`common/v1alpha1`）、`class`（`error`・`warning`・`undetermined`・`pending`）を持つ。実装固有の`code`・`message`・`location`は加えてよい。
- 要件IDは版ごとに意味を持つので、`rule`と`schemaVersion`の組で規則を特定する。
- 警告・判定不能・保留は、不合格の診断と区別する。警告だけでは不合格にしない。

## 適合ケースの使い方

- 索引は種類ごとにある（`conformance/<種類>/<版>/manifest.json`）。形は[索引のschema](../schemas/common/v1alpha1/conformance.schema.json)、期待結果は[期待結果のschema](../schemas/common/v1alpha1/expected.schema.json)にある。
- ケースは、スイート（索引の`suite`）ごとに[適合ケースが前提とする組](../spec/README.md#適合ケースが前提とする組)の表に挙げた組だけを処理するものとして実行する（common/v1alpha3のCONF-05）。理由と例（loj-history/v1alpha1のhist-015とcommon/v1alpha3のcommon-057）は、その表の節にある。
- 入力の`kind`は、`package`（`law.yaml`）、`repository`（法令リポジトリのディレクトリ）、`registry`（登録台帳のディレクトリ）、`records`（登録台帳と複数の法令リポジトリ）、`change`（`git bundle`と、比べる二つのcommit）、`reference`（`git bundle`、登録台帳、参照の文字列）である。
- `git bundle`は、`git clone <bundle> <dir>`で取り出す。commitのハッシュは固定であり、作り直すと変わる。
- 変更の入力の`base`と`head`は、比べる二つのcommitである。`base`の後から`head`までの各commitを、順にその親と比べて検査する（common/v1alpha3では[CHG-07](../spec/common/v1alpha3/07-changes.md#chg-07-変更検査の入力と範囲)が入力として定め、結果に記録する範囲は[VAL-03](../spec/common/v1alpha3/03-validation.md#val-03-判定の入力と対象の記録版)による）。`base`のない入力は、リポジトリの最初のcommitからの検査である。`head`から親を辿った最初のcommit（親のないcommit）から`head`までの各commitを順に検査し、最初のcommitは変更前の記録版がないものとして検査する（common/v1alpha1のcommon-059〜064）。変更の入力の`repository`は、`git bundle`が法令リポジトリ（`law`。省略時）か登録台帳のリポジトリ（`registry`）かを示す。変更検査は、これを入力として受け取り、正本のデータのファイルと最初のcommitの種類を決める。ファイルから推定しない（CHG-03。common/v1alpha3ではCHG-07。登録台帳の最初のcommitはcommon/v1alpha1のcommon-062〜064）。親のないcommitが二つ以上ある履歴は、それらを合わせるmergeのcommitを含み、そのmergeのcommitはCHG-03（common/v1alpha3ではCHG-06）で不合格となる。適合ケースの`base`のない入力の`head`は、どれも`git bundle`の中で唯一の親のないcommitである。変更の入力の`legacyBoundary`は、旧リポジトリのcommitの上に始めた正本ブランチの旧履歴の境界（最初のcommitの親）である。境界と、境界から親を辿って到達できるcommitは旧履歴のcommitで、検査しない。境界を親とするcommitを最初のcommitとして検査する。境界は入力でだけ受け取り、`rebuild.yaml`の`legacy.frozenAt`やtrailerの有無から推定しない（CHG-03。common/v1alpha3ではCHG-07。common/v1alpha1のcommon-065〜069）。条件に合わない境界（`head`から到達できない、`head`そのもの）は、不合格とする（common/v1alpha1のcommon-068）。common/v1alpha3では、条件に合わない`base`（リポジトリにないcommit、`head`から到達できない、`head`そのもの）も、各commitを検査せずに不合格とする（common/v1alpha3のcommon-062〜064）。境界と`base`の両方が条件に合わない入力も同じで、CHG-07の診断は一件以上であれば件数を問わない（common/v1alpha3のcommon-065）。common-064の`git bundle`は、`main`のほかに、`head`から到達できない枝`side`を持つ。common/v1alpha3の報告では、変更検査の`head`を`target`の`commit`に、与えた`base`と旧履歴の境界を`target`の`base`と`legacyBoundary`に記録する（VAL-03）。
- 成功するケースは、期待結果に挙げた`results`がすべて報告にあって一致し、期待結果に挙げた診断（警告等。hist-027、hist-052、common-014）がすべて報告にあり、ケースの検査（L3・L4は区分）に属する規則の`error`の診断がないことを確かめる。期待結果に挙げていない検査（区分）の結果と診断は比べない（CONF-01。common/v1alpha3ではCONF-04）。版パッケージのL1の正例では、意味ASTを位置情報を除いて完全一致で比べ、`positions`をソースのバイトで照合する。L0の正例はASTを持たず、L0の`pass`だけを比べる。L1の違反を含む入力も、L0では合格する（pkg-145）。
- 失敗するケースは、期待する`error`の診断（`rule`と`schemaVersion`の組）をすべて含むことを確かめる。ほかの診断が加わってもよい。部分的なASTは比べない。期待結果の診断に`location`があれば、同じ規則の診断の`location`の`path`・`start`・`end`も一致させる。位置はUTF-8のバイトで数え、行は行末の改行（CRLFは2バイト）まで含む（SRC-01）。重複の「後」は`documents`の順で決め、ファイルの名前の順にはよらない。Manifestの意味の違反には位置を定めないので、期待結果に位置はない。このリポジトリの検査は、期待結果の位置が行の境界にあることだけを確かめ、規則が指すべき行かは確かめていない。位置は規範の本文（SRC-01）に従って報告し、期待結果と食い違ったときは、[CONTRIBUTING](../CONTRIBUTING.md#検査器と期待結果が食い違ったとき)の手続きによる。検査器の出力に合わせて期待結果を直さない。
- 索引の`derivedFrom`は、写しで作った入力の元と変更の記録である。資料の検査のためのもので、検査器は読まなくてよい。入力はチェックインしたファイルをそのまま読む（CONF-01）。
- 索引の`rejectedBy: schema`は、入力がschemaに合わない負例の印である。資料の検査のためのもので、ケースを満たすかの判定には使わない。schemaの違反でも、期待結果の規則の診断を報告する必要がある（CONF-01）。
- 版パッケージのL2の正例（`loj/v1alpha3`）では、意味ASTに加えて、期待結果に挙げた`nodeReferences`の`from`・`target`・`result`を比べる。`from`の`offset`と`length`は、印を除いたノード自身の本文の中のコードポイントで数える（REF-07）。L1が不合格の入力のL2のケース（pkg-026・027）は、L1の規則の診断も挙げた負例であり、L2の結果（未完了・不合格）を比べる（common/v1alpha2のCONF-01）。`loj/v1alpha3`の索引と期待結果は、`common/v1alpha2`のschemaで読む。
- 結果は検査（L3・L4は区分）ごとに集計する（CONF-02）。参考のケース（`loj/v1alpha2`のL2のpkg-026等）を、正式な結果に混ぜない。common/v1alpha1の組では、予約のL2も混ぜない。
- どの要件にケースがないかは[要件との対応表](coverage.md)にある。

## v1alpha1から流用できる部分

- 版パッケージのMarkdownの扱い（CommonMarkの領域、予約コメント、見出し、マーカー、ID、ソースの位置）は、v1alpha1から大きく変わっていない。v1alpha1の実装を土台にできる。
- 変わる点: `schemaVersion`が`loj/v1alpha2`、`Paragraph`の`numbering`（`explicit`、無番号の項は`implicit`。PARA-01）、項の見出し（`caption=present`とParagraphの`caption`。PARA-02）、前文・制定文（PRE）、目次（TOC）、表の構造（TABLE）、列記（LIST）、細分の表示のいろは・括弧付きの十進（DISP-01）、条の見出しの括弧書き（HEAD-01）、診断に`schemaVersion`と`class`が加わる。規則と各レベルの対応は[v1alpha2の検証](../spec/v1alpha2/10-validation.md)にある。
- 項の見出し（PARA-02）の見出しの行は、Paragraphの`caption`にも`text`の最初の行にもある。`text`は原文の区間で、`caption`はその写しである。表示器が`caption`を見出しとして別に出すときは、`text`の最初の行を重ねて出さない。
- 目次（TOC-01）は中身を解析しない。目次と本文の見出しの一致はL1で検査しないので、L1の合格を、目次が本文と一致することの確認として報告しない。
- 履歴マニフェスト・字体注記・登録台帳・再構築報告と、L3・L4・変更・参照の検査は、新しく作る。

## 実装上の注意

- 本文のコードポイント列を正規化しない。互換漢字（例: U+FA51）は、NFC等で統合漢字に変わる。読み込み・比較・出力のどこでも正規化しないこと（CHAR-01）。
- ソースの位置は、文字数ではなく元のUTF-8のバイトで数える。CRLFや正規化後の文字列から逆算しない。
- 版パッケージのファイルを書き出す機能を提供する場合は、元の入力の保持（SRC-02）を実装の試験で確かめる。例えば、読み込んで何も変えずに書き出したファイルが元のバイト列と一致すること、一部を編集して保存したファイルで、編集しなかった部分が元のバイトのままであることを確かめる。検査の結果だけを返す実装には、SRC-02は適用しない。
- `label`等の表示用の値を、参照の解決・同一性の判断・順序の決定に使わない。
- historyブランチを作る生成器は、付録A（参考）の形式（trailer、索引ファイル、タグ、commitのハッシュの一致）に従ってよい。付録Aは参考であり、従うことはVIEWの要件を満たす条件ではない。形式によらず、VIEW-01〜07を満たす。
- commitメッセージのtrailer（`LoJ-Change`、`LoJ-Revisions`、`LoJ-Reviewed`）はUTF-8で読み、CHG-03の構文で取り出す。`git interpret-trailers`の結果をそのまま使うと、名前とコロンの間に空白のある行や、形に合わない行を含む段落も読めてしまい、CHG-03と食い違う。trailerの段落に、ホスティングサービスのsquashが付ける箇条書き等の本文の行が混ざると、宣言が読めなくなる（宣言のないcommitになる）。統合の操作でメッセージを組み立てるときは、trailerを最後の段落に単独で置く。
- 推奨のCLIの例は`check <パス> --level L3 --json`である。推奨であり、規範ではない。
