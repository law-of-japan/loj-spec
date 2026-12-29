# 変更履歴

見出しの「草案」は、[草案の版](spec/README.md#版の状態)への変更であることを示す。版の状態の正は、[規範仕様の入口](spec/README.md#規範とするもの)の表にある。版を公開したときは、公開の日付の項目を加える。

## Sourceのidの重複の適合ケースを加える

- `common/v1alpha3`の[TYPE-02](spec/common/v1alpha3/05-types.md#type-02-source)が定める、ファイルの中でのSourceの`id`の一意に、負例を加えた。履歴マニフェスト（common-131）は根拠の区分、登録台帳のRecord（reg-014）は登録台帳の検査で不合格とし、どちらもTYPE-02で報告する。
- 公開した版へのケースの追加であり、版の意味は変えない。仕様の本文、schema、既存の期待結果も変えていない。ケースがなかったため、検査器の誤りが公開の前の全件実行で見つからなかった（[law-of-japan/loj-spec#470](https://github.com/law-of-japan/loj-spec/pull/470)）。

## 組11・13の7つの版の公開（2026-12-29）

[組み合わせて使える版](spec/README.md#組み合わせて使える版)の組11・13で使う7つの版を、草案から公開にした（[版の状態](spec/README.md#版の状態)）。以後、これらの版の意味は変えない。意味を変えるときは、版番号を上げた新しい版を草案として作る（CORE-04）。

- 公開した版: `loj/v1alpha4`、`common/v1alpha3`（共通の型）、`loj-history/v1alpha2`、`loj-glyphs/v1alpha3`、`loj-collation/v1alpha1`、`loj-registry/v1alpha3`、`loj-rebuild/v1alpha2`。
- 対応表の組は、すべて公開した版からなる。組11・13、再構築報告の版、登録台帳の版の表から「草案」の印を外した。
- 公開の前の手順（[CONTRIBUTING](CONTRIBUTING.md#版の状態と公開)）: 規範のケース1,066件を検査器（`loj-validator` `9fe818a`）で実行し、すべて期待どおりであった（結果は公開のPR [law-of-japan/loj-spec#470](https://github.com/law-of-japan/loj-spec/pull/470#issuecomment-8188606896) に添付した）。公開の後では版番号を上げないと直せない論点を、解決するか[制限](docs/limitations.md)に書いた。
- 公開したcommitに、schemaVersionと同じ名前のタグ（共通の型は`common/v1alpha3`）を打つ。
- README・制限・要件との対応表と、`common/v1alpha3`の冒頭の、これらの版を草案とした記述を直した。意味は変えていない。

## 原典の行の間の空きを組版とし、本文に空行を書かないと定める（草案）

- loj/v1alpha4の[MD-04](spec/v1alpha4/03-markdown.md#md-04-字間と改行)で、本文に空行を書かないことと、GFMの表・リスト等と前後の字の間にだけ空行を一つ書くことを定めた。以前は定めがなく、同じ字を写しても原典照合の結果が分かれた（[law-of-japan/loj-spec#467](https://github.com/law-of-japan/loj-spec/issues/467)）。
- 空行で終わるHTMLブロック（`<div>`等）の後に見出し・マーカーの行が続くときも、空行を一つ書くとした。空行がないと、マーカーがHTMLブロックに取り込まれる。
- [FIG-01](spec/v1alpha4/12-figures.md#fig-01-図の位置)の例から空行を除いた。
- L1の結果、既存の期待結果、公開した版の本文は変えていない。
- 理由は[DDR-012](docs/design-decisions/012-version-package-v1alpha2.md#本文の空行2026-12-29)にある。

## 範囲のラベルの形の部分の切り出しと、一致に要るノードの場所を書く（草案）

- common/v1alpha3の[TYPE-07](spec/common/v1alpha3/05-types.md#type-07-scopeとノードの照合)で、範囲のラベルの形の部分（「第二條乃至第四條」等）は、列の定義によらず全体を一つの番号で指す部分とすることと、一致に要るノードは`nodes`にあるものとすることを書いた。文だけでは別の読みを排除できなかった（[law-of-japan/loj-spec#465](https://github.com/law-of-japan/loj-spec/issues/465)）。
- 範囲の番号を持つ条が版になく、端の番号が版の範囲の削除条に含まれるときは、不合格とせず判定不能とした。
- 正例common-130を加えた。既存の期待結果と、公開した版の本文は変えていない。
- 理由は[DDR-044](docs/design-decisions/044-scope-label-extraction.md#範囲のラベルの形の部分の読み方2026-12-29)にある。

## 範囲のラベルの照合のケースを加え、制限と対応表の古い記述を直す（草案）

`loj/v1alpha4`と、組み合わせて使う版の公開の準備である。規範の本文、schema、既存の期待結果は変えていない。

- common/v1alpha3の[TYPE-07](spec/common/v1alpha3/05-types.md#type-07-scopeとノードの照合)の、範囲のラベルの形の部分の照合を確かめるケースがなかったので、正例common-125〜127と負例common-128・129を加えた（`scripts/author_range_scope_cases.py`、[law-of-japan/loj-spec#265](https://github.com/law-of-japan/loj-spec/issues/265)）。
- [要件との対応表](docs/coverage.md#ケースのない要件)の、照合記録の大文字・小文字の違いのケースがないとする記述を、coll-023で確かめているという記述に直した（[law-of-japan/loj-spec#321](https://github.com/law-of-japan/loj-spec/issues/321)）。
- [制限](docs/limitations.md#未対応予約)で、原典資料の実体の識別を、組13で記録できるという記述に直した。公開した組の版では見送った論点（[law-of-japan/loj-spec#130](https://github.com/law-of-japan/loj-spec/issues/130)）で、草案の版で定めたことに制限の記述が追い付いていなかった。理由は[DDR-040](docs/design-decisions/040-artifacts.md)にある。本文のある版を本文のない版に改める変更は、common/v1alpha3でも定めず見送ることを書いた。

## 改正内容の中の項・号・細分に置いた図を違反とする（草案）

- loj/v1alpha4の[DIR-02](spec/v1alpha4/05-directives.md#dir-02-対応入れ子空の禁止)の親の表で、`figure`の親から、改正内容の中の項・号・細分を除いた。[BASIC-03](spec/v1alpha4/01-overview.md#basic-03-対象とする構造と収録しないもの)と[FIG-01](spec/v1alpha4/12-figures.md#fig-01-図の位置)は改正内容の中の図を未対応としていたが、DIR-02と[AST-01](spec/v1alpha4/06-semantic-model.md#ast-01-意味astの形)の表からは違反を導けなかった（[law-of-japan/loj-spec#462](https://github.com/law-of-japan/loj-spec/issues/462)）。
- 改正内容の中の図は、改正内容の直下か、その中の項・号・細分（条の中のものを含む）かによらず、DIR-02の規則で報告する。BASIC-03、FIG-01、AST-01、[LIST-02](spec/v1alpha4/09-structures.md#list-02-列記の範囲)の記述をそろえた。
- 負例pkg-086〜089を加えた。既存の期待結果と、公開した版の本文は変えていない。`verify.py`は、正例のASTで、改正内容の中に図がないかを検査する。
- 理由は[DDR-048](docs/design-decisions/048-figures.md#改正内容の中の項号細分の図)にある。

## 本文の一部が欠けた版の変更検査と、欠落範囲の書き方を定める（草案）

- common/v1alpha3の[CHG-04](spec/common/v1alpha3/07-changes.md#chg-04-astを生成できない版)で、本文の状態が`partial`の版も、L1に合格してASTを生成できれば、ASTを比べるとした。以前は判定不能としていた（[law-of-japan/loj-spec#459](https://github.com/law-of-japan/loj-spec/issues/459)）。
- [CHG-01](spec/common/v1alpha3/07-changes.md#chg-01-変更の種類)で、本文を補わずに、本文の状態と欠落範囲の宣言だけを直す変更を`metadata`とした。図の欠落を解く変更を`metadata`と宣言する誤りを、CHG-03の、変更検査で判定しない誤りの一覧に加えた。
- [TYPE-06](spec/common/v1alpha3/05-types.md#type-06-scope)に、`gaps`の`text`の書き方の例外を、[HIST-08](spec/loj-history/v1alpha2/01-history.md#hist-08-本文の状態)に、原典に表示のない番号の表記も書けることを、[TYPE-08](spec/common/v1alpha3/05-types.md#type-08-scopeのノードの記録版)に、`gaps`と`variances`の`nodes`が指す版を書いた。
- 正例common-121〜123と負例common-124を加えた（`scripts/author_partial_change_cases.py`）。既存の期待結果と、公開した版の本文は変えていない。
- 理由は[DDR-015](docs/design-decisions/015-change-kinds.md)にある。

## 規則の系列とレベルの表に、欠けていた系列を加える

[VAL-07](spec/common/v1alpha3/03-validation.md#val-07-規則と診断)の系列とレベルの表が、版パッケージの[規則とレベル](spec/v1alpha4/10-validation.md#規則とレベル)の表や、系列の定義と合っていなかった。草案のcommon/v1alpha3では表を直し、公開したcommon/v1alpha1・v1alpha2には、意味を変えない説明の補足だけを加えた。

- 草案のcommon/v1alpha3の表に、LISTとAMEND（L1）、CLREF（L4）を加えた。ASTは、一律にL1としていたのを、L1と変更検査に改めた。AST-03（旧版からのASTの対応表）が変更検査の規則であるためである。
- 公開したcommon/v1alpha1・v1alpha2の表にも、LISTとAMENDがなかった。表は変えず、L1の規則であるという説明の補足を加えた。loj/v1alpha2・v1alpha3の規則とレベルの表がすでにL1とし、既存の負例もL1の違反としているので、どの入力の適合の結果、診断の規則、ASTも変わらない。この二つの版と組み合わせるloj/v1alpha2・v1alpha3にはAST-03がなく、CLREFの系列もないので、ほかの行に欠けはない。
- 適合ケースと期待結果は変えていない。

## 版パッケージの規則とレベルの表に、HEAD-05を加える（草案）

- loj/v1alpha4の[規則とレベル](spec/v1alpha4/10-validation.md#規則とレベル)の表に、[HEAD-05](spec/v1alpha4/04-headings.md#head-05-底本の誤りのある見出し)（L1）がなかったので加えた。L1と原典照合の分担を各要件の本文に委ねる箇条にも挙げた。
- この章は要件の要約であり、HEAD-05の本文、適合ケース、期待結果は変えていない。

## 図の位置と内容の記録の仕方を定める（草案）

- loj/v1alpha4に[FIG-01・FIG-02](spec/v1alpha4/12-figures.md)を加えた。項・号・細分の本文と附属資料の図の位置を、`<!-- loj:figure number=1 -->`のマーカーで書き、意味ASTでは`Figure`ノードとする（[law-of-japan/loj-spec#450](https://github.com/law-of-japan/loj-spec/issues/450)）。図の中の字は、本文に起こさない（[law-of-japan/loj-spec#451](https://github.com/law-of-japan/loj-spec/issues/451)）。
- [BASIC-03](spec/v1alpha4/01-overview.md#basic-03-対象とする構造と収録しないもの)の未対応の構造の「図」を、表のセル、改正内容、列記、前文、制定文、目次の中の図に改めた。マーカーの文法、DIR-01・DIR-02、HEAD-03、MAN-03、AST-01、ID-01、SRC-01、REF-05を合わせた。
- 図の内容は、履歴マニフェストの資料の実体で示す。loj-history/v1alpha2の[HIST-08](spec/loj-history/v1alpha2/01-history.md#hist-08-本文の状態)に、実体を指していない図を欠落として`gaps`に挙げることを加えた。
- common/v1alpha3の[SRCM-01・SRCM-03](spec/common/v1alpha3/12-source-match.md#srcm-01-l3の原典照合)で`Figure`を原典照合の対象とし、人の確認だけで判定する。loj-collation/v1alpha1の[COLL-01](spec/loj-collation/v1alpha1/01-collation.md)で、図に翻字を置くことを禁じた。[VIEW-02](spec/common/v1alpha3/09-views.md#view-02-選択規則と主張の限界)に、図があることをビューで示すことを加えた。
- common/v1alpha3の[TYPE-07](spec/common/v1alpha3/05-types.md#type-07-scopeとノードの照合)で、図のある箇所の番号で書いた欠落範囲が、その中の図のノードと一致するとした。[CHG-01・CHG-02](spec/common/v1alpha3/07-changes.md#chg-01-変更の種類)で、図の実体を後で加えて欠落を解く変更を`restoration`とした。
- 正例pkg-073〜076、coll-027〜030、common-119・120と、負例pkg-077〜085、coll-031を加えた。既存の期待結果と、公開した版の本文は変えていない。`verify.py`は、正例のASTの図が入力のマーカーと合うかを検査する。
- 理由は[DDR-048](docs/design-decisions/048-figures.md)にある。

## 適用の条件に当たる規定と、その記録の仕方を定める（草案）

- loj-history/v1alpha2の[HIST-07](spec/loj-history/v1alpha2/01-history.md#hist-07-適用関係)に、適用の条件の定義を加えた。規定が特定の対象に適用されるかどうかを定めるもの（従前の例による旨、一部の規定の適用除外等）に限り、内容の特例・読替えと、効力の発生の条件を含めない。記録するRevisionと、`noneConfirmed`とするために調べる範囲も定めた（[law-of-japan/loj-spec#448](https://github.com/law-of-japan/loj-spec/issues/448)）。
- 条件の各項目に、条件が関わる規定を示す任意の`provisions`（Scopeの一覧）を加えた。`scope`は、条件の対象の原文とした。
- common/v1alpha3の[TYPE-07・TYPE-08](spec/common/v1alpha3/05-types.md#type-07-scopeとノードの照合)に、適用の条件のScopeの`nodes`が指す版と、`scope`を`nodes`の推奨の対象としないことを加えた。[VIEW-02](spec/common/v1alpha3/09-views.md#view-02-選択規則と主張の限界)で示す内容に、`provisions`の原文を加えた。
- 公開したloj-history/v1alpha1のHIST-07には、説明の補足を加えた。検査は、規定が適用の条件に当たるかを判定しないので、どの入力の適合の結果、診断の規則も変わらない。
- 正例common-114・115と負例common-116〜118を加えた（`scripts/author_applicability_cases.py`）。既存の期待結果は変えていない。
- 理由は[DDR-017](docs/design-decisions/017-history-manifest.md)にある。

## 本文のルビの記法と意味ASTを定める（草案）

- loj/v1alpha4に[RUBY-01・RUBY-02](spec/v1alpha4/11-ruby.md)と[ルビの文法](grammar/v1alpha4/ruby.ebnf)を加えた。本文のルビを`<ruby>親字<rt>ルビ</rt></ruby>`の形だけで書き、意味ASTでは`text`に親字を残し、ルビをノードの`rubies`に位置付きで置く。ほかの形のルビのタグはL1の違反とする（[law-of-japan/loj-spec#449](https://github.com/law-of-japan/loj-spec/issues/449)）。
- [BASIC-03](spec/v1alpha4/01-overview.md#basic-03-対象とする構造と収録しないもの)の未対応の構造から「ルビの意味型」を除き、見出しと項の見出しのルビ、一つの親字に二つ以上付くルビ、傍点を挙げた。
- 旧版からの移行の対応表（[AST-03](spec/v1alpha4/06-semantic-model.md#ast-03-旧版からのastの対応表)）の前提に、ルビのタグを持たないことを加えた。
- loj-glyphs/v1alpha3の[GLYPH-04](spec/loj-glyphs/v1alpha3/01-glyphs.md#glyph-04-注記の位置)に、ルビの字を指す`field: ruby`と`ruby`を加えた。変更検査の位置のずれの警告（CHG-02）は、ルビの注記を対象にしない。
- loj-collation/v1alpha1の翻字に`rubies`を加え、common/v1alpha3の[SRCM-03・SRCM-04](spec/common/v1alpha3/12-source-match.md#srcm-03-文字の比較)に、ルビの比較と差の報告を加えた。報告と期待結果のschemaの`difference`の`field`に`ruby`を加えた。
- 正例のpkg-055〜057、glyph-010、coll-024と、負例のpkg-058〜072、common-113、glyph-011〜013、coll-025・026を加えた。既存の期待結果と、公開した版の本文は変えていない。`verify.py`は、正例のASTの`rubies`が入力のルビと合うかを検査する。
- 理由は[DDR-047](docs/design-decisions/047-ruby.md)にある。

## 本文から除いた未対応の構造を、申告ではなく欠落として示す（草案）

- loj/v1alpha4の[BASIC-03](spec/v1alpha4/01-overview.md#basic-03-対象とする構造と収録しないもの)に、`unsupportedFeatures`の申告が要るのは、未対応の構造を型で表さないまま本文に書いた入力だと書いた。不透明な附属資料で記録の対象外とするのは、字の間の関係だけであり、図と書いていない字は含まないことも書いた（[law-of-japan/loj-spec#452](https://github.com/law-of-japan/loj-spec/issues/452)）。
- loj-history/v1alpha2の[HIST-08](spec/loj-history/v1alpha2/01-history.md#hist-08-本文の状態)に、仕様が表せない構造（図、ルビ等）を除いたRevisionを`partial`とし、除いた部分を`gaps`に挙げることを加えた（[law-of-japan/loj-spec#453](https://github.com/law-of-japan/loj-spec/issues/453)）。
- 公開したloj/v1alpha2・v1alpha3とloj-history/v1alpha1には、説明の補足を加えた。BASIC-03が「L1の検査は、`unsupportedFeatures`の記録の有無だけを判定する」とし、除いたことは機械で検査しないので、どの入力の適合の結果、診断の規則、ASTも変わらない。loj/v1alpha3の本文は「内部構造」を定義しておらず、不透明な附属資料の中の図に申告が要るかは二通りに読めた。補足は、loj/v1alpha4と同じ読みを示すものであり、既存の文だけから一つに決まる読みではない。loj/v1alpha2には、不透明な附属資料についての補足を加えていない。
- 正例のpkg-054（loj/v1alpha4）とcommon-112（common/v1alpha3）を加えた（`scripts/author_omitted_structure_cases.py`）。既存の期待結果は変えていない。
- 理由は[DDR-009](docs/design-decisions/009-scope.md)にある。

## 法令リポジトリのL0〜L2で、版ごとの結果のまとめ方と診断の版を定める（草案）

common/v1alpha3の[VAL-04](spec/common/v1alpha3/03-validation.md#val-04-結果の値)に、次を加えた。

- 対象に当たるか、または版パッケージのパスを決められないRevision（`id`や`text.status`がない・不正等）があるとき、その版の判定を処理不能とし、ほかの版の検査は続ける。空の`revisions`は、一覧を得られない場合に含める。理由はHIST-01の診断で示す（[law-of-japan/loj-spec#443](https://github.com/law-of-japan/loj-spec/issues/443)）。
- 全版をまとめたL2の結果は、印が一つもない版を除いて決める。残る版がなければ対象なしとする（[law-of-japan/loj-spec#444](https://github.com/law-of-japan/loj-spec/issues/444)）。
- 法令リポジトリを入力とするL0〜L2では、版パッケージについての診断に`revision`を示す。位置の`path`は、入力の種類によらず`law.yaml`のあるディレクトリからの相対パスとする。報告と期待結果のschema、[CONF-03・CONF-04](spec/common/v1alpha3/04-conformance.md)を合わせた（[law-of-japan/loj-spec#445](https://github.com/law-of-japan/loj-spec/issues/445)）。
- 対象の版は`text.status`だけで決め、撤回・統合・分割したRevisionの版パッケージも対象とすることを明記した（[law-of-japan/loj-spec#446](https://github.com/law-of-japan/loj-spec/issues/446)）。
- 正例common-107・108と負例common-103〜106・109〜111を加えた（`scripts/author_repository_revision_cases.py`）。既存の期待結果と、公開した版の本文は変えていない。`verify.py`は、期待結果の診断の`revision`が、書かない診断に付いていないかを検査する。
- 理由は[DDR-016](docs/design-decisions/016-l3-l4.md)にある。

## 法令リポジトリのL0〜L2で、版の一覧を得られない場合と、参照の結果の版を定める（草案）

- `history.yaml`からRevisionの一覧を得られないとき（ない、知らないschemaVersion、CORE-03の違反、`revisions`がないか配列でない）、L0〜L2を、対象なしとせず処理不能（未完了）とする。理由はHIST-01の診断で示し、`versions/`の下のディレクトリから版を推し量ることを禁じる。common/v1alpha3の[VAL-04](spec/common/v1alpha3/03-validation.md#val-04-結果の値)に置いた（[law-of-japan/loj-spec#440](https://github.com/law-of-japan/loj-spec/issues/440)）。
- 法令リポジトリを入力とするL2の参照の結果（`nodeReferences`）の各項目に、印のある版のrevision_idを`revision`として示す。一つの版パッケージを入力とするときは書かない。同じくVAL-04に置き、common/v1alpha3の報告と期待結果のschema、[CONF-03・CONF-04](spec/common/v1alpha3/04-conformance.md)、loj/v1alpha4の[REF-07](spec/v1alpha4/08-references.md#ref-07-l2の判定と結果)の要約を合わせた（[law-of-japan/loj-spec#441](https://github.com/law-of-japan/loj-spec/issues/441)）。
- 負例common-094〜100・102と正例common-101を加えた（`scripts/author_repository_package_cases.py`）。既存の期待結果と、公開した版の本文は変えていない。`verify.py`は、期待結果の`nodeReferences`の`revision`の有無が入力の種類と合うかを検査する。
- 理由は[DDR-016](docs/design-decisions/016-l3-l4.md)にある。

## law.yamlがない版のL0〜L2を未完了とする（草案）

- 履歴マニフェストの`complete`・`partial`のRevisionに対応する`law.yaml`がないとき、その版のL0〜L2を、対象なしとせず処理不能（未完了）とする。理由はBASIC-01の診断で示す。common/v1alpha3の[VAL-04](spec/common/v1alpha3/03-validation.md#val-04-結果の値)に置き、loj-history/v1alpha2の[HIST-08](spec/loj-history/v1alpha2/01-history.md#hist-08-本文の状態)から引いた（[law-of-japan/loj-spec#438](https://github.com/law-of-japan/loj-spec/issues/438)）。loj/v1alpha4の[検査](spec/v1alpha4/10-validation.md)のL0だけを挙げた要約も、L0〜L2に合わせた。公開した版の本文は変えていない。
- 負例common-088〜093を加えた（`scripts/author_missing_package_cases.py`）。既存の期待結果は変えていない。
- 理由は[DDR-016](docs/design-decisions/016-l3-l4.md)にある。

## 読めない統合先と、ないglyphs.yamlの扱いを定める（草案）

指す先のファイルを読めない場合とない場合の扱いが、次の二点で決まっていなかった。

- `replacedBy`の`record`を解決できないとき、登録台帳に`id`を読めないRecordのファイル（知らないschemaVersion、YAMLの構文エラー等）があれば、違反とせず判定不能とする。loj-registry/v1alpha3の[REG-02](spec/loj-registry/v1alpha3/01-registry.md#reg-02-recordのファイル)に置き、common/v1alpha3の[VAL-04](spec/common/v1alpha3/03-validation.md#val-04-結果の値)から引いた（[law-of-japan/loj-spec#435](https://github.com/law-of-japan/loj-spec/issues/435)）。
- `glyphNotes`が自身のパスを指すのに`glyphs.yaml`がないことを、loj-history/v1alpha2の[HIST-08](spec/loj-history/v1alpha2/01-history.md#hist-08-本文の状態)の違反とした。L3（根拠）は、違反とは別に未完了となる。ファイルの有無の判定と内容を読む判定の区別を、VAL-04に書いた（[law-of-japan/loj-spec#436](https://github.com/law-of-japan/loj-spec/issues/436)）。公開したloj-history/v1alpha1の本文は変えていない。
- 負例を加えた: loj-registry/v1alpha3のreg-011〜013（`scripts/author_registry_v3_cases.py`）と、common/v1alpha3のcommon-085〜087（`scripts/author_missing_glyphs_cases.py`）。既存の期待結果は変えていない。
- 理由は[DDR-018](docs/design-decisions/018-registry-and-record-ids.md)と[DDR-021](docs/design-decisions/021-glyph-notes.md#glyphnotesの指すファイルがない場合)にある。

## 空のlaw.yamlと、版の混ざる登録台帳のほかの違反の扱いを明記する（草案）

[law-of-japan/loj-spec#430](https://github.com/law-of-japan/loj-spec/issues/430)・[law-of-japan/loj-spec#432](https://github.com/law-of-japan/loj-spec/issues/432)の規則を検査器に実装したとき、次の二点が本文に明記されていないと分かった。

- 空の`law.yaml`は、`schemaVersion`の行がなく版を読めないので、処理不能とする。空のファイルを禁じる`loj/v1alpha4`の[BASIC-02](spec/v1alpha4/01-overview.md)の違反としては報告しない。common/v1alpha3の[VAL-04](spec/common/v1alpha3/03-validation.md#val-04-結果の値)に、版を読めないファイルではCORE-03のほかの要件の違反も報告しないことを書いた。
- 版の混ざる登録台帳では、Recordのファイルの違反だけでなく、登録台帳のほかの違反（置き場所の違反、Recordの間のIDの衝突等）も報告しない（VAL-04）。
- 負例を加えた: v1alpha4のpkg-053（`scripts/author_yaml_model_cases.py`）と、loj-registry/v1alpha3のreg-010（`scripts/author_registry_v3_cases.py`）。既存の期待結果は変えていない。
- DDR-016・038、要件との対応表、CONTRIBUTINGを合わせた。

## YAMLのデータモデルの違反のあるファイルの版をschemaVersionの行から読む（草案）

バイトは正しいがYAMLとして解析できないファイルや重複キーのあるファイルを、違反と処理不能のどちらとし、どの版で報告するかが決まっていなかった（[law-of-japan/loj-spec#432](https://github.com/law-of-japan/loj-spec/issues/432)）。

- common/v1alpha3の[VAL-04](spec/common/v1alpha3/03-validation.md#val-04-結果の値)の、版を`schemaVersion`の行から読む規則を、バイトの違反だけでなく、CORE-03のすべての違反（構文エラー、重複キー等）のあるYAMLのファイルに及ぼした。版を読めればその版の要件の違反とし、読めなければ処理不能とする。読んだ版は、Recordの組と、登録台帳の版が混ざるかを決めるのにも使う。
- `schemaVersion`の行が二つ以上あっても、値がすべて同じならその版で読むことにした。値が違えば、これまでと同じく読めない。
- CORE-03と、`loj/v1alpha4`のMAN-01・検査の章の要約を合わせた。
- 負例を加えた: v1alpha4のpkg-050〜052（`scripts/author_yaml_model_cases.py`）と、loj-registry/v1alpha3のreg-008・009（`scripts/author_registry_v3_cases.py`）。既存の期待結果は変えていない。
- `verify.py`は、版パッケージのケースを除く入力のYAMLがデータモデルに合わないとき、schemaに合わないものとして数える（`rejectedBy: schema`の印を求める）。
- 理由は[DDR-016](docs/design-decisions/016-l3-l4.md#yamlのデータモデルの違反のあるファイルの版2026-12-23)にある。

## 登録台帳の検査で、版の混ざる登録台帳の処理不能の理由を定める（草案）

登録台帳だけを対象とする検査で、版の違うRecordのファイルが混ざる登録台帳の処理不能の理由をどの診断で示すかが決まっていなかった（[law-of-japan/loj-spec#430](https://github.com/law-of-japan/loj-spec/issues/430)）。

- common/v1alpha3の[VAL-04](spec/common/v1alpha3/03-validation.md#val-04-結果の値)に、登録台帳の全体を処理不能とし、理由をCORE-05（`common/v1alpha3`、`class: error`）の診断で登録台帳ごとに一件示すことと、Recordのファイルの違反を報告しないことを加えた。
- 負例を加えた: 版の混ざる登録台帳（loj-registry/v1alpha3のreg-006）と、ファイル名と`id`の不一致も持つもの（reg-007。不合格にしない）。生成は`scripts/author_registry_v3_cases.py`。
- 理由は[DDR-038](docs/design-decisions/038-rebuild-versions.md#登録台帳の検査で版の混ざる登録台帳の処理不能の理由)にある。

## 登録台帳の版を、対応表の組の列から外す（草案）

登録台帳は法令リポジトリと別のリポジトリで、版も別に上がるのに、その版を対応表の列にしていた。登録台帳の版だけが違う組が増え、登録台帳と法令を別々に移せなかった（[law-of-japan/loj-spec#428](https://github.com/law-of-japan/loj-spec/issues/428)）。

- [規範仕様の入口](spec/README.md#組み合わせて使える版)の対応表から`loj-registry`列を外し、共通の型の版ごとに一緒に読める登録台帳の版を[登録台帳の版](spec/README.md#登録台帳の版)の表で定めた。いまは、どの共通の型の版でも`loj-registry/v1alpha1`・`v1alpha2`・`v1alpha3`を読める。
- 登録台帳の版だけが違った組2・6・7を欠番とし、それぞれ組1・5・4にまとめた。当たっていた入力は、共通の型の版の同じ組に当たり続ける。公開した版の意味は変えていない。適合ケースが前提とする組の表と、草案の版の本文の番号も改めた。
- common/v1alpha3の[CORE-05](spec/common/v1alpha3/01-overview.md#core-05-種類ごとの版と対応表)と[VAL-04](spec/common/v1alpha3/03-validation.md#val-04-結果の値)を、登録台帳の版を別の表で読む形に改めた。登録台帳の版の要件と組の共通の型の版の要件が違うとき（別名での解決）は、組の共通の型の版による。版の違うRecordのファイルが混ざる登録台帳は、これまでと同じく処理不能である。
- ケースを加えた: 組11のRecordと`loj-registry/v1alpha1`の登録台帳での関係の解決（common-082）、同じ登録台帳で別名で書いた起点の未取得（common-083）、版の混ざる登録台帳の処理不能（common-084）。生成は`scripts/author_registry_version_cases.py`。既存の期待結果は変えていない。
- `verify.py`が、登録台帳のスイートの組を新しい表と比べる。理由は[DDR-038](docs/design-decisions/038-rebuild-versions.md#登録台帳の版を組の列から外す)にある。

## migrationのケースのbundleを、再構築報告の正例の変更に合わせて作り直す

common/v1alpha3のmigrationのケース（common-014〜020）の`git bundle`は、元にするloj-rebuild/v1alpha2のrebuild-001の正例から、再構築報告の`sourceChecks`の`glyphPreservation`を除く前（e5ffe9f）に作られていた。bundleの再構築報告は、いまのschemaに合わない値を持っていた（[law-of-japan/loj-spec#421](https://github.com/law-of-japan/loj-spec/issues/421)）。

- `scripts/author_migration_cases.py`を実行し直し、bundleと索引の`base`・`head`を更新した。期待結果は変わらない（commitのハッシュを含まない）。
- rebuild-001の記録から作るほかの変更のケース（common-046〜048、059〜065、078・079）は、作り直しても同じcommitになることを確かめた。
- 単体テストに、これらのケースを一時ディレクトリに作り直し、bundleの先頭のcommitとほかのファイルが一致することを確かめる検査を加えた。bundleのバイト列はGitの圧縮によるので比べない。

## ファイル名と`id`が違うRecordへの参照を、`id`だけで解決すると明記する（草案）

登録台帳のRecordのファイル名と`id`が違う（REG-01の違反）とき、参照の値をどちらで解決するかが読み取れなかった。RID-01はファイル名を「パスでの解決」に使うと書いていた（[law-of-japan/loj-spec#418](https://github.com/law-of-japan/loj-spec/issues/418)）。

- common/v1alpha3の[VAL-03](spec/common/v1alpha3/03-validation.md#val-03-判定の入力と対象の記録版)に、Record IDをファイル名とは比べず、ファイル名と`id`が違うRecordでも`id`に一致する値だけをそのRecordとし、ファイル名にだけ一致する値を未取得とすることを書いた。
- loj-registry/v1alpha3の[RID-01](spec/loj-registry/v1alpha3/02-record-ids.md#rid-01-新しいrecord-idの発行)の「パスでの解決」を、ファイルの置き場所と、`id`によるRecord IDの解決（VAL-03）に書き分けた。衝突の確かめ方は変えていない。
- 正例を加えた: 関係の起点をファイル名で書いた未取得（common-080）と、`id`で書いた解決（common-081）。生成は`scripts/author_record_file_cases.py`。

## CONF-01の主題を、CONF-03〜CONF-05に分ける（草案）

common/v1alpha3のCONF-01は、ケースの形、期待結果の形、期待結果と報告の比べ方、スイートの組を一つの要件にまとめていた（[law-of-japan/loj-spec#410](https://github.com/law-of-japan/loj-spec/issues/410)）。

- [common/v1alpha3の適合データの章](spec/common/v1alpha3/04-conformance.md)で、CONF-01を次に分けた。本文はそのまま移し、要件の間の参照だけを加えた。
  - CONF-01 適合ケース: 索引のケースの形、入力、資料の管理の情報、`category`の禁止、登録空間、期待結果を規範から定めること。
  - CONF-03 期待結果の形: 成功・失敗するケースの期待結果、診断の位置、L2・L4・原典照合のケースの項目、結果を一つだけ挙げること。
  - CONF-04 期待結果と報告の比べ方: 比べ方の表と、ケースを満たす条件。
  - CONF-05 適合ケースが前提とする組。
- 規範仕様の入口の組の表、`loj/v1alpha4`の検査の章、FIXREF-02、common/v1alpha3のschemaの注記、参考の文書の参照を、分けた先の要件に向けた。要件との対応表とDDR-022を更新した。期待結果は変えていない。

## 旧版からのASTの対応表を、AST-01からAST-03に分ける（草案）

`loj/v1alpha4`のAST-01（意味ASTの形）の中に、変更検査で版を移すときだけに使う「旧版からのASTの対応表」があった（[law-of-japan/loj-spec#409](https://github.com/law-of-japan/loj-spec/issues/409)）。

- 対応表を[AST-03](spec/v1alpha4/06-semantic-model.md#ast-03-旧版からのastの対応表)として分けた。本文は変えていない。[規則とレベルの表](spec/v1alpha4/10-validation.md#規則とレベル)にAST-03の行を加えた。
- common/v1alpha3のCHG-09、参考の文書、このファイルの以前の項目のリンクを、AST-03に向けた。
- `migration`のケース（common-014〜020）の索引の`requirements`をAST-01からAST-03に変えた。期待結果と入力は変えていない。要件との対応表とDDR-039を更新した。

## SRCM-01を原典照合の章に移し、SRCM-01〜SRCM-04に分ける（草案）

common/v1alpha3のSRCM-01は、原典照合の全体を一つの要件に持ち、適合レベルの枠組みのVALの章の中にあった（[law-of-japan/loj-spec#408](https://github.com/law-of-japan/loj-spec/issues/408)）。

- 新しい章[L3の原典照合](spec/common/v1alpha3/12-source-match.md)を設け、SRCM-01を03-validation.mdから移した。本文はそのまま移し、要件の間の参照だけを直した。
  - SRCM-01 L3の原典照合: 対象のノード、欠落範囲、区分の結果と診断。
  - SRCM-02 照合記録の項目と資料の実体。
  - SRCM-03 文字の比較。
  - SRCM-04 原典照合の記録: 判定不能の理由の表、`sourceMatch.nodes`、`difference`。
- 診断は、従来どおりすべてSRCM-01の規則で報告する。期待結果とschemaは変えていない。
- SRCM-01へのリンク（VAL-05、CLREF-03、TYPE-02、loj-collation/v1alpha1、loj-glyphs/v1alpha3、参考の文書）を新しい章に向けた。このファイルの以前の項目も、リンク先だけを直した。
- 照合のケース（loj-collation/v1alpha1のcoll-001〜023、common/v1alpha3のcommon-066）の索引の`requirements`に、SRCM-02〜SRCM-04を加えた（`scripts/author_collation_cases.py`）。要件との対応表とDDR-041を更新した。

## 条項参照の解決の段階を、CLREF-01〜CLREF-03に移す（草案）

common/v1alpha3の条項参照の解決は、区分の入口のXREF-04と段階のXREF-07〜XREF-09の間に主題の違うXREF-05・XREF-06があり、続けて読めなかった（[law-of-japan/loj-spec#407](https://github.com/law-of-japan/loj-spec/issues/407)）。

- common/v1alpha3に系列CLREFと章[条項参照の解決の段階](spec/common/v1alpha3/11-clause-references.md)を設け、XREF-07をCLREF-01、XREF-08をCLREF-02、XREF-09をCLREF-03として本文をそのまま移した。要件の間のリンクだけを直した。XREF-07〜XREF-09は欠番とする。XREF-04は区分の入口としてXREFに残す。
- [系列の表](spec/README.md#要件id)のcommon/v1alpha3の行にCLREFを加えた。
- 適合ケースの索引の`requirements`と期待結果の規則、生成スクリプト、要件との対応表、用語集、DDR-037・041・045の要件IDを書き換えた。入力と結果は変えていない。このファイルの以前の項目の要件IDは当時のまま残し、リンク先だけを新しい章に向けた。
- 理由はDDR-037に記録した。

## CHG-02とCHG-03の主題を、CHG-06〜CHG-09に分ける（草案）

common/v1alpha3のCHG-02とCHG-03は、仕様で最も大きい二つの要件で、複数の主題を一つの要件IDにまとめていた。mergeのcommit、trailerの構文の誤り、条件に合わない`base`がどれもCHG-03の診断になる等、診断の規則が粗かった（[law-of-japan/loj-spec#406](https://github.com/law-of-japan/loj-spec/issues/406)）。

- [common/v1alpha3の変更の章](spec/common/v1alpha3/07-changes.md)で、次の部分を新しい要件に分けた。本文はそのまま移し、要件の間の参照と、報告する規則だけを直した。CHG-05は欠番のままとする。
  - CHG-06 正本ブランチの形: mergeのcommitの禁止、正本ブランチの始め方、最初のcommitの種類（CHG-03から）。
  - CHG-07 変更検査の入力と範囲: リポジトリの別、`head`・`base`、旧履歴の境界、条件に合わない入力（CHG-03から）。
  - CHG-08 正本のデータのファイルとモード: 「ファイルを変える」の定義と、モード`100644`（CHG-02から）。
  - CHG-09 migrationの検査: 一括移行の規則と、`loj/v1alpha2`へ`migration`しないこと（CHG-02から）。CHG-02の表の`migration`の検査の違反も、CHG-09の規則で報告する。範囲の外の正本のデータのファイル（履歴マニフェスト等）の変更は、従来どおりCHG-02で報告する。
- CHG-02には種類ごとの検査の表と範囲の外の変更を、CHG-03には種類の宣言と種類ごとの検査をせずに不合格とするcommitの扱いを残した。mergeのcommitと最初のcommitの種類の誤りは、種類ごとの検査をせずに不合格とすることは変えず、CHG-06の規則で報告する。モードの違反と範囲の外の変更の両方に当たる変更は、CHG-08とCHG-02の両方で報告する。
- 適合ケースの期待結果の規則を直した: common-017・018・020はCHG-09、common-062〜065はCHG-07。common-019（範囲の外の履歴マニフェスト）とcommon-060はCHG-02のままである。入力と結果は変えていない。
- common/v1alpha3に、CHG-06とCHG-08の負例を加えた: 正本ブランチにmergeのcommitを置く（common-078）、`format`と宣言して版パッケージのファイルを実行可能にする（common-079）。生成は`scripts/author_chg_shape_cases.py`。
- 公開した版（common/v1alpha1・v1alpha2）は変えていない。

## AST-01の`display`の列挙に、分類と条を加える

AST-01は「`display`は次のとおりとする」としてkindごとの`display`を挙げていたが、分類（Part、Chapter、Section、Subsection、Division）とArticleがなく、列挙だけを読むと定まっていないように見えた。条の`（見出し）`を`display`に含めるかを誤ると、原典照合（SRCM-01）の結果も変わる（[law-of-japan/loj-spec#405](https://github.com/law-of-japan/loj-spec/issues/405)）。

- [v1alpha4](spec/v1alpha4/06-semantic-model.md)、[v1alpha3](spec/v1alpha3/06-semantic-model.md)、[v1alpha2](spec/v1alpha2/06-semantic-model.md)のAST-01の列挙に、分類と条は見出し全体のラベルの原文（HEAD-01。条の`（見出し）`を含む。範囲の削除条はHEAD-04、v1alpha4のマーカーを付けた見出しはHEAD-05）とする要約を、要求の語を使わずに加えた。
- 各版のHEAD-01・HEAD-04（v1alpha4はHEAD-05も）がすでに定めていることの要約であり、どの版の意味も変えていない。公開した版（v1alpha2・v1alpha3）への変更は、説明の補足である。

## Recordの別名を参照の解決に使わないことを定める（草案）

登録台帳のRecordの別名（`aliases`）は「参照の解決にだけ使う」（loj-registry/v1alpha3のRID-03、loj-rebuild/v1alpha2のREB-02）とされていたが、RecordRef・固定参照・条項参照の解決の要件はどれも別名の使い方を定めておらず、別名で書いた参照を別名で解決するか未取得とするかが決まらなかった（[law-of-japan/loj-spec#404](https://github.com/law-of-japan/loj-spec/issues/404)）。

- common/v1alpha3の[VAL-03](spec/common/v1alpha3/03-validation.md#val-03-判定の入力と対象の記録版)に、登録台帳でRecord IDを解決するときは、値をRecordの`id`とコードポイントの列として比べ、別名とは比べず、大小文字だけが違う値も一致としないことを書いた。別名だけに当たる値は、登録台帳にないRecord ID（未取得）とする。RecordRef（関係、固定参照、`determinedBy`等）と条項参照の印に当てる。
- [RID-03](spec/loj-registry/v1alpha3/02-record-ids.md#rid-03-リポジトリの名前と参照の解決)（loj-registry/v1alpha3）と[REB-02](spec/loj-rebuild/v1alpha2/01-rebuild.md#reb-02-idの維持)（loj-rebuild/v1alpha2）の別名の用途を、旧リポジトリの名前を含む値（旧本文のリンク等）をRecord IDに読み替えることに限って書き直した。[用語集](docs/glossary.md)も合わせた。
- 公開した版（loj-registry/v1alpha1・v1alpha2、loj-rebuild/v1alpha1、共通の型のv1alpha1・v1alpha2）は変えていない。
- 適合ケースcommon-076・077を加えた。

## 条項参照の対象が`partial`の欠落に「重なる」範囲を定める（草案）

common/v1alpha3のXREF-09は、`partial`の`gaps`でScopeの`nodes`が示す欠落に対象が「重なる」場合を`noText`とするが、対象が欠落のノードの祖先のとき、範囲の途中のノードが欠落に当たるとき、範囲の端の一方だけが当たるときの扱いが読み分けられなかった（[law-of-japan/loj-spec#403](https://github.com/law-of-japan/loj-spec/issues/403)）。

- [XREF-09](spec/common/v1alpha3/11-clause-references.md#clref-03-条項参照のノードと期間中の変化)で、欠落範囲に当たるノードを、SRCM-01と同じく`nodes`に挙げたノードとその子孫とした。対象が当たれば`noText`、範囲の印では両端のどちらかが当たれば`noText`とする。
- 対象が欠落のノードの祖先であるだけのときと、範囲の両端の間のノードだけが当たるときは、当たらないものとして存在等を調べることを書いた。
- 従来の「`text`だけで重なりを決められない場合」は、`nodes`を持たない（`text`だけの）Scopeの場合と言い換えた。Scopeは`text`を必ず持ち、`nodes`は任意なので、同じ場合である。
- 適合ケースcommon-071〜075を加えた。

## 条項参照の期間中の後続版を判定できないときの扱いと、後続版・上限の範囲を定める（草案）

common/v1alpha3のXREF-09の期間中の後続版の再検査は、後続版の本文が`absent`のとき、取得できないとき、L1に不合格のときの扱いを定めず、VAL-02の既定どおり判定不能を報告すると、VAL-04の「警告しか出さない検査」の列挙にないので区分が未完了になり、「区分の結果を変えず」と合わなかった。「候補に由来し」の範囲と、上限の版の施行の時点が精度が月・年のときの扱いも決まっていなかった（[law-of-japan/loj-spec#402](https://github.com/law-of-japan/loj-spec/issues/402)）。

- [XREF-09](spec/common/v1alpha3/11-clause-references.md#clref-03-条項参照のノードと期間中の変化)に、後続版が候補なら`noText`・`unavailable`・`unprocessable`・`invalidAst`となるものであるときは、その後続版について判定不能を報告し、ほかの後続版の再検査を続けることを書いた。
- この判定不能を、[VAL-04](spec/common/v1alpha3/03-validation.md#val-04-結果の値)の警告しか出さない検査の判定不能に加え、区分の結果を決めるときに数えないとした。後続版の版パッケージを参照元として判定することは別で、その結果は数える。
- 後続版を、候補を基礎状態（HIST-04を推移的にたどったもの）とするactiveの版のうち施行の時点が確定日のものと定めた。
- 上限を決める版の施行の時点に一つでも確定日でないもの（精度が月・年の`date`、`pending`等）があれば、上限が確定しないものとし、再検査をしないことを書いた。
- 適合ケースcommon-070を加えた。

## 参照先のファイルを読めない条項参照の印の結果を`unprocessable`とする（草案）

common/v1alpha3のCORE-05は、条項参照の参照先の版パッケージの版が参照元の組の`loj`の列の版と違うときに、その参照を処理不能とするが、XREF-04の印の`result`に処理不能に当たる値がなく、診断の規則、版を比べる時点、参照先の履歴マニフェストを読めないときの扱いも決まっていなかった（[law-of-japan/loj-spec#401](https://github.com/law-of-japan/loj-spec/issues/401)）。

- 印の`result`に`unprocessable`を加えた（[XREF-04](spec/common/v1alpha3/10-cross-record.md#xref-04-条項参照の解決)、報告と期待結果のschema）。違反とも判定不能ともせず、処理不能として区分を未完了にする。
- [CORE-05](spec/common/v1alpha3/01-overview.md#core-05-種類ごとの版と対応表)に、参照先のファイルを読む判定（XREF-07の履歴マニフェスト、XREF-09の候補の版パッケージ）を、参照先のRecordが組に当たらないとき、読むファイルが処理不能のとき、候補の版パッケージの版が参照元の組の`loj`の列の版と違うときに行わず、`unprocessable`とすることを書いた。関係の相手のRecordの履歴マニフェストを読む判定と同じ扱いである。版を比べるのは、意味ASTを得る候補の版パッケージだけとし、参照先のファイルを読まずに止まる印は処理不能にしない。
- [VAL-04](spec/common/v1alpha3/03-validation.md#val-04-結果の値)に、組に当たる参照先の版パッケージの版が違うための処理不能の理由を、CORE-05の診断で版パッケージごとに一件示すことを書いた。組に当たらないRecordと処理不能のファイルの理由の診断は、従来の規則による。
- XREF-07・XREF-09に、`unavailable`（未取得）と`unprocessable`の分け方を書いた。
- 適合ケースcommon-067〜069を加えた。

## 組11の入力の原典照合のケースを、common/v1alpha3のスイートに移す（草案）

loj-collation/v1alpha1のスイートが前提とする組は13だけだが、coll-010（組11の文字列の`fixed`だけでは対応なし）の入力は`loj-history/v1alpha1`と`loj/v1alpha4`で、組11にだけ当たる。組13だけを処理する検査器ではCORE-05で処理不能となり、組11で処理した期待結果を満たせなかった（[law-of-japan/loj-spec#400](https://github.com/law-of-japan/loj-spec/issues/400)）。

- coll-010を、組11・13を前提とするcommon/v1alpha3のスイートのcommon-066に移した。入力と期待結果のバイト列は変えていない。期待結果はcommon/v1alpha3のSRCM-01（照合記録のない組では本文のある版を合格にしない）によるので、要件からCOLL-01を除いた。
- coll-010は欠番とした。表の組を「11・13」にする案は、組11が照合記録の版の列を持たない（`なし`）ので取らなかった。

## 規範仕様の入口に、仕様の目的と、EBNF・実装・形式的な検証の資料の扱いを書く

規範仕様の入口は、規範とするものにJSON Schemaと適合データを挙げていたが、各版の構成の章とDDR-043で規範としているEBNF（`grammar/`）を挙げていなかった。仕様の目的と、形式的なモデル・証明を規範とするかも書いていなかった（[law-of-japan/loj-spec#411](https://github.com/law-of-japan/loj-spec/issues/411)）。

- [規範仕様の入口](spec/README.md)の冒頭に、仕様が定めるもの（構文、データモデル、意味、適合）と目的（独立に実装でき、適合を一つの実装の挙動によらずに決められること）を書いた。
- [規範とするもの](spec/README.md#規範とするもの)に`grammar/`のEBNFを加えた。検査器等の実装の挙動と、形式的なモデル・証明は規範を定めず、規範と食い違う場合は規範に従うことを書いた。
- [要求レベル](spec/README.md#要求レベル)に、EBNFは構文を定め、各版の要件がそれを引いて適用し、適用と違反の報告は引く要件によることを書いた。EBNFと本文の食い違いは、既存の「規範の間に矛盾があれば、仕様の欠陥として報告する」による。
- どの版の意味も変えていない。公開した版を含め、EBNFはすでに各版の構成の章（[v1alpha2](spec/v1alpha2/01-overview.md)、[v1alpha3](spec/v1alpha3/01-overview.md)、[v1alpha4](spec/v1alpha4/01-overview.md)）で規範としており、入口の一覧をそれに合わせただけである。
- 形式的な記述を規範にしない理由を[DDR-043](docs/design-decisions/043-source-of-truth.md#形式的な記述と検証の資料)に追記した。

## 変更検査の報告に、与えたbaseと旧履歴の境界を記録する場所を加える（草案）

common/v1alpha3の[VAL-03](spec/common/v1alpha3/03-validation.md#val-03-判定の入力と対象の記録版)は、変更検査の結果に、リポジトリ、`head`、与えた`base`と旧履歴の境界を記録することを求めるが、[報告のschema](schemas/common/v1alpha3/report.schema.json)の`target`は`repository`・`commit`・`path`だけを持ち、閉じていた。schemaに合う報告では、この要求を満たせなかった（[law-of-japan/loj-spec#397](https://github.com/law-of-japan/loj-spec/issues/397)）。

- 報告のschemaの`target`に、任意の`base`と`legacyBoundary`を加えた。変更検査では、`commit`を`head`とする。
- VAL-03に、報告のschemaのどの項目に記録するかを書いた。要求は変えていない。
- テストと[実装ガイド](docs/implementation-guide.md#適合ケースの使い方)に加えた。

## 適合ケースのスイートごとに、期待結果が前提とする組を定める（草案）

版パッケージを持たない履歴だけの法令リポジトリは組1〜7と組11に当たり、CORE-05（common/v1alpha3）でその組は組11になる。loj-history/v1alpha1のスイートのhist-015等は同じ種類の入力に`common/v1alpha1`の診断を、common/v1alpha3のcommon-057は`common/v1alpha3`の診断を期待しており、対応表のすべての組を処理する検査器は両方には合格できなかった（[law-of-japan/loj-spec#396](https://github.com/law-of-japan/loj-spec/issues/396)）。

- [規範仕様の入口](spec/README.md#適合ケースが前提とする組)に、スイートごとに期待結果が前提とする組の表を加えた（例: loj-history/v1alpha1は組1・2・4・7）。
- common/v1alpha3の[CONF-01](spec/common/v1alpha3/04-conformance.md#conf-01-適合ケース)に、ケースの期待結果はその組だけを処理する検査器の結果であり、ほかの組も処理する実装は、表にない組を処理しないものとしてRecordの組を決めることを加えた。
- 既存のケースの期待結果は変えていない。`verify.py`が表の形を検査する。理由は[DDR-046](docs/design-decisions/046-suite-groups.md)、実装者向けの説明は[実装ガイド](docs/implementation-guide.md#適合ケースの使い方)にある。

## loj/v1alpha4の適合ケースに、law.yamlの形（MAN-01）の負例を加える（草案）

`loj/v1alpha4`の適合ケースに、期待結果でMAN-01を挙げる負例がなかった。`law.yaml`の未知のフィールドをMAN-01で報告すると決めた（[law-of-japan/loj-spec#364](https://github.com/law-of-japan/loj-spec/issues/364)）が、それを確かめるケースもなかった（[law-of-japan/loj-spec#385](https://github.com/law-of-japan/loj-spec/issues/385)）。

- 未知のフィールド（pkg-046）、存在しない日付（pkg-047）、YAMLの重複キー（pkg-048）、空の`unsupportedFeatures`（pkg-049）の負例を加えた。`loj/v1alpha3`のpkg-064・084・102・197の`schemaVersion`を`loj/v1alpha4`に替えた写しで、期待結果はMAN-01（`schemaVersion: loj/v1alpha4`）である（`scripts/author_manifest_cases.py`）。版パッケージのケースなので、`rejectedBy: schema`の印は付けない。
- テスト、CONTRIBUTINGの表、[要件との対応表](docs/coverage.md)に加えた。要件の本文は変えていない。

## 再構築で使う資料の固定の手段を、組の共通の型のSourceによって書き分ける（草案）

loj-rebuild/v1alpha2のREB-04は、使う資料を`fixed`で固定することを推奨していた。再構築報告は共通の型のv1alpha3の組（組11・13）にも付けられるが、その組では外部資料の固定に`fixed`の文字列を使えず（TYPE-02のMUST NOT）、`artifacts`で固定する。REB-04の推奨とTYPE-02が矛盾していた（[law-of-japan/loj-spec#373](https://github.com/law-of-japan/loj-spec/issues/373)）。

- [REB-04](spec/loj-rebuild/v1alpha2/01-rebuild.md#reb-04-原典資料の事前の確認)の推奨（SHOULD）を、資料の内容を固定することとし、固定の手段は組の共通の型のSourceによるとした。共通の型のv1alpha2の組（組3・5・6）では`fixed`、v1alpha3の組（組11・13）では、LoJの外の資料は`artifacts`、LoJの中の資料は`fixed`である。
- [REB-05](spec/loj-rebuild/v1alpha2/01-rebuild.md#reb-05-原典の入手経路と記録)の「URIを持たない資料に`fixed`を設定できなくてもよい」を、内容を固定できなくてもよい（REB-04の推奨によらない）とした。
- 組3・5・6での判定は変わらない。組11・13では、推奨に従うと違反になる矛盾がなくなる。

## 版の本文の出どころをREB-03に一か所置き、改正後の全文から本文を起こさない規則を一つにまとめる（草案）

loj-rebuild/v1alpha2で、本文を原典資料から作ることと旧本文を根拠にしないことが、REB-03とREB-06（記録する値に「本文」を含めていた）の二か所にあった。改正後の全文から本文を起こさないことは、旧本文をREB-03、e-GovをREB-05に分けて書き、REB-05の禁止は原典を入手できない場合の箇条の中にあった（[law-of-japan/loj-spec#372](https://github.com/law-of-japan/loj-spec/issues/372)）。

- [REB-03](spec/loj-rebuild/v1alpha2/01-rebuild.md#reb-03-本文の出どころ)の禁止（MUST NOT）を、旧本文・e-Govの法令データ等の改正後の全文に及ぶ一つの要求にした。全文を下書きにして原典資料と照合して直すこと（REB-03のMAY）はこの禁止に当たらず、原典資料を入手できない場合は照合できないので全文から本文を作れないことを書いた。判定は変わらない。
- [REB-05](spec/loj-rebuild/v1alpha2/01-rebuild.md#reb-05-原典の入手経路と記録)は、入手できない場合に本文のない版として記録してよいこと（MAY）だけにし、e-Govの全文の禁止はREB-03へのリンクにした。
- [REB-06](spec/loj-rebuild/v1alpha2/01-rebuild.md#reb-06-旧データの手がかりとしての利用)の記録する値の列挙から本文を除き、版の本文の出どころはREB-03へのリンクにした。

## Record IDのファイル名との一致をREG-01に、大小文字を区別しない比べ方をRID-01にまとめる（草案）

loj-registry/v1alpha3で、ファイル名と`id`の一致がREG-01（MUST）とREG-02の表の制約の二か所にあり、大小文字だけが違うIDの扱いとその理由がRID-01・RID-02・RID-05に三度書かれていた（[law-of-japan/loj-spec#371](https://github.com/law-of-japan/loj-spec/issues/371)）。

- [REG-02](spec/loj-registry/v1alpha3/01-registry.md#reg-02-recordのファイル)の表の`id`の欄から一致の制約を除き、[REG-01](spec/loj-registry/v1alpha3/01-registry.md#reg-01-置き場所と形式)へのリンクにした。違反はこれまでどおりREG-01で報告する。
- [RID-02](spec/loj-registry/v1alpha3/02-record-ids.md#rid-02-idの文字種と長さ)の、大小文字だけが違うIDの箇条を除いた。比べ方と理由は[RID-01](spec/loj-registry/v1alpha3/02-record-ids.md#rid-01-新しいrecord-idの発行)にある。
- [RID-05](spec/loj-registry/v1alpha3/02-record-ids.md#rid-05-統合分割撤回)は、大小文字だけが違うIDを同じIDとすることをRID-01の比べ方へのリンクにした。判定は変わらない。

## 表示用の値を参照の解決・同一性の判断・順序の決定に使わない規則を、CORE-02に一か所置く（草案）

表示用の値（`label`、名称等）を参照の解決等に使わない規則が、HIST-01とREV-02（Revisionの`label`）、RID-03とREG-02の表（登録台帳の`label`と名称）、REG-06、TYPE-01に、禁じる範囲を少しずつ変えて書かれていた（[law-of-japan/loj-spec#370](https://github.com/law-of-japan/loj-spec/issues/370)）。

- common/v1alpha3の[CORE-02](spec/common/v1alpha3/01-overview.md#core-02-ファイルの種類とschemaversion)に、各種類の要件が表示用と定める値を、根拠・参照の解決・同一性の判断・順序の決定に使わない要求（MUST NOT）を置き、表示用の値の一覧を挙げた。版パッケージの`law.number`・`law.promulgatedAt`はその一つとした。
- [TYPE-01](spec/common/v1alpha3/05-types.md#type-01-recordref)、loj-history/v1alpha2の[HIST-01](spec/loj-history/v1alpha2/01-history.md#hist-01-ファイルと形式)・[REV-02](spec/loj-history/v1alpha2/02-revision-ids.md#rev-02-可読ラベル)、loj-registry/v1alpha3の[RID-03](spec/loj-registry/v1alpha3/02-record-ids.md#rid-03-リポジトリの名前と参照の解決)・[REG-02](spec/loj-registry/v1alpha3/01-registry.md#reg-02-recordのファイル)・[REG-06](spec/loj-registry/v1alpha3/01-registry.md#reg-06-名称)は、表示用の値であることとCORE-02へのリンクにした。種類に固有の禁止（可読ラベルから意味を導かない、RecordRefの`label`を番号主張の代わりにしない、リポジトリの名前・説明文・READMEを参照の解決に使わない）は残した。
- `loj/v1alpha4`の[MAN-01](spec/v1alpha4/02-manifest.md#man-01-lawyamlの形)の`number`・`promulgatedAt`の「根拠・順序・同定に使わない」も、CORE-02へのリンクにした。一覧は例示であり、附則の`supplements[].title`等、各種類の要件が表示用と定める値はすべて表示用の値である。
- 登録台帳の`label`と名称にも、同一性の判断と順序の決定に使わないことが及ぶようになった。これらの値はもともと参照の解決に使わず、判定の入力でないので、適合の結果は変わらない。
- [用語集](docs/glossary.md)の表示用の値と、[要件との対応表](docs/coverage.md)のCORE-02・RID-03・REV-02の行を合わせた。

## Sourceの`id`の一意をTYPE-02だけに置き、版パッケージの有無を一対一の対応の一つの要求にまとめる（草案）

Sourceの`id`の一意がTYPE-02の表とHIST-02の両方にあり、違反を報告する規則が決まらなかった。HIST-08では、版パッケージの存在、`absent`の版に置かないこと、ディレクトリとの一対一の対応が三つの要求に分かれ、三つ目が前の二つを含んでいた（[law-of-japan/loj-spec#369](https://github.com/law-of-japan/loj-spec/issues/369)）。

- loj-history/v1alpha2の[HIST-02](spec/loj-history/v1alpha2/01-history.md#hist-02-トップレベル)の要求を、common/v1alpha3の[TYPE-02](spec/common/v1alpha3/05-types.md#type-02-source)へのリンクにした。TYPE-02には、表の制約にあった一意の要求を、どの種類のファイルのSourceにも及ぶ箇条（MUST）として明示した。重複した`id`はTYPE-02の規則で報告する。
- [HIST-08](spec/loj-history/v1alpha2/01-history.md#hist-08-本文の状態)の三つの要求を、一対一の対応の一つの要求（MUST）にまとめ、違反の例（版パッケージがない、`absent`の版にディレクトリがある、どの版でもないディレクトリがある）をその下に挙げた。どれもHIST-08の違反で、判定は変わらない。

## 意味ASTを使うL3・L4の判定で、L1が不合格の版を判定不能とする原則をVAL-02に置く（草案）

版パッケージのL1が不合格で意味ASTを得られないとき、それを使うL3・L4の判定を判定不能にし、不合格にしないことを、TYPE-07とGLYPH-11がほぼ同文で、SRCM-01とCOLL-01がそれぞれの言い方で書いていた。HIST-13のように飛ばして判定不能にしない例外との区別も読み取りにくかった（[law-of-japan/loj-spec#368](https://github.com/law-of-japan/loj-spec/issues/368)）。

- common/v1alpha3の[VAL-02](spec/common/v1alpha3/03-validation.md#val-02-独立した判定)に、意味ASTを使うL3・L4の検査は、L1が不合格の版について判定不能とし（MUST）、L1の不合格を理由に不合格にしない（MUST NOT）原則を置いた。別の扱い（HIST-13の飛ばす版、XREF-09の`invalidAst`等）を定める要件はその要件による。変更検査のCHG-04は、適合レベルの外の検査で、本文が一部しかない版も扱うので、その判定不能の要求を残した。
- [TYPE-07](spec/common/v1alpha3/05-types.md#type-07-scopeとノードの照合)、loj-glyphs/v1alpha3の[GLYPH-11](spec/loj-glyphs/v1alpha3/01-glyphs.md#glyph-11-互換漢字と異体字セレクタの注記)、[SRCM-01](spec/common/v1alpha3/12-source-match.md#srcm-01-l3の原典照合)、loj-collation/v1alpha1の[COLL-01](spec/loj-collation/v1alpha1/01-collation.md#coll-01-ファイルと項目)は、意味ASTを使うことの明記と、VAL-02へのリンクにした。判定は変わらない。

## 構造の要件のIDとASTの値をID-01・AST-01へのリンクにし、一つのファイルで書く規則をMAN-03に置く（草案）

`loj/v1alpha4`の構造の要件が、ID-01のIDの導出とAST-01の`number`・`display`を書き直していた（TABLE-03は「とする」で定義していた）。`numbering=implicit`の項と列記に表示番号の検査をしないことはDISP-01・PARA-01・LIST-01の三か所にあった。項の形式の本則と直接の項の形式の附則を一つのファイルで書く規則は、MAN-03・PARA-03（MUST）・HEAD-03にあり、附則の違反を報告する規則が決まらなかった（[law-of-japan/loj-spec#367](https://github.com/law-of-japan/loj-spec/issues/367)）。

- [PRE-01](spec/v1alpha4/09-structures.md#pre-01-前文)、[PRE-02](spec/v1alpha4/09-structures.md#pre-02-制定文)、[TOC-01](spec/v1alpha4/09-structures.md#toc-01-目次)、[LIST-01](spec/v1alpha4/09-structures.md#list-01-列記)、[AMEND-01](spec/v1alpha4/09-structures.md#amend-01-改正規定と改正内容)、[PARA-03](spec/v1alpha4/09-structures.md#para-03-項の形式の本則)、[TABLE-02](spec/v1alpha4/09-structures.md#table-02-行のkey)、[TABLE-03](spec/v1alpha4/09-structures.md#table-03-セル)のIDと`number`・`display`の値を、ID-01・AST-01へのリンクにした。値は変わらない。
- 表示番号を持たないもの（`numbering=implicit`の項と列記）に表示番号の検査をしないこと（MUST NOT）と、本文の先頭の数字や「一」を本文に残すことを[DISP-01](spec/v1alpha4/05-directives.md#disp-01-表示番号)に置き、PARA-01・LIST-01はリンクにした。判定は変わらない。
- 項の形式の本則と直接の項の形式の附則を一つのファイルで書く規則（MUST）を[MAN-03](spec/v1alpha4/02-manifest.md#man-03-読み込みの順序とファイルの分割)に置き、違反をMAN-03の規則で報告するとした。PARA-03とHEAD-03はリンクにした。項の形式の本則を二つのファイルに分けた違反は、これまでのPARA-03ではなくMAN-03で報告する。既存の期待結果は変わらない。
- `loj/v1alpha4`の適合ケースに、二つのファイルに分けた項の形式の本則（pkg-044）と直接の項の形式の附則（pkg-045）の負例（MAN-03）を加えた（`scripts/author_single_file_cases.py`）。
- [検査の章](spec/v1alpha4/10-validation.md)のMAN-03の行と、[要件との対応表](docs/coverage.md)のPARA-03の行を合わせた。

## L2の参照の印と条項参照の印に共通の認識・構文・配置の規則を、REF-02とREF-03にまとめる（草案）

`loj/v1alpha4`で、L2の参照の印（REF-02・REF-03）と条項参照の印（REF-09・REF-10）が、印の認識・構文・配置の規則を並行して書き、除くもの（画像のリンク先、コード内の字列、未使用の定義）がREF-09にしかなかった（[law-of-japan/loj-spec#366](https://github.com/law-of-japan/loj-spec/issues/366)）。

- [REF-02](spec/v1alpha4/08-references.md#ref-02-印の構文)に、二種類の印に共通の認識（リンク先の解き方、大小文字、リンクの種類、除くもの、見出しのリンク）と構文（titleのないインラインリンク、空でない表示語句、文法、小文字のスキーム）を置いた。除くものはL2の参照の印にも及ぶと明記した。CommonMarkでこれらはリンクではないので、判定は変わらない。
- [REF-03](spec/v1alpha4/08-references.md#ref-03-印を置けない場所)に、二種類の印に共通の配置の禁止を置いた。
- 規則の正と報告する規則を分けた（DDR-022）。違反は、L2の参照の印ではREF-02・REF-03（L2）、条項参照の印では[REF-09](spec/v1alpha4/08-references.md#ref-09-条項参照の印の構文)・[REF-10](spec/v1alpha4/08-references.md#ref-10-条項参照の印の配置)（L1）の規則で報告する。報告する規則とレベルは変えていない。REF-09には、`lojxref:`に固有の書き方（Record ID、版、ノード）を残した。
- [AST-01](spec/v1alpha4/06-semantic-model.md#ast-01-意味astの形)の`text`の置き換えと、旧版からのASTの対応表の前提を、REF-02の認識を引く形にした。対応表の前提は、見出しの中のリンクも調べる点だけが違う。
- 検査の章の表を合わせた。

## 意味ASTの親と子の表を要約とし、行ごとに正の要件と報告する規則を示す（草案）

`loj/v1alpha4`で、親子と子の数の制約がDIR-02の親の表と、AST-01の親と子の表の両方にあり、HEAD-04・AMEND-02・PRE-01等にも同じ制約があった。違反をどの規則で報告するかが、文面から決まらなかった（[law-of-japan/loj-spec#365](https://github.com/law-of-japan/loj-spec/issues/365)）。

- 正は入力の側の要件（マーカーで書く構造はDIR-02、見出しで書く分類・条はHEAD-02・HEAD-04、本則・附則の形式はPARA-03・HEAD-03、前置部分はPRE-01・PRE-02・TOC-01、改正規定はAMEND-01・AMEND-02等）とした。既存の適合ケースの期待結果も、これらの規則で報告している。
- [AST-01](spec/v1alpha4/06-semantic-model.md#ast-01-意味astの形)の親と子の表を、入力の要件から導かれる要約と明示し、「正の要件」の列を加えた。各行の違反は、その列の要件の規則で報告する。分類の子の数（1以上）は、ほかの要件に正がなく、PARA-03とAMEND-02がAST-01の違反として引いているので、AST-01を正とし、要求の語（MUST）をAST-01の箇条に置いた。附則の子の数（1以上）も、表にだけあってほかの要件に正がないので、同じくAST-01を正とした。表は要求の語のない記述だったので、子のない附則を違反とするのは新しい要求である。
- 分類の子の数はこれまでもAST-01の違反とされ（PARA-03、AMEND-02）、ほかの制約は入力の要件の規則で報告していたので、それらの報告する規則は変わらない。
- `loj/v1alpha4`の適合ケースに、条のない章（pkg-042）と見出しだけの附則（pkg-043）の負例を加えた（`scripts/author_child_count_cases.py`）。これまで分類と附則の子の数のケースはなかった。

## law.yamlの未知のフィールドの要求をCORE-02に置き、報告する規則をMAN-01に決める（草案）

`law.yaml`の未知のフィールドを黙って無視しない要求（MUST NOT）が、共通の型のCORE-02と版パッケージのBASIC-04の二か所にあり、違反をBASIC-04・MAN-01・BASIC-01のどれで報告するかが読み分けられなかった（[law-of-japan/loj-spec#364](https://github.com/law-of-japan/loj-spec/issues/364)）。

- `loj/v1alpha4`の[BASIC-04](spec/v1alpha4/01-overview.md#basic-04-拡張の禁止)の要求の語を、予約したマーカーと構造の見出し（L1）だけにした。未知のManifestのフィールドは、common/v1alpha3の[CORE-02](spec/common/v1alpha3/01-overview.md#core-02-ファイルの種類とschemaversion)（schemaは閉じている）により拒否し、[MAN-01](spec/v1alpha4/02-manifest.md#man-01-lawyamlの形)の規則で報告するとした。CORE-02の表は`law.yaml`のschemaをMAN-01としており、VAL-07も未知のフィールドをその種類の形式の要件の規則で報告するので、それに合わせた。
- [検査の章](spec/v1alpha4/10-validation.md)の表で、BASIC-04をL1（マーカー・見出し）だけにし、MAN-01の対象に未知のフィールドを加えた。
- 各種類の01の「schemaは閉じており、未知のフィールドを拒否する」は、要求の語のない要約なので残した。

## 字体の変換・正規化・踊り字の展開をしない規則を、CHAR-01・CHAR-02にまとめる（草案）

正本のコードポイント列を変える操作（正規化、字体の変換、踊り字の展開）の禁止が、CHAR-01・CHAR-02と、派生処理の結果で書き換えない要求（CHAR-05）に二重にあり、踊り字はCHAR-02（MUST NOT）とGLYPH-08（MUST）の両方に要求の語があった（[law-of-japan/loj-spec#363](https://github.com/law-of-japan/loj-spec/issues/363)）。意味は変えていない。

- common/v1alpha3の[CHAR-05](spec/common/v1alpha3/02-characters.md#char-05-派生処理の分離)の「派生処理の結果で、正本のデータのコードポイント列を書き換えてはならない」を、派生処理は正本と別の値を作り、書き戻さないことはCHAR-01（保持と正規化の禁止）とCHAR-02（字体の変換と踊り字の展開の禁止）による、という要約にした。一覧の新字体への統一や検索用の異体字の統合、比較のための変換の結果を書き戻すことも、CHAR-01の選んだコードポイント列の保持（MUST）の違反に当たるので、禁じる範囲は変わらない。CHAR-05は、派生処理の一覧と分離を定める。
- loj-glyphs/v1alpha3の[GLYPH-08](spec/loj-glyphs/v1alpha3/01-glyphs.md#glyph-08-踊り字)の一つ目の箇条で、展開と変換の禁止をCHAR-02へのリンクにした。原典の記号のまま転記する要求（MUST）と、使う文字の表は変えていない。
- [SRCM-01](spec/common/v1alpha3/12-source-match.md#srcm-01-l3の原典照合)の比較の文を、比較にはCHAR-05の派生処理のうちUnicode正規化、字体変換、踊り字の展開を使わない、という形にした。[TYPE-07](spec/common/v1alpha3/05-types.md#type-07-scopeとノードの照合)の、変換した文字列を書き戻さない根拠をCHAR-01にした。

## 派生ビューが判定の対象外であることをVIEW-01に置き、固定参照の値と案内の規則を分ける（草案）

common/v1alpha3で、派生ビューが適合の判定の対象でないことがCORE-01・VIEW-01・VIEW-07の三か所に、派生ビューのcommitを固定参照にしない要求（MUST NOT）がFIXREF-04とVIEW-04の二か所にあった（[law-of-japan/loj-spec#362](https://github.com/law-of-japan/loj-spec/issues/362)）。意味は変えていない。

- 派生ビューの規範性の正を[VIEW-01](spec/common/v1alpha3/09-views.md#view-01-定義と一方向性)の表とし、[CORE-01](spec/common/v1alpha3/01-overview.md#core-01-データの構成)と[VIEW-07](spec/common/v1alpha3/09-views.md#view-07-適合との関係)の文はそこへのリンクにした。VIEW-07には、生成できたことを適合の証明にしない要求と、生成の条件の箇条を残した。
- [FIXREF-04](spec/common/v1alpha3/08-references.md#fixref-04-commitの条件)は固定参照の値（構造化形式の`commit`、文字列表記の`@<commit>`）の規則、[VIEW-04](spec/common/v1alpha3/09-views.md#view-04-参照の区別)はビューの表示や説明での案内の規則であることを、文面で分けた。VIEW-04は値の規則をFIXREF-04へのリンクで引く。

## 未取得の扱いをVAL-04に、二つの時点の一致の比べ方をTIME-03にまとめる（草案）

common/v1alpha3で、未取得の扱い（不存在とみなさない、違反にしない、判定不能として数える）がVAL-03・VAL-04・VAL-06・XREF-01・FIXREF-06・TYPE-01に書かれ、要求の語は固定参照のFIXREF-06にしかなかった。XREF-03とXREF-06は、二つの時点の一致の同じ比べ方をそれぞれ書いていた（[law-of-japan/loj-spec#361](https://github.com/law-of-japan/loj-spec/issues/361)）。

- [VAL-04](spec/common/v1alpha3/03-validation.md#val-04-結果の値)に、未取得の定義と扱いの箇条を置いた。未取得を不存在とみなさず、違反としない（MUST NOT）。判定不能の一つとして数えて結果を未完了にし（数えない判定不能の項は及ぶ）、件数と参照ごとの対象を報告する。件数と対象の報告は、これまでVAL-06（L4）にだけあったものを、未取得の全体に及ぼした。これまで要求の語はFIXREF-06（固定参照）にだけあり、L4の関係の解決等では要求の語のない文で決まっていた。
- [VAL-03](spec/common/v1alpha3/03-validation.md#val-03-判定の入力と対象の記録版)、[VAL-06](spec/common/v1alpha3/03-validation.md#val-06-l4の区分)、[XREF-01](spec/common/v1alpha3/10-cross-record.md#xref-01-関係の解決)、[FIXREF-06](spec/common/v1alpha3/08-references.md#fixref-06-解決できない場合)、[TYPE-01](spec/common/v1alpha3/05-types.md#type-01-recordref)の未取得の扱いの文を、VAL-04へのリンクにした。未取得になる条件は、それぞれの要件に残した。
- [TIME-03](spec/common/v1alpha3/06-time.md#time-03-derivedとcalc)に、二つの時点の一致を比べる検査の比べ方（両方が確定日のときだけ比べ、食い違えば違反、一方が確定日でなければ判定不能。どちらもその検査の規則で報告する）を置き、[XREF-03](spec/common/v1alpha3/10-cross-record.md#xref-03-時点の整合)と[XREF-06](spec/common/v1alpha3/10-cross-record.md#xref-06-公布の時点の整合)はそれを引く形にした。

## 固定参照の章で二か所にあった、ノードと登録空間とSourceのfixedの規則を一か所にまとめる（草案）

Revision参照にノードを付けない規則の要求の語がFIXREF-02とFIXREF-07に、文字列表記で登録空間を省かない要求が登録台帳のRID-04に、Sourceの`fixed`の型がTYPE-02・FIXREF-01・FIXREF-03にあった（[law-of-japan/loj-spec#360](https://github.com/law-of-japan/loj-spec/issues/360)）。

- common/v1alpha3の[FIXREF-02](spec/common/v1alpha3/08-references.md#fixref-02-文字列表記)の「`@<commit>`のない`#<node>`を使ってはならない」から要求の語を除き、正の[FIXREF-07](spec/common/v1alpha3/08-references.md#fixref-07-ノードの指定)へのリンクにした。FIXREF-07の「Revision参照にノードを付けてはならない」を、固定参照でない参照（Record参照、Revision参照）にノードを付けてはならない、構造化形式でも文字列表記でも同じ、とした。FIXREF-02の旧文はRecord参照に付けた`#<node>`も禁じていたので、禁じる範囲は変わらない。
- 文字列表記で登録空間を省略しない要求（MUST NOT）を、文字列表記を定めるFIXREF-02に移した。loj-registry/v1alpha3の[RID-04](spec/loj-registry/v1alpha3/02-record-ids.md#rid-04-登録空間の識別子)はFIXREF-02へのリンクにした。RID-04は固定参照の文字列表記とだけ書いていたが、FIXREF-02の表記はどの参照も`loj:<space>/`で始まるので、要求の範囲をRecord参照とRevision参照の文字列表記にも広げた（草案での拡張であり、FIXREF-02の構文とは合う）。
- [FIXREF-03](spec/common/v1alpha3/08-references.md#fixref-03-固定参照の解決)の最後の「LoJの中の資料をSourceの`fixed`で指すときは、FixedRefを使う」を除いた。`fixed`の型の正は[TYPE-02](spec/common/v1alpha3/05-types.md#type-02-source)の表である。
- 公開した版は変えていない。

## CHG-02〜CHG-04で二度ずつ書いていた定義と条件を、一か所にまとめる（草案）

common/v1alpha3のCHG-02・CHG-03で、正本のデータのファイルを「変える」の中身、CHG-04の判定不能に当たらない場合、`base`と旧履歴の境界の条件が、それぞれ二か所以上に書かれていた（[law-of-japan/loj-spec#359](https://github.com/law-of-japan/loj-spec/issues/359)）。意味は変えていない。

- [CHG-02](spec/common/v1alpha3/07-changes.md#chg-02-種類ごとの検査)の表の`auxiliary`の検査の欄を、「変える」の定義を引く形にした。定義の次の箇条の「モードだけを変えた場合も同じである」を除いた（定義がモードの変更を含む）。
- CHG-04の判定不能に当たらない場合を、[CHG-04](spec/common/v1alpha3/07-changes.md#chg-04-astを生成できない版)の一つの箇条（版のASTを比べるのは、CHG-02の表の検査がその版のASTの一致を求める種類だけである）にまとめた。CHG-02の`correction`等・登録台帳の`metadata`・`auxiliary`の三か所の記述は、除くかCHG-04へのリンクにした。
- [CHG-03](spec/common/v1alpha3/07-changes.md#chg-03-種類の宣言)の、条件に合わない境界または`base`を与えた検査の項から、条件の再度の列挙を除き、「上の条件に合わない境界（登録台帳のリポジトリの検査に与えた境界を含む）または`base`」とした。`base`の項の扱いの先取りも、その項へのリンクにした。

## 独自の内容を持たないCHG-05を、common/v1alpha3で欠番にする（草案）

common/v1alpha3のCHG-05の三つの箇条は、どれも[VAL-07](spec/common/v1alpha3/03-validation.md#val-07-規則と診断)の要約であり、変更の種類の章の冒頭がCHG-05を、CHG-05がVAL-07を引く二段の参照になっていた（[law-of-japan/loj-spec#358](https://github.com/law-of-japan/loj-spec/issues/358)）。意味は変えていない。

- common/v1alpha3の[変更の種類の章](spec/common/v1alpha3/07-changes.md)からCHG-05を除き、欠番とした。章の冒頭に、変更検査が適合レベルとは別に報告する検査でL3に含めないことと、適合の主張との関係がVAL-07によることを書いた。公開したv1alpha1・v1alpha2のCHG-05は変えていない。
- [DDR-023](docs/design-decisions/023-version-states.md)の、合格の主張が検査していないcommitに及ばないことの根拠を、CHG-05から[VAL-03](spec/common/v1alpha3/03-validation.md#val-03-判定の入力と対象の記録版)に改めた。
- 要件との対応表を合わせた。

## CONF-01の期待結果と報告の比べ方を、一つの箇条と表にまとめる（草案）

common/v1alpha3のCONF-01は、期待結果の項目（診断、位置、`references`、`nodeReferences`、`clauseReferences`、`sourceMatch`、`results`）ごとに、「挙げたものが報告にあり、一致しなければならない。挙げていないものが加わってもよい」の定型文を写し、成功・失敗のケースを満たす条件でそれらを一部だけ挙げ直していた（[law-of-japan/loj-spec#357](https://github.com/law-of-japan/loj-spec/issues/357)）。

- [CONF-01](spec/common/v1alpha3/04-conformance.md#conf-01-適合ケース)の比べ方を、一つの箇条（要求の語はここだけ）と、項目ごとの比べ方（含む・一対一・全体）と一致させる値の表にまとめた。項目ごとの箇条には、挙げるケース、書き方、数え方等の固有の内容だけを残した。
- 成功・失敗のケースを満たす条件は、表の比べ方を引く形にした。これまで条件の箇条に挙がっていなかった`references`、`clauseReferences`、`sourceMatch`も、それぞれの箇条で報告になければならない（MUST）としていたので、ケースを満たす条件に含まれることは変わらない。
- 公開した共通の型のv1alpha1・v1alpha2は変えていない。

## レベルの独立の正をVAL-02に置き、L3・L4の区分の表から「本版での扱い」の列を除く（草案）

common/v1alpha3で、レベルの間に包含関係がないことがVAL-02とCONF-02の両方に書かれ、VAL-05・VAL-06の表の「本版での扱い」の列はすべて「正式」で情報を持たなかった（[law-of-japan/loj-spec#356](https://github.com/law-of-japan/loj-spec/issues/356)）。意味は変えていない。

- [CONF-02](spec/common/v1alpha3/04-conformance.md#conf-02-レベルごとの適合の主張)の「レベルの数字の大小による包含関係はない」を、[VAL-02](spec/common/v1alpha3/03-validation.md#val-02-独立した判定)へのリンクにした。CONF-02は、ケースの成否を代用しない規則と集計だけを持つ。
- [VAL-05](spec/common/v1alpha3/03-validation.md#val-05-l3の区分と主張)・[VAL-06](spec/common/v1alpha3/03-validation.md#val-06-l4の区分)の表から「本版での扱い」の列を除いた。予約の区分を再び設けるときに戻す。
- CONF-02の「予約の区分と参考のケースの成否を、正式なレベルの結果に混ぜてはならない」を、参考のケースの成否をレベル（区分）の結果に混ぜない要求とし、本版に予約の区分がないことを書いた。
- VAL-05の「L3の合格は、判断の正しさを保証しない」に、合格が示す範囲の正（CONF-02）へのリンクを付けた。
- 用語集、実装ガイドを合わせた。

## 処理しきれなかった判定を合格にしない要求を、VAL-04の一か所にまとめる（草案）

common/v1alpha3で、処理しきれなかった判定を合格にしない要求（MUST NOT）が、VAL-04の中に二つ（対象なし・未完了、不完全な処理）と、SRCM-01に一つあった（[law-of-japan/loj-spec#355](https://github.com/law-of-japan/loj-spec/issues/355)、[DDR-022](docs/design-decisions/022-spec-structure.md)）。意味は変えていない。

- [VAL-04](spec/common/v1alpha3/03-validation.md#val-04-結果の値)の「不完全な処理を、合格としてはならない」を除き、「対象なし・未完了を、合格とみなしてはならない」に、不完全な処理（判定不能または処理不能のある検査）が表で未完了となることを加えた（数えない判定不能の項は変えていない）。
- [CHG-04](spec/common/v1alpha3/07-changes.md#chg-04-astを生成できない版)の、ASTを比べられない版のAST検査を「判定不能と報告し、合格としてはならない（MUST NOT）」から、判定不能と報告すること（MUST）と、VAL-04により合格にならないことの要約にした。
- [SRCM-01](spec/common/v1alpha3/12-source-match.md#srcm-01-l3の原典照合)の「一部だけ比較できたことを合格としてはならない」から要求の語を除き、VAL-04の表で未完了となることの要約にした。

## 条件に合わない境界とbaseを両方与えた検査の診断の件数を定めない（草案）

common/v1alpha3のCHG-03は、条件に合わない旧履歴の境界や`base`を与えた検査を不合格とし、CHG-03で報告するが、両方が条件に合わない入力や、一つの入力が二つ以上の条件に反する入力の診断の件数を定めていなかった（[law-of-japan/loj-spec#354](https://github.com/law-of-japan/loj-spec/issues/354)）。

- common/v1alpha3の[CHG-03](spec/common/v1alpha3/07-changes.md#chg-03-種類の宣言)の、条件に合わない境界または`base`を与えた検査の項に、両方が条件に合わない入力と、一つの入力が二つ以上の条件に反する入力も同じく不合格とし、CHG-03の診断を一件以上報告して件数は定めないことを加えた。適合ケースは同じ規則の診断の件数を比べない（CONF-01）ので、件数を定めても確かめられないためである。
- [DDR-031](docs/design-decisions/031-legacy-boundary.md#条件に合わない入力の診断の件数)に「条件に合わない入力の診断の件数」を加えた。
- common/v1alpha3の適合ケースに、`head`そのものを旧履歴の境界と`base`の両方として与える負例（common-065）を加えた（`scripts/author_base_change_cases.py`）。公開した共通の型のv1alpha1・v1alpha2は変えていない。
- 要件との対応表、実装ガイドを合わせた。

## 変更検査の入力の条件に合わないbaseを与えた検査を不合格とする（草案）

common/v1alpha3のCHG-03は、変更検査の入力の`base`を「`head`から親を辿って到達できるcommitで、`head`でないもの」と定めたが、この条件に合わない`base`を与えた検査の結果と、報告する規則を定めていなかった（[law-of-japan/loj-spec#351](https://github.com/law-of-japan/loj-spec/issues/351)）。

- common/v1alpha3の[CHG-03](spec/common/v1alpha3/07-changes.md#chg-03-種類の宣言)の、条件に合わない境界を与えた検査の項を、条件に合わない`base`（リポジトリにないcommit、`head`から到達できないcommit、`head`そのもの）にも及ぼした。検査するcommitの範囲を決められないので、各commitを検査せず、不合格とし、CHG-03の規則で報告する。処理不能（VAL-04）や対象なしとはしない。`base`の項には要約を置いた。境界と`base`の両方が条件に合わない入力の診断の件数は、定めていない。
- [DDR-031](docs/design-decisions/031-legacy-boundary.md#条件に合わないbase)に、`base`を境界と同じ扱いにする理由を加えた。
- common/v1alpha3の適合ケースに、`head`そのもの、リポジトリにないcommit、`head`から到達できない別の枝のcommitを`base`として与える負例（common-062〜064）を加えた（`scripts/author_base_change_cases.py`）。`author_next_cases.py`の`build_bundle`が、`main`のほかの枝をbundleに入れられるようにした。公開した共通の型のv1alpha1・v1alpha2は変えていない。
- 要件との対応表、実装ガイド、CONTRIBUTINGを合わせた。

## 検査器が処理しない凍結した版のcommitの変更検査の結果と、凍結の条件を定める（草案）

正本のcommitで使っている版を凍結し、検査器がその版の処理をやめると、移行より前のcommitと`migration`のcommitを変更検査で検査し直せなくなる。そのときの結果と、凍結してよい時期が決まっていなかった（[law-of-japan/loj-spec#299](https://github.com/law-of-japan/loj-spec/issues/299)）。

- common/v1alpha3の[CORE-05](spec/common/v1alpha3/01-overview.md#core-05-種類ごとの版と対応表)に、凍結した版を、対応表の組にあっても検査器は処理しなくてよく、処理しない版は知らないschemaVersion（VAL-04）として処理不能とすることを加えた。対応表の行は除かない。
- common/v1alpha3の[CHG-04](spec/common/v1alpha3/07-changes.md#chg-04-astを生成できない版)に、記録版に処理不能のファイルがあるcommitの変更検査を加えた。そのファイルの内容を読む判定（ASTの比較、`migration`の版の値を読む範囲の検査）を処理不能とし、判定不能（`undetermined`）としない。パス・モード・バイト列だけで決まる判定（種類の宣言、ファイルのモード、`auxiliary`の一致、パスで決まる範囲）は続け、違反があれば不合格とする。内容を読む判定のないcommitでは処理不能にならない。VAL-04に要約を加えた。
- common/v1alpha3の[CHG-03](spec/common/v1alpha3/07-changes.md#chg-03-種類の宣言)に、変更検査の入力の`head`と`base`と、検査するcommitの範囲を加えた。これまで実装ガイドにだけあった。条件に合わない`base`を与えた検査の結果は、後の項（[law-of-japan/loj-spec#351](https://github.com/law-of-japan/loj-spec/issues/351)）で定めた。[VAL-03](spec/common/v1alpha3/03-validation.md#val-03-判定の入力と対象の記録版)に、変更検査の結果に記録する対象の記録版（リポジトリ、`head`、与えた`base`と旧履歴の境界）と、結果が範囲の外のcommitに及ばないことを加えた。
- [規範仕様の入口の「凍結した版」](spec/README.md#凍結した版)と[CONTRIBUTING](CONTRIBUTING.md#版の凍結)に、凍結の条件（後継の版へ移る道があること、法令リポジトリと登録台帳の移行の状況をPRに添えること）と手順を加えた。これらは資料の管理の規則である。
- [DDR-023](docs/design-decisions/023-version-states.md#凍結と変更検査)に「凍結と変更検査」を加えた。
- common/v1alpha3の適合ケースに、知らない版の版パッケージで処理しない版を表した変更検査のケース（common-059〜061）を加えた（`scripts/author_frozen_change_cases.py`）。公開した共通の型のv1alpha1・v1alpha2は変えていない。
- 要件との対応表、用語集を合わせた。

## ファイル名とidが違うRecordのIDの衝突を両方で確かめる（草案）

REG-01の違反でファイル名と`id`が違う登録台帳で、ファイル名だけ、または`id`だけがほかのRecordのIDや別名と衝突するとき、RID-01（またはRID-05）の違反として報告するかが本文から決まらなかった（[law-of-japan/loj-spec#345](https://github.com/law-of-japan/loj-spec/issues/345)）。

- 草案のloj-registry/v1alpha3の[RID-01](spec/loj-registry/v1alpha3/02-record-ids.md#rid-01-新しいrecord-idの発行)に、Recordに現れるIDはファイル名（拡張子を除く）、`id`、別名の`id`のすべてであり、ファイル名と`id`が違うRecordでは両方をほかのRecordのIDと比べることを加えた。ファイル名は発行時の衝突の確認とパスでの解決に、`id`は宣言に使われ、どちらかだけの衝突でも同じIDが二つのRecordを指しうるためである。一つのRecordの中の重なりは衝突としない。公開したv1alpha2は変えていない。
- loj-registry/v1alpha3の負例に、`id`だけが衝突するreg-004と、ファイル名だけが別名と衝突するreg-005（どちらもREG-01とRID-01）を加えた（`scripts/author_registry_v3_cases.py`）。
- 要件との対応表を合わせた。

## 一つのRecordを読む検査でもRecordの組を決め、処理不能のファイルを組の決定から除く（草案）

一つのRecordを読む検査（L3、再構築報告の検査等）で、Recordが共通の型の版の違う二つ以上の組に当たるときの組の選び方と、知らない`schemaVersion`のファイルがあるときにRecordの組をどう決めるかが、本文から決まらなかった。種類のschemaが埋め込む前の共通の型の版の制約と、組の共通の型の版の要件が食い違うときの扱いも決まっていなかった（[law-of-japan/loj-spec#341](https://github.com/law-of-japan/loj-spec/issues/341)）。

- common/v1alpha3の[CORE-05](spec/common/v1alpha3/01-overview.md#core-05-種類ごとの版と対応表)の、Recordの組の定義と選び方（共通の型の版が最も新しい組、なお残れば番号の最も小さい組）を、L4だけでなく、Recordのファイルを読むすべての検査に及ぼした。登録台帳の版は、登録台帳を入力に含む検査でだけ組を決めるのに使う。
- `schemaVersion`が処理不能のファイルを、組を決めるのに使わないことにした。そのファイルを読む判定だけを処理不能とし、ほかの判定は残りのファイルで決めた組で続ける。理由の診断の版はVAL-04による。照合記録が処理不能のとき原典照合を続けること（SRCM-01、coll-023）は、これを前提としていた。
- 種類のschemaへの適合は種類の版のschemaで判定し、埋め込んだ型の制約と組の共通の型の版の要件の両方を満たさなければ違反とした。埋め込んだ型の制約の違反は、組の共通の型の版の要件が同じ制約を定めていればその規則で、定めていなければ種類の形式の要件の規則で報告する。
- common/v1alpha3の適合ケースに、履歴だけの法令リポジトリを組11で判定する正例・負例（common-056・057）と、知らない`schemaVersion`の字体注記を組の決定から除く負例（common-058）を加えた（`scripts/author_pair_common_cases.py`）。
- 要件との対応表を合わせた。

## ファイルから版を決められない処理不能の理由の診断の版を決める（草案）

IOの失敗や知らないschemaVersionでは、ファイルから版を決められないので、処理不能の理由をどの種類の、どの版の形式の要件の診断で示すかが本文から決まらなかった（[law-of-japan/loj-spec#339](https://github.com/law-of-japan/loj-spec/issues/339)）。

- [VAL-04](spec/common/v1alpha3/03-validation.md#val-04-結果の値)に、種類はファイルの置き場所で決め、版はほかのファイルから決められなければ、共通の型の版が本版である組のその種類の最も新しい版とすることを加えた。既存の期待結果（coll-023、pkg-036・037・039等）は変わらない。pkg-036・037・039の診断の`schemaVersion`は、これまで前例に倣った暫定の値であったが、この規則で本文から決まる。
- v1alpha4の検査の章の要約、用語集を合わせた。
- v1alpha4の負例pkg-040（知らない版）・pkg-041（ほかの種類の`schemaVersion`）を加えた（`scripts/author_byte_cases.py`）。どちらも、VAL-04の追加の項により置き場所の種類の規則BASIC-01（`loj/v1alpha4`）で理由を示し、L0は未完了とする。

## バイトの違反のあるYAMLのファイルの版をschemaVersionの行から読む（草案）

common/v1alpha3のVAL-04は、厳密なUTF-8でないバイトを読めない入力ではなく違反としたが、デコードできないバイトやNULのために`schemaVersion`の値を読めないとき、処理不能とバイトの違反のどちらとするかと、どの版の規則で報告するかが決まらなかった（[law-of-japan/loj-spec#338](https://github.com/law-of-japan/loj-spec/issues/338)）。

- [VAL-04](spec/common/v1alpha3/03-validation.md#val-04-結果の値)に、バイトの違反のあるYAMLのファイルでは、YAMLとして解析できるかによらず、版を`schemaVersion`の行（行頭が`schemaVersion:`の行。先頭のBOMは除き、単独のCRも行の区切りとする）から読むことを加えた。その行が一つだけあり、デコードできないバイトの列とNULがなく、値が知っている値と厳密に一致すれば、その版の要件の違反とする。そうでなければ、知らないschemaVersionとして処理不能とする。ほかの行のバイトの違反は版を読む妨げにならない。バイトの違反を優先する案は、版を決められないので、どの版の規則で報告するかが決まらず、知らない版の正しいファイルを違反と判定しうるので採らなかった。既存のpkg-031〜035の期待結果は変わらない。
- VAL-04は共通の型の版の要件なので、common/v1alpha3と組むすべての種類のYAMLのファイル（組11・13）に及ぶ。
- v1alpha4の[BASIC-02](spec/v1alpha4/01-overview.md)に例外をVAL-04への要約で書き、[検査の章](spec/v1alpha4/10-validation.md)の要約を合わせた。
- v1alpha4の負例に、`schemaVersion`の値の中のデコードできないバイトの列（pkg-036）と、行の中のNUL（pkg-037）の処理不能（L0未完了、BASIC-01）と、それより前の行のデコードできないバイトの列の違反（pkg-038、BASIC-02）と、`schemaVersion`の行の行末のコメントとほかの行のデコードできないバイトの列の処理不能（pkg-039）を加えた（`scripts/author_byte_cases.py`）。処理不能の理由の診断の`schemaVersion`（`loj/v1alpha4`）は、版を読めないときにどの版の規則で示すかを決める[law-of-japan/loj-spec#339](https://github.com/law-of-japan/loj-spec/issues/339)まで暫定である。
- 用語集、要件との対応表、CONTRIBUTINGを合わせた。

## 再構築報告の版を対応表の列から外し、どの組にも付けられるようにする（草案）

再構築報告の版が対応表の列であったため、`loj`や`loj-history`の版を上げるたびに、報告を持つ変種の行と報告の版を足す必要があった。組13には報告ありの行がなく、報告を持つ法令リポジトリは組13に移れなかった（[law-of-japan/loj-spec#300](https://github.com/law-of-japan/loj-spec/issues/300)、[DDR-038](docs/design-decisions/038-rebuild-versions.md#再構築報告の版を組の列から外す)）。

- [対応表](spec/README.md#組み合わせて使える版)から`loj-rebuild`列を外し、[再構築報告の版](spec/README.md#再構築報告の版)の表で、組1・2・4・7には`loj-rebuild/v1alpha1`、ほかのすべての組には`loj-rebuild/v1alpha2`を付けられるとした。公開した組1〜7の判定は変わらない。
- 草案の組8〜10・12を欠番とした。これらは組3・5・6・11に報告v1alpha2を付けた組と同じであり、その入力は組3・5・6・11に報告を付けた入力として判定する。
- 草案のloj-rebuild/v1alpha2の[REB-01](spec/loj-rebuild/v1alpha2/01-rebuild.md)を、版を名指しせず、履歴マニフェスト・版パッケージ・字体注記を、本版を付けられる組のうち同じ一つの組の版で書くことを求める形にした。字体注記を指定の対象に加えた（従来も組に当たるには同じ組の版が要った）。[REBR-01](spec/loj-rebuild/v1alpha2/02-report.md)に、報告を付けた組の決め方を加え、処理不能とする場合（本版を付けられる組がない場合）と、適合として主張しない要求の対象の組を合わせた。
- common/v1alpha3の[CORE-05](spec/common/v1alpha3/01-overview.md#core-05-種類ごとの版と対応表)とCORE-02の表で、再構築報告の版を再構築報告の版の表で読むことにした。草案の版（common/v1alpha3、v1alpha4、loj-glyphs/v1alpha3）の組12への言及を除いた。
- loj-rebuild/v1alpha2の適合ケースに、組13の版に報告を付けた正例（rebuild-009）を加えた。rebuild-001と、common/v1alpha3のケース（common-014・015・040・054・055）の題から、欠番にした組の番号を除いた。期待結果は変わらない。
- 要件との対応表、制限、DDR-021・037・039・045を合わせた。

## 再構築報告の資料の確認結果から資料の性質の値を除く（草案）

loj-rebuild/v1alpha2の`sourceChecks`の各項目は、Sourceの`glyphPreservation`と同じ値を持ち、食い違いを許していた。どちらが正かは本文で決めたが、データだけでは値を突き合わせなければ食い違いに気づけなかった（[law-of-japan/loj-spec#335](https://github.com/law-of-japan/loj-spec/issues/335)）。

- [REBR-03](spec/loj-rebuild/v1alpha2/02-report.md#rebr-03-資料の確認結果)の`sourceChecks`の各項目から`glyphPreservation`を除き、`source`・`evidence`・`note`（どの根拠で確かめたか。時期は`note`に書ける）だけにした。資料の性質はSourceの`glyphPreservation`にだけ記録する。v1alpha1の報告を移すときは、項目の値を除き、Sourceと違っていれば資料を確かめ直してSourceを直すと書いた。食い違いを違反とする案は、同じ値を二度書かせ続けるので採らなかった。
- 再構築報告v1alpha2のschemaから`sourceChecks[].glyphPreservation`を除いた。
- loj-rebuild/v1alpha2の適合ケース（rebuild-001〜008）の入力から、その値を除いた。正例の写しの変更（`scripts/author_next_cases.py`）に加えたので、負例も揃う。期待結果は変わらない。公開したloj-rebuild/v1alpha1は変えていない。
- REB-03、用語集、DDR-021、旧リポジトリからの移行の手引きを合わせた。

## 登録台帳の版v1alpha3を加え、組11〜13で使う（草案）

公開したloj-registry/v1alpha2は、適合レベルとは別に報告する検査の結果を主張しない要求（REG-01）と、Record IDの発行の方式（RID-01）を、要求の語付きで自身に持つ。組11〜13では、common/v1alpha3のVAL-07・CORE-06と重なっていた（DDR-022。[law-of-japan/loj-spec#324](https://github.com/law-of-japan/loj-spec/issues/324)、[law-of-japan/loj-spec#327](https://github.com/law-of-japan/loj-spec/issues/327)）。

- 草案の[loj-registry/v1alpha3](spec/loj-registry/v1alpha3/01-registry.md)と、そのschemaを加えた。v1alpha2の要件を写し、共通の型の要件へのリンクをcommon/v1alpha3にした。schemaは共通の型v1alpha3のschemaを引くので、Sourceは資料の実体`artifacts`を任意で持てる。
  - REG-01の`schemaVersion`の定型文を、ほかの草案の版と同じく、値と、CORE-02・CORE-03・VAL-04・VAL-07への要約とリンクにした。
  - REG-01の、登録台帳の検査の結果を適合として主張しない要求を、VAL-07への要約にした。v1alpha2はL0〜L3だけを挙げていたが、VAL-07によりL4も含む。
  - [RID-01](spec/loj-registry/v1alpha3/02-record-ids.md#rid-01-新しいrecord-idの発行)の発行の方式を、CORE-06への要約にし、衝突を確かめる範囲（発行したすべてのID、別名、大小文字を区別しない比較）と、仮登録・既存のIDの扱いを残した。同じIDの二つのRecordが両方とも統合・分割・撤回したRecordである場合も、RID-05として報告することを明示した（「少なくとも一方」）。
  - REG-01の、ファイルの`id`とファイル名の一致の文に要求の語を付けた（v1alpha2でも同じ文の要求であり、意味は変わらない）。
- [対応表](spec/README.md#組み合わせて使える版)の組11〜13の`loj-registry`を、v1alpha2からv1alpha3にした。CORE-02の表、CORE-06の断り書き、共通の型v1alpha3とv1alpha4からloj-registryへのリンクを、v1alpha3に替えた。
- common/v1alpha3の適合ケースの登録台帳のRecord（45ファイル）の`schemaVersion`をv1alpha3にした。期待結果は変わらない。生成スクリプト（`author_clause_cases.py`、`author_l4_combination_cases.py`）も合わせた。
- loj-registry/v1alpha3の適合ケース（reg-001〜003）を加えた。
- 草案のloj-rebuild/v1alpha2の[REBR-01](spec/loj-rebuild/v1alpha2/02-report.md)の、再構築報告の検査の結果を適合として主張しない要求を、組12ではVAL-07への要約とし、要求の語を組8〜10（共通の型v1alpha2。そのVAL-07はこの要求を持たない）に限った。

## 処理不能の照合記録の原典照合の各ノードの結果（草案）

照合記録のファイルが処理不能（知らない`schemaVersion`等）のとき、原典照合の各ノードの結果と判定不能の理由が決まっておらず、`schemaVersion`の厳密な一致のケースの期待結果を書けなかった（[law-of-japan/loj-spec#321](https://github.com/law-of-japan/loj-spec/issues/321)）。

- [SRCM-01](spec/common/v1alpha3/12-source-match.md#srcm-01-l3の原典照合)に、照合記録のファイルが処理不能の版では項目を読まず、その版の対象のすべてのノードを判定不能とし、新しい理由`unprocessableCollation`を付けることを書いた。照合記録がない（`missingEntry`）と区別するのは、記録が置かれているのに読めないことを利用者が見分けられるようにするためである。理由の表では`unresolvedGap`の次に置いた。
- common/v1alpha3の報告と期待結果のschemaの`reason`に`unprocessableCollation`を加えた。
- 大文字・小文字だけが違う`schemaVersion`の照合記録の負例（loj-collation/v1alpha1のcoll-023）を加えた。原典照合は未完了で、COLL-01の処理不能の理由の診断（結果を不合格にしない）とSRCM-01の判定不能の診断を報告する。既存の期待結果は変わらない。

## 組の共通の型の版の要件を組のすべての種類に適用する（草案）

組11〜13は、公開したloj-history/v1alpha1、loj-glyphs/v1alpha2、loj-registry/v1alpha2と、loj-rebuild/v1alpha2（組12）を、common/v1alpha3と組む。これらの版の本文は前の共通の型の版の要件を引くので、その要件の違反をどの版の規則で診断するか（診断の`schemaVersion`）が本文から決まらなかった（[law-of-japan/loj-spec#320](https://github.com/law-of-japan/loj-spec/issues/320)）。

- [CORE-05](spec/common/v1alpha3/01-overview.md#core-05-種類ごとの版と対応表)に、組の共通の型の版の要件をその組のすべての種類のファイルに適用し、種類の版が前の共通の型の版の要件を引いていても、同じ要件IDの組の共通の型の版の要件で判定し、診断の`schemaVersion`を組の共通の型の版とすることを書いた。種類の版の要件の規則の診断は、従来どおりその種類の版とする。公開した版の本文は変えていない。
- 組11・12の履歴マニフェストv1alpha1の時点値の正例と、TIME-01の違反を`common/v1alpha3`で報告する負例（common/v1alpha3のcommon-054・055）を加えた。既存の期待結果は変わらない。

## デコードできないバイトの列を読めない入力としない（草案）

common/v1alpha3のVAL-04が処理不能とする「読めない入力」の範囲が決まっておらず、UTF-8としてデコードできないバイトの列が、未完了（処理不能）とBASIC-02の違反（不合格）のどちらに当たるかが本文から決まらなかった。v1alpha4の検査の章は、処理不能の理由をBASIC-02の診断でも示すと書き、VAL-04と食い違っていた（[law-of-japan/loj-spec#317](https://github.com/law-of-japan/loj-spec/issues/317)）。

- [VAL-04](spec/common/v1alpha3/03-validation.md#val-04-結果の値)に、読めない入力はファイルのバイトを得られない入力（IOの失敗）であり、CORE-03のバイトの規則に合わないこと（デコードできないバイトの列、BOM、NUL、単独のCR）は、解析できなくても違反とすることを書いた。
- [v1alpha4の検査の章](spec/v1alpha4/10-validation.md)の、処理不能の理由をBASIC-02でも示すとする文を、VAL-04のとおりBASIC-01だけにし、読めないバイトをBASIC-02で扱うとする文を、デコードできない列を含めて違反とする書き方にした。
- デコードできないバイトの列を含む`law.yaml`の負例（v1alpha4のpkg-035）を加えた。既存の期待結果は変わらない。

## 再構築報告の資料の確認結果の値の正（草案）

loj-rebuild/v1alpha2のREBR-03が、Sourceの`glyphPreservation`（TYPE-02）の値と意味の表を再掲し、原典どおりと主張しない規則がどちらの値によるかを書いていなかった（[law-of-japan/loj-spec#315](https://github.com/law-of-japan/loj-spec/issues/315)）。

- [REBR-03](spec/loj-rebuild/v1alpha2/02-report.md)の`glyphPreservation`の値の表を、TYPE-02へのリンクにした。
- 資料の性質の値はSourceの`glyphPreservation`を正とし、原典どおりと主張しない規則とGLYPH-10の条件はSourceの値で確かめると書いた。`sourceChecks`は、いつ・どの根拠で確かめたかの記録とした。食い違いを違反としないことは変えていない。
- REB-03・REB-04は、すでに要求の語を持たずREBR-03を引く要約であることを確かめた。
- `sourceChecks[].glyphPreservation`を除くか一致を求めるかは、[law-of-japan/loj-spec#335](https://github.com/law-of-japan/loj-spec/issues/335)で扱う。期待結果は変わらない。

## 字体注記の〓、別の複製、実体の指定のない出典の規則の正（草案）

loj-glyphs/v1alpha3で、〓を置く規則がGLYPH-03とGLYPH-05に要求の語付きで二重にあり、公布された本文の別の複製で読めた字の扱いが四か所に、実体の指定のない出典を`unfixed`とすることがGLYPH-05とSRCM-01（二回）にあった（[law-of-japan/loj-spec#314](https://github.com/law-of-japan/loj-spec/issues/314)）。

- 〓の要求の語は、注記の`recorded`の規則として[GLYPH-05](spec/loj-glyphs/v1alpha3/01-glyphs.md#glyph-05-注記の内容)に置いた（schemaの検査と同じ所）。[GLYPH-03](spec/loj-glyphs/v1alpha3/01-glyphs.md#glyph-03-本文に置く字)は、`recorded`が本文と一致すること（GLYPH-04）による要約にした。`illegible`の`basis`の値は、GLYPH-05の表の欄を要約にし、箇条を正とした。
- 公布された本文の別の複製で読めた字の扱いは[GLYPH-07](spec/loj-glyphs/v1alpha3/01-glyphs.md#glyph-07-字体の根拠とする資料)を正とし、GLYPH-02とGLYPH-06の3a・6はリンクにした。
- 実体の指定のない出典を`unfixed`とすることは、[SRCM-01](spec/common/v1alpha3/12-source-match.md#srcm-01-l3の原典照合)の照合記録の項目の箇条を正とし、同じ要件の文字の比較の箇条とGLYPH-05はそれを引くようにした。文字の比較の箇条では、取得できない場合の理由（`unavailable`・`digestMismatch`）も、実体の確かめの箇条によることを明示した。
- 期待結果は変わらない。

## 変更の種類の章の重複の整理（草案）

common/v1alpha3の変更の種類の章で、最初のcommitの種類、正本のデータの外のファイルの扱い、変更検査で判定しない宣言の誤り、適合レベルとの分離が、それぞれ二〜六か所に書かれていた（[law-of-japan/loj-spec#313](https://github.com/law-of-japan/loj-spec/issues/313)）。

- 最初のcommitの種類は[CHG-03](spec/common/v1alpha3/07-changes.md#chg-03-種類の宣言)だけに書き、CHG-01はリンクにした。範囲は従来どおりCHG-02にある。
- 正本のデータの外のファイルの扱いはCHG-01に置き、CHG-02はリンクにした。
- 変更検査で判定せずレビューで確かめる宣言の誤りを、CHG-03の一つの一覧にまとめ、CHG-01・CHG-02はそこを引くようにした。
- 適合レベルとの分離はCHG-05にまとめ、章の冒頭とCHG-02の箇条はリンクにするか除いた。
- 変更検査の結果は変わらず、期待結果も変わらない。

## 未対応の構造の一覧の正（草案）

v1alpha4のBASIC-03が、DISP-01、LIST-02、TABLE-03、TABLE-04、AMEND-03で未対応とした構造を写して列挙し、個別の要件にしかない項目（数字で始まる無番号の第1項、削除した項・号等）と混ざって、網羅しているかが読めなかった（[law-of-japan/loj-spec#312](https://github.com/law-of-japan/loj-spec/issues/312)）。

- [BASIC-03](spec/v1alpha4/01-overview.md)の未対応の構造を、各構造の要件で未対応とした構造（その要件を正とし、例として要件へリンクする）と、個別の要件で未対応と書いていない構造（ルビの意味型、図、表のセルの中の項・号・表と入れ子の表、斜線で分けた欄）に分けた。個別の要件の未対応の構造は写さない。
- L1で検出できる未対応の構造の例の再掲を除き、どの規則の違反として現れるかは各要件によるとした。
- 申告の規則は変わらず、期待結果も変わらない。

## 検査の章の再掲の整理（草案）

v1alpha4の検査の章が、要件ごとのL1・L3の分担と文字の存在を違反にしない規則を、要件の本文とほぼ同じ文で再掲していた。L2の合格の限界は、REF-07、検査の章、VAL-01の三か所にあった（[law-of-japan/loj-spec#311](https://github.com/law-of-japan/loj-spec/issues/311)）。

- [検査の章](spec/v1alpha4/10-validation.md)の、TABLE-02、PARA-02、PARA-03、AMEND-01、LIST-01、TABLE-01・TABLE-03のL1・L3の分担の再掲を、各要件の本文によることを示す一つの箇条にまとめた。文字の存在を違反にしない規則と、字体注記を求める規則がL3根拠の要件に属するという文は、BASIC-02に同じ文があるので、BASIC-02へのリンクにした。
- L2の合格が示す範囲は[REF-07](spec/v1alpha4/08-references.md)を正とし、検査の章と[VAL-01](spec/common/v1alpha3/03-validation.md)はリンクにした。
- 期待結果は変わらない。

## 前置部分の位置と番号のない見出しの規則の正（草案）

v1alpha4で、制定文・目次・前文の位置と順をPRE-01・PRE-02・TOC-01がそれぞれ要求の語付きで書き、番号のない分類・条をHEAD-01の違反とする文がHEAD-03にもあった（[law-of-japan/loj-spec#310](https://github.com/law-of-japan/loj-spec/issues/310)）。

- 前置部分（制定文・目次・前文）の位置と順の要求の語を[PRE-01](spec/v1alpha4/09-structures.md)の一か所に置き、違反を報告する規則（前文の位置はPRE-01、制定文の位置はPRE-02、目次の位置と順はTOC-01）を書いた。既存の期待結果の規則と同じである。PRE-02・TOC-01の位置の文は要約とリンクにした。目次の個数とscopeの制限はTOC-01に残した。
- [HEAD-03](spec/v1alpha4/04-headings.md)の番号のない分類・条の文を、HEAD-01の未認識の見出しに当たることだけを示す形にした。
- 期待結果は変わらない。

## 表示番号を持たないコンテナのnumberとdisplayの規則の正（草案）

v1alpha4で、表示番号を持たないコンテナの`number`の連番の規則と、`display`が空文字列のノードの一覧が、AST-01・DIR-02・DISP-01と各構造の要件に散らばっていた（[law-of-japan/loj-spec#309](https://github.com/law-of-japan/loj-spec/issues/309)）。

- `numbering=implicit`の項、列記、表、改正規定の`number`を同じ親の中の順序（1から始まる連番）で明示する要求の語を、[DIR-02](spec/v1alpha4/05-directives.md)の一か所に置いた。違反は、これまでどおり各構造の要件（PARA-01、LIST-01、TABLE-01、AMEND-01）の規則で報告する。各構造の要件は要約とリンクにした。
- `display`の値の正を[AST-01](spec/v1alpha4/06-semantic-model.md)の一覧とし、項・号・細分は表示番号の要件（DISP-01）によることを書いた。DISP-01、PARA-01、LIST-01、TOC-01、AMEND-01の空文字列の記述を、AST-01を引く形にした。
- 期待結果は変わらない。

## 不透明な識別子の発行の規則の正（草案）

ランダムな識別子の発行の規則（ランダム、計算する方式の禁止、衝突の確認）が、RID-01・REV-01・TABLE-02に三重に書かれ、TABLE-02だけ禁止の範囲が狭かった（[law-of-japan/loj-spec#308](https://github.com/law-of-japan/loj-spec/issues/308)）。

- common/v1alpha3に[CORE-06](spec/common/v1alpha3/01-overview.md)（不透明な識別子の発行）を加えた。書式、衝突を確かめる範囲、値を変えないこと・再利用しないことは、各識別子の要件に残した。
- loj-history/v1alpha2の[REV-01](spec/loj-history/v1alpha2/02-revision-ids.md)と、v1alpha4の[TABLE-02](spec/v1alpha4/09-structures.md)の発行の文を、CORE-06の要約と衝突の範囲にした。TABLE-02の行の`key`も、時刻を含む方式と、鍵付きのハッシュ・暗号化した連番等を使えないことになった（草案の意味の変更）。
- 公開したloj-registry/v1alpha2のRID-01は変えていない。
- 発行の方式は機械で確かめられないので、CORE-06のケースはない。理由を[要件との対応表](docs/coverage.md#ケースのない要件)に書いた。用語集に「不透明な識別子」を加えた。

## 時点値と共通の型の要求の語の重複（草案）

同じ規則の要求の語が二つの要件にあった（[law-of-japan/loj-spec#307](https://github.com/law-of-japan/loj-spec/issues/307)）。いずれもcommon/v1alpha3の変更である。

- 確定日でない時点値を確定日として順序の比較に使わない禁止を、[TIME-03](spec/common/v1alpha3/06-time.md)の一か所にまとめ、確定日でない時点値のすべてに及ぶ形で書いた。[TIME-02](spec/common/v1alpha3/06-time.md)は要約とリンクにした。
- [TIME-06](spec/common/v1alpha3/06-time.md)の「TYPE-05を満たさなければならない」から要求の語を除き、TYPE-05へのリンクにした。
- [TYPE-07](spec/common/v1alpha3/05-types.md)の照合のための変換の書き戻しの禁止を、CHAR-05への要約にした。
- 期待結果は変わらない（順序の比較の禁止を診断の規則とするケースはない）。

## 時点の区間の定義の正（草案）

精度が月・年の`date`を区間として比べる手順が、loj-history/v1alpha2のHIST-06とcommon/v1alpha3のXREF-08で別々に定義されていた（[law-of-japan/loj-spec#306](https://github.com/law-of-japan/loj-spec/issues/306)）。

- common/v1alpha3の[TIME-03](spec/common/v1alpha3/06-time.md)の確定日の定義の隣に、時点の区間と区間による順序の決め方を置いた。確定日の定義は変えない。
- [HIST-06](spec/loj-history/v1alpha2/01-history.md)・HIST-12と[XREF-08](spec/common/v1alpha3/11-clause-references.md)の手順2を、その定義を引く形にした。HIST-06のXREF-08への断り書きを除いた。区間でどの検査を決めるかと、XREF-08の時点Tとの比べ方は、それぞれの要件に残した。
- 用語集に「時点の区間」を加えた。

## 適合レベルとは別に報告する検査の結果の主張（草案）

適合レベルとは別に報告する検査の結果を適合として主張しない要求が、REG-01・REBR-01・CHG-05に別々の文言であり、参照の解決にはなかった（[law-of-japan/loj-spec#305](https://github.com/law-of-japan/loj-spec/issues/305)）。

- common/v1alpha3の[VAL-07](spec/common/v1alpha3/03-validation.md)に、表で適合レベルとは別に報告するとした四つの検査（登録台帳の検査、変更検査、参照の解決、再構築報告の検査）の結果を、適合レベル（L0〜L4とその区分）の結果として主張しないことを一つ置いた。参照の解決にも及ぶことになった。
- [CHG-05](spec/common/v1alpha3/07-changes.md)の要求の語を除き、VAL-07への要約にした。
- 公開したloj-registry/v1alpha2のREG-01（「L0〜L3の適合」）と、common/v1alpha2（公開）とも組むloj-rebuild/v1alpha2のREBR-01は変えていない。組11〜13でcommon/v1alpha3と組むとき、これらの要求の語はVAL-07と重なる。それぞれの種類の次の版で、要約とリンクに揃える。

## 正本のファイルの種類の正（草案）

正本を構成するファイルの種類が五か所に列挙され、照合記録を加えたときに[VIEW-01](spec/common/v1alpha3/09-views.md)の表だけが直っていなかった（[law-of-japan/loj-spec#304](https://github.com/law-of-japan/loj-spec/issues/304)）。

- common/v1alpha3の[CORE-02](spec/common/v1alpha3/01-overview.md)の表を正本のファイルの種類の正とし、CORE-01、CORE-05、文字の章の冒頭、変更の種類の章の冒頭、VIEW-01の表がこれを引く形にした。VIEW-01の正本に照合記録が含まれることになった。
- CHG-01の正本のデータのファイル（パスの一覧）と、`metadata`の行の例示は、種類の列挙ではないので変えていない。
- 用語集の「正本」に照合記録と、種類の正を書いた。

## schemaVersionとschemaの規則の正（草案）

各種類のファイルと形式の要件に、`schemaVersion`・schema・YAMLの定型文が写されており、[COLL-01](spec/loj-collation/v1alpha1/01-collation.md)だけ「厳密に」とschemaへの適合の要求の語がなかった（[law-of-japan/loj-spec#303](https://github.com/law-of-japan/loj-spec/issues/303)）。

- common/v1alpha3の[CORE-02](spec/common/v1alpha3/01-overview.md)に、`schemaVersion`の値の厳密な一致（大文字・小文字、前後の空白を許さない）と、YAMLのファイルのschemaへの適合の要求の語を置いた。表に、種類ごとの形式の要件（違反と処理不能の理由を報告する規則）の列を加えた。
- common/v1alpha3のVAL-04・VAL-07の、種類ごとの形式の要件の一覧を、CORE-02の表を引く形にした。
- 草案の版のBASIC-01（v1alpha4）、HIST-01（loj-history/v1alpha2）、GLYPH-01（loj-glyphs/v1alpha3）、COLL-01の定型文を、値と、CORE-02・CORE-03・VAL-04・VAL-07への要約とリンクにした。COLL-01の`schemaVersion`も厳密な一致を求めることになった。
- 公開した版（loj-registry/v1alpha2のREG-01、loj-history/v1alpha1のHIST-01、loj-glyphs/v1alpha2のGLYPH-01）と、組8〜10でcommon/v1alpha2とも組むloj-rebuild/v1alpha2のREBR-01は変えていない。これらの版は組11〜13（REBR-01は組12）でcommon/v1alpha3とも組むので、その組では定型文がCORE-02と同じ規則を重ねて述べる。

## law.idとRecord IDの一致の規則の正（草案）

`law.yaml`の`law.id`とRecord IDの一致の要求の語が、v1alpha4の[MAN-01](spec/v1alpha4/02-manifest.md)と履歴マニフェストの[HIST-02](spec/loj-history/v1alpha2/01-history.md)の二か所にあった（[law-of-japan/loj-spec#302](https://github.com/law-of-japan/loj-spec/issues/302)）。

- MAN-01の文から要求の語を除き、規則の正のHIST-02へのリンクと、組ごとに引く履歴マニフェストの版を書いた。検査する要件は変わらない。

## 入力のバイトの規則の正（草案）

`law.yaml`のBOM・NUL・単独のCRの違反が、common/v1alpha3のCORE-03ではMAN-01、v1alpha4のBASIC-02ではBASIC-02の違反となり、期待結果に挙げる規則が決まらなかった（[law-of-japan/loj-spec#301](https://github.com/law-of-japan/loj-spec/issues/301)）。理由は[DDR-022](docs/design-decisions/022-spec-structure.md)にある。

- バイトの規則（BOMのない厳密なUTF-8、NULを含まないこと、単独のCRを使わないこと）の正を[CORE-03](spec/common/v1alpha3/01-overview.md)に置き、YAMLと版パッケージのMarkdownに適用することにした。見出しを「ファイルのバイトとYAMLのデータモデル」に改めた。
- 版パッケージのファイル（`law.yaml`を含む）のバイトの違反はBASIC-02、`law.yaml`のYAMLのデータモデルの違反はMAN-01として報告することにした。
- [BASIC-02](spec/v1alpha4/01-overview.md)のバイトの規則と文字の保持の文から要求の語を除き、CORE-03とCHAR-01〜05への要約とリンクにした。空のファイルの禁止はBASIC-02に残した。
- [MAN-01](spec/v1alpha4/02-manifest.md)に、`law.yaml`のバイトの違反はBASIC-02で報告することを書いた。
- `law.yaml`にBOM・NUL・単独のCR（すべての行末と、一か所だけ）を置いた負例（v1alpha4のpkg-031〜034）を`scripts/author_byte_cases.py`に加えた。

## 資料の実体の与え方と保存先の欠陥（草案）

common/v1alpha3の[TYPE-02](spec/common/v1alpha3/05-types.md)が、手元の実体の与え方、外部取得の取得先、保存先の欠陥の報告の形を定めていなかった（[law-of-japan/loj-spec#288](https://github.com/law-of-japan/loj-spec/issues/288)）。理由は[DDR-040](docs/design-decisions/040-artifacts.md)にある。

- Artifactのフィールド（`digest`、`mediaType`、`size`、`part`、`retrieved`）の表を加えた。
- 手元の実体の与え方と外部取得の取得先は実装が定めることにし、ハッシュが一致した実体だけを使うので判定の結果は与え方によらないことを書いた。
- 保存先の欠陥の報告を、SRCM-01の判定不能の理由`digestMismatch`とした。期待結果は変わらない。

## 照合記録の要件の要求レベル（草案）

[COLL-01](spec/loj-collation/v1alpha1/01-collation.md)の要求の語のない制約が、データの違反になるかが読み取れなかった（[law-of-japan/loj-spec#287](https://github.com/law-of-japan/loj-spec/issues/287)）。理由は[DDR-041](docs/design-decisions/041-source-match.md)にある。

- 一つのノードを二つ以上の項目に挙げることをMUST NOT、`nodes`のノードが意味ASTにあることをMUSTとし、違反をL3の`sourceMatch`の区分でCOLL-01の`error`として報告することにした。重複したノードは判定不能（新しい理由`duplicateEntry`）とする。意味ASTを得られない版では存在を判定しない。
- 頁をまたぐ箇所と官報正誤の出典の挙げ方、翻字の書き方を、入力者へのMUST（原典照合で人が確認）とした。
- common/v1alpha3の[SRCM-01](spec/common/v1alpha3/12-source-match.md#srcm-01-l3の原典照合)の理由の表と、期待結果と報告のschemaの`reason`に`duplicateEntry`を加えた。
- 負例2件（coll-021・022）を`scripts/author_collation_cases.py`に加えた。

## 原典照合で欠落範囲に当たるノード（草案）

common/v1alpha3の[SRCM-01](spec/common/v1alpha3/12-source-match.md#srcm-01-l3の原典照合)が、`partial`の版でどのノードが欠落範囲に当たるかを定めていなかった（[law-of-japan/loj-spec#286](https://github.com/law-of-japan/loj-spec/issues/286)）。理由は[DDR-041](docs/design-decisions/041-source-match.md)にある。

- 欠落範囲に当たるノードを、`text.gaps`のScopeの`nodes`に挙げたノードとその子孫とし、祖先は対象に残すことにした。欠落範囲に当たるノードは`sourceMatch.nodes`に記録しない。
- `nodes`を持たないScopeが`gaps`にある版は、対象のすべてのノードを判定不能（新しい理由`unresolvedGap`）とした。期待結果と報告のschemaの`reason`に`unresolvedGap`を加えた。
- 正例2件（coll-019・020）を`scripts/author_collation_cases.py`に加えた。

## 版を省いた条項参照の確定日でない施行時点（草案）

common/v1alpha3の[XREF-08](spec/common/v1alpha3/11-clause-references.md)が参照先のすべてのactiveの版に確定日を求め、施行時点が不明な収録開始の起点、施行日が未定の改正、精度が月・年の施行時点を持つ法令への版を省いた印が、常に`uncertainTime`になっていた（[law-of-japan/loj-spec#285](https://github.com/law-of-japan/loj-spec/issues/285)）。理由は[DDR-037](docs/design-decisions/037-cross-record-marks.md)にある。

- 参照先の各版がT以前かTより後かを、確定日の比較、精度が月・年の`date`の区間の比較、基礎状態の関係、`pending`の扱いの順に決め、決まらない版が残るときだけ`uncertainTime`とした。Tが確定日でなければ従来どおり`uncertainTime`とする。
- [履歴v1alpha2のHIST-06](spec/loj-history/v1alpha2/01-history.md)の区間の比較の使い道に、XREF-08が同じ比べ方を定めることを書き添えた。
- 正例5件（common-049〜053）と、ケースを書き出す`scripts/author_xref_time_cases.py`を加えた。

## 版を省いた条項参照の候補から除く版（草案）

common/v1alpha3の[XREF-08](spec/common/v1alpha3/11-clause-references.md)で、候補から除く「他の版の基礎状態になっている版」の「他の版」が、T以前に施行された版に限るかが読み分けられなかった（[law-of-japan/loj-spec#284](https://github.com/law-of-japan/loj-spec/issues/284)）。理由は[DDR-037](docs/design-decisions/037-cross-record-marks.md)にある。

- 「他の版」を「集めた版のうちの他の版」と明記し、Tより後に施行された版の基礎状態であることでは除かないと書いた。
- この読み方は既存のcommon-001の期待結果（候補は改正前の版）と同じであり、期待結果は変わらない。

## 照合記録の従属する更新（草案）

common/v1alpha3の[CHG-02](spec/common/v1alpha3/07-changes.md#chg-02-種類ごとの検査)が、従属して更新できるファイルに照合記録を挙げておらず、版の追加・訂正と同じcommitで照合記録を加え・直せるかが決まらなかった（[law-of-japan/loj-spec#283](https://github.com/law-of-japan/loj-spec/issues/283)）。理由は[DDR-015](docs/design-decisions/015-change-kinds.md)にある。

- `correction`・`officialCorrection`・`restoration`で宣言した版の照合記録を、`revisionAdd`で新しい版の照合記録を、従属するファイルとして変えられるようにした。宣言していない版の照合記録を変えた場合は不合格とした。
- [COLL-01](spec/loj-collation/v1alpha1/01-collation.md)に、この扱いへの案内を書いた。
- 正例2件（common-046・047）と負例1件（common-048）と、ケースを作る`scripts/author_collation_change_cases.py`を加えた。

## 組によって版が違う種類の引用（草案）

v1alpha4とcommon/v1alpha3が、組11〜13で版が違う履歴マニフェストの要件を`loj-history/v1alpha1`に固定してリンクしていた（[law-of-japan/loj-spec#282](https://github.com/law-of-japan/loj-spec/issues/282)）。理由は[DDR-022](docs/design-decisions/022-spec-structure.md)にある。

- [v1alpha4](spec/v1alpha4/01-overview.md)と[common/v1alpha3](spec/common/v1alpha3/01-overview.md)の冒頭に、組を示して引用する場合を除き、ほかの種類の要件IDは対応表の該当する組のその種類の列の版を指すと書いた。
- v1alpha4の[REF-04](spec/v1alpha4/08-references.md)の「L4の条項参照として予約している」を、条項参照の印（REF-09）で書き、XREF-04で解決するという案内に直した。

## 再構築報告の検査で組に当たらない理由（草案）

再構築報告v1alpha2の[REBR-01](spec/loj-rebuild/v1alpha2/02-report.md)と、common/v1alpha3の[VAL-04](spec/common/v1alpha3/03-validation.md)が、組に当たらない入力の処理不能の理由を別の規則（REBR-01とCORE-05）で示すとしていた（[law-of-japan/loj-spec#281](https://github.com/law-of-japan/loj-spec/issues/281)）。理由は[DDR-045](docs/design-decisions/045-l4-record-combinations.md)にある。

- 再構築報告の検査では、Recordのファイルの版がどの組にも当たらない理由を、報告の版のREBR-01の診断で示すことにした。VAL-04のCORE-05の診断から、再構築報告の検査を除いた。rebuild-008の期待結果は変わらない。
- [再構築報告v1alpha2](spec/loj-rebuild/v1alpha2/01-rebuild.md)の冒頭に、引用するほかの種類と共通の型の要件IDは、対応表の該当する組の版を指し、リンクは組8の版を指すことを書いた。

## 字体注記v1alpha3への移し方（草案）

loj-glyphs/v1alpha3の冒頭の「前版から`schemaVersion`だけを替えて移せる」が、GLYPH-05の`role`と食い違い、CHG-02の`migration`で字体注記をv1alpha3にできる組もなかった（[law-of-japan/loj-spec#280](https://github.com/law-of-japan/loj-spec/issues/280)）。理由は[DDR-021](docs/design-decisions/021-glyph-notes.md)にある。

- [loj-glyphs/v1alpha3](spec/loj-glyphs/v1alpha3/01-glyphs.md)の冒頭で、意味を保つのは`illegible`・`basis: otherSource`の注記を除く場合とし、その注記の`role`は資料と箇所を読んで加えることを書いた。組11から組13へは、一つの`metadata`のcommitで履歴マニフェストと字体注記を移す手順を書いた。
- common/v1alpha3の[CHG-01・02](spec/common/v1alpha3/07-changes.md)で、`migration`の範囲から字体注記の版の変更を除き、`glyphs.yaml`の比較に`schemaVersion`を含めた。字体注記v1alpha1からv1alpha2への変更はもともと含めず、v1alpha2からv1alpha3への変更はどの組にも当たらなかったので、変更検査の結果が変わる入力はない。

## 附則の第2項に表示番号のない適合ケースの入力（草案）

common/v1alpha3のcommon-021〜035の版パッケージで、附則の`paragraph number=2`の本文に表示番号「２」がなく、[DISP-01](spec/v1alpha4/05-directives.md)（表示番号を省略できるのは第1項だけ）の違反で、15件のどれもL1に合格しなかった。そのため、違反または合格を期待するケース（common-024〜028・030・033）は、TYPE-07の照合まで進めず、期待結果を出せなかった。判定不能を期待するケース（common-021〜023・029・031・032・034・035）は、結果が期待と一致しても、TYPE-07の規則による判定不能と、ASTのない版であることによる判定不能を区別できなかった。

- 15件の`supplement.md`の附則第2項の本文の先頭に「２　」を加えた。期待結果は変わらない。

## 別資料で補った字の箇所の役割（草案）

loj-glyphs/v1alpha3の[GLYPH-05](spec/loj-glyphs/v1alpha3/01-glyphs.md)で、`illegible`・`basis: otherSource`の注記の`evidence`の各項目に、読めない箇所か読めた箇所かを示す`role`（`illegible`／`readable`）を求めることにした（[law-of-japan/loj-spec#269](https://github.com/law-of-japan/loj-spec/issues/269)）。理由は[DDR-021](docs/design-decisions/021-glyph-notes.md)にある。

- `role: illegible`の項目は公布された本文のSourceを、`role: readable`の項目はそれと異なり`kind`が`egov`・`index`でないSourceを指す。どちらも一つ以上とした。ほかの注記の`evidence`は`role`を持たない。
- 字体注記のschemaに、`role`を持つEvidenceの形を加えた。
- 負例glyph-007（`role`の欠落）・glyph-008（役割の取り違え）・glyph-009（読めない箇所がない）を加え、別資料で補った字の既存の例（coll-004・coll-018、glyph-002・003）の入力に役割を加えた。期待結果は変わらない。

## 組に当たらないRecordの処理不能の理由の診断（草案）

common/v1alpha3の[VAL-04](spec/common/v1alpha3/03-validation.md)で、各ファイルの版は知っているがRecordのファイルの版の組み合わせが組に当たらないための処理不能の理由を、CORE-05の診断（`schemaVersion: common/v1alpha3`）で示すことにした（[law-of-japan/loj-spec#275](https://github.com/law-of-japan/loj-spec/issues/275)）。理由は[DDR-045](docs/design-decisions/045-l4-record-combinations.md)にある。

- CORE-05から、処理不能の理由を本要件の規則の診断で報告することへリンクした。
- common-041・042の期待結果にCORE-05の診断を加えた。041は違反の診断を挙げるので、ほかの処理不能の入力と同じく負例（`invalid/`）に移した。期待結果の合否（未完了・不合格）は変わらない。

## 底本の誤植の見出し（草案）

v1alpha4に[HEAD-05](spec/v1alpha4/04-headings.md#head-05-底本の誤りのある見出し)を加え、底本の誤植で形や番号の合わない構造の見出しを、原文のラベルのまま書けるようにした（[law-of-japan/loj-spec#262](https://github.com/law-of-japan/loj-spec/issues/262)）。理由は[DDR-001](docs/design-decisions/001-headings.md)にある。

- 見出しの直前の行に置く、終了のマーカーを持たない`heading`のマーカー（`kind`、`number`）を加えた（DIR-01、DIR-02、EBNF）。マーカーを付けた見出しは、ラベルの形を検査せず、与えた種類と番号で所属と一意性を決める。
- 形と番号の合う見出しと、範囲のラベルの見出しには付けられない。底本の誤植であることと根拠は、原典照合とcommitの本文で確かめる。
- v1alpha4に、正例3件（pkg-022・023・028）と負例6件（pkg-024〜027・029・030）と、ケースを展開する`scripts/author_heading_marker_cases.py`を加えた。`scripts/verify.py`の正例の突き合わせがマーカーを読むようにした。

## 精度が月・年の時点の順序（草案）

[履歴v1alpha2のHIST-06](spec/loj-history/v1alpha2/01-history.md#hist-06-版の時間の情報と順序)と[HIST-12](spec/loj-history/v1alpha2/01-history.md#hist-12-効力の終了)の順序の検査で、精度が月・年の`date`を区間として比べ、区間が重ならなければ順序を決めることにした（[law-of-japan/loj-spec#268](https://github.com/law-of-japan/loj-spec/issues/268)）。理由は[DDR-014](docs/design-decisions/014-revisions-and-time.md#確定日でない時点の順序2026-12-10)の追記にある。

- 区間が重なるとき、`pending`・`unknown`等は、今どおり判定不能とする。確定日の定義（TIME-03）と一致の比較は変えない。
- どちらの検査も警告しか出さないので、適合の結果は変わらない。
- common/v1alpha3に正例3件（common-043〜045）と、ケースを書き出す`scripts/author_interval_order_cases.py`を加えた。

## L4でRecordごとに組を決める（草案）

common/v1alpha3の[CORE-05](spec/common/v1alpha3/01-overview.md#core-05-種類ごとの版と対応表)で、二つ以上のRecordを読むL4では、組をRecordごとに決めることにした（[law-of-japan/loj-spec#267](https://github.com/law-of-japan/loj-spec/issues/267)）。理由は[DDR-045](docs/design-decisions/045-l4-record-combinations.md)にある。

- 関係の判定は関係を記録したRecordの組、条項参照は参照元の組の規則で判定する。二つ以上の組に当たるRecordは、共通の型の版が最も新しい組とする。
- 組に当たらないRecordのファイルを読む判定だけを処理不能とし、ほかの判定を続ける。
- 公開した共通の型の組で判定するものは、読むRecordがすべて同じ組のときだけ判定する。[制限](docs/limitations.md)に、組1〜10ではRecordを組ごとに分けて検査することを書いた。
- common/v1alpha3に正例2件（common-040・041）と負例1件（common-042）と、ケースを書き出す`scripts/author_l4_combination_cases.py`を加えた。

## 表示番号と本文の間に区切りのない号（草案）

v1alpha4の[DISP-01](spec/v1alpha4/05-directives.md#disp-01-表示番号)で、原典で表示番号と本文の間に区切りのない項・号・細分を、空白を加えずに書けるようにした（[law-of-japan/loj-spec#261](https://github.com/law-of-japan/loj-spec/issues/261)）。理由は[DDR-003](docs/design-decisions/003-display.md)にある。

- `paragraph`・`item`・`subitem`のマーカーに、任意の属性`display-length`（表示番号のコードポイントの数）を加えた（DIR-01、EBNF）。区切りのない表示番号では必須とし、表示番号の直後が空白の場合、`numbering=implicit`の項には書けない。ASTは変えない。
- v1alpha4に、正例1件（pkg-015）と負例6件（pkg-016〜021）と、ケースを展開する`scripts/author_display_length_cases.py`を加えた。
- `scripts/verify.py`の正例のASTの突き合わせが、`display-length`を読むようにした。

## 訂正の後の字体注記の位置のずれの警告（草案）

common/v1alpha3の[CHG-02](spec/common/v1alpha3/07-changes.md#chg-02-種類ごとの検査)で、`correction`・`officialCorrection`・`restoration`の変更検査が、本文の変わった部分の前後にある字体注記の`offset`のずれを警告することにした（[law-of-japan/loj-spec#266](https://github.com/law-of-japan/loj-spec/issues/266)）。理由は[DDR-015](docs/design-decisions/015-change-kinds.md#訂正の後の字体注記の位置のずれ2026-12-10)にある。

- 変更前後の文字列の共通の先頭部分の中の注記は`offset`が同じ、共通の末尾部分の中の注記は長さの差だけずれているはずとし、違えば警告とする。不合格にしない。変わった部分にかかる注記は確かめない。
- [字体注記v1alpha3のGLYPH-04](spec/loj-glyphs/v1alpha3/01-glyphs.md#glyph-04-注記の位置)の、変更検査では検出できないという説明を、この警告の要約に改めた。
- common/v1alpha3に正例4件（common-036〜039）と、ケースを展開する`scripts/author_glyph_shift_cases.py`を加えた。

## Scopeのtextから番号で指す部分を切り出す規則（草案）

common/v1alpha3の[TYPE-07](spec/common/v1alpha3/05-types.md#type-07-scopeとノードの照合)で、改正の指示の文のまま記録した`text`から、番号で指す部分を切り出す規則を定めた（[law-of-japan/loj-spec#265](https://github.com/law-of-japan/loj-spec/issues/265)）。理由は[DDR-044](docs/design-decisions/044-scope-label-extraction.md)にある。

- かぎ括弧の中（引いた字句）と、続く改正の動作の語を照合しない。構造ラベルが続く列を一つの番号で指す部分とし、結ぶ語でつながった下の階層の列には上の階層を補う。
- 番号で指す部分に内容で指す部分が続くときは、子孫のノードでも一致とした。範囲のラベルの形の部分は、範囲のノードか両端のノードで一致とした。
- ほかの条項を受けて指す語（「同条」等）と「全部」「全文」を、番号で照合できない部分とし、判定不能とした。
- 番号で指す部分を含むScopeに`nodes`を書くことをSHOULDとした。`nodes`のないScopeは照合しない。
- 同じ`text`に一致しない番号で指す部分があっても、番号で照合できない部分は判定不能として報告することを明記した。
- common/v1alpha3に、正例8件（common-025・027・029・031〜035）と負例3件（common-026・028・030）を加えた。

## 仕様の正本と要件の索引

仕様の正本は`spec/`のMarkdownのままとし、機械可読な情報は本文から生成して使うことを[DDR-043](docs/design-decisions/043-source-of-truth.md)に記録した（[law-of-japan/loj-spec#255](https://github.com/law-of-japan/loj-spec/issues/255)）。規範は変えていない。

- `scripts/req.py --index`を加えた。版ごとの要件（ID、名前、ファイルと行、要求の語、引く要件ID）と、要件IDごとの適合ケースをJSONで出す。生成した索引はリポジトリに置かない。
- `scripts/verify.py`は、凍結した版を除く要件IDのうち、適合ケースがなく、[要件との対応表](docs/coverage.md#ケースのない要件)の表にも挙げていないものを失敗とする。表が未知の要件IDを挙げることも失敗とする。表の「CONF-01・02」のような書き方を読めるようにした。

## calcの表で表せるruleのcalc（草案）

common/v1alpha3の[TIME-03](spec/common/v1alpha3/06-time.md#time-03-derivedとcalc)で、`rule`が`calc`の表のいずれかで表せるなら`calc`を書くことをSHOULDとした（[law-of-japan/loj-spec#264](https://github.com/law-of-japan/loj-spec/issues/264)）。理由は[DDR-014](docs/design-decisions/014-revisions-and-time.md#derivedの計算calc)の追記にある。適合の結果は変わらないので、ケースは加えていない。

## 別表を指すScopeの部分の照合（草案）

common/v1alpha3の[TYPE-07](spec/common/v1alpha3/05-types.md#type-07-scopeとノードの照合)で、別表等の附属資料の名前で指す部分（「別表第一」等）を、番号で照合できない部分とし、判定不能とした（[law-of-japan/loj-spec#259](https://github.com/law-of-japan/loj-spec/issues/259)）。理由は[DDR-042](docs/design-decisions/042-appendix-scope-labels.md)にある。

- 附属資料のノードは番号を持たず、表題（`display`）とは比べないので、名前の中の番号を照合しない。`nodes`が附属資料でないノード（附則の項の中の表等）を指すことを理由に不合格にしない。同じ`text`の中の番号で指すほかの部分は従来どおり照合する。
- 判定不能として報告する対象を、内容で指す部分から、番号で照合できない部分の全体に揃えた。番号で指す部分のそれぞれに、その番号の経路を持つノードが`nodes`にあることを求めると明記した。
- common/v1alpha3に、判定不能の正例3件（common-021〜023）と、条の番号が一致しない負例1件（common-024）を加えた。

## 字体を照合済みにした版が指す公布の原典（草案）

[字体注記v1alpha3のGLYPH-10](spec/loj-glyphs/v1alpha3/01-glyphs.md#glyph-10-照合状態との関係)で、`text.glyphCheck: verified`の版の`text.sources`が`kind: promulgation`のSourceを一つ以上指すことを求めた（[law-of-japan/loj-spec#256](https://github.com/law-of-japan/loj-spec/issues/256)）。理由は[DDR-021](docs/design-decisions/021-glyph-notes.md#照合済みの版が指す公布の原典v1alpha3)にある。公開したv1alpha2は変えていない。

- 『法令全書』等の底本（`kind: other`）だけから起こした版を`verified`にした記録を、L3（根拠）の違反にした。官報正誤（`officialCorrection`）のSourceは公布の原典に数えない。
- `glyphPreservation`の条件と合わせて、字体注記のファイルがない版にも適用し、組の`loj-glyphs`列の版で決めることを書いた。
- GLYPH-07に、この検査がGLYPH-10によることの要約を加えた。履歴v1alpha2のschemaの`glyphCheck`に`$comment`を加えた。
- 正例1件（glyph-004）と負例2件（glyph-005・006）を加えた。

## 本文のない版の派生ビューでの扱い（草案）

common/v1alpha3の[VIEW-02](spec/common/v1alpha3/09-views.md#view-02-選択規則と主張の限界)・[VIEW-05](spec/common/v1alpha3/09-views.md#view-05-版間差分)で、列に含めた本文のない版（`text.status: absent`）と本文の一部が欠けた版（`partial`）の扱いを定めた（[law-of-japan/loj-spec#253](https://github.com/law-of-japan/loj-spec/issues/253)）。理由は[DDR-013](docs/design-decisions/013-derived-views.md#列に含めた本文のない版の示し方とその期間差分の扱い)にある。

- VIEW-02の表に、本文のない版と本文の一部が欠けた版（`gaps`の原文）の行を加えた。
- 列に含めた本文のない版の期間の状態として、ほかの版の本文を示すことを禁じ、本文がないことを示すことを求めた。`partial`の版の`gaps`の範囲を、ほかの版の本文で補うことも禁じた。
- VIEW-05で、基礎状態の版の本文がないとき、ほかの版との差分をその改正の変化として示すことを禁じ、またいで比べる場合は間の本文のない版を示すことを求めた。比べる版の一方が本文のない版であるときに、ほかの版の本文で代えることも禁じた。
- VIEW-03の生成元の記録で、本文のない版の単位には、版パッケージのパスに代えてrevision_idを記録することにした。
- 付録A（参考）に、本文のない版のcommitに版パッケージを置かない例を加えた。

## 要件を引く補助と仕様の読み方

版ごとに全体を写した`spec/`を通して読まずに済むように、`scripts/req.py`を加えた（[law-of-japan/loj-spec#250](https://github.com/law-of-japan/loj-spec/issues/250)）。[AGENTS.md](AGENTS.md#仕様の読み方)に、これを使った読む順を書いた。規範は変えていない。

- `--current`は、[版の状態の表](spec/README.md#規範とするもの)から、種類ごとの最新の版（凍結を除く）を出す。
- `--diff <版>`は、同じ種類の直前の版から追加・削除・変更した要件と節を出す。リンクの版や`schemaVersion`の表記だけが変わった節は分けて挙げる。
- 要件IDを与えると、その要件がある版と、最新の版の節を出す。
- 生成した索引はリポジトリに置かない。その場で`spec/`から読むので、最新かの検査は要らない。出力は読むための補助で、適合を判定しない。

## 字体注記の出典が指す実体（草案）

組13の[字体注記v1alpha3](spec/loj-glyphs/v1alpha3/01-glyphs.md)で、出典ごとに資料の実体を指定できるようにした。v1alpha2の注記は`schemaVersion`だけを替えて移せる。別資料で補った字について、両方の出典に実体を指定した原典照合の例と、根拠の検査の正例1件・負例2件を加えた。

## 原典資料の実体と原典照合（草案）

[組13](spec/README.md#組み合わせて使える版)に履歴v1alpha2と照合記録v1alpha1を加えた。common/v1alpha3で外部資料の実体を固定し、ノードごとに翻字との一致と人の確認を分けて報告する。合成した実体で17件の入力と期待結果を固定した。

## 版パッケージの移行（草案）

`loj/v1alpha2`・`loj/v1alpha3`から`loj/v1alpha4`への[ASTの対応表](spec/v1alpha4/06-semantic-model.md#ast-03-旧版からのastの対応表)と変更検査を定めた。組12では再構築報告を保持する。変更検査の7件と[再構築済み7件の調査](docs/design-decisions/039-migration.md)を加えた。

## 条項参照の印と解決（草案）

組11の`loj/v1alpha4`に[条項参照の印](spec/v1alpha4/08-references.md)を、`common/v1alpha3`に[L4の解決](spec/common/v1alpha3/10-cross-record.md)を加えた。印ごとの報告と期待結果、構文・解決の27件を加えた。公開した版の予約は維持する。

## 再構築報告v1alpha2（草案）

[組8〜10](spec/README.md#組み合わせて使える版)で、これから再構築するRecordの版パッケージに`loj/v1alpha3`を使えるようにした。再構築報告の項目を保ち、schemaと適合ケース8件を加えた。既に再構築したRecordの移行は別に扱う（[DDR-038](docs/design-decisions/038-rebuild-versions.md)）。

## 公開した版の組み合わせの追加（組7）

[対応表](spec/README.md#組み合わせて使える版)に組7を加えた。再構築報告を持つ`loj/v1alpha2`のリポジトリでも、字体注記と登録台帳の両方にv1alpha2を使える。公開した版の意味は変えない。

## 組3・5・6の4つの版の公開（2026-12-03）

[組み合わせて使える版](spec/README.md#組み合わせて使える版)の組3・5・6で使う4つの版を、草案から公開にした（[版の状態](spec/README.md#版の状態)）。以後、これらの版の意味は変えない。意味を変えるときは、版番号を上げた新しい版を草案として作る（CORE-04）。

- 公開した版: `loj/v1alpha3`、`common/v1alpha2`（共通の型）、`loj-glyphs/v1alpha2`、`loj-registry/v1alpha2`。
- これで組1〜6はすべて公開した版からなる。対応表の組2〜6から「草案」の印を外した。組2・4は公開済みの`loj/v1alpha2`と、今回公開した`loj-registry/v1alpha2`・`loj-glyphs/v1alpha2`の組である。
- 公開の前の手順（[CONTRIBUTING](CONTRIBUTING.md#版の状態と公開)）: 組3・5・6に関わる欠陥と準備のissue（#220・#222・#228・#229・#230）を閉じた。規範のケース782件を検査器（`loj-validator` `efbe34d`）で実行し、すべて期待どおりであった（結果は公開のPR [law-of-japan/loj-spec#237](https://github.com/law-of-japan/loj-spec/pull/237#issuecomment-7378405418) に添付した）。公開の後では版番号を上げないと直せない論点を、解決するか制限に書いた。
- 公開したcommitに、schemaVersionと同じ名前のタグ（共通の型は`common/v1alpha2`）を打つ。
- 制限・README・用語集・要件との対応表の、これらの版を草案とした記述を直した。`loj-registry/v1alpha2`の冒頭の「本版は草案である」を除いた。意味は変えていない。

## 組3・5・6の範囲と検査器での試行結果を整理する（2026-12-03）

[制限一覧](docs/limitations.md)にL2、別表、号の順位表示、字体注記、名称と再構築報告の境界を記し、公開に向けて確認した不一致を挙げた（[#230](https://github.com/law-of-japan/loj-spec/issues/230)）。

## 草案: 版パッケージのL0・L1の規範のケースをv1alpha3に写す（2026-12-03）

v1alpha2の規範の232件をpkg-045〜276に写した。分割した別表と予約、範囲の削除条のScopeの照合をpkg-277〜284に加えた。L1の検査一覧に見出しの行を補い、共通の要件の検査に使う索引を[対応表](docs/coverage.md)に記した（[#229](https://github.com/law-of-japan/loj-spec/issues/229)）。

## 草案: 登録台帳の名称と従来の規則を適合ケースで確かめる（2026-12-03）

`loj-registry/v1alpha2`にreg-008〜030を加えた。従来の16件、通称、表記と根拠の境界、台帳を使うL4と変更検査を含む（[対応表](docs/coverage.md)、[#229](https://github.com/law-of-japan/loj-spec/issues/229)）。

## 草案: loj/v1alpha3で条項参照のスキームを予約する（2026-12-03）

[REF-08](spec/v1alpha3/08-references.md)で`lojxref:`のリンクをL1の違反とし、未対応の構造の申告があっても報告する。理由を[DDR-035](docs/design-decisions/035-l2-references.md)に追記し、pkg-034〜044を加えた（[#228](https://github.com/law-of-japan/loj-spec/issues/228)）。

## L4の条項参照の印の設計を記録する（2026-12-03）

[DDR-037](docs/design-decisions/037-cross-record-marks.md)に、電波法の例、`lojxref:`の構文、解決に渡す情報と固定参照との区別を記した（[#222](https://github.com/law-of-japan/loj-spec/issues/222)）。規範の変更は含まない。

## 草案: loj/v1alpha3で別表の構造と見出しの行を記録できるようにする（2026-12-03）

[DDR-036](docs/design-decisions/036-appendix-tables.md)に従い、附属資料に本文と同じ表を許し、両方の表に`role=header`を加えた。従来の不透明な附属資料も受け付ける。ASTのschema、マーカーと参照の文法、資料の検査を更新し、pkg-028〜033を加えた（[#220](https://github.com/law-of-japan/loj-spec/issues/220)）。

## 草案: loj/v1alpha3にL2の参照を加え、common/v1alpha2を設ける（2026-12-03）

[DDR-035](docs/design-decisions/035-l2-references.md)の判断を、規範、schema、EBNF、適合ケースに反映した（[#216](https://github.com/law-of-japan/loj-spec/issues/216)）。草案の版だけを変え、公開した版と凍結した版は変えていない。

- `loj/v1alpha3`の[REF-01〜REF-07](spec/v1alpha3/08-references.md)に、L2の印の構文（REF-02）、印を置けない場所（REF-03）、解決（REF-04）、参照先にできるノード（REF-05）、範囲の両端（REF-06）、判定と結果（REF-07）を定めた。範囲の違反は、形をREF-02、存在をREF-04、両端の関係をREF-06に分け、重ねて報告しない。
- リンク先の文法を[grammar/v1alpha3/references.ebnf](grammar/v1alpha3/references.ebnf)に加えた。AST-01に、印をリンクのテキストに置き換えて`text`に残す規則を加えた。
- 共通の型の草案`common/v1alpha2`を設けた。VAL-01でL2の規則を版パッケージの要件に委ね、CONF-01に`nodeReferences`の比べ方を加え、CONF-02からL2の予約を除いた。期待結果と検査報告のschemaに`nodeReferences`を加えた。組み合わせて使える版の表の組3・5・6を`common/v1alpha2`に替えた。
- `conformance/v1alpha3`にL2のケースpkg-008〜027（正例3件、負例17件）を加えた（`scripts/author_l2_cases.py`）。`loj/v1alpha2`のpkg-026は参考のままとした。
- `verify.py`が、L2の正例の`nodeReferences`の位置の語句とソースの印のリンクのテキストの一致、印のない正例の対象なしを確かめる。正例の意味木の照合では、印をリンクのテキストに置き換えて比べる。
- DDR-035の参照先に本則を加え、見出しの中のリンクをHEAD-01の違反だけとするよう改めた。用語集、要件との対応表、制限、実装ガイド、検証記録、READMEを更新した。

## L2の参照の構文・解決・対象の版をDDR-035に記録（2026-12-03）

[DDR-035](docs/design-decisions/035-l2-references.md)に、L2の参照の設計判断を記した。規範、schema、EBNF、適合ケースはまだ変えていない。反映は[#216](https://github.com/law-of-japan/loj-spec/issues/216)で行う。

- 解決するのは、記録者が印を付けた参照だけとする。印は任意とし、L2の合格は網羅性を示さない。
- 印は、スキーム`lojref:`のインラインのMarkdownリンクで書く。リンク先は、`law.id`を除いたノードIDとする。範囲は`..`で両端を書く。
- 印はASTの`text`から除き、リンクのテキストだけを残す。解決の結果はASTの外の新しい配列で報告する。
- 草案の`loj/v1alpha3`にL2を加え、`common/v1alpha2`を設ける。草案の組3・5・6の共通の型を`common/v1alpha2`に替える。
- [DDR-016](docs/design-decisions/016-l3-l4.md)と[DDR-019](docs/design-decisions/019-fixed-references.md)に、再検討の条件への回答を追記した。[L2の論点の整理](docs/l2-design-questions.md)からDDR-035へリンクした。

## Claudeによるレビューの観点をこのリポジトリに合わせる（2026-12-02）

`.github/workflows/claude-code-review.yaml`のプロンプトを、汎用のコードレビューから、この仕様のリポジトリの規則に沿ったレビューに改めた。規範と適合ケースは変えていない。

- 観点を、版の状態と変えてよい範囲、規範の資料の揃い、規範の間の食い違い、適合ケース、参考の文書と書き方、PRの範囲の順に定めた。規則の出典として`AGENTS.md`、`CONTRIBUTING.md`、`spec/README.md`を読ませる（`CLAUDE.md`はない）。
- 新しい負例と、規則が二つ以上関係しうる負例は、索引の期待結果を見る前に規範の本文から期待結果を書き、突き合わせた結果をレビューに書かせる（[CONTRIBUTING](CONTRIBUTING.md#期待結果の確かめ方)の別の人による期待結果）。
- 規範から決められることを作者に「確かめてください」と返さず、根拠の文を引いて判断させる。レビューは日本語のである体で、決まった節に分けて投稿させる。
- トークンを持たない別のジョブで、PRの前と後の`verify.py`の警告を比べ、レビューに渡す。DDR-022の要求の語の重複が増えたかを、レビューで判断できるようにした。
- merge commitの親を取得し（`fetch-depth: 2`）、`git show`等で変更前のファイルを読めるようにした。最大のターン数を30から60にした。

## L2の参照を設計するための論点を整理（2026-12-02）

電波法の附則を例に、L2の対象と構文、解決結果、版の選択、採用時に更新する資料を[参考文書](docs/l2-design-questions.md)にまとめた。L2は引き続き予約である。

## v1alpha2の移植スクリプトが手で直したケースを再現する（2026-12-02）

`scripts/port_v1alpha2_cases.py`に、移植の後に手で直したpkg-058（#43で加えた区分の結果）とpkg-074（#74で改めた入力とtitle）の変更を加えた。再実行しても、チェックインした入力、期待結果、索引が変わらない。ケースの内容は変えておらず、適合の結果、診断の規則、ASTは変わらない。

## L2の参考例の仮表記（2026-12-02）

公開済みの `loj/v1alpha2` の参考ケースpkg-026で、存在しない条を指すリンク先を `#article-999` に改め、索引に仮表記であることを明記した。L2の構文は引き続き未定である。pkg-026は適合判定の対象外であり、適合の結果、診断の規則、ASTは変わらない。

## 布告等の頒布で公布された法令の原典（2026-12-02、草案）

loj-glyphs/v1alpha2のGLYPH-07に、配布本と指定された別冊を根拠とすること、および別の底本から翻刻した範囲の記録方法を定めた。

配布本と照合していない範囲の字体注記は底本の字について判断するとした。正誤の調査状況はHIST-08の定めによるとし、新たな義務を加えない。頒布による公布の正誤の扱いは定めていない。GLYPH-09の照合の条件を、官報から公布された本文に改めた。

## 版の組み合わせと要件の引用（2026-12-01、草案）

[対応表](spec/README.md#組み合わせて使える版)に草案の組6を加えた。新しく登録するRecordで、`loj/v1alpha3`、`loj-glyphs/v1alpha2`、`loj-registry/v1alpha2`を一緒に使える。

字体注記（v1alpha1・v1alpha2）と履歴マニフェスト（v1alpha1）が引用する版パッケージの要件IDは、対応表の組の `loj` 列の版を指すことを明記した。

## 再構築に使える版の組（2026-12-01、草案）

[対応表](spec/README.md#組み合わせて使える版)の組3・5で、`loj-rebuild`の列を「なし」とした。これらの組の版パッケージは`loj/v1alpha3`であり、旧リポジトリからの再構築でREB-01が指定する`loj/v1alpha2`とは異なる。

注記に、再構築報告を持つ法令リポジトリが、再構築の後も組3・5に当たらないことを補った。再構築報告を取り除く規則がないことと、対応表から導かれることで、規則は加えていない。あわせて、[要件との対応表](docs/coverage.md)でCORE-05の照合の対象に、履歴マニフェストの版を加えた。

## K0単独出典の互換漢字（2026-12-01、草案）

`loj-glyphs/v1alpha2`を草案として加えた。原典の印刷と手元の書体が似ていても、KS X 1001だけに由来する互換漢字との選択では統合漢字を置き、候補と判断理由を注記する。出典が複数ある字や、IBM拡張漢字に由来する字には、この例外は及ばない。

## 号の順位表示（2026-12-01、草案）

`loj/v1alpha3`の草案を加えた。民法第330条のように「第一」「第二」と掲げた順位を号として記録し、原文を保持してマーカーの番号と照合する。公開版で表示番号の違反だったこの形が、草案では合格する。根拠は[DDR-033](docs/design-decisions/033-ranked-items.md)に記した。他の要件のケースは公開前にv1alpha2から移す。

## 正本を直接表示したときの改行（2026-12-01）

公開版`loj/v1alpha2`のMD-02に、一般のMarkdown表示器で正本の改行が画面に再現されることは適合の条件に含まれず、派生ビューで改行を表示できることを補足した。

## 登録台帳の名称とloj-registry/v1alpha2（2026-11-26、草案）

法令略称・通称を、GitHubの説明文ではなく正本のデータとして出典付きで記録するための変更である。公開した`loj-registry/v1alpha1`は意味を変えられないので、新しい版`loj-registry/v1alpha2`を草案として作った。理由は[DDR-032](docs/design-decisions/032-record-names.md)にある。

- `loj-registry/v1alpha2`（草案）を加えた。v1alpha1の要件とschemaを写し、次を変えた。
  - REG-06（名称）を加えた。Recordの`names`（必須、空可）に、`abbreviation`（法令略称）・`commonName`（通称）の名前を、出典と確認状態とともに置く。`id`はRecordの`names`の中で一意とする。一つのRecordに同じ`kind`と`value`の組を二つ置かない（コードポイントの列で比べる）。`value`を正規化しない。`evidence`は確認状態によらず一つ以上とする。名称の一致で同一と判断しない。名称の訂正と削除はGit履歴で追い、名称の確認状態を`retracted`にしない（schemaでも拒否する）。
  - REG-02の表に`names`を加えた。REG-01の登録台帳の検査に、名称の重複を加えた。REG-04の、Git履歴で追う値に`names`を加えた。
  - RID-03の、参照の解決に使わない値に`names`を加えた。
- 規範仕様の入口: 表に`loj-registry/v1alpha2`（草案）と、組み合わせて使える版の組2（草案）を加えた。系列は種類に属するとし、同じ種類の版は同じ系列を使うとした。
- 適合ケース: `conformance/loj-registry/v1alpha2`のreg-001〜007を加えた。負例6件（reg-002〜007）は、期待結果を書いたのと別のセッションが規範だけを読んで期待結果を書き、突き合わせた。規則はすべて一致した。reg-005は確認済みの名称だったのでTYPE-05にも違反しており、未確認の名称に直してREG-06だけの違反にした。
- 公開した`common/v1alpha1`の欠陥の修正: 適合ケースの索引のschemaの`suite`を、公開した6つの版の列挙からパターンに改めた。期待結果と実装の報告のschemaの`schemaVersion`のパターンも、共通の型を`common/v1alpha1`だけに限っていたので、`common/<版>`を受け入れるようにそろえた。列挙のままでは、どの種類についても次の版のケースの索引を作れなかった。法令データの検査の結果は変わらず、今まで受け入れた値は引き続き受け入れる（[DDR-032](docs/design-decisions/032-record-names.md#公開した共通の型のschemaの修正)、[制限](docs/limitations.md#検証の境界)）。
- `verify.py`: 条件の外で禁止するフィールドの表の要件を、schemaの版のディレクトリで引くようにした。同じ種類の別の版の要件は引かない。同じ種類の別の版に写した同じ文の要求の語の警告を、一つにまとめるようにした。
- `author_next_cases.py`: schemaで落ちる負例の印を（ケース集、ケースID）の組で持つようにした。
- 要件との対応表に、v1alpha2の公開の前に写すケースの表を加えた。
- 要件との対応表・用語集・制限に、名称と草案の版のケースの範囲を加えた。

## 組1の6つの版の公開（2026-11-26）

[組み合わせて使える版](spec/README.md#組み合わせて使える版)の組1の6つの版を、草案から公開にした（[版の状態](spec/README.md#版の状態)）。以後、これらの版の意味は変えない。意味を変えるときは、版番号を上げた新しい版を草案として作る（CORE-04）。

- 公開した版: `common/v1alpha1`（共通の型）、`loj/v1alpha2`、`loj-history/v1alpha1`、`loj-glyphs/v1alpha1`、`loj-registry/v1alpha1`、`loj-rebuild/v1alpha1`。
- 公開の前の手順（[CONTRIBUTING](CONTRIBUTING.md#版の状態と公開)）: 欠陥のissueを閉じるか制限に書いた。規範のケース463件を検査器（`loj-validator` `1be397e`）で実行し、すべて期待どおりであった（結果は公開のPR [law-of-japan/loj-spec#193](https://github.com/law-of-japan/loj-spec/pull/193#issuecomment-7184444138) に添付した）。公開の後では版番号を上げないと直せない論点を、解決するか制限に書いた。
- 公開したcommitに、schemaVersionと同じ名前のタグ（共通の型は`common/v1alpha1`）を打つ。
- 制限の「検証の境界」の、検査器で確かめていないとした文を、公開の前の実行の結果に合わせて直した。

## XREF-05・XREF-06の残りの場合のケース（2026-11-26、草案）

公開の前の手順2（[CONTRIBUTING](CONTRIBUTING.md#版の状態と公開)）で、要件との対応表が「一部だけ」としていたXREF-05・XREF-06に、ケースのない場合のケースを加える変更である。仕様の本文は変えない。

- 適合ケース: common-102〜104（XREF-05。`illegible`の主張、`law.number`が`null`の版、`structured.period`のない主張との食い違いの警告）を加えた。
- 適合ケース: common-105・106（XREF-06。もう一方のRecordを収録していない場合と、同じ履歴マニフェストの中の関係どうしを比べない正例）を加えた。
- 要件との対応表のXREF-05・XREF-06の段落を要件の文ごとに書き直し、ケースの表の範囲を直した。

## 本文のない版を宣言した変更（2026-11-26、草案）

公開の前の手順3（[CONTRIBUTING](CONTRIBUTING.md#版の状態と公開)）で、期待結果を一つに決められなかった入力を定める変更である。草案の版（`common/v1alpha1`）の意味を変える。理由は[DDR-015](docs/design-decisions/015-change-kinds.md)にある。

- CHG-02: 本文のない版（`text.status: absent`）を宣言した`correction`・`officialCorrection`は、`text.sources`を持たない（HIST-08）ので根拠の確かめで不合格とすると書いた。
- CHG-02: `text.status`の変更と、本文のない版への版パッケージの追加は`restoration`の範囲で、`correction`・`officialCorrection`では範囲の外とした。`restoration`で宣言した版が変更後に本文のない版であれば、変更前の本文の状態によらず不合格とした。
- 適合ケース: common-098〜101（負例3件、正例1件）を加えた。
- 制限に、本文のある版を本文のない版に改める変更の種類を定めないことを加えた。
- 要件との対応表の該当する段落とケースの表の範囲を直した。

## 状態の訂正でのRevisionのidの再利用の検査（2026-11-26、草案）

[law-of-japan/loj-spec#189](https://github.com/law-of-japan/loj-spec/issues/189)の変更である。草案の版（`common/v1alpha1`）の意味を変える。理由は[DDR-015](docs/design-decisions/015-change-kinds.md#表が他の要件を引く検査の規則と関係の撤回の種類2026-11-26)の制約にある。既存のケースの期待結果は変わらない。

- CHG-02: `revisionFix`の旧IDの再利用の検査は、変更前の記録版で撤回・統合・分割したRevisionのrevision_idを、変更後の記録版で二つ以上のRevisionが持つかを確かめると書いた。撤回・統合・分割したRevisionの項目そのものを`active`に戻す変更は取り消し（CHG-03）で、再利用に当たらず、そのときにほかのフィールドを変えても変更検査では再利用と判定しない。
- CHG-02: 変更前から二つ以上のRevisionが持っていたidは、そのcommitが生じた再利用ではないので報告しないと書いた。
- 適合ケース: 分割先の一つに撤回したRevisionのrevision_idを使う`revisionFix`の負例（common-097、REV-01）を加えた。
- 制限に、撤回・統合・分割したRevisionの項目そのものを書き換えて旧IDを使う形を検出しないことを加えた。
- 要件との対応表の該当する段落とケースの表の範囲、DDR-015の制約を直した。

## 表が他の要件を引く変更検査の規則と、関係の撤回の種類（2026-11-26、草案）

[law-of-japan/loj-spec#184](https://github.com/law-of-japan/loj-spec/issues/184)の変更である。草案の版（`common/v1alpha1`、`loj-history/v1alpha1`）の意味を変える。理由は[DDR-015](docs/design-decisions/015-change-kinds.md#表が他の要件を引く検査の規則と関係の撤回の種類2026-11-26)にある。既存のケースの期待結果は変わらない。

- CHG-02: 表の`metadata`の検査で、統合・分割・撤回したRecordのIDの再利用の違反をRID-05の規則で報告すると書いた。`revisionFix`の旧IDの再利用の検査には、REV-01を挙げた。`revisionFix`の変更してよい範囲を「Revisionの撤回・統合・分割の対応の記録」とし、関係の撤回を含まないと書いた。
- CHG-03: 表が報告する規則を挙げた検査はその規則で、表のほかの検査はCHG-02の規則で報告すると書いた。
- HIST-12: 関係を撤回して`termination`の項目を削る変更の種類を、`revisionFix`から`metadata`に改めた。関係の撤回は、Revisionの撤回・統合・分割ではなく、関係の更新である（CHG-01の表）。
- 適合ケース: 関係の撤回と`termination`の項目の削除（common-094）、別の関係への置き換え（common-095）を、一つの`metadata`の変更とする正例と、同じ変更を`revisionFix`と宣言する負例（common-096、CHG-02）を加えた。
- 要件との対応表の該当する段落とケースの表の範囲を直し、DDR-017の採用の項に改めたことを書き添えた。

## 分割したRecordへの参照の結果（2026-11-26、草案）

[law-of-japan/loj-spec#183](https://github.com/law-of-japan/loj-spec/issues/183)の変更である。草案の版（`common/v1alpha1`）の意味を変える。理由は[DDR-016](docs/design-decisions/016-l3-l4.md#分割したrecordへの参照の結果2026-11-26)にある。既存のケースの期待結果は変わらない。

- VAL-06: Record間の参照の結果に、四つ目の値として候補（`candidates`）を加えた。未取得と同じく判定不能の一つとして数え、区分の結果を未完了にする。
- XREF-01: 分割したRecordへの参照の結果を候補とし、登録台帳の`replacedBy`の各項目の`record`を、確認状態によらず候補のRecordとして挙げると定めた。候補の参照は判定不能として報告し、確定した関係が参照していても違反にしない。候補以外の結果の参照は`candidates`を持たない。
- CONF-01: 期待結果の参照の比較に、候補のRecordの集合を加えた。
- `report.schema.json`・`expected.schema.json`: 参照の`result`に`candidates`を加え、`candidates`（候補のRecordの文字列表記の配列）を、`result: candidates`で必須、それ以外で禁止とした。要件との対応表の条件付きの禁止の表に、2行を加えた。
- 適合ケース: 関係の起点が分割したRecordで、関係の解決の区分が未完了になり、参照の結果が候補になる正例（common-093）を加えた。入力はcommon-071の正例を共有して読む。
- 用語集に「候補」を加え、要件との対応表のXREF-02の段落とケースの表の範囲を直した。

## v1alpha2の手で加えたケースの作成の補助への取り込み（2026-11-26）

[law-of-japan/loj-spec#180](https://github.com/law-of-japan/loj-spec/issues/180)の変更である。資料を作る補助を直しただけで、規範の本文と適合ケースは変えていない。`conformance/v1alpha2`のファイルは、1バイトも変わらない。

- `scripts/author_v1alpha2_cases.py`に、スクリプトを使わずに手で加えたpkg-226〜233の定義を加えた。番号、入力、期待結果、索引の項目は変えていない。スクリプトを実行しても、`conformance/v1alpha2`に差分が出ないことを確かめた。
- スクリプトを、読み込んだときはファイルを書かず、`main()`で書くように分けた。
- `tests/test_artifacts.py`に、スクリプトが書く索引とファイルが、チェックインしたものと一致することを確かめるテストを加えた。CIはスクリプトを実行しないので、pkg-107以降を手で加えたり直したりすると、このテストが失敗する。
- CONTRIBUTINGの補助のスクリプトの表の対象と注意を、pkg-107以降のすべてをスクリプトに定義する扱いに合わせて直した。

## 変更検査の不足したケース（2026-11-26、草案）

公開の手順2（[CONTRIBUTING](CONTRIBUTING.md#版の状態と公開)）で、要件との対応表が「まだない」としたケースを加える変更である。草案の版（`common/v1alpha1`）に適合ケースを加えただけで、規範の本文は変えていない。既存のケースの期待結果は変わらない。

- CHG-04: 一部しか本文がない版を含む`metadata`の変更の判定不能（common-083）と、その版のファイルを`LoJ-Reviewed`なしに`format`で変える負例（common-084）。
- CHG-02の従属するファイル: 宣言した版の字体注記（common-085）とScopeの`nodes`（common-086）を併せて更新する`correction`の正例と、宣言していない版の`text.sources`（common-087）・字体注記（common-088）を変える負例。
- 登録台帳のリポジトリの2番目以降のcommitの`metadata`: Recordのラベルを改める正例（common-089）と、統合したRecordのIDを別の法令のRecordに再利用する負例（common-090、RID-05）。
- CHG-03の取り消し: `revisionAdd`の取り消しを`revisionFix`でRevisionを撤回して行う正例（common-091）と、`git revert`の差分を`revisionAdd`と宣言する負例（common-092）。
- `scripts/author_next_cases.py`の`build_bundle`で、ファイルを削除する手順を書けるようにした。既存のバンドルは変わらない。
- 要件との対応表の該当する段落とケースの表の範囲を直した。RID-05の報告の規則と、関係の撤回の種類（HIST-12とCHG-01の食い違い）を、[law-of-japan/loj-spec#184](https://github.com/law-of-japan/loj-spec/issues/184)に挙げた。関係の撤回と`termination`の項目の削除を一つの変更で行うケースは、その結論を待って加える。

## Record間の検査と共通の型の不足したケース（2026-11-26、草案）

公開の手順2（[CONTRIBUTING](CONTRIBUTING.md#版の状態と公開)）で、要件との対応表が「まだない」としたケースを加える変更である。草案の版（`common/v1alpha1`、`loj-registry/v1alpha1`、`loj-rebuild/v1alpha1`）に適合ケースを加えただけで、規範の本文は変えていない。既存のケースの期待結果は変わらない。

- XREF-02: 関係の`from`が統合したRecord（common-070、合格）、分割したRecord（common-071、判定不能）、旧Recordの履歴マニフェストを取得できない（common-072、未取得）正例。
- XREF-01: 確定した関係の終点が登録を撤回したRecordである負例（common-073）。
- XREF-05: 採用中の番号主張が`nonexistent`・`unknown`で`law.number`がある場合の警告（common-074・075）と、`conflicting`・採用中の主張がない場合の判定しない正例（common-076・077）。
- XREF-06: 一方が確定日でない判定不能（common-078）、撤回した関係（common-079）、一方だけが`promulgated`を持つ場合（common-080）、統合したRecordを起点とする関係の食い違い（common-081、負例）、分割したRecordを起点とする関係（common-082）。
- 登録台帳（reg-014〜016）と再構築報告（rebuild-006・007）の中の、共通の型（TYPE-03〜05）の違反の負例。TYPE-04・TYPE-05の4件はschemaで不合格になる。
- 要件との対応表の該当する段落とケースの表の範囲を直した。分割したRecordへの参照の結果がVAL-06の三つの値に当てはまらないことを、要件との対応表に書いた。

## 字体注記と履歴の不足したケース（2026-11-25、草案）

公開の手順2（[CONTRIBUTING](CONTRIBUTING.md#版の状態と公開)）で、要件との対応表が「まだない」としたケースを加える変更である。草案の版（`loj-history/v1alpha1`、`loj-glyphs/v1alpha1`）に適合ケースを加えただけで、規範の本文は変えていない。既存のケースの期待結果は変わらない。

- HIST-13: 本文のない版を挟む（hist-063）、L1が不合格の版を挟む（hist-064）、表の番号が変わる（hist-065）、`basedOn`が分岐する（hist-066）正例。どれも、比べないとされた版・表・枝を比べると不合格になる入力である。
- HIST-08の`text.variances`: `disputed`の正例（hist-067）と、`readings`が一件だけの負例（hist-068、schemaで不合格）。
- GLYPH-05の`ivd`: 異体字セレクタを付けた字の`selected`の注記の正例（glyph-028）と、`ivd`がない（glyph-029）、`sequence`が合わない（glyph-030）、異体字セレクタのない注記に`ivd`がある（glyph-031）負例。
- GLYPH-05の`variance`: 正例（glyph-032）と、`candidates`のない負例（glyph-033、schemaで不合格）。
- 官報正誤の複製で読めない字の`illegible`・`basis: otherSource`の正例（glyph-034）。
- 要件との対応表と制限の記述を直した。字体注記のファイルの選び方のケースが「まだない」とした記述は、hist-054・055が当たるので直した。

## 目次の中のATX見出しとsourceUrisのケース（2026-11-25、草案）

公開の手順2（[CONTRIBUTING](CONTRIBUTING.md#版の状態と公開)）で、要件との対応表が「まだない」とした適合ケースを加える変更である。草案の版（`loj/v1alpha2`）に適合ケースを加えただけで、規範の本文は変えていない。既存のケースの期待結果は変わらない。

- 負例pkg-232: 目次の中の行をATX見出しで書いた版。TOC-01と、見出しを越えて`toc`のマーカーを閉じないDIR-02の、二つの診断を期待する。
- 正例pkg-233: `law.yaml`に`sourceUris`を置いた版。ASTは`sourceUris`を置かない場合と同じである。
- 要件との対応表の二つの段落とケースの表の範囲を直した。
- CONTRIBUTINGの補助のスクリプトの表に、`author_v1alpha2_cases.py`がpkg-226以降を定義しておらず、実行すると消えることを書いた。

## 公開の前の制限の整理（2026-11-25）

[CONTRIBUTING](CONTRIBUTING.md#版の状態と公開)の公開の手順3による変更である。参考の文書（`docs/limitations.md`）だけの変更であり、規範の本文、schema、適合ケースは変わらない。

- 未対応・予約の表の「統合案の§15の論点」の行を、公開の後では版番号を上げないと扱えない論点の行に置き換えた。原典資料の実体の識別と保管（[law-of-japan/loj-spec#130](https://github.com/law-of-japan/loj-spec/issues/130)、本版では見送り）、官報正誤の前の本文の参照、`amends`と`totallyRevises`の重ねた登録と関係の推論である。
- 表の後に、公開した版ではこれらを版番号を上げて扱うことと、§15の論点のうち表にないものの扱いを書いた。

## 要件との対応表のケースの範囲（2026-11-25）

[law-of-japan/loj-spec#176](https://github.com/law-of-japan/loj-spec/issues/176)による変更である。仕様の資料と、その検査の変更であり、規範の本文、schema、適合ケースは変わらない。

- 要件との対応表のケースの表の範囲を索引に合わせ（hist-001〜062、reg-001〜013、rebuild-001〜005、common-001〜069）、内容の列に、加えたケースの種類を足した。
- `verify.py`: ケースの表が、凍結した版を除くすべての索引を挙げ、その最初と最後のケースIDを範囲に書いていることを検査するようにした。内容の列は検査しない。節の最初の表だけを読むよう、表の行を読む処理を直した（同じ節の後の表を、最初の表の行として読んでいた）。
- CONTRIBUTINGに、ケースを加えた・除いたときに表を直すことを書いた。

## 段階施行の版の本文（2026-11-25、草案）

[law-of-japan/loj-spec#173](https://github.com/law-of-japan/loj-spec/issues/173)による変更である。草案の版（`loj-history/v1alpha1`、`common/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-014に節を加えた。

- HIST-05: 段階施行の法令（起点が`origin: enactment`で、`basis`が`enactment`の`status: active`のRevisionを持つ法令）の、版パッケージを持つ各版（`complete`・`partial`）の本文は、制定時に公布された本文の全体にその版までの改正を反映したものでなければならない（MUST）とし（`partial`は`gaps`の範囲だけを欠いてよい）、後の施行時点を待つ規定（未施行の規定）を未施行であることを理由に本文から除いてはならない（MUST NOT）とした。起点の版と、後の施行時点のRevisionとの間の改正の版にも及ぶ。未施行の規定が`partial`の`gaps`に当たらないこと、未施行の範囲は後のRevisionの`basis`の`enactment`の`scope`で表すことを書いた。
- VIEW-02: ビューで示す表に、列に含めた版のうち後に段階施行の施行時点がある版（`basis`が`enactment`の有効なRevisionから`basedOn`を辿って到達する版）の行を加え、後のRevisionのrevision_idと`scope`の原文を示すこととした。起点と後の施行時点のRevisionの間の改正の版も当たり、辿る途中の版が除いた版でも辿ることを止めない。付録A（参考）の索引ファイルの注記に加えた。
- 適合ケース: 鉱山保安法の段階施行の二つの版の正例（hist-062）を加えた。参照するRecord（鉱山保安法と、施行期日を定めた昭和二十四年政令第二百九十三号）を、登録台帳の正例reg-001に加え、写しのケース（reg-002〜reg-013）を作り直した。
- 用語集の段階施行と、要件との対応表（HIST-05の入力者への要求、VIEW-02の行）を更新した。

## 未登録のRecordを指す仮の値（2026-11-25、草案）

[law-of-japan/loj-spec#172](https://github.com/law-of-japan/loj-spec/issues/172)による変更である。草案の版（`common/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-014に節を加えた。

- TYPE-01: RecordRefの`id`を、参照する登録空間で発行したRecord IDでなければならない（MUST）とし、Recordを登録していないことや特定していないことを表す仮の値（`unregistered`等）を置いてはならない（MUST NOT）とした。参照するRecordが登録台帳になければ登録して指すこと、本文を収録しない法令は`notCollected`で登録できること、仮の値は機械で一般に区別できず、関係の解決（L4）では未取得と報告されることを書いた。
- TIME-04: `determinedBy`の`record`が登録台帳に登録した施行期日政令等のRecordを指すことを、TYPE-01へのリンクで要約した。
- 適合ケース: 正例hist-003の`determinedBy`の`record`が仮の値`unregistered`を指していたので、平成二十九年政令第三百二号を`notCollected`のRecord（`tfy1ccapzk`）として登録台帳の正例reg-001に加え、そのIDで指すようにした。写しのケース（hist-060・hist-061、reg-002〜reg-013）を作り直した。
- 要件との対応表のTYPE-01の行を、データへの要求と入力者への要求に分けた。

## 期待結果の作り方（2026-11-25、草案）

[law-of-japan/loj-spec#167](https://github.com/law-of-japan/loj-spec/issues/167)による変更である。草案の版（`common/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-024に追記した。

- CONF-01: 期待結果を、規範の本文から定めた固定のデータとし、検査の対象の実装から独立したものとした。出力の写しとsnapshotの更新を禁じる対象を、規範の判定を行う処理（検査器、パーサー等）とした。共通のデータを組み立てる処理とその入力の条件、期待結果を人が書くことは、CONTRIBUTINGの「適合ケースの作り方」へ移した。
- CONTRIBUTING: 組み立てる処理の説明を一つにまとめ、処理が規範の判定を行わないものに限ることを書いた。
- AGENTS.md、要件との対応表のCONF-01の行を更新した。

## IDのランダムな発行（2026-11-25、草案）

[law-of-japan/loj-spec#166](https://github.com/law-of-japan/loj-spec/issues/166)による変更である。草案の版（`loj-history/v1alpha1`、`loj-registry/v1alpha1`、`loj/v1alpha2`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-024に節を加え、DDR-012・DDR-014・DDR-018に追記した。

- REV-01: ランダムな発行（MUST）の理由（値とその並びが施行日・改正法の番号・版の順序・発行の順序や時刻を表さないこと）を書き、Revisionの情報や発行の順序から計算する方式（鍵付きのハッシュ、暗号化した連番等を含む）を使ってはならない（MUST NOT）ことを、連番・時刻を含む方式と並べた。発行と衝突の確認を別の項にした。
- RID-01: 要求の語のなかったランダムな発行をMUSTとし、理由を書いた。番号・日付・種別・題名から作ってはならない禁止を、REV-01と同じ形（連番、時刻を含む方式、Recordの情報や登録の順序から計算する方式を使ってはならない（MUST NOT））に改めた。
- TABLE-02: 要求の語のなかった、新しい`key`をランダムに選ぶことと衝突を確かめることをMUSTとし、理由を書いた。REV-01と同じく、選ぶことと衝突の確認を別の項にした。行の内容から作らない禁止を、REV-01と同じ形（連番、行の内容や位置・加えた順序から計算する方式を使ってはならない（MUST NOT））に改めた。
- 要件との対応表のREV-01・RID-01・TABLE-02の行を更新した。

## 改名の転送に頼るか（2026-11-25、草案）

[law-of-japan/loj-spec#165](https://github.com/law-of-japan/loj-spec/issues/165)による変更である。草案の版（`loj-rebuild/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-020・DDR-024に追記した。

- REB-08: 「ホスティングサービスの改名の転送に、到達性を依存させない」を削り、転送に頼るかを、ブランチの配置・名前を保つ方法と並べて移行の運用で定めることとした。旧commitへの到達性（MUST）、既存のURLでの到達性（SHOULD）、旧commitと新しい記録版を同じ記録として案内しないこと（MUST NOT）は変えていない。

## 旧リポジトリのcommitの上に始めた正本ブランチ（2026-11-24、草案）

[law-of-japan/loj-spec#163](https://github.com/law-of-japan/loj-spec/issues/163)による変更である。草案の版（`common/v1alpha1`と`loj-rebuild/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-031にある。

- CHG-03: 法令リポジトリの正本ブランチを、旧リポジトリのcommitの上に始めてよいとし、その親のcommitを旧履歴の境界とした。変更検査は境界を任意の入力として受け取り、境界とその祖先（旧履歴のcommit）を検査しない。`head`から到達でき、境界から到達できないcommitを正本のcommitとし、境界を親とする正本のcommitを最初のcommitとする。境界をファイル（`rebuild.yaml`の`legacy.frozenAt`等）やtrailerの有無から推定してはならない（MUST NOT）とした。条件に合わない境界（`head`から到達できない、`head`そのもの、登録台帳のリポジトリに与えた）を与えた検査は、CHG-03で不合格とする。旧履歴のmergeのcommitは、mergeのcommitの禁止に当たらない。
- CHG-01・CHG-02: 最初のcommitの文が、旧履歴の境界を親とするcommitを含むことを明記した。境界の木のファイルは、変更前の記録版のファイルとして比べない。
- CORE-01: 旧履歴のcommitを記録版の履歴に含まないことを要約した。
- REB-08: 正本ブランチを親のないcommitから始めても、旧commitの上に始めてもよい（MAY）とし、後者の変更検査の扱いをCHG-03へのリンクで要約した。境界は`legacy.frozenAt`と同じでなくてもよい。
- 適合ケースの索引の変更の入力に`legacyBoundary`を加えた（索引のschema）。旧commitの上に始めた正本ブランチを境界を与えて検査する正例（common-065）、旧履歴のcommitを`base`とする正例（common-066）、境界を与えない負例（common-067。CHG-02・CHG-03）、`head`そのものを境界として与える負例（common-068。CHG-03）、境界の子を`format`と宣言する負例（common-069。CHG-03）を加えた。
- 用語集に旧履歴の境界を加え、実装ガイド、移行の手順（親のないcommitから`main`を始めることを勧め、公開済みの`main`は作り直さない）、CONTRIBUTING、要件との対応表を更新した。

## 字体注記の範囲（2026-11-24、草案）

[law-of-japan/loj-spec#161](https://github.com/law-of-japan/loj-spec/issues/161)による変更である。草案の版（`loj-glyphs/v1alpha1`と`loj/v1alpha2`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-030に追記した。

- GLYPH-04: 注記の範囲（`offset`から`recorded`の長さだけの区間）は、`field`の指す文字列の中になければならず、両端がCRLFのCRとLFの間にあってはならない（MUST）とした。空の`recorded`の注記の`offset`は文字列の長さ以下とする。CRLFの行の終端を記録する注記は、CRとLFの2字をCRの位置で記録するほかない。機械の検査（L3）が確かめる範囲に、注記の範囲を加えた。
- AST-01（`loj/v1alpha2`、草案）: 本文の行の終端を元の入力のまま（LFまたはCRLF）とし、正規化しないことを明記した。既存のCRLFの正例の期待結果は既にそうなっており、意味は変わらない。
- 適合ケース: 文字列の長さを超える`offset`の空の注記（glyph-023）と、CRLFのLFの位置を指してLFだけを記録した注記（glyph-024）の負例を加えた。文字列の長さに等しい`offset`の空の注記（文字列の末尾）の正例（glyph-025）を、範囲の境界として加えた。空の注記がCRとLFの間を指す負例（glyph-026）と、CRだけを記録した負例（glyph-027）を加えた。
- 要件との対応表を更新した。

## 改行の字間の注記の適合ケース（2026-11-24、草案）

[law-of-japan/loj-spec#159](https://github.com/law-of-japan/loj-spec/issues/159)による変更である。草案の版（`loj-glyphs/v1alpha1`）に適合ケースを加えただけで、規範の本文は変えていない。既存のケースの期待結果は変わらない。

- 適合ケース: 二行割りの行の区切りを書いた・書かなかった`kind: spacing`の注記の正例（glyph-021。LFとCRLFの本文、`recorded`が`"\n"`・`"\r\n"`・空文字列）と、CRLFの行の区切りをLFだけで記録した負例（glyph-022、GLYPH-04）を加えた。`author_next_cases.py`が負例を写して作る。
- 要件との対応表を更新した。

## 二行割りの行の区切り（2026-11-24、草案）

[law-of-japan/loj-spec#154](https://github.com/law-of-japan/loj-spec/issues/154)による変更である。草案の版（`loj/v1alpha2`と`loj-glyphs/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-030にある。

- MD-04: 二行割り（割注を含む）の二つの行の区切りも改行の規則で決め、二行割りで組んだことだけから本文の改行とも組版とも決めないとした。引いた字句の中で、改正の対象の規定（改正前・改正後）で別の行に掲げる字句を引く・掲げるための区切りは本文の改行、一行に収めるための区切り（割注の折り返し等）は組版としてつなぐ。二つの行は読む順に書く。判断できない空白・改行を`kind: spacing`で記録するとした。見出しの中の区切りはつないで書く。AMEND-03の引いた字句の行の区切りの文に、二行割りを含むことを補った。
- GLYPH-02・GLYPH-04（字体注記）: `spacing`の対象を字間・改行に広げ、改行を書いた場合の`recorded`と、書かなかった場合の`offset`を定めた。
- 適合ケース: 昭和二十二年勅令第百四十三号の形の正例（pkg-231）を加えた。
- DDR-030を加え、DDR-028、用語集、要件との対応表、制限、調査の記録を更新した。

## 二つ以上の条をまとめた削除条（2026-11-24、草案）

[law-of-japan/loj-spec#153](https://github.com/law-of-japan/loj-spec/issues/153)による変更である。草案の版（`loj/v1alpha2`と共通の型`common/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-029にある。

- HEAD-04: 二つの条を`及び`・`及ヒ`・`乃至`・`から…まで`で結んだ範囲のラベル（例: `第九十條及ヒ第九十一條`、`第六十六条から第六十八条まで`）を、削除条のラベルとしてだけ受け付けるようにした。意味ASTは一つのArticle（`status: deleted`）で、`number`は始めと終わりの正規の番号を`:`で結んだ範囲の番号（例: `90:91`）とする。始めの条は番号の順で終わりの条より前でなければならない（MUST）。条ごとの削除条に分けたASTにしてはならない（MUST NOT）。三つ以上の条を列挙した削除の表示と、削除した項・号は、未対応のままとする。
- HEAD-01: 範囲のラベルを条のラベルとして受け付け、範囲のラベルの形に当たらない条をまとめたラベル（`第四條から第七條`等）を未認識の見出しとすることを明記した。見出しの文法に`article_range`を加えた。
- HEAD-02: 範囲の削除条は範囲に含まれるすべての番号を持つものとして、条の番号の一意性を判定するとした。
- AST-01・ID-01・ID-02・AMEND-02: 範囲の番号を`number`とし、IDを同じ形で導く（例: `/article/90:91`）。改正内容の中にも同じ規則で置ける。AST Schemaの`number`に範囲の番号を加え、範囲の番号を持つノードを削除条に限った。
- TYPE-07（共通の型）: Scopeの照合で、範囲のラベルの形の部分は範囲の番号に直して比べ、範囲の中の一つの条を指す部分は判定不能とした。
- 適合ケース: 正例1件（pkg-226）と負例4件（pkg-227〜230）を加えた。`verify.py`の正例の検査で、範囲のラベルと範囲の番号の一致、範囲の順、scopeの中の番号の重なりを確かめる。
- DDR-029を加え、DDR-005・DDR-028、用語集、要件との対応表、制限、e-Gov法令XMLとの対応、試行の記録、調査の記録を更新した。

## 最初のcommitの範囲と登録台帳の最初のcommit（2026-11-24、草案）

[law-of-japan/loj-spec#152](https://github.com/law-of-japan/loj-spec/issues/152)による変更である。草案の版（共通の型`common/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-015に追記した。

- CHG-02: 最初のcommitの`revisionAdd`の「変更してよい範囲」は、`history.yaml`と`rebuild.yaml`のファイルの全体（最上位のフィールドを含む）を作ることを含むと明記した。登録台帳のリポジトリの最初のcommitの`metadata`の範囲は、`space.yaml`と`records/`の下のファイルを作ることを含む。
- CHG-03: 変更検査は、リポジトリが法令リポジトリか登録台帳のリポジトリかを入力として受け取り、ファイルから推定してはならない（MUST NOT）とした。登録台帳のリポジトリの最初のcommitは`metadata`を宣言しなければならない（MUST）とし、`metadata`でない種類を宣言した最初のcommitを、種類ごとの検査をせずにCHG-03で不合格とする列挙に加えた。
- 適合ケースの索引のschema: 変更の入力に`repository`（`law`／`registry`。省略時は`law`）を加えた。実装ガイドに読み方を書いた。
- CHG-01: 正本のデータのファイルを変えないcommitを`auxiliary`とする規定から、最初のcommitを除いた。最初のcommitは、正本のデータのファイルを持たなくても、CHG-03の最初のcommitの種類とする。CHG-01とCHG-03の最初のcommitの規定（#149以来、法令リポジトリでも）の食い違いを解く。
- CHG-02: 表の検査のASTの一致は、比べる版がなければ満たされること（登録台帳のリポジトリの`metadata`）を明記した。
- 適合ケース: 登録台帳のリポジトリの最初のcommitの正例（common-062）と、`revisionAdd`と宣言する負例（common-063。CHG-03）と、正本のデータのファイルを置かずに説明だけを置く`metadata`の正例（common-064。リポジトリの別を入力から受け取ること）を加えた。
- 要件との対応表を更新した。

## 昭和22〜24年の改正規定の調査と試料のケース（2026-11-24、草案）

[law-of-japan/loj-spec#150](https://github.com/law-of-japan/loj-spec/issues/150)による変更である。草案の版（`loj/v1alpha2`）に正例を加えただけで、規範の本文は変えていない。既存のケースの期待結果は変わらない。

- [調査の記録](docs/survey-showa-amendments.md)（参考）を加えた。国立国会図書館デジタルコレクションの全文検索で、1947〜1949年の官報の改正規定から、改正の指示の文のない改正規定と、複数行にわたる引いた字句を探し、一部を画像で確かめた。指示の文のない改正規定は、この時期の法律・政令・勅令に普通に現れる。
- 適合ケース: 調査で見つけた形をなぞった架空の正例（pkg-223〜225）を加えた。昭和二十二年法律第百七十四号（項の形式の本則の、指示の文のない削除条の形）、同年法律第百七十三号（条ごとの、指示の文のない条の全文と、番号のない項からなる附則）、同年政令第四十五号（指示の文の間に置いた、続けて掲げた四つの削除条を一つにした改正内容）の形である。
- 今の規則で書けない形を、別のIssueにした。二つ以上の条をまとめた削除条の形（[law-of-japan/loj-spec#153](https://github.com/law-of-japan/loj-spec/issues/153)）と、二行割りで組んだ引いた字句の行の区切り（[law-of-japan/loj-spec#154](https://github.com/law-of-japan/loj-spec/issues/154)）である。
- 要件との対応表とDDR-028の制約を更新した。

## 最初のcommitの変更検査（2026-11-20、草案）

[law-of-japan/loj-spec#149](https://github.com/law-of-japan/loj-spec/issues/149)による変更である。草案の版（共通の型`common/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-015に追記した。

- CHG-03: 法令リポジトリの最初のcommit（親のないcommit）は`revisionAdd`を宣言しなければならない（MUST）とした。`revisionAdd`でない種類を宣言した最初のcommitを、種類ごとの検査をせずにCHG-03で不合格とするcommitの列挙に加えた。列挙したcommitには、CHG-02の検査（ファイルのモードの確かめを含む）とCHG-04の検査をせず、CHG-03の規則だけで報告することを明記した（CHG-02のモードの確かめの「宣言した種類によらず」から、これらのcommitを除いた）。
- 適合ケースの索引のschema: 変更の入力（`input.kind: change`）の`base`を任意にした。`base`のない入力は、最初のcommit（親のないcommit）から`head`までの各commitを順に検査し、最初のcommitを変更前の版がないものとして検査する。実装ガイドとCONTRIBUTINGに読み方を書いた。
- 適合ケース: `revisionAdd`の最初のcommitの正例（common-059）と、最初のcommitを`format`と宣言する負例（common-060。CHG-03）、最初のcommitに`100755`の版の本文のファイルを置く負例（common-061。CHG-02）を加えた。
- 要件との対応表を更新した。

## 正本のデータのファイルのモード（2026-11-20、草案）

[law-of-japan/loj-spec#147](https://github.com/law-of-japan/loj-spec/issues/147)による変更である。草案の版（共通の型`common/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-015に追記した。

- CHG-02: 正本のデータのファイルを変えるとは、追加・削除・パスの変更・バイト列の変更・Gitのファイルのモードの変更をいうと定めた。モードだけの変更もファイルの変更に当たる。宣言した種類の「変更してよい範囲」の外の正本のデータのファイルを変えたcommitは、表の検査の結果によらず、CHG-02の規則で不合格とすることを明記した。
- CHG-02: 正本のデータのファイルのモードを`100644`（実行可能でない通常のファイル）に限った。実行可能なファイル、シンボリックリンク、サブモジュールを置かない。変更検査で、各commitが加えた・変えた正本のデータのファイルについて確かめる。既存の法令リポジトリに`100644`でない正本のデータのファイルがあれば、そのファイルを変える次のcommitが不合格になる（モードを`100644`に戻すcommitは合格する）。
- CHG-03: 宣言と検査の結果が合わないcommitの説明に、範囲とモードを加えた。
- 適合ケース: 正例（common-056）と負例（common-057・058）を加えた。`author_next_cases.py`の`build_bundle`に、ファイルを実行可能として記録する指定（`EXECUTABLE`）を加えた。
- 用語集、要件との対応表を更新した。

## 改正の指示の文のない改正規定（2026-11-20、草案）

[law-of-japan/loj-spec#143](https://github.com/law-of-japan/loj-spec/issues/143)による変更である。草案の版（`loj/v1alpha2`）への変更であり、版番号は上げない。意味ASTのAmendmentに`instruction`を加えたので、既存の正例（pkg-192・193・208）の期待結果のAmendmentに`instruction: explicit`を加えた。この書き換えは規範（AST-01）の変更によるもので、検査器の出力を写したものではない。判断はDDR-028に書いた。

- AMEND-01: 改正の指示の文を置かずに、改めた後の規定（削除条の形、条の全文等）だけを掲げる改正規定を、`amendment`のマーカーに`instruction=implicit`を書いて表すことにした。値は`implicit`だけで、省略時は指示の本文を持つ改正規定とする。`instruction=implicit`の改正規定は改正内容だけからなり、別の`instruction=implicit`の改正規定の直後に置かない（続けて掲げた規定は一つの改正内容に書く）。原典にない指示の文を補わないこと、原典に指示の文がある改正規定に属性を書かないことを加えた。改正内容の後に改正の指示が続く書き方の例を加えた。意味ASTのAmendmentの`instruction`（`explicit`／`implicit`）を定めた。
- AMEND-02: 改正内容の中の削除条の後の空行と、項がすべて無番号の条の書き方を明記した。
- AMEND-03: 書ける改正規定に`instruction=implicit`の改正規定を加えた。番号のない項の未対応を、項の群の改正内容に限ることを明記した（条の全文の中の項は`numbering=implicit`で書ける）。引いた字句の中の行の扱いをMD-04へのリンクで示した。
- MD-04: 同じ文言をほかの幅・ほかの組版で組んでも残る改行（引用元で一行ずつ掲げた字句を、その行のまま引くもの）を本文の改行として書き、続く行の頭をそろえる字下げを組版とすることにした。
- DIR-01・AST-01・検査の章: `amendment`の任意の属性`instruction`、Amendmentの`instruction`と子の形、L1とL3で確かめる範囲を加えた。
- AST Schema、マーカーの文法を更新した。
- 適合ケース: 正例（pkg-217）と負例（pkg-218〜222）を加えた。
- 用語集、要件との対応表、e-Gov法令XMLとの対応を更新した。

## 番号のない列挙（列記）（2026-11-20、草案）

[law-of-japan/loj-spec#142](https://github.com/law-of-japan/loj-spec/issues/142)による変更である。草案の版（`loj/v1alpha2`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-027に書いた。

- LIST-01・LIST-02を加えた。項・号・細分の柱書に続けて、番号を付けずに一行ずつ掲げる名称・事項を、号と別の構造（列記）とし、一つの行ごとに`list`のマーカーで囲む。`number`は同じ親の中の列記の順序で、表示番号を持たない。意味ASTは`List`、IDは`{親のID}/list/{number}`である。号・細分と列記を同じ親に置くこと、入れ子の列記、段に分けた列記は未対応とし、号・細分と列記の混在は申告がなければLIST-02の違反とする。
- BASIC-03: 列記を型付けする構造に、LIST-02で未対応とした列記を未対応の構造に加えた。
- MD-03・DIR-01・DIR-02・DISP-01・AST-01・SRC-01・ID-01: 列記のマーカー、親、空の禁止、`display`、意味ASTの`List`、位置、ID（`/list/{number}`）を加えた。
- AMEND-02・AMEND-03: 改正内容の群に「列記」を加えた。
- AST Schema、マーカーの文法を更新した。
- 適合ケース: 正例（pkg-208）と負例（pkg-209〜216）を加えた。
- 用語集、要件との対応表、制限、e-Gov法令XMLとの対応、実装ガイドを更新した。

## 官報の複製で読めない字（2026-11-20、草案）

[law-of-japan/loj-spec#141](https://github.com/law-of-japan/loj-spec/issues/141)による変更である。草案の版（`loj-glyphs/v1alpha1`。登録台帳の番号主張の`glyphs`も同じ形による）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-021に追記した。

- GLYPH-02: `illegible`の場合に複製の傷を加え、読めない原因（印刷のかすれか複製の傷か）で種類を分けないことにした。字の一部だけが見える場合は、従来の`illegible`と`ambiguous`の境界によることを明記した。
- GLYPH-03・GLYPH-05・GLYPH-06の6: 入手できた官報の複製で読めず、ほかの原典資料（御署名原本、法令全書等）で読めた字は、本文に置いてよいことにした。`illegible`、`basis: otherSource`として注記する。`illegible`の`basis`は`otherSource`か`undetermined`（省略と同じ）に限り、`otherSource`でなければ`recorded`は従来どおり〓とする。`otherSource`の`recorded`は〓を含まず、`evidence`は二つ以上の異なるSourceを指し、一つ以上は公布された本文（`kind`が`promulgation`または`officialCorrection`）、それとは別の一つ以上は`kind`が`egov`・`index`でないSourceとする。同じ資料のほかの箇所と下書きの資料の字は、読めない字には置かない。
- GLYPH-07: 同じ号の官報の別の複製で読めた字は、官報の字として本文に置き、読めない字・曖昧な字としては注記しないことにした。その複製を別のSource（`kind: promulgation`）として記録し、`text.sources`から指す。ほかの原典資料を使える場合に、読めない字の確認を加えた。字が合わない場合も、読めない字に置いた〓はGLYPH-02により注記し、文言の食い違いは`text.variances`に記録することを明記した。GLYPH-06の3aの資料の例から「より高い解像度の画像」を除き、この規則へのリンクにした。
- GLYPH-10: `otherSource`の判読困難の注記が残っていても`verified`にできることを明記した。
- Schema: 字体注記と登録台帳のRecordの`glyphs`で、上の`illegible`の条件を表した。`evidence`のSourceが異なることとSourceの`kind`の条件は、検査器が確かめる。
- 適合ケース: 正例（glyph-013）と、負例（glyph-014〜020。glyph-014〜016・019はschemaで不合格）を加えた。
- 用語集、要件との対応表を更新した。

## 検査のPythonと依存の更新（2026-11-17）

このリポジトリの検査の環境の変更である。規範と適合ケースは変えていない。

- CIのPythonを3.12から3.15にした。
- `requirements.txt`を、jsonschema 4.26.0、PyYAML 6.0.3、markdown-it-py 4.3.0にした。jsonschemaとmarkdown-it-pyがPython 3.10以上を求めるので、READMEの前提を「Python 3.9以上」から「Python 3.10以上」にした。
- READMEに、C拡張をビルドできない環境でPyYAMLを入れる方法（`PYYAML_FORCE_LIBYAML=0`）を書いた。

## 正本のデータの外の変更の種類（2026-11-17、草案）

[law-of-japan/loj-spec#138](https://github.com/law-of-japan/loj-spec/issues/138)による変更である。草案の版（`common/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-015に追記した。

- CHG-01: 変更の種類に`auxiliary`（正本のデータの外の変更）を加えた。正本のデータのファイルを、法令リポジトリの`history.yaml`・`rebuild.yaml`・`versions/`の下のファイルと、登録台帳のリポジトリの`space.yaml`・`records/`の下のファイルとして定めた。正本のデータのファイルを変えないcommitは`auxiliary`とする。ほかの種類と宣言する誤りは変更検査では判定せず、レビューで確かめる。正本のデータの外のファイル（CIの設定、生成器、文書等）の変更は、どの種類の検査の対象にもならず、ほかの種類のcommitに含めてよい。従来の「分類の対象外」は、宣言を求めるCHG-03と食い違っていた。
- CHG-02: `auxiliary`の検査を、正本のデータのファイルが変更前後で一致すること（追加・削除・パスの変更がなく、バイト列とGitのファイルのモードが同じ）とした。ASTを比べないので、ASTを生成できない版があってもCHG-04の判定不能に当たらない。`metadata`の変更してよい範囲を「版パッケージ以外の正本のデータのファイル」とした。
- CHG-03: `LoJ-Revisions`を省略してよい種類に`auxiliary`を加えた。
- CHG-04: `auxiliary`はASTを比べないことを、CHG-02へのリンクとともに書いた。
- 適合ケース: CIの設定だけを加える`auxiliary`の正例（common-050）、CIの設定の変更を含む`correction`の正例（common-051）、`auxiliary`と宣言して`history.yaml`を変える負例（common-052、CHG-02）、ASTを生成できない版を持つリポジトリの`auxiliary`の正例（common-053）、`auxiliary`と宣言して`versions/`の下に説明の文書を加える負例（common-054、CHG-02）、`LoJ-Revisions`を書いた`auxiliary`の正例（common-055、CHG-03）を加えた。
- 既存の法令リポジトリへの影響: CIの設定・文書だけの変更を`metadata`と宣言していたcommitは、今後は`auxiliary`と宣言する。既に正本ブランチにあるそのようなcommitは、ASTを生成できる版だけなら`metadata`の検査で合格のままであり、履歴を書き換えて直す必要はない（CORE-01）。
- 用語集、要件との対応表を更新した。

## calcのないderivedの計算結果の報告（2026-11-16、草案）

[law-of-japan/loj-spec#136](https://github.com/law-of-japan/loj-spec/issues/136)による変更である。草案の版（`common/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-014に追記した。

- TIME-03: `calc`がない`derived`の`value`は、計算結果との一致を検査しないことにした。実装は、検査しなかったことを警告として報告してよい。この報告は判定不能ではなく、結果を未完了にしない。従来の「未検査として報告する」は、診断の区分にも結果にも対応していなかった。
- 適合ケース: 既存のhist-001（`calc`のない`derived`の施行の時点を持ち、L3（履歴構造）の合格を期待する）が、この扱いの正例に当たる。新しいケースは加えていない。

## 改正法の版の改正内容を指す字体注記の適合ケース（2026-11-16）

[law-of-japan/loj-spec#132](https://github.com/law-of-japan/loj-spec/issues/132)の残りによる変更である。適合ケースの追加と、規範の読み方の明記（HEAD-03）であり、規則の意味は変えない。既存のケースの期待結果は変わらない。

- 適合ケース: 昭和四十一年法律第八十六号のRecord（`19660625-act-86`）の、制定の版だけの法令リポジトリの正例（glyph-012）を加えた。版パッケージは項の形式の本則（PARA-03）と改正規定（AMEND-01〜03）で書く。本則の改正内容の中の表のセル（建国記念の日の日付の欄）を、見え消しの注記（GLYPH-09の`sourceEdit`）がIDで指す（GLYPH-04、AMEND-02）。
- HEAD-03: 改正内容の中の分類・条の見出しが、附則の形式の混在に当たらないことを、AMEND-02へのリンクとともに書いた。AMEND-02から導ける読み方の明記であり、意味は変えていない。
- 要件との対応表を更新した。

## 改正規定と改正内容（2026-11-16、草案）

[law-of-japan/loj-spec#132](https://github.com/law-of-japan/loj-spec/issues/132)による変更である。草案の版（`loj/v1alpha2`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-026に書いた。

- AMEND-01〜03を加えた。改正内容を持つ改正規定を`amendment`のマーカーで囲み、改正の指示を本文に、改正内容を`amendment-content`のマーカーに書く。改正内容のない改正の指示は、`amendment`で囲まず本文に書く。改正内容は、分類・条、項、号、細分、表、本文のどれか一つの群とし、改正内容の中の分類・条は改正内容を一つのscopeとして読む。改正の指示の文の意味は型付けしない。
- BASIC-03: 改正規定を型付けする構造に加え、未対応の範囲を「複雑な改正指示」からAMEND-03で挙げたもの（改正内容の中の改正規定、二つ以上の群からなる改正内容、改正前後の対照表による改正等）にした。
- MD-03・HEAD-02・HEAD-03・DIR-01・DIR-02・DISP-01・AST-01・SRC-01・ID-01: 改正規定と改正内容のマーカー、親、意味ASTの`Amendment`・`AmendmentContent`、位置、ID（`/amendment/{number}`、`/content`）を加えた。改正内容の直下の見出しは、改正内容と、それを囲むマーカーを閉じない。改正内容の中の附則の見出しは、HEAD-03の禁止ではなく未認識の見出し（HEAD-01）とする。
- PARA-03: 改正の指示の後に規定や表を置く改正法の本則は、改正規定として書くことにした。
- AST Schema、マーカーの文法を更新した。
- 適合ケース: 昭和四十一年法律第八十六号と同じ構造の架空の改正法（pkg-192）と、条の形式の改正法（pkg-193）の正例と、改正規定・改正内容の違反の負例（pkg-194〜207）を加えた。
- `scripts/verify.py`: 正例のASTの検査で、改正規定と改正内容を扱うようにした。
- 用語集、要件との対応表、制限、e-Gov法令XMLとの対応、DDR-025を更新した。

## 条を持たない本則（2026-11-16、草案）

[law-of-japan/loj-spec#131](https://github.com/law-of-japan/loj-spec/issues/131)による変更である。草案の版（`loj/v1alpha2`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-025に書いた。

- PARA-03を加えた。本則は、条の形式（分類・条の見出し）か項の形式（本則のscopeの直下の項）のどちらかとし、混在を禁止する。項の形式の本則は一つのファイルで書く。分類・条・項のどれもない本則は違反とする。原典にない条・項の番号を補わない。原典に項番号のない一つの項は、表示番号のない`paragraph number=1`とする。
- BASIC-03: 条を持たない本則を未対応から外し、型付けする構造に加えた。改正の指示の後に規定や表を置く本則は、複雑な改正指示として未対応のままである。
- DIR-02: 項の親にMainProvisionを加えた。本則の形式と混在の扱いはPARA-03による（混在した本則の直下の項は、親の違反としない）。
- AST-01: MainProvisionの子を、分類・Articleの群、またはParagraphの群のどちらかとした。
- ID-01: 項の形式の本則の項のID（`{law.id}/main/paragraph/{number}`）の説明と例を加えた。導出の規則は変えていない。
- PRE-01・PRE-02・TOC-01: 項の形式の本則では、最初の項の開始のマーカーより前に置くことにした。
- MAN-03・HEAD-03: 項の形式の本則を一つのファイルで書くことの要約と、PARA-03へのリンクを加えた。MAN-03の完結した条の間で分割する規則の対象を、条の形式の本則と書いた。
- 適合ケース: 表示番号のある二つの項からなる本則（pkg-183）、項番号のない一つの項からなる改正法の本則（pkg-184）、制定文と無番号の二つの項からなる本則（pkg-185）の正例と、形式の混在（pkg-186）、二つのファイルへの分割（pkg-187）、章の下の項（pkg-188）、分類・条・項のどれもない本則（pkg-189）、項の後の制定文（pkg-190）、一つだけの無番号の項（pkg-191）の負例を加えた。
- `scripts/verify.py`: 正例のASTの検査で、本則の子がParagraphだけの場合を受け付けるようにした。
- 用語集、要件との対応表、制限、e-Gov法令XMLとの対応を更新した。

## DDR-024の方針と食い違う記述の修正（2026-11-16、草案）

[law-of-japan/loj-spec#128](https://github.com/law-of-japan/loj-spec/issues/128)による変更である。草案の版（`loj/v1alpha2`、`loj-registry/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-024に追記した。

- BASIC-02: 元の文字列・改行・バイト位置の保持の要求を削り、位置の数え方（SRC-01）と元の入力の保持（SRC-02）へのリンクの要約にした。保持は、ファイルを損失なく書き出す機能を提供する実装だけへの要件である。
- SRC-01: 位置をUTF-16のコード単位の数で数えてはならないことを、BASIC-02から移した。新しい禁止ではない。
- RID-03: 題名・法令番号をリポジトリの説明文・README・登録台帳の`label`で示すことを外し、[リポジトリ管理ガイドライン](https://github.com/law-of-japan/loj-repository-management-guideline)で定めることにした。これらの表示用の値を参照の解決に使わないことは残した。
- TABLE-02: 行の`key`の付け方の誤りを記録訂正で直すときに理由をcommitメッセージに書くことを外し、リポジトリ管理ガイドラインで定めることにした。誤って付けた`key`を同じ表で再使用しないことは残した。「前項の『変えてはならない』は、同じ行の`key`を理由なく変えることを禁じる」を削り、既存の行の`key`を変えない禁止の項に、例外が`key`の付け方そのものの誤りの記録訂正だけであることを書いた（「前項」が禁止の項を指しておらず、「理由」が運用へ移した記録を指していた）。例外は変えていない。
- 要件との対応表を更新した。

## ASTを生成できない版を宣言した記録訂正と復元の適合ケース（2026-11-16）

[law-of-japan/loj-spec#126](https://github.com/law-of-japan/loj-spec/issues/126)による変更である。適合ケースの追加であり、規範の本文は変えない。既存のケースの期待結果は変わらない。

- 適合ケース: L1が不合格の版の本文を直す`correction`の正例（common-048）と、一部しか本文がない版の欠落を補う`restoration`の正例（common-049）を加えた（CHG-02、CHG-04）。どちらも、宣言した版のASTを生成・比較しないので、判定不能の診断は出ない。
- 要件との対応表を更新した。

## 宣言した版の本文の内容の変化（2026-11-16、草案）

[law-of-japan/loj-spec#122](https://github.com/law-of-japan/loj-spec/issues/122)による変更である。草案の版（`common/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-015に追記した。

- CHG-01: `correction`・`officialCorrection`・`restoration`で宣言する版を、そのcommitで本文の内容を変える版に限った。本文の内容を変えない版を宣言してはならない。本文の内容を変えず根拠・出典・確認状態等だけを更新する変更は`metadata`とする。この宣言の誤りは、変更検査では判定せず、レビューで確かめる。
- CHG-01: 表の「版パッケージの本文」と「Revisionへの影響」の列は意図する効果を示し、変更検査の条件はCHG-02の表によることを書いた。
- CHG-02: `correction`・`officialCorrection`・`restoration`の検査は、宣言した版の本文の内容が変わったことを確かめず、宣言した版のASTを生成・比較しないとした。宣言した版がASTを生成できなくても、CHG-04の判定不能に当たらない。
- CHG-03: 「宣言と検査の結果が合わないcommit」を、CHG-02の表の検査またはCHG-04の条件を満たさないcommitと書き、変更検査で判定しない宣言の誤りは当たらないとした。
- 適合ケース: 宣言した版の本文を変えず、本文の出典の箇所だけを直す`correction`の正例（common-047）を加えた。
- 要件との対応表を更新した。

## mergeのcommitの適合ケース（2026-11-16）

[law-of-japan/loj-spec#120](https://github.com/law-of-japan/loj-spec/issues/120)による変更である。適合ケースの追加であり、規範の本文は変えない。既存のケースの期待結果は変わらない。

- 適合ケース: 分岐したブランチの記録訂正を、mergeのcommit（親が二つ）で`main`に統合する負例（common-046、CHG-03）を加えた。
- `scripts/author_next_cases.py`: `build_bundle`に、ブランチを作る・切り替える手順と、mergeのcommitを作る手順を加えた。gitの各呼び出しで署名の設定（`commit.gpgsign`）を無効にし、環境によらず同じハッシュで作り直せるようにした。既存のバンドルとcommitのハッシュは変わらない。
- 要件との対応表を更新した。

## 種類の宣言と宣言した版の重複（2026-11-16、草案）

[law-of-japan/loj-spec#117](https://github.com/law-of-japan/loj-spec/issues/117)による変更である。草案の版（`common/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-015に追記した。

- CHG-03: `LoJ-Change`は、値が同じでも二つ以上置かないとした。`LoJ-Revisions`は一つのcommitに一つまでとし、二つ以上の行をまとめて読まないとした。`LoJ-Change`または`LoJ-Revisions`を二つ以上置いたcommitは、種類によらず、種類ごとの検査をせずに不合格とし、CHG-03の規則で報告する。
- 適合ケース: 同じ値の`LoJ-Change`を二つ置いた負例（common-043）と、`LoJ-Revisions`を二行に置いた負例（common-044）、`format`で`LoJ-Revisions`を二行に置いた負例（common-045）を加えた（CHG-03）。
- 要件との対応表を更新した。

## 記録訂正と官報正誤の根拠の判定基準（2026-11-16、草案）

[law-of-japan/loj-spec#116](https://github.com/law-of-japan/loj-spec/issues/116)による変更である。草案の版（`common/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-015に追記した。

- CHG-02: 「宣言した版ごとに根拠がある」を、変更後の記録版で判定するとした。`correction`では宣言した各版の`text.sources`がEvidenceを一つ以上持つこと、`officialCorrection`ではそれに加えて、少なくとも一つが`kind: officialCorrection`のSourceを指すこととした。そのcommitで根拠を加えることは求めない。違反はCHG-02の規則で報告する。
- 適合ケース: 官報正誤のSourceを本文の出典に加える`officialCorrection`の正例（common-041）と、官報正誤のSourceを本文の出典で指さない`officialCorrection`の負例（common-042、CHG-02）を加えた。
- 要件との対応表を更新した。

## 適合レベルとは別に報告する検査の結果と、宣言のないcommitの規則（2026-11-16、草案）

[law-of-japan/loj-spec#115](https://github.com/law-of-japan/loj-spec/issues/115)による変更である。草案の版（`common/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。判断はDDR-016に追記した。

- VAL-04: 結果の値（合格・不合格・対象なし・未完了）と決め方の表を、適合レベルとは別に報告する検査（変更検査、登録台帳の検査、再構築報告の検査、参照の解決）にも及ぼした。参照の解決では、未取得を判定不能、解決の誤りを違反として数えるとした。
- CHG-03: 宣言のないcommit（trailerを持たないもの、構文に合わないものを含む）、`LoJ-Change`の値が種類でないcommit、mergeのcommitを、CHG-03の規則で報告するとした。宣言と検査の結果が合わないcommitは、その検査を定める要件の規則で報告する。
- 適合ケース: `LoJ-Change`の値が種類でない負例（common-040、CHG-03）を加えた。
- 要件との対応表を更新した。

## 列に含めた版の未確定の施行条件と併存する状態の示す内容（2026-11-16、草案）

[law-of-japan/loj-spec#111](https://github.com/law-of-japan/loj-spec/issues/111)による変更である。草案の版（`common/v1alpha1`）への変更であり、版番号は上げない。VIEWの適合ケースはなく、適合の結果、診断の規則、ASTは変わらない。判断はDDR-013に追記した。

- VIEW-02: 示す内容を表にした。除いた版のほか、列に含めた版のうち、施行時点が確定日でない版（原表記）、適用の条件がある版（条件の原文）、併存する版がある版（併存する版のrevision_id）を、その版のrevision_idとともに示すとした。併存する版を、同じ基礎状態を持つ`status: active`の別のRevisionと定め、除いた場合は除いた版としても示すとした。
- 付録A（参考）: 列に含めた版の注記を、索引ファイルに書くとした。trailerは変えない。
- 要件との対応表、用語集を更新した。

## trailerの構文、宣言した版、判定不能の診断（2026-11-16、草案）

[law-of-japan/loj-spec#107](https://github.com/law-of-japan/loj-spec/issues/107)による変更である。草案の版（`common/v1alpha1`）への変更であり、版番号は上げない。判断はDDR-015に追記した。

- CHG-03: trailerの構文を定めた。最初の段落を除く最後の段落の、すべての行が`名前:値`の形（名前とコロンの間に空白なし、コロンの後の空白は任意）であるときだけtrailerとする。値は前後の空白（U+0020、U+0009）を除いたもので、値のない行も値が空のtrailerとする。gitの`interpret-trailers`の読み方には依らない。この構文に合わない宣言は、宣言のないcommitになる。
- CHG-03: `LoJ-Revisions`はCHG-02の「宣言した版」を示すとした。`format`・`metadata`・`migration`では、版パッケージのファイルを変えるかによらず省略してよく、書いても検査の結果を変えない。`LoJ-Revisions`のないcommitは、宣言した版がないものとして検査する。
- CHG-04: ASTを比べられない版の判定不能を、CHG-04の規則の`undetermined`の診断として版ごとに報告し、同じcommitにCHG-04の違反があるときも報告するとした。
- 適合ケース: 正例 common-032（コロンの後のタブと空白）、common-033（`LoJ-Revisions`を書いた`format`）、common-036（判定不能の診断）。common-038（CRLFの行末）、common-039（値がU+3000だけの`LoJ-Reviewed`は記録）。負例 common-034（名前とコロンの間の空白）、common-035（trailerの後の段落）、common-037（違反と判定不能の診断）。既存のケースの期待結果は変えていない。
- `author_next_cases.py`: 種類を`RAW`とした手順の題名を、commitメッセージの全体としてそのまま書けるようにした。既存のバンドルとハッシュは変わらない。
- 実装ガイド、要件との対応表を更新した。

## 条件の外で禁止するフィールドの本文の禁止（2026-11-16、草案）

[law-of-japan/loj-spec#104](https://github.com/law-of-japan/loj-spec/issues/104)による変更である。草案の版（`common/v1alpha1`、`loj-history/v1alpha1`、`loj-registry/v1alpha1`、`loj-rebuild/v1alpha1`）への変更であり、版番号は上げない。schemaは変わらない。schemaが条件の外で禁止していたが本文に禁止の文がなかったフィールドについて、本文に禁止を書き、schemaに合わせた。schemaで拒否していた入力の扱いは変わらない。

- CONF-01: `check`がL3・L4でない索引のケース、期待結果の結果、実装の報告の結果は、`category`を持たないとした。
- TIME-01: `pending`の時点値は`determinedBy`を持たないとした。`unknown`・`notApplicable`に`raw`を置かないという文に、要求の語（MUST NOT）を付けた。
- HIST-04: `origin`が`totalRevision`でないRevisionは、`totallyRevises`を持たないとした。
- HIST-07: `state`が`conditions`でない`applicability`は、`conditions`を持たないとした。
- HIST-10: `merged`・`split`でないRevisionは、`replacedBy`を持たないとした。
- HIST-12: `repealed`・`totallyRevised`の項目は`effective`・`evidence`・`verification`を、`expired`の項目は`relation`を持たないとした。
- REBR-05: `class`が`glyph`でない項目は、`count`・`examples`を持たないとした。
- REG-02: `merged`・`split`でないRecordは、`replacedBy`を持たないとした。
- 適合ケース: schemaで落ちる負例を加えた（hist-056〜061、rebuild-005、reg-013。`rejectedBy: schema`）。`category`の禁止は索引・期待結果・報告の形であり、ケースを加えていない。
- 要件との対応表の「条件の外で禁止するフィールド」を更新した。`verify.py`の警告はなくなった。

## 字体注記の検査にかけるファイルの選び方のケース（2026-11-16）

[law-of-japan/loj-spec#87](https://github.com/law-of-japan/loj-spec/issues/87)による変更である。適合ケースを加えた。規範の本文とschemaは変わらない。

- hist-054: `absent`のRevisionのディレクトリに残った`glyphs.yaml`（`revision`が合わない）を、字体注記の検査にかけない（HIST-08）。根拠の区分は合格。
- hist-055: `glyphNotes`が別の版の`glyphs.yaml`を指すとき、指す先を自身の字体注記として読まない（HIST-08）。根拠の区分は合格。
- 要件との対応表を更新した。

## 記録がないものとして扱うLoJ-Reviewedの負例（2026-11-16、草案）

[law-of-japan/loj-spec#86](https://github.com/law-of-japan/loj-spec/issues/86)による変更である。草案の版（`common/v1alpha1`）への変更であり、版番号は上げない。

- CHG-03: 値の前後の空白（U+0020、U+0009）を除くと空になる`LoJ-Reviewed`も、値が空のものとして記録がないものとして扱うとした。空白だけの値を記録とみなすかが決まっていなかった。gitのtrailerの読み取りも値の前後の空白を除く。
- 適合ケース: ASTを生成できない版のファイルを変える`format`のcommitで、`LoJ-Reviewed`を二つ置くもの（common-029）、値が空のもの（common-030）、値が空白だけのもの（common-031）の負例を加えた（CHG-04の違反）。
- `author_next_cases.py`: 空白だけの値を残すため、`commit`の整形を`verbatim`にして書けるようにした。既存のバンドルとハッシュは変わらない。

## 正本ブランチの線形履歴の制約の維持（2026-11-16）

[law-of-japan/loj-spec#97](https://github.com/law-of-japan/loj-spec/issues/97)による判断の記録である。規範の本文、schema、適合ケースは変わらない。

- DDR-015に、正本ブランチにmergeのcommitを置かない制約（CHG-03）を維持すること、再検討の条件を満たす事情がないこと、mergeを許す場合に要る規則（mergeのcommitの種類と検査、取り込んだcommitの検査、固定参照（FIXREF-04）に使えるcommitの範囲）を追記した。

## 派生ビューの生成元の記録と除いた版の示す内容の要求（2026-11-16、草案）

[law-of-japan/loj-spec#100](https://github.com/law-of-japan/loj-spec/issues/100)による変更である。草案の版（`common/v1alpha1`）への変更であり、版番号は上げない。VIEWの適合ケースはなく、適合の結果、診断の規則、ASTは変わらない。

- VIEW-03: ビューの各単位に、生成元の正本のcommit、対象の版パッケージのパス、生成器の版を記録しなければならない（MUST）とした。記録の場所と書式はビューの形式による。
- VIEW-02: 除いた版等の存在を、適用した選択規則と、除いた版それぞれのrevision_idと理由とともに示さなければならない（MUST）とし、示す内容を示すことの要求に含めた。
- 要件との対応表に、VIEW-02・VIEW-03の確かめ方（ビューの形式によらない実装の試験）を書いた。DDR-013を更新した。

## 条件の外で禁止するフィールドの一覧（2026-11-16）

[law-of-japan/loj-spec#83](https://github.com/law-of-japan/loj-spec/issues/83)による変更である。仕様の資料の検査の変更であり、規範の本文、schema、適合ケースは変わらない。

- [要件との対応表](docs/coverage.md#条件の外で禁止するフィールド)に、草案の版のschemaが`if`/`then`/`else`で条件の外のフィールドを禁止している箇所と、その禁止を書いた本文の要件の一覧を加えた。
- `verify.py`は、schemaから禁止を抽出して一覧と一致することを検査し（失敗）、禁止の文が本文にないフィールドを警告として挙げる（失敗にしない）。
- 本文に禁止の文がない箇所（`category`、`determinedBy`、`conditions`、`totallyRevises`、`replacedBy`、`termination`の根拠、再構築報告の`count`・`examples`）は、仕様の欠陥として[law-of-japan/loj-spec#104](https://github.com/law-of-japan/loj-spec/issues/104)で扱う。

## 未確認・不明とした主張の理由の要求の一本化（2026-11-16、草案）

[law-of-japan/loj-spec#85](https://github.com/law-of-japan/loj-spec/issues/85)による変更である。草案の版（`common/v1alpha1`）への変更であり、版番号は上げない。適合の結果、診断の規則、ASTは変わらない。

- TYPE-05: 「未確認・不明とした主張は、理由を持つ。」を、本要件では理由を求めないことと、理由の要求の正（確認状態の理由はTYPE-04のSHOULD、不明・該当しない時点値の`reason`はTIME-01の必須のフィールド、書く内容はTIME-05）へのリンクにした。TYPE-04のSHOULDと食い違って読めないようにするためである。

## 旧本文の採用の条件（2026-11-15、草案）

[law-of-japan/loj-spec#89](https://github.com/law-of-japan/loj-spec/issues/89)による変更である。草案の版（`loj-rebuild/v1alpha1`）への変更であり、版番号は上げない。再構築報告の検査の結果、診断の規則、ASTは変わらない。

- REB-03: 原典照合の正式化の後に限って旧本文を採用できるとする時期の条件を外した。旧本文を本文の根拠（`text.sources`）にしないこと（MUST NOT）、旧本文はほかの下書きの資料と同じく下書きにだけ使えること（MAY）、原典と照合して直したものを本文とし、照合の状態を`text.glyphCheck`と再構築報告に記録すること、改正後の版を旧本文の改正後の全文から起こさないこと（MUST NOT）、旧本文と原典の差を`differences`に記録することを定めた。下書きの使い方と作業の進め方は運用で定めるとした。
- DDR-020・DDR-024、用語集、移行の手順、制限（原典照合の行）を更新した。

## リポジトリの名前と旧URLの分離（2026-11-15、草案）

[law-of-japan/loj-spec#89](https://github.com/law-of-japan/loj-spec/issues/89)による変更である。草案の版（`loj-registry/v1alpha1`、`loj-rebuild/v1alpha1`）への変更であり、版番号は上げない。登録台帳・再構築報告の検査の結果、診断の規則、ASTは変わらない。

- RID-03: 名前を「リポジトリの名前と参照の解決」とした。新しいリポジトリの名前をRecord IDと同じにすることを外し、所在を登録台帳の`repository`で解決すること、リポジトリの名前を同定と参照の解決に使わないことを定めた。命名と改名の方針は運用（[リポジトリ管理ガイドライン](https://github.com/law-of-japan/loj-repository-management-guideline)）で定めるとした。
- RID-01・RID-02: 大小文字だけが違うIDを衝突とする理由を、大小文字を区別しない場所（リポジトリの名前、ファイル名等）で衝突しうることとした。
- REB-02: 凍結後に旧リポジトリの名前を変えることの禁止を外した。名前が変わっても、既存のIDと別名は変わらないとした。
- REB-08: 既存のURLによるリンクで旧commitと旧本文に到達できるように保つべきである（SHOULD）とし、ブランチの配置と名前を保つ方法は移行の運用で定めるとした。
- DDR-018・DDR-020・DDR-024、用語集を更新した。

## 正本の編集と統合の手順の分離（2026-11-15、草案）

[law-of-japan/loj-spec#89](https://github.com/law-of-japan/loj-spec/issues/89)による変更である。草案の版（`common/v1alpha1`）への変更であり、版番号は上げない。適合の結果、変更検査の結果、診断の規則、ASTは変わらない。

- CORE-01: 「正本は人が編集し」を外し、正本の変更を、変更の種類を宣言した正本ブランチのcommitとして記録することとした。編集の体制と作業の進め方は運用で定めるとした。
- CHG-03: PRの統合の操作（squashは種類が同じcommitに限り、種類の違うcommitを含むPRはrebaseで統合すること）を外し、[リポジトリ管理ガイドライン](https://github.com/law-of-japan/loj-repository-management-guideline)で定めることにした。一つのcommitに一つの種類、各commitが単独で変更検査を受けること、mergeのcommitの禁止と不合格は残した。線形履歴の制約を維持するかは[law-of-japan/loj-spec#97](https://github.com/law-of-japan/loj-spec/issues/97)で判断する。
- FIXREF-04: 作業ブランチのcommitが統合の後に到達できない理由を、CHG-03の統合の操作の定めから引かず、統合の操作によって同じハッシュで残るとは限らないこととした。
- DDR-015・DDR-024、用語集を更新した。

## 派生ビューの形式の分離（2026-11-15、草案）

[law-of-japan/loj-spec#89](https://github.com/law-of-japan/loj-spec/issues/89)による変更である。草案の版（`common/v1alpha1`、`loj-history/v1alpha1`、`loj-rebuild/v1alpha1`）への変更であり、版番号は上げない。適合の結果、診断の規則、ASTは変わらない。

- 派生ビューの章: 本章の要件は、派生ビューを生成する実装と、派生ビューを書く者・案内する者に適用するとした。
- VIEW-01: 正本の書き手を、編集の主体（人がPRで編集する）ではなく、変更の種類を宣言して変更検査を受ける正本のcommitとした。派生ビューを人が直接編集する禁止を、生成器の出力でない変更を加える禁止とした。
- VIEW-02: 除いた版を示す内容（適用した選択規則と、除いた版のrevision_idと理由）を定め、示す場所と書式（commitのtrailerと索引ファイルの両方）は付録Aへ移した。
- VIEW-03: 同じビューを、ビューの内容と、ビューの形式が持つメタデータが同じものと定めた。commitのハッシュの一致は付録Aへ移した。生成元の記録と法的な日付の扱いを、Gitでない形式にも読めるようにした。
- VIEW-04: タグを、ビューが版ごとに付ける名前（タグ、URLのパス等）とした。移行前の既存の履歴の凍結は、REB-08を正とした。
- REB-08、REV-03、固定参照の表（FIXREF-01）の文を、VIEW-04の変更に合わせた。
- 付録A、DDR-013、DDR-024、用語集、要件との対応表を更新した。

## 元の入力の保持の分離（2026-11-15、草案）

[law-of-japan/loj-spec#89](https://github.com/law-of-japan/loj-spec/issues/89)による変更である。草案の版（`loj/v1alpha2`）への変更であり、版番号は上げない。適合の結果、診断の規則、ASTは変わらない。元の入力の全バイトの保持を求める対象が、ファイルを書き出す機能を提供する実装に限られる。旧SRC-01の保持は、L1の機械検査の対象ではなく（実装の試験）、L1の結果に含まれていなかったので、L1の結果は変わらない。

- SRC-01: 名前を「ソースの位置」とし、意味ASTと診断の位置の定めだけを残した。
- SRC-02（新設）: 元の入力の全バイトとソースの対応の保持と、番号や`display`だけで再構成しないことを、SRC-01から移した。版パッケージのファイルを損失なく書き出す機能（元のファイルの復元、編集した結果の保存、意味ASTからの再出力）を提供する実装にだけ適用し、検査の結果だけを返す実装には適用しないとした。保持の方法と期間は、書き出す結果に影響しない限り、実装に委ねた。
- v1alpha2の検証: 規則とレベルの表のSRC-01の対象を「位置」とし、SRC-02がどのレベルの規則でもないことを書いた。
- DDR-024、用語集、要件との対応表を更新した。

## 要件の適用対象と、適合ケースの管理情報の分離（2026-11-15、草案）

[law-of-japan/loj-spec#89](https://github.com/law-of-japan/loj-spec/issues/89)による変更である。草案の版（`common/v1alpha1`）への変更であり、版番号は上げない。適合の結果、診断の規則、ASTは変わらない。

- 規範仕様の入口: 要件の適用対象（データ、入力者、実装）を定めた。特定の機能を対象とする要件は、その機能を提供する実装にだけ適用するとした。機能を対象とする要件は、本文の最初で対象の機能を示し、示さない実装への要件はすべての実装に適用するとした。法令リポジトリの運用の手順（リポジトリ管理ガイドライン）と仕様の資料の管理（CONTRIBUTING）は規範ではないとした。
- CONF-01: 索引の`rejectedBy`・`derivedFrom`の付け方を、CONTRIBUTINGへ移した。CONF-01には、これらが資料の管理の情報で、ケースを満たすかの判定を変えず、実装は読まなくてよいことを残した。ケースを加えるときのレビューを、CONTRIBUTINGへ移した。
- CONF-02: 特定の機能を対象とする要件の適用を、規範仕様の入口へのリンクで示した。
- CONF-03: 削除した。このリポジトリのCIの説明と、その成功を適合済みと表示しないことは、CONTRIBUTINGの「検査」へ移した。`docs/archive/`の文書が引く旧CONF-03は、CONTRIBUTINGの「検査」に読み替える。
- 索引のschemaの`description`、`verify.py`とtestsのdocstring、README、制限、用語集、要件との対応表を更新した。DDR-024を加えた。

## 附属資料のtitleの不一致、Markdownの中のMAN-03の位置、重複と未認識の見出しの規則（2026-11-15、草案）

[law-of-japan/loj-spec#81](https://github.com/law-of-japan/loj-spec/issues/81)による変更である。草案の版（`loj/v1alpha2`）への変更であり、版番号は上げない。附属資料の`title`の不一致を報告する規則とレベルが、MAN-01（L0）からHEAD-03（L1）になる。既存のケースの期待結果は変わらない。

- HEAD-03: 附属資料のscopeの最初の行が`appendices[].title`と一致するATX見出しであることを要求の語で定めた（L1）。MAN-01の文は、HEAD-03への要約にした。番号のない分類・条と未認識の構造の見出しを、HEAD-01の違反として報告するとした。
- HEAD-01: 文書の直下の見出しのうち、分類・条のラベルとして受け付けないもの（表にない字体、対応しない括弧、番号のないもの等）を未認識の見出しと定め、HEAD-01の違反として報告するとした。附則・附属資料の最初の見出しはHEAD-03による。
- MAN-03・SRC-01: 最後のファイルに課さないのは閉鎖の条件だけで、空白以外の本文の条件は課すとした。閉鎖の不足の位置の規定を、後続のファイルではなく最後でないファイル（scopeの最初のファイルを含む）に揃えた。
- AST-02: 番号・`key`の重複が生むノードIDの重複は、HEAD-02・DIR-02・TABLE-02の違反として報告し、AST-02の診断は連鎖する違反とした。
- 適合ケースに、位置を挙げた負例pkg-180（`title`の不一致、HEAD-03）、pkg-181（空白だけの後続のファイル、MAN-03、ファイルの全体）、pkg-182（閉じないコードフェンス、MAN-03、ブロックの開始行）を加えた。
- `verify.py`: 期待結果の位置に、一つの行のほかにファイルの全体を受け付けるようにした。testsを加えた。
- 要件との対応表を更新した。

## 正例・負例のディレクトリの検査（2026-11-15）

[law-of-japan/loj-spec#78](https://github.com/law-of-japan/loj-spec/issues/78)による変更である。資料の検査の変更であり、規範と期待結果は変わらない。

- `verify.py`: 正例・負例のディレクトリの検査を、ケース自身のディレクトリの入力（自身の入力）で行うようにした。自身の入力は索引の`success`の側のディレクトリになければならず、共有の入力は正例のディレクトリになければならず、自身の入力のないケースは正例でなければならない。共有の正例を読む負例（common-002等）の`success`の取り違えを検出できるようになった。
- testsに、common-002の`success`の取り違えと、共有の入力だけを読むケース（common-003）を負例に取り違えたときの回帰テストを加えた。
- CONTRIBUTINGの適合ケースの作り方に、共有の入力の読み方を書いた。

## 表の矩形（2026-11-15、草案）

[law-of-japan/loj-spec#73](https://github.com/law-of-japan/loj-spec/issues/73)による変更である。草案の版（`loj/v1alpha2`）への変更であり、版番号は上げない。矩形でない表を持つ版パッケージのL1の結果が不合格になる（新しい規則TABLE-04）。意味ASTと、既存のケースの期待結果は変わらない。

- TABLE-04（新設）: セルを格子の位置に置く手順（上の行の`rowspan`が占める位置を飛ばし、左から置く）を定め、表が矩形であること（列数の一致、`rowspan`のはみ出しがないこと、重なりがないこと）を求めた。格子の位置はIDとASTに使わない。矩形でない原典の表は、未対応として申告し、セルや結合を足して矩形にしないとした。
- BASIC-03: 未対応の構造に、矩形でない表を加えた。v1alpha2の検証: L1の規則にTABLE-04を加えた。
- 適合ケースに、負例pkg-177（列数の不一致）、pkg-178（`rowspan`のはみ出し）、pkg-179（重なり）を加えた。
- DDR-012、制限、要件との対応表を更新した。

## 版パッケージの空白の字（2026-11-15、草案）

[law-of-japan/loj-spec#72](https://github.com/law-of-japan/loj-spec/issues/72)による変更である。草案の版（`loj/v1alpha2`）への変更であり、版番号は上げない。全角空白・NBSP等だけの本文を空とするかが決まり、その入力のL1の結果が一つに決まる。既存のケースの期待結果は変わらない。

- MD-04: 「空白」を、Unicode 15.1の`White_Space`の属性を持つ25字と定義した。ゼロ幅の字は空白以外の文字とした。空白の種類を個別に定める規則（DIR-01、HEAD-01・HEAD-03、DISP-01）は、その規則によるとした。
- DIR-02・MAN-03・MD-03・PARA-02: 空白の字をMD-04へのリンクで示した。
- 適合ケースに、全角空白だけのセルの負例pkg-174、NBSPだけの項の負例pkg-175（どちらもDIR-02）、U+200Bだけのセルの正例pkg-176を加えた。
- DDR-012、要件との対応表を更新した。

## 構造を変える編集での字体注記の更新（2026-11-15、草案）

[law-of-japan/loj-spec#70](https://github.com/law-of-japan/loj-spec/issues/70)による変更である。草案の版（`loj-glyphs/v1alpha1`）への変更であり、版番号は上げない。注記の機械の検査（`node`の解決と`recorded`の一致）は変えない。既存のケースの期待結果は変わらない。

- GLYPH-04: 注記を更新する義務を、本文の字の変更だけでなく、ノードIDの変更と本文の帰属の変更（移動、分割・統合、親子関係の変更）を含む、注記が指す字を変える変更すべてとした。分割・統合の例を書いた。これらはASTを変えるので`format`では行わないとした。機械の検査が確かめる範囲と、偶然同じ字の別の位置への対応を検出できないことを書いた。
- 要件との対応表を更新した。

## 時点照会を規範にしないこと（2026-11-15、草案）

[law-of-japan/loj-spec#69](https://github.com/law-of-japan/loj-spec/issues/69)による変更である。草案の版（`loj-history/v1alpha1`）への変更であり、版番号は上げない。履歴マニフェストの検査の結果は変わらない。時点照会を提供する実装への禁止を加えた。

- HIST-07: 本版は時点照会の入力・手順・結果を定めず、L3（履歴構造）の合格は一意の結果を保証しないとした。照会を提供する実装は、日付だけから一つのRevisionが決まると仮定してはならず、`unsurveyed`のRevisionを条件なし・適用なしと扱ってはならないとした。
- DDR-017、制限、要件との対応表を更新した。

## 登録空間の識別子の入力（2026-11-15、草案）

[law-of-japan/loj-spec#68](https://github.com/law-of-japan/loj-spec/issues/68)による変更である。草案の版（`common/v1alpha1`、`loj-registry/v1alpha1`）への変更であり、版番号は上げない。登録空間の識別子をどの入力で確定するかと、他の登録空間を指す参照・入力がない場合の結果が一つに決まる。既存のケースの期待結果は変わらない。

- VAL-03: 登録台帳を入力に含む検査と参照の解決は、登録空間の識別子を入力として受け取り、これだけで確定するとした。`space.yaml`は読まず、結果を変えないとした。`space`を省略した・入力と一致するRecordRefは入力の登録台帳で解決し、入力と異なるRecordRefは他の登録空間のRecordとして未取得とした。入力がない場合は、識別子を要する判定を判定不能とした。
- REG-01・FIXREF-02・XREF-01・CONF-01: VAL-03への要約とリンクにした。適合ケースを実行するときの登録空間の入力を`loj`とした。
- 適合ケースに、他の登録空間のRecordを起点とする関係の正例common-028（L4の関係の解決が未完了）と、他の登録空間を指す統合先の負例reg-012（REG-02）を加えた。
- DDR-018、制限、要件との対応表、用語集を更新した。

## 人のレビューの記録と、検査にかける字体注記（2026-11-15、草案）

[law-of-japan/loj-spec#63](https://github.com/law-of-japan/loj-spec/issues/63)による変更である。草案の版（`common/v1alpha1`、`loj-history/v1alpha1`、`loj-glyphs/v1alpha1`）への変更であり、版番号は上げない。人のレビューの記録を付けた書式の変換の変更検査の結果と、字体注記の検査にかけるファイルが一つに決まる。既存のケースの期待結果は変わらない。

- CHG-03: 人のレビューの記録のtrailer`LoJ-Reviewed`を定めた。値が空のものと二つ以上のものは記録がないものとして扱い、ASTを生成できない版の書式の変換以外では結果を変えないとした。trailerの名前を、大文字・小文字を区別して比べるとした。
- CHG-04: 「ASTを生成できない版を含む変更」を、CHG-02でその版のASTを比べる種類の変更（版パッケージに触れない`metadata`を含む）とした。ASTを生成できない版のファイルを変える`format`のcommitが`LoJ-Reviewed`を持たなければ、自動変換とみなして違反とした。
- HIST-08・GLYPH-01: 字体注記の検査にかけるファイルを、`glyphNotes`の値ではなく、`complete`・`partial`のRevisionの自身のrevision_idのパスで決めるとした。自身のパスに`glyphs.yaml`があるRevisionに`glyphNotes`を求めた。`glyphNotes`の誤りと`absent`のRevisionのディレクトリの`glyphs.yaml`は、検査にかけないとした。
- 適合ケースに、統合したRecordのIDを別名に再利用する負例reg-011（RID-05）と、`LoJ-Reviewed`を付けた書式の変換の正例common-027（判定不能）を加えた。
- DDR-015・DDR-021、要件との対応表、用語集を更新した。

## 表とschemaの読み方と、要求の語の欠け（2026-11-15、草案）

[law-of-japan/loj-spec#63](https://github.com/law-of-japan/loj-spec/issues/63)による変更である。草案の版（`common/v1alpha1`、`loj-history/v1alpha1`、`loj-glyphs/v1alpha1`、`loj-registry/v1alpha1`、`loj-rebuild/v1alpha1`）への変更であり、版番号は上げない。表の「必須」の列やschemaだけが定め、本文に要求の語がなかった制約を、要求として読めるようにした。既存のケースの期待結果は変わらない。

- 規範仕様の入口の要求レベル: 要件のフィールドの表の「必須」「任意」「〜で必須」と値の列挙の読み方を定めた。条件の外での禁止は、この読み方から導かず、本文に書くとした。schemaは表と本文の写しであり、食い違いは欠陥とした。
- HIST-01・GLYPH-01・REG-01・REBR-01: ファイルが、その`schemaVersion`のschemaに合わなければならないとした。
- VAL-07: schemaに合わない箇所を、その制約を定める要件の規則で報告し、未知のフィールド等は各種類のファイルと形式の要件で報告するとした。取得を伴わない参照の形の規則（FIXREF-01の構造化形式、FIXREF-03の`revision`、FIXREF-04のハッシュの書式、RID-04の登録空間の書式）の違反を、その参照を含むファイルの検査の結果として報告するとした。
- TYPE-05: Evidenceの数を記載の数で数え、`source`の解決はTYPE-03で報告するとした。
- TYPE-01: `space`の形をRID-04への要約とした。RID-04: 登録空間の識別子の書式に要求の語を付け、RecordRefの`space`の書式の違反もRID-04で報告するとした。
- RID-01・RID-02・RID-05: 登録台帳の中のIDの衝突（大小文字の違いと別名を含む）を、一方が統合・分割・撤回したRecordならRID-05、そうでなければRID-01で報告するとした。大小文字だけが違うIDの禁止は、RID-01の衝突の確認に含め、RID-02は要約にした。
- REG-02: `replacedBy`の`record`が同じ登録台帳で解決できなければならないとした。
- REV-01、TIME-02、FIXREF-03、HIST-04、HIST-10: revision_idの形、`precision`に合わせた`value`の書式、固定参照の`revision`、`basedOn`の参照先と循環、`replacedBy`のrevision_idの存在に要求の語を付けた。
- HIST-08: `absent`のRevisionが`package`・`sources`・`glyphCheck`・`glyphNotes`を持たないこと、`partial`でないRevisionが`gaps`を持たないこと、`sources`が一つ以上のEvidenceを持つことを、本文に書いた（schemaと同じ）。
- 要件との対応表を更新した。

## 重複・見出しの違反の診断の位置と、Manifestの意味の違反（2026-11-13、草案）

[law-of-japan/loj-spec#67](https://github.com/law-of-japan/loj-spec/issues/67)による変更である。草案の版（`loj/v1alpha2`、`common/v1alpha1`）への変更であり、版番号は上げない。診断の規則と意味ASTは変わらない。診断の位置の規則は、読み方が二つあった箇所を一つにした。`law.yaml`の中の重複の位置は、定めないことにした。既存のケースの期待結果は変わらない。

- SRC-01: 診断の位置の一覧を、違反の種類ごとの項目に分けた。重複の「後」を読み込みの順（MAN-03）で決め、ファイルの名前の順によらないとした。定義の行は、分類・条では見出しの行、明示のコンテナでは開始のマーカーの行とした。属性の重複は属性の不正と同じマーカーの行、見出しの違反はHEAD-01・NUM-01・HEAD-03の見出し（附属資料の`title`との不一致を含む）の行とした。附属資料の閉鎖の不足と空白だけの後続のファイルの位置を、MAN-03から移した。Manifestの意味の違反を、Markdownの本文によらず`law.yaml`と`documents`のファイルで判定する違反と定め、`law.yaml`の中の重複をこれに含めて、位置を定めないとした。一覧にない診断の位置も定めないとした。
- MAN-03: 閉鎖の不足と空白だけの後続のファイルの位置を、SRC-01への要約とリンクにした。
- CONF-01: 期待結果の位置は、SRC-01の一覧の違反にだけ挙げ、位置を定めない診断には挙げないとした。比べるのは期待結果に挙げた位置だけで、実装がそれ以外の診断に報告した位置は比べないとした。
- 適合ケースに、位置を挙げた負例pkg-166〜173（読み込みの順で後のファイルの条の重複、分類の番号・項の番号・行の`key`・属性の重複、見出しの違反）を加えた。
- `verify.py`: `law.yaml`を指す期待結果の位置を拒否するようにした。testsを合わせた。
- DDR-016、要件との対応表、実装ガイドを更新した。

## 項の見出し（2026-11-13、草案）

[law-of-japan/loj-spec#56](https://github.com/law-of-japan/loj-spec/issues/56)による変更である。草案の版（`loj/v1alpha2`）への変更であり、版番号は上げない。`caption`の属性を持つ`paragraph`のマーカーの入力のL1の結果が変わる（DIR-01の違反から、合格またはPARA-02の違反に）。見出しのない項のASTと、既存のケースの期待結果は変わらない。

- PARA-02（新設）: 原典で見出しを持つ項（附則の`（施行期日）`等）は、開始のマーカーに`caption=present`を書き、見出しを項の本文の最初の空でない行（見出しの行）に書くとした。見出しの行は、括弧の対応が条の見出しと同じ形の、括弧で囲んだ見出しだけからなる行とし、その後に本文の行を求めた。見出しのない項に属性を書かないこと、属性のない項の本文の行を見出しと推測しないこと、続く項にかかる見出しを最初の項にだけ書くこと（この三つのうち原典と比べる部分はL3）、意味ASTのParagraphが属性を書いた場合にだけ`caption`（見出しの行の原文）を持ち、見出しの行を`text`にも残すことを定めた。
- DIR-01: `paragraph`の任意の属性に`caption`（値は`present`だけ）を加えた。
- DISP-01: `caption=present`の項では、見出しの行の次の空でない行で表示番号を検査するとした。
- AST-01・SRC-01: Paragraphが`caption`を持てるとし、見出しの行の形の違反の診断の位置を見出しの行とした。
- BASIC-03・v1alpha2の検証: 型付けする構造とL1の規則に、項の見出しを加えた。
- AST Schemaに`caption`を、マーカーの文法に`caption_attr`を、見出しの文法に`paragraph_caption`を加えた。
- 適合ケースに、正例pkg-155〜157・165（CRLF）と負例pkg-158〜164を加えた。PARA-02の負例は、pkg-161・162を除き、診断の位置も挙げる。testsに、正例の`caption`の改変を`verify.py`が検出すること、改行を含む`caption`とParagraph以外の`caption`をAST Schemaが拒否することのテストを加えた。`verify.py`は、正例の`caption`が本文の最初の行と一致し、括弧が対応し、その後に本文の行があることを確かめる。
- DDR-012、要件との対応表、制限、用語集、e-Gov XMLとの対応、実装ガイド、試行の記録を更新した。

## 次期仕様の索引の検査の回帰テスト（2026-11-13）

[law-of-japan/loj-spec#8](https://github.com/law-of-japan/loj-spec/issues/8)による変更である。規範、索引、期待結果は変えない。

- tests: 次期仕様の6つの索引（版パッケージ、共通、履歴、字体注記、登録台帳、再構築）について、`verify.py`の`audit_suite`の回帰テストを加えた。索引の件数と期待結果・入力のファイルの実在を確かめ、期待結果の孤立、入力の欠落、未知の要件ID、未知の診断の規則、正例の期待結果の失敗（`error`の診断、`fail`の結果）、負例の`error`の欠落、ケースIDの重複、正例・負例のディレクトリの取り違えを、索引か期待結果の一か所をメモリの上で改変して検出することを確かめる。

## 写しで作った入力の記録（2026-11-13、草案）

[law-of-japan/loj-spec#7](https://github.com/law-of-japan/loj-spec/issues/7)による変更である。草案の版（`common/v1alpha1`）の索引の形への変更であり、版番号は上げない。ケースの入力と期待結果、ケースを満たすかの判定は変わらない。

- CONF-01: 別の入力の写しに変更を加えて作った入力は、索引の`derivedFrom`に、元（`from`）と順に適用する変更（`edits`）を挙げてよいとした。挙げたときは、元に変更を適用した結果が入力と一致しなければならないとした。資料の自己整合の検査のための記録であり、検査器は入力をそのまま読む。索引のschemaに`derivedFrom`を加えた。
- `author_next_cases.py`: 写しを作るたびに元と変更を記録し、写しを置いたケースの索引に書くようにした。共通・履歴・字体注記・登録台帳・再構築の索引の82件（正例を含む。写しの入力は86個）に`derivedFrom`が付いた。一から組み立てた入力（hist-032等）には付かない。
- `verify.py`: `derivedFrom`の元に変更を適用し直し、写しとファイルの集合とバイト列が一致することを検査するようにした。正例だけを直して写しを作り直し忘れると、検査が失敗する。
- CONTRIBUTING、AGENTS.md、要件との対応表、制限、実装ガイドを更新した。

## 効力の終了の時点と、成功するケースの警告（2026-11-13、草案）

[law-of-japan/loj-spec#53](https://github.com/law-of-japan/loj-spec/issues/53)による変更である。草案の版（`loj-history/v1alpha1`、`common/v1alpha1`）への変更であり、版番号は上げない。撤回していない内訳を二つ以上持つ`repeals`・`totallyRevises`の関係を持つ入力のL3（履歴構造）の結果が変わる（不合格になる）。既存のケースの期待結果は変わらない。

- HIST-03: `status: active`の`repeals`・`totallyRevises`の関係は、撤回していない内訳を二つ以上持ってはならないとした。
- HIST-12: 終了の時点は撤回していない一つの内訳の`effective`とし、「本版では定めない」の文を削った。終了の時点より後に施行されるRevisionの警告は、`status: active`のRevisionの施行時点と終了の時点が両方とも確定日のときに日付で比べ（同じ日は含めない）、一方が確定日でなければ判定不能とした。
- VAL-04: 判定不能を数えない検査に、HIST-12の警告の検査を加えた。
- CONF-01: 成功するケースの期待結果に挙げた`error`でない診断（警告等）も比べ、報告になければならないとした。既存のhist-027・common-014の警告が比べられるようになる。
- 履歴の索引に、終了の時点より後に施行される版の警告の正例hist-052と、撤回していない内訳が二つある廃止の関係の負例hist-053を加えた。
- DDR-016・DDR-017、要件との対応表、実装ガイドを更新した。

## 未対応の構造の申告の有無（2026-11-13、草案）

[law-of-japan/loj-spec#50](https://github.com/law-of-japan/loj-spec/issues/50)による変更である。草案の版（`loj/v1alpha2`）への変更であり、版番号は上げない。空の`unsupportedFeatures`を持つ入力のL0の結果が変わる（不合格になる）。既存のケースの期待結果は変わらない。

- BASIC-03: L1の検査は`unsupportedFeatures`の申告の有無だけを判定し、申告のない未対応の構造の検出を含めないとした。機械で認識できる未対応の構造は、申告がなければDISP-01・PARA-01等の違反として現れ、それ以外は原典照合に属する。申告はほかの規則の違反を免除せず、申告のある入力のほかのL1の規則の診断は参考の集計としてだけ扱うとした。`unsupportedFeatures`の値は構造と結び付けない。
- MAN-01: `unsupportedFeatures`を1つ以上の要素を持つ配列とした。Manifest Schemaの`minItems`を1にした。
- 検査の章: BASIC-03の要約を、申告の有無の検査に改めた。
- pkg-074: 細分の字種にいろはを加えた変更（[law-of-japan/loj-spec#54](https://github.com/law-of-japan/loj-spec/pull/54)）の後、入力の`イ　細分。`がDISP-01に違反しなくなり、期待結果（DISP-01）と矛盾していた。入力をローマ数字の`（ｉ）　細分。`に直し、題を改めた。期待結果は変えない。
- v1alpha2の索引に、申告したローマ数字の細分の表示の負例pkg-153（L1でBASIC-03だけ）と、空の`unsupportedFeatures`の負例pkg-154（L0でMAN-01）を加えた。
- DDR-009・DDR-012、要件との対応表、制限を更新した。

## 表の空の欄（2026-11-12、草案）

[law-of-japan/loj-spec#57](https://github.com/law-of-japan/loj-spec/issues/57)による変更である。草案の版（`loj/v1alpha2`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。

- TABLE-03: 原典の表で上の欄（または左の欄）が続く箇所は、結合したセル（`rowspan`・`colspan`）として書くとした。欄が続くかは原典で確かめ、e-Gov XMLの罫線の属性から機械で推定しない。原典で罫線に囲まれた空の欄は未対応とし、空の欄をコメントや原典にない字で埋めることは、未表現の構造を本文に隠すこと（BASIC-03）の一つとした。
- BASIC-03: 未対応の一覧に、原典で罫線に囲まれた空の表のセルを加えた。未表現の構造を本文に隠すことの例に、表の空の欄を埋めることを加えた。
- DIR-02: セルの空の欄の書き方はTABLE-03によることを示すリンクを加えた。空の禁止とAST-01（Cellはtextちょうど1）は変えない。
- 検査の章: TABLE-01・TABLE-03のうち原典照合で確かめる部分を、L1では検査しないと明記した。
- CONF-01（共通の型の版、草案）: 索引の対象の要件IDはケースが関わる要件で、必ず出るべき診断の規則は期待結果で決まることを、説明として加えた。既存のケースの読み方を書いたもので、意味は変えない。
- v1alpha2の索引に、上の欄が続く読替えの表を`rowspan`で書く正例pkg-151と、空のセルの負例pkg-152を加えた。
- DDR-012、e-Gov XMLとの対応、要件との対応表、実在の法令での試行の記録を更新した。

## 版パッケージのL0の正例と、診断の位置の期待結果（2026-11-12、草案）

[law-of-japan/loj-spec#1](https://github.com/law-of-japan/loj-spec/issues/1)による変更である。草案の版（`loj/v1alpha2`、`common/v1alpha1`）への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。

- CONF-01: 版パッケージのL0の成功するケースの期待結果は、意味ASTを持たず、L0の結果（`pass`）を挙げるとした。「完全な意味AST」はL1・L2の成功するケースに限った。成功するケースを満たす条件に、意味ASTを挙げたケースでは意味ASTが一致することを明記した。
- CONF-01: 期待結果の診断に、任意の位置（`location`、`{path, start, end}`）を加えた。要件が位置を定める診断（SRC-01）にだけ挙げ、挙げた診断は位置も一致しなければならない。期待結果のschemaに`location`を加え、検査の報告のschemaの`location`に`path`・`start`・`end`を定めた。
- SRC-01: 診断の位置の行は行末の改行（CRLFは2バイト）を含み、最後の行に改行がなければファイルの末尾までとした。表示の不一致の位置は、表示番号を検査した本文の行とした。位置の`path`は`law.yaml`のあるディレクトリからの相対パス（`documents[].path`と同じ表記）とした。位置は違反の元になった行で決まり、違反を見つけた時点や回復の方法によらないことを明記した（未閉鎖は開始のマーカーの行）。
- v1alpha2の索引に、L0の正例pkg-144（`unsupportedFeatures`を申告した入力）・pkg-145（L1の違反を含む入力）と、位置を固定した負例pkg-146〜150（CRLFと4バイトの文字を含む表示の不一致、未閉鎖、対応しない終了、属性の不正、改行のない最後の行の対応しない終了）を加えた。
- `verify.py`: L0の正例がASTを持たずL0の`pass`を挙げること、Manifestが通ることを検査する。期待結果の診断の位置が、版パッケージのケースにだけあり、一つの行か`law.yaml`の全体を指すことを検査する。
- DDR-016、要件との対応表、制限、実装ガイド、用語集を更新した。

## 履歴・登録台帳・変更のケースの補い（2026-11-12、草案）

[law-of-japan/loj-spec#32](https://github.com/law-of-japan/loj-spec/issues/32)の結論（4）による変更である。草案の版への変更であり、版番号は上げない。規範の本文と既存のケースの期待結果は変わらない。

- 履歴マニフェストの索引に、HIST-04・05・08の負例hist-047〜051を加えた（`glyphNotes`のパスの不一致、`absent`のRevisionのディレクトリ、同じ関係・同じ施行時点の重複、統合したRevisionを基礎状態とする版、撤回した内訳だけを参照する成立根拠）。
- 登録台帳の索引に、統合したRecordを残した正例reg-009（RID-04・RID-05）と、大文字を含む登録空間の負例reg-010（RID-04、`rejectedBy: schema`）を加えた。
- 共通の索引に、L1が不合格の版を含む変更の正例common-025（変更検査は判定不能）と、その版のファイルを`format`で変える負例common-026（CHG-04）を加えた。
- 要件との対応表: 機械で検査できるのにケースがない要件がなくなった。ケースが一部だけの場合を書き直した。

## 共通の型と時点値のケース（2026-11-12、草案）

[law-of-japan/loj-spec#32](https://github.com/law-of-japan/loj-spec/issues/32)の結論（4）による変更である。草案の版への変更であり、版番号は上げない。既存のケースの期待結果は変わらない。

- 履歴マニフェストの索引に、hist-037〜046を加えた。登録空間を書いたRecordの参照と版の外部識別子の正例（hist-037）と、TYPE-01・03・04・06、HIST-02（Sourceのidの重複）、TIME-02、TIME-03（`pending`の基準、`value`の書式）、HIST-01・HIST-09（Recordを対象とする外部識別子）の負例である。hist-038・041〜043・045・046に`rejectedBy: schema`の印を付けた。
- hist-013（根拠のない確認済みの時点）の要件にTIME-06を加えた。診断の規則はTYPE-05のままである。
- HIST-09: 外部識別子の`kind`は`revision`とした。履歴マニフェストのschemaの`kind`を`const: revision`にした。Recordの外部識別子を履歴マニフェストに写さない、というHIST-01の既存の禁止を、schemaで検査できる形にしたものである。規則の正はHIST-01のままとし、HIST-09は要約とリンクにした。
- 要件との対応表: TIME-05（理由の中身）とCHG-05（適合の主張）を、ケースを作らない要件に移した。名宛人と確かめ方の区分（レビュー）による。

## 公開の条件と期待結果の確かめ方（2026-11-12、草案）

[law-of-japan/loj-spec#32](https://github.com/law-of-japan/loj-spec/issues/32)の結論（1〜3）による変更である。草案の版への変更であり、版番号は上げない。適合ケースの期待結果は変わらない。

- 公開の手順の2を定めた。公開する版の規範のケースをすべて検査器で一度実行し、検査器のcommitと結果の一覧を公開のPRに添付する。食い違いはすべて決着させ、決着しないものは制限に書いて公開できる。すべてが期待どおりであることは条件にしない。
- CONTRIBUTINGに、期待結果の確かめ方（別の人による期待結果、schemaで落ちる負例の検査、検査器からの`期待結果の疑義`のissue）と、検査器と期待結果が食い違ったときの手続き（規範の本文で決め、検査器の出力を根拠にしない）を書いた。参照実装はこのリポジトリに置かない。DDR-023に理由を書いた。
- CONF-01: 版パッケージのケースを除くケースは、入力のYAMLがschemaに合わないとき、そのときに限り、索引に`rejectedBy: schema`の印を持つとした（印を持てるのは負例だけ）。適合ケースの索引のschemaに`rejectedBy`を加えた。印は資料の検査のためのものであり、ケースを満たすかの判定を変えない。
- 履歴マニフェスト・字体注記・登録台帳・再構築報告の負例のうち14件（hist-005・006・010・012・013・020・021・022・026、glyph-005、reg-005・006・007、rebuild-002）に印を付けた。
- `verify.py`: 印のある負例の入力にschemaに合わないYAMLがあること、印のない負例の入力のYAMLがすべてschemaに合うことを検査する。

## 要求の名宛人と確かめ方、適合の主張の範囲（2026-11-12、草案）

[law-of-japan/loj-spec#31](https://github.com/law-of-japan/loj-spec/issues/31)の結論による変更である。草案の版への変更であり、版番号は上げない。適合ケースの期待結果は変わらない。

- CONF-02: 各レベル（区分）の合格は、そのレベルに属する規則を機械で検査した結果だけを示し、原典照合とレビューで確かめる要求を含まないとした。合格をそれらを満たしたことの主張に使うことを禁じた。実装の適合の宣言の条件は本仕様では定めないとした。
- VAL-07: 機械で検査しない要求（原典照合、入力者の作業の手順、実装の挙動）と、具体化する規則のない要件は、診断として報告されないとした。
- 規範仕様の入口: 要件IDを持たない規則（要件IDの付け方、版の状態、タグ）は仕様の資料の管理の規則であり、レビューと公開の手順で確かめるとした。公開した版の意味を変えない規則の正をCORE-04とし、表の文を要約に直した。
- 要件との対応表に、要件ごとの名宛人（データ、入力者、実装、仕様の資料）と確かめ方（機械検査、原典照合、レビュー、適合ケース、実装の試験）の一覧を加えた。DDR-016に理由を書いた。用語集に名宛人と確かめ方を加えた。`verify.py`が、対応表に草案の版のすべての要件IDがあり、ほかのIDがないことを検査する。
- 版パッケージの検査の章の要求の語を既存の要件に移すこと（結論の3）は、#30の変更（規則の正と要約の書き分け。[law-of-japan/loj-spec#60](https://github.com/law-of-japan/loj-spec/pull/60)）で行った。

## 規則の正と要約の書き分け（2026-11-12、草案）

[law-of-japan/loj-spec#30](https://github.com/law-of-japan/loj-spec/issues/30)の結論と、[law-of-japan/loj-spec#31](https://github.com/law-of-japan/loj-spec/issues/31)の結論（3）による変更である。草案の版への変更であり、版番号は上げない。規則の正を一つにする整理であり、適合ケースの期待結果は変わらない。

- 規範仕様の入口: 一つの規則の要求の語は一つの要件（規則の正）にだけ書き、ほかの文は正へのリンクを付けた要約であるとした。DDR-022に理由と正の選び方を書き、CONTRIBUTINGとAGENTS.mdに書き方の規則を加えた。
- 既存の重複を整理した。正に要求の語を残し、ほかを要約に直した: 官報正誤と記録訂正でRevisionを作らない（正はCHG-01。REV-04）、ノードIDは条の同一性を主張しない（正はID-02。TYPE-06、FIXREF-07）、改正法の附則を版パッケージに写さない（正はBASIC-03。HIST-03）、効力の終了を登録台帳の`status`で表さない（正はHIST-12。REG-02）、字体の照合（正はGLYPH-10。REBR-03）、文字情報の保持を確かめていない資料を原典どおりと主張しない（正はREBR-03。REB-04）、踊り字（正はCHAR-02。GLYPH-08）、処理不能（正はVAL-04。CORE-05）、成分の字種の混在（正はNUM-01。DISP-01）、Revisionを削除しない（正はHIST-10。CHG-03）、分割したRecordを一つへ転送しない（正はXREF-01。RID-05）、派生処理の結果を書き戻さない（正はCHAR-05。REBR-05）。
- VAL-04: 処理不能を未完了とし、不合格にしないことを、要求の語で書いた。BASIC-03: 改正法の附則を版パッケージに写すことの禁止を、要求の語で書いた（HIST-03から移した）。
- 版パッケージの検査の章（`spec/v1alpha2/10-validation.md`）から要求の語を外した。L0・L1で文字の存在を違反にしない規則を、BASIC-02に移した。
- `verify.py`: 要件の中で要求の語と別の要件IDを同じ文に含む箇所を、警告として挙げる（失敗にしない）。unittestを加えた。

## 取り違えやすいフィールドの改名と命名の規則（2026-11-12、草案）

[law-of-japan/loj-spec#29](https://github.com/law-of-japan/loj-spec/issues/29)の結論による変更である。草案の版への変更であり、版番号は上げない。旧名のフィールドは、閉じたschemaにより拒否される。依存する実装（`loj-validator`）は、改名への追随が要る。

- HIST-08: Revisionの`text.glyphs`（`verified`・`unverified`）を`text.glyphCheck`に改めた。字体注記のファイル（`glyphs.yaml`）、番号主張の`glyphs`（注記の配列）と名前が重なっていたためである。GLYPH-10、REB-05、REBR-03、CHG-02の表を合わせた。
- REBR-03: 再構築報告の`sourceChecks[].glyphs`を`glyphPreservation`に改め、Source（TYPE-02）の`glyphPreservation`と名前と値をそろえた。
- MAN-01: `law.yaml`の`sources`（出典のURIの文字列の配列）を`sourceUris`に改めた。ほかのファイルの`sources`はSourceの一覧で、型が違うためである。
- REG-02: Recordの`text`（本文の取得状況`state`）を`collection`に改めた。Revisionの`text`（本文の状態）と意味が違うためである。
- DDR-022に、`state`と`status`の使い分けの規則を加えた。Revisionの`text.status`は例外として名前を残した。`pending`・`evidence`・`basis`・`label`等の、出てくる型で意味が一つに決まる名前は改めず、用語集の区別で足りるとした。
- 適合ケースの入力を新しい名前に改めた。変更・参照のケースの`git bundle`を作り直したため、commitのハッシュが変わった（期待結果と索引、hist-019の固定参照のcommitを合わせた）。ケースの成否は変わらない。
- 用語集、移行の手引き、DDR-015・018・020・021を更新した。

## 実在の法令での試行（2026-11-12）

[law-of-japan/loj-spec#27](https://github.com/law-of-japan/loj-spec/issues/27)の結論（3）による試行の記録である。規範は変えていない。

- [試行の記録](docs/trial-real-laws.md)（参考）を加えた。行政手続法、所得税法施行令、印紙税法、祝日法を、e-Govの法令データから版パッケージの下書きにし、本版で書けない箇所を数えた。合否は検査器ではなく、仕様を読んだ判断である。
- 制限に、項の見出しと空のセルを書く方法がないことを書いた。DDR-012に試行の結果を書いた。

## 目次、細分の表示、条の見出しの括弧（2026-11-12、草案）

[law-of-japan/loj-spec#27](https://github.com/law-of-japan/loj-spec/issues/27)の結論による変更である。草案の版への変更であり、版番号は上げない。

- TOC-01（新設）: 目次を`toc`のマーカーと`Toc`ノードで、不透明な本文として型付けした。位置は本則のscopeの最初のファイルの、制定文の後、前文と最初の構造の見出しの前とする。本文の見出しとの一致は検査しない。BASIC-03の未対応から目次を除いた。DIR-01・DIR-02・DISP-01・MD-03・AST-01・SRC-01・ID-01・PRE-01、AST Schema、マーカーの文法を合わせた。
- DISP-01: 細分の表示番号に、いろは（47字の列の順で正規化）と、全角の括弧で囲んだASCII・全角の十進を加えた。同じ親の細分の表示番号は同じ字種とした。いろは・括弧付きの十進の枝番号と、ローマ数字等は未対応のままとした。
- HEAD-01: 条の見出しに括弧書きを許した。見出しを囲む括弧は、番号の直後の`（`と入れ子で対応する`）`で、ラベルの最後の字とする。見出しの文法の`caption`を入れ子の形にした。
- BASIC-03: 未対応の構造を申告した版について、BASIC-03を除くL1の規則の診断を、参考の集計として報告してよいとした。L1の結果は不合格のままで、適合の主張に使わない。
- 別表の内部構造は本版で扱わず、制限に見送りを書いた。
- `verify.py`が、目次、いろは・括弧付きの十進の表示、条の見出しの括弧の対応を、正例の監査で扱うようにした。
- 適合ケースpkg-129〜143を加えた。既存のケースは変わらない。
- DDR-003・012、制限、用語集、e-Gov法令標準XMLとの対応、実装ガイド、移行の手引き、要件との対応表を更新した。

## 撤回した関係を根拠とする効力の終了（2026-11-12、草案）

[law-of-japan/loj-spec#46](https://github.com/law-of-japan/loj-spec/issues/46)の修正である。草案の版への変更であり、版番号は上げない。

- HIST-12: `repealed`・`totallyRevised`の`relation`は`status: active`の関係とした。終了の時点を、撤回していない内訳から得るとした。すべての内訳を撤回した関係を根拠にすることを禁じた。関係を撤回するときは、同じ`revisionFix`で`termination`の項目を削るか置き換えるとした。
- 適合ケースhist-034（撤回した関係）、hist-035（内訳をすべて撤回した関係）、hist-036（内訳の一部を撤回した関係）を加えた。
- common-020（XREF-02の負例）の旧Recordから、撤回した関係を根拠とする`termination`の項目を削った（入力だけの変更。期待結果は変わらない）。
- DDR-017、要件との対応表を更新した。

## 適合ケースの結果の比べ方（2026-11-12、草案）

[law-of-japan/loj-spec#45](https://github.com/law-of-japan/loj-spec/issues/45)の修正である。草案の版への変更であり、版番号は上げない。

- CONF-01: 期待結果の`results`を、診断・参照と同じく比べるとした（挙げた結果があり、値が一致する。挙げていない結果が加わってよい）。L3・L4、変更、登録台帳、再構築報告のケースは、ケースの検査（区分）の結果を一つだけ挙げるとした。成功するケースの期待結果に、不合格の結果と`error`の診断を含めないことを明文化した（`verify.py`は従来から検査していた）。ケースの成否を、ケースの検査（区分）の結果と、それに属する規則の診断で決めるとした。成功するケースが違反のないことを表し、合格とは限らないことを書いた。
- 実装ガイドの、成功するケースの確かめ方をCONF-01に揃えた。
- `verify.py`で、期待結果がケースの検査（区分）の結果を一つだけ挙げていることを検査する。既存の期待結果は変わらない。
- DDR-016を更新した。

## 表の行のkeyの同一性と、版をまたぐ検査（2026-11-12、草案）

[law-of-japan/loj-spec#23](https://github.com/law-of-japan/loj-spec/issues/23)の修正である。草案の版への変更であり、版番号は上げない。

- TABLE-02: 行の`key`が、同じ表の中で版をまたぐ同一性を入力者が主張するものであることと、条・項との違いを書いた。`key`の付け方の誤りを記録訂正で直してよいとした。各文を検査するレベル（L1、L3の履歴構造、機械では検査しない）を書いた。
- HIST-13（新設）: `basedOn`の連なりで、削った行の`key`の再使用を検査する（L3の履歴構造）。
- ID-02: 一つ目の要件をL1で満たす理由を書いた。行の`key`の安定性はTABLE-02を引き、表の番号の変更で行のIDが変わることを書いた。版パッケージの検査の章に、TABLE-02の検査の分け方を書いた。
- 適合ケースhist-031（削った`key`を使わずに行を加える）、hist-032（削った`key`の再使用）、hist-033（本文が一部しかない版を飛ばす）を加えた。
- DDR-012、用語集、要件との対応表を更新した。

## 字体注記の記録先と、互換漢字の範囲（2026-11-12、草案）

[law-of-japan/loj-spec#21](https://github.com/law-of-japan/loj-spec/issues/21)の修正である。草案の版への変更であり、版番号は上げない。

- HIST-08: Revisionの`text`に、任意の`variances`（原典資料の間の文言の食い違い）と`correctionsSurveyed`（官報正誤を確かめたか）を加えた。確認の状況を`sources`の`locator`に書くことを禁じた。GLYPH-07とREB-05の記録先を、これらに改めた。
- GLYPH-04・05: `law.number`の字体は注記しないとした。字体注記に`ivd`を加え、異体字セレクタを含む注記で必須とした。`variance`で`candidates`を必須とし、本文に置いた字と置かなかった字を書くとした（草案の意味の変更。本リポジトリのケースに`variance`の注記はない）。
- TYPE-02: Sourceに任意の`glyphPreservation`を加えた。GLYPH-10: `text.glyphs: verified`のRevisionは、`glyphPreservation: preserved`のSourceを指すとした。`glyphPreservation`を持たないSourceだけを指す`verified`のデータは、L3（根拠）で不合格になる（本リポジトリの正例には該当がない）。REBR-03の`sourceChecks`を確認の記録とした。
- GLYPH-06・GLYPH-11・VAL-08: 互換漢字の範囲を、正規分解を持つ字に限った（12字を除く）。Unicodeの版を15.1に固定した。
- 共通の型、履歴マニフェスト、字体注記のschemaを更新した。
- 正例hist-001の資料に`glyphPreservation`を加え、確認の状況を`locator`から`correctionsSurveyed`に移した（hist-001を写したケースも同じ行が変わる。期待結果は変わらない）。適合ケースglyph-010（注記のないU+FA11）とglyph-011（字体を保持する資料を指さない`verified`）を加えた。
- DDR-021、用語集、要件との対応表を更新した。

## 変更の種類の範囲、登録台帳の変更、正本ブランチの統合の方法（2026-11-12、草案）

[law-of-japan/loj-spec#18](https://github.com/law-of-japan/loj-spec/issues/18)と[law-of-japan/loj-spec#33](https://github.com/law-of-japan/loj-spec/issues/33)の修正である。草案の版への変更であり、版番号は上げない。

- CHG-02: `correction`・`officialCorrection`・`restoration`・`revisionAdd`の変更してよい範囲に、従属して更新するファイル（字体注記、Scopeの`nodes`、`text.sources`・`text.glyphs`、根拠、再構築報告の対応等）を加えた。従属する更新は別の種類として分けない。
- CHG-01・CHG-02: 登録台帳の変更を`metadata`に含め、検査にRID-05（IDの再利用の禁止）を適用した。`migration`は、ASTの対応表を提供する版の組に限るとし、v1alpha1からv1alpha2への移行で宣言することを禁じた。
- CHG-03: 正本ブランチへの統合をsquash・rebaseに限り、mergeのcommitを禁じた。法令リポジトリの最初のcommitを`revisionAdd`とした。revertを意味の上の取り消しと定め、取り消す変更と同じ種類とした。`revisionAdd`の取り消しは`revisionFix`（撤回）とし、Revisionを削除しない。変更検査は各commitをその親と比べるとした。従属して更新できるのは宣言した版の部分に限るとした。
- FIXREF-04: 正本ブランチのオブジェクト形式の変更を禁じた。作業ブランチのcommitが統合後に到達できないことを書いた。
- 適合ケースcommon-024（記録訂正で同じ版の本文の出典を併せて更新する）を加えた。既存の`git bundle`は変えていない。
- DDR-015・019、制限（commitの日時、複数のリポジトリにまたがる変更、オブジェクト形式）、要件との対応表を更新した。

## L4の関係の整合と不存在確認済み、他のRecordへの固定参照（2026-11-12、草案）

[law-of-japan/loj-spec#16](https://github.com/law-of-japan/loj-spec/issues/16)の修正である。草案の版への変更であり、版番号は上げない。

- XREF-02: 比べる記録のなかった「成立根拠が参照する関係と登録台帳・起点の記録」の比較を、全部改正後のRecordの`totallyRevises`が指す関係の対応（存在、種類、状態、起点）に改めた。対象範囲の比較を削った。VAL-06の表の説明を合わせた。
- XREF-01: 不存在確認済みのRecordを登録台帳の`status: withdrawn`とし、確定した関係を`status: active`かつ`verification.state: confirmed`の関係と定めた。登録台帳にないIDは未取得とした。REG-02に`withdrawn`の意味を書いた。
- FIXREF-06・VAL-07: 他のRecordへの参照の解決を、L4ではなく参照の解決の検査（適合レベルの外）で扱うとした。`sameAs`はXREF-03のままとした。
- 適合ケースcommon-017（全部改正の対応）、common-018（存在しない関係を指す`totallyRevises`）、common-019（確定した関係の起点が`withdrawn`のRecord）、common-020〜022（撤回した関係、全部改正でない関係、起点が別のRecordの関係を指す`totallyRevises`）、common-023（未確認の関係の起点が`withdrawn`のRecord。違反にしない）を加えた。
- DDR-016、用語集、要件との対応表を更新した。

## 検査の結果の決め方と、L1が不合格の版のL3根拠（2026-11-12、草案）

[law-of-japan/loj-spec#15](https://github.com/law-of-japan/loj-spec/issues/15)と[law-of-japan/loj-spec#24](https://github.com/law-of-japan/loj-spec/issues/24)の修正である。草案の版への変更であり、版番号は上げない。

- VAL-04: 区分の結果の決め方の表を置いた（違反→不合格、判定不能→未完了、警告・保留だけ→合格）。警告しか出さない検査（HIST-06の順序）の判定不能は数えない。知らないschemaVersion（知っている種類の知らない版を含む）を処理不能として未完了とし、理由をschemaVersionの規則の診断で示すと定めた。BASIC-01・HIST-01・GLYPH-01・REG-01・REBR-01から引いた。
- HIST-06: 順序の比較を、両方が確定日の場合とした。収録開始の起点の、確定日でない施行時点とは比べないとした。
- CONF-01と版パッケージの検査の章: 負例では、期待結果に挙げたすべての規則の診断を含める、に揃えた。期待結果には必ず出るべき規則だけを挙げる。
- VAL-05: 区分の結果をRecordにつき一つとした。VAL-06: 未取得を判定不能として表で扱うとした。
- VAL-07: MD系列をL1とし、L0の「CommonMarkの構文解析」を削った。診断のschemaVersionを規則を定める版のもの（共通の要件は`common/<版>`）とし、共通の型の規則の違反を、その型を使うファイルの検査で報告すると定めた。報告のschemaで`target`（`repository`、`commit`）を必須にした（VAL-03）。
- TYPE-07: L1が不合格の版の`nodes`は判定不能とした。GLYPH-11も判定不能として表で未完了にする形に揃えた。
- pkg-058・124の期待結果に、L0の`incomplete`を加えた。適合ケースhist-029（L1が不合格の版のScopeのノード）とhist-030（版に存在しないScopeのノード）を加えた。
- DDR-016、用語集、制限、要件との対応表を更新した。

## 法令番号・公布日の表示用の値と、公布の時点・遡及の根拠（2026-11-12、草案）

[law-of-japan/loj-spec#13](https://github.com/law-of-japan/loj-spec/issues/13)と[law-of-japan/loj-spec#19](https://github.com/law-of-japan/loj-spec/issues/19)の修正である。草案の版への変更であり、版番号は上げない。

- CORE-02に、版パッケージの`law.number`・`law.promulgatedAt`を表示用の値とする例外を書いた。根拠・順序・同定に使わない。正は、登録台帳の採用中の番号主張と、関係の`promulgated`とした。
- MAN-01: `number`と`promulgatedAt`の`null`を「表示する値を持たない」とし、判読できない字を〓とした。REG-03に、採用中の番号主張が法令番号の正であることを書いた。
- HIST-03: 関係に任意の`promulgated`（公布の時点）、内訳に任意の`retroactive`（遡及の根拠）を加えた。HIST-05は、改正法の公布の時点を関係から得るとした。HIST-06の順序の警告の根拠を、これらのフィールドで定めた。
- L4に区分「表示の整合」（`displayConsistency`）とXREF-05（`law.number`と採用中の番号主張。食い違いは警告）を加えた。XREF-06（同じ起点の関係の公布の時点。食い違いは違反）を「時点の整合」に加えた。
- 履歴マニフェストのschema、適合ケースの索引・期待結果・報告のschemaの区分、Manifestのschemaの説明を更新した。
- 正例hist-001・hist-016の関係に`promulgated`を加えた（hist-001を写した負例も同じ行が増える）。適合ケースhist-027（遡及の根拠のない公布より前の施行の警告）、hist-028（遡及の根拠あり）、common-013・014（表示の整合の合格と警告）、common-015・016（公布の時点の一致と食い違い）を加えた。
- DDR-012・016・017と用語集を更新した。

## 版パッケージの表示番号・マーカーの空白・セルの結合・附則のtitle（2026-11-11、草案）

[law-of-japan/loj-spec#25](https://github.com/law-of-japan/loj-spec/issues/25)の修正である。草案の版への変更であり、版番号は上げない。

- DISP-01: 表示番号の字種を種類ごとの表にした。番号のない第1項が数字で始まる場合は、未対応として`unsupportedFeatures`に申告すると定めた。
- NUM-01: 一つの番号のすべての成分を同じ字種とした（成分の中の幅の混在と、成分の間の字種の混在を禁止）。
- DIR-01とEBNF: マーカーの空白を、どの位置もちょうど1個とした。属性のない`cell`のマーカーが2個の空白を受け付けないようにした。
- 意味ASTのschema: Cellの`rowspan`・`colspan`の最小を2とした（TABLE-03に合わせた）。
- MAN-01: `supplements[].title`を、検査しない表示用の名前と定めた。
- 負例pkg-125〜128（属性の間の二つの空白、属性のないセルのマーカーの二つの空白、号の全角の表示番号、条の番号の字種の混在）を加えた。DDR-012に追記した。

## 旧データの値の記録（2026-11-11、草案）

[law-of-japan/loj-spec#22](https://github.com/law-of-japan/loj-spec/issues/22)の修正である。草案の版への変更であり、版番号は上げない。

- REB-06の「旧データの値をやむを得ず記録する場合」を削り、原典で確かめられない値は確かめていないことを記録し、旧データの値は確認状態の理由にだけ手がかりとして書くと改めた。値の欄と根拠に旧データの値を置くことを禁じた。
- 原典で確かめられない旧`number`（`null`を含む）を、番号主張の`state: unknown`・`verification.state: unverified`で記録すると定めた。旧`null`を`nonexistent`に読み替えることの禁止は残した。
- 移行の手順（参考）とDDR-020を合わせた。`law.yaml`の`number: null`の意味は#13で扱う。

## 履歴マニフェストの本文のパスと成立根拠（2026-11-11、草案）

[law-of-japan/loj-spec#20](https://github.com/law-of-japan/loj-spec/issues/20)の修正である。草案の版への変更であり、版番号は上げない。

- HIST-08: `text.package`と`text.glyphNotes`は、書く場合は自身のrevision_idの既定のパス（`versions/<revision_id>/law.yaml`、`versions/<revision_id>/glyphs.yaml`）とした。ディレクトリとの一対一を、`complete`・`partial`のRevisionに限った。GLYPH-01に字体注記のファイル名`glyphs.yaml`を書いた。
- HIST-05: `basis`を項目一つの配列とし、起点は`basis`を持たないとした。同じ関係・同じ施行時点の重複を、有効なRevisionの確定日どうしで比べると定めた。有効なRevisionの`basis`が、撤回した関係・内訳を参照することを禁じた。
- HIST-04: 有効なRevisionの`basedOn`が、撤回・統合・分割したRevisionを参照することを禁じ、付け替え先を定めた。
- FIXREF-03: `path`の照合先に、`text.package`を省略したときの既定のパスを書いた。
- 履歴マニフェストのschemaで、パスの形、`basis`の項目の数、起点の`basis`の禁止を検査するようにした。
- 負例hist-023〜026（既定と違うパス、撤回したRevisionを基礎状態とする版、撤回した関係を成立根拠とする版、成立根拠を持つ起点）を加えた。DDR-017に追記した。

## 固定参照の構造化形式（2026-11-11、草案）

[law-of-japan/loj-spec#17](https://github.com/law-of-japan/loj-spec/issues/17)の修正である。草案の版への変更であり、版番号は上げない。

- 共通の型のschemaに、RevisionRef、FixedRef、commitHashを定義した。`sameAs`はRevisionRefとした（形は変わらない）。
- Sourceの`fixed`を、FixedRefのmapping、またはLoJの外の資料を固定する記述の文字列とした（TYPE-02）。`loj:`で始まる文字列を拒否する。
- FIXREF-02に、Record参照の文字列表記`loj:<space>/<record>`を加えた。変換で落とさないものを参照の同一性のフィールドに限り、省略した`space`の補い方を定めた。
- 期待結果の参照の`target`を文字列表記で書くと定め（CONF-01）、期待結果のschemaに書式を加えた。common-001・003の`target`を`loj:loj/…`に書き直した。
- FIXREF-04で、commitのハッシュを小文字の16進数に限った（大文字を含むものは不合格）。
- 適合ケースhist-019（固定参照と外部の資料の固定、架空）と、負例hist-020〜022（短縮したcommit: FIXREF-04、`revision`のない固定参照: FIXREF-03、LoJの中の資料の文字列での固定: TYPE-02）を加えた。
- DDR-019、用語集、制限、要件との対応表を更新した。

## 確定日の定義（2026-11-11、草案）

[law-of-japan/loj-spec#14](https://github.com/law-of-japan/loj-spec/issues/14)の修正である。草案の版への変更であり、版番号は上げない。

- TIME-03に、確定日の定義（精度が日の`date`、または`base`が確定日である`derived`）を置いた。`base`が確定日なら`value`を必須とし、確定日でないなら`value`を禁じた。`base`が`date`でない場合を一律に禁じていた文を、`base`が確定日でない`derived`を順序の比較に使うことの禁止に改めた。
- TIME-02から確定日の定義を引き、TIME-01の`derived`の説明を、確定日を前提としない文に改めた。
- 共通の型のschemaで、`derived`の`value`を`YYYY-MM-DD`に限った。
- 適合ケースhist-016（`derived`を基準とする`derived`、架空）とhist-017（精度が月の`date`を基準として`value`を書いた負例）、hist-018（確定日の基準から計算した`value`の書き漏らし）を加えた。まだないケースを`docs/coverage.md`に書いた。
- DDR-014に「確定日の定義」を加えた。用語集の「確定日」を改めた。

## 互換漢字の例の訂正（2026-11-11、草案）

[law-of-japan/loj-spec#12](https://github.com/law-of-japan/loj-spec/issues/12)の訂正である。規範の意味は変えていない。

- CHAR-01、CHAR-02、GLYPH-06の2で「神 U+FA19」と書いた箇所の字が、統合漢字（U+795E）に変わっていた。U+FA19に直した。
- `scripts/verify.py`に、「字（U+XXXX）」「字 U+XXXX」の形で字とコードポイントを並べた箇所について、字のコードポイントが表記と一致することの検査を加えた。対象は、ルートの文書、`spec/`、`docs/`（`docs/archive/`を除く）である。範囲の表記と、語の末尾の字（「空白（U+3000）」の「白」）は対象にしない。
- `docs/archive/`の統合案にも同じ現象が残っているが、内容を変えない文書なので直していない。

## 版の状態と公開（2026-11-11、草案）

[law-of-japan/loj-spec#28](https://github.com/law-of-japan/loj-spec/issues/28)の結論に基づく。

- 版の状態（草案・公開・凍結）を、規範仕様の入口（`spec/README.md`）に定めた。「規範とするもの」の表に「状態」の列を加え、この表と「凍結した版」の表を状態の正とした。
- 公開を、表の状態を「公開」とした変更が`main`に入った時点と定めた。公開したcommitには、schemaVersionと同じ名前のタグを打つ（共通の型は`common/<版>`）。
- 意味を変える修正を、いずれかの入力について、適合の結果・診断の規則・ASTのいずれかが変わる修正と定めた。schemaの`description`と`$comment`、参考の付録、`docs/`、`examples/`の変更は、これらを変えない限り、意味を変えない。
- `spec/`の下でMarkdownを置くディレクトリを、規範仕様の入口の二つの表のディレクトリだけとした。
- 組1の6つ（`loj/v1alpha2`、4種類と共通の型の`v1alpha1`）を草案とした。草案は、版番号を上げずに意味を変えてよい。
- CORE-04から、版の状態の定義を引いた。
- DDR-023を加え、DDR-010から参照した。用語集に「版の状態」「草案の版」「公開した版」「意味を変える」を加えた。
- CONTRIBUTINGに、状態ごとの変えてよい範囲と、公開の手順を加えた。AGENTS.mdを合わせた。
- `scripts/verify.py`に、状態の表の検査（状態の値、`spec/`のディレクトリとの一致）を加えた。
- この変更履歴の見出しの「未公開」を、草案の版への変更の項目では「草案」に改め、版と関係のない項目からは外した。

## エージェント向けの手引き（2026-11-10）

- AIエージェント向けの手引き[AGENTS.md](AGENTS.md)（規範ではない）を加えた。構成、検査、変えてはならないもの、適合ケースの扱いをまとめ、規則の正はCONTRIBUTINGと規範仕様の入口に置いた。CONTRIBUTINGからリンクした。
- `scripts/verify.py`のリンクと要件IDの見出しの検査の対象に、AGENTS.mdを加えた。

## 用語集（2026-11-09）

- 本仕様に固有の用語を、定める要件へのリンクとともに一覧にした[用語集](docs/glossary.md)（参考）を加えた。取り違えやすい用語の区別も載せた。READMEと規範仕様の入口からリンクし、CONTRIBUTINGに更新の規則を加えた。

## 文書の整理（2026-11-09）

- 役目を終えた文書（統合案、v1alpha1の作成時の報告・調査・検査の記録）を`docs/archive/`に移し、冒頭に状態を書いた。統合案の要件IDの見出しには「案」を付けた。内容は変えていない。
- `scripts/verify.py`に、`spec/`から`docs/archive/`へのリンク、`docs/archive/`の文書の状態の行、`spec/`の外の要件IDの見出しの検査を加えた。

## 次期仕様 — loj/v1alpha2と新しい4種類（2026-11-09、草案）

[統合案](docs/archive/next-spec-integration.md)の決定に基づく。

- 規範仕様の入口（`spec/README.md`）を加えた。要件IDの付け方、組み合わせて使える版の対応表、凍結した版を定める。
- 種類にまたがる要件を`spec/common/v1alpha1`に置いた（構成、文字、適合レベル、共通の型、時点値、変更の種類、固定参照、派生ビュー、Record間の検査）。
- 版パッケージ`loj/v1alpha2`を加えた。無番号の項、項・号・細分の本文の中の表、前文と制定文を型付けし、診断に`schemaVersion`と`class`を加えた。
- 履歴マニフェスト（`loj-history/v1alpha1`）、字体注記（`loj-glyphs/v1alpha1`）、登録台帳（`loj-registry/v1alpha1`）、再構築報告（`loj-rebuild/v1alpha1`）を加えた。
- 各種類のJSON Schema、適合ケースの索引・期待結果・検査の報告のschema（`schemas/common/v1alpha1`）、v1alpha2の文法を加えた。
- DDR-012〜022を加え、DDR-003〜006・009〜011に次期仕様での扱いを追記した。
- 適合ケースを種類ごとの索引に分けた（版パッケージ124件、共通12件、履歴15件、字体注記9件、登録台帳8件、再構築4件）。L1負例とL3・L4等のケースの結果は、検査器で未確認である。
- `loj/v1alpha1`を凍結した。v1alpha1の適合データを`conformance/v1alpha1`に移した（内容は不変）。
- 移行の文書を、旧本文の変換から、原典による再構築の手順に書き直した。README、実装ガイド、制限、XML対応、検証記録、CONTRIBUTINGを次期仕様に合わせた。

## loj/v1alpha1 — 文字保存規則（2026-11-07）

CHAR-01を追加し、原典に対応するコードポイント列、正規化禁止、旧字体・異体字と異体字セレクタの保持、派生処理の分離を規定。VAL-01で機械検査と原典照合を区別し、DDR-011と既存データの移行上の制約を記録。Schema・EBNFは不変。文字保存の正式L1正例T106を追加。

## loj/v1alpha1 — 独立した適合レベル（2026-11-07）

VAL-01にL0〜L4の正確な定義表を明記。各レベルの判定は独立し、数字の大きいレベルの合格で
小さいレベルの合格を保証しない。CONF-02の累積適合要件を撤回し、指定レベルの正式ケースで検証する。
Schema・文法・固定ケースは不変。L0正例の期待値契約はIssue #1で扱い、今回は変更しない。

## loj/v1alpha1 — MAN-03明確化（2026-11-06、Issue #2 B案）

附属資料後続ファイルの見出し不要・非空条件、非最終ファイルのフェンス/HTML明示終端、
最終ファイルEOF許容、L0/L1の適用範囲と診断位置を明確化。DDR-007と見出し文法の注記を更新。
AST/Manifest Schemaは不変。旧74正式ケースを保持し、T076〜T105の30正式L1ケースを追加。
正式合計104（L0 11、L1 93）、参考L2 1。旧固定commitの意味は書き換えず、新commitで追跡する。

## loj/v1alpha1 — 2026-11-06

最初の規範仕様、Manifest/AST/ケース/期待結果Schema、コメントEBNF、固定適合データ、架空法令を追加。
HTMLコメント方式を採用。見出しの語による階層、scope基準の条ID、明示附則キーを確定。
L0/L1を正式対象とし、L2は参考設計に限定。CIは資料検査として提供。
調査、DDR、移行・実装ガイド及び検証の限界を記録。
