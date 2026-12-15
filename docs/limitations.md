# 制限と検証の境界

## 正式な範囲

[組み合わせて使える版](../spec/README.md#組み合わせて使える版)の組1〜7は、すべて公開した版からなる（組1は2026-11-26、組2〜6は2026-12-03に公開。組7はこれらの版の組み合わせ）。組8〜10・12は欠番である。組1・2・4・7を除く組に付ける再構築報告v1alpha2は草案である。組13は履歴v1alpha2、[字体注記v1alpha3](../spec/loj-glyphs/v1alpha3/01-glyphs.md)と照合記録v1alpha1を使う。組11・13は版パッケージv1alpha4と共通の型v1alpha3の草案を使う。版の状態は[版の状態](../spec/README.md#版の状態)による。

| 組 | 版パッケージと共通の型 | 字体注記 | 登録台帳 | 再構築報告 |
|---|---|---|---|---|
| 1 | v1alpha2・common/v1alpha1 | v1alpha1 | v1alpha1 | v1alpha1 |
| 2 | v1alpha2・common/v1alpha1 | v1alpha1 | v1alpha2 | v1alpha1 |
| 3 | v1alpha3・common/v1alpha2 | v1alpha1 | v1alpha1 | なし |
| 4 | v1alpha2・common/v1alpha1 | v1alpha2 | v1alpha1 | v1alpha1 |
| 5 | v1alpha3・common/v1alpha2 | v1alpha2 | v1alpha1 | なし |
| 6 | v1alpha3・common/v1alpha2 | v1alpha2 | v1alpha2 | なし |
| 7 | v1alpha2・common/v1alpha1 | v1alpha2 | v1alpha2 | v1alpha1 |
| 8（草案） | v1alpha3・common/v1alpha2 | v1alpha1 | v1alpha1 | v1alpha2 |
| 9（草案） | v1alpha3・common/v1alpha2 | v1alpha2 | v1alpha1 | v1alpha2 |
| 10（草案） | v1alpha3・common/v1alpha2 | v1alpha2 | v1alpha2 | v1alpha2 |
| 11（草案） | v1alpha4・common/v1alpha3 | v1alpha2 | v1alpha2 | なし |
| 12（草案） | v1alpha4・common/v1alpha3 | v1alpha2 | v1alpha2 | v1alpha2 |
| 13（草案） | v1alpha4・common/v1alpha3 | v1alpha3 | v1alpha2 | なし |

履歴はすべて`loj-history/v1alpha1`である。

- 版パッケージ（`loj/v1alpha2`）のL0・L1: 編〜目、条、項、号、細分1〜10、枝番号、削除条、本則、keyを持つ附則、不透明な附属資料、無番号の項、項・号・細分の本文の中の表、前文と制定文、不透明な目次（[BASIC-03](../spec/v1alpha2/01-overview.md)）。
- 組3・5・6・11・13では、L0・L1に加えて同じ版の本文に付けた印のL2を定める。ファイルをまたぐ参照、削除条と範囲の両端を扱い、印がなければ対象なしである（[REF-02〜07](../spec/v1alpha3/08-references.md)）。L1では号の順位表示、本文と別表の見出しの行、附属資料単位での表の構造を扱う（[DISP-01](../spec/v1alpha3/05-directives.md)、[TABLE-01〜04](../spec/v1alpha3/09-structures.md)）。
- 組4〜7・11・13の字体注記は、布告等の配布本との照合とK0単独出典の互換漢字の選択を扱う（[loj-glyphs/v1alpha2](../spec/loj-glyphs/v1alpha2/01-glyphs.md)）。組2・6・7・11・13では法令略称と通称を出典付きで登録できる（[REG-06](../spec/loj-registry/v1alpha2/01-registry.md)）。
- L3の履歴構造と根拠、L4の関係の解決・関係の整合・時点の整合・表示の整合（表示の食い違いは警告だけ。[VAL-05・VAL-06](../spec/common/v1alpha1/03-validation.md)）。
- 登録台帳・対応する組での再構築報告・変更の種類・固定参照の検査。これらは適合レベルとは別に報告する。

日本法令全体の表現を保証するものではない。

## 未対応・予約

| 対象 | 状態 |
|---|---|
| L2（法令内の参照とファイル間参照） | 組3・5・6（`loj/v1alpha3`と`common/v1alpha2`）と組11・13で定めた（REF-02〜REF-07）。組1・2・4・7（`loj/v1alpha2`と`common/v1alpha1`）では予約で、合格を宣言できない |
| L2の網羅性と、表示語句と参照先の対応 | 検査しない（REF-07）。印を付けるかは任意で、L2の合格は印を付けた参照がすべて解決したことだけを示す。本文の参照に印を付け漏らしていないか、「第二十五條」の語句を第二十五条に結んでいるかは、レビューで確かめる |
| 他法令・同じ法令の別の版・改正規定の中の参照（L2の印） | 印で表さない（REF-03、REF-04）。組11・13では他法令と明記した自法令の別の版を条項参照で指せる。自法令を改める改正規定の中の参照も、印を置けない |
| 表のセルと法令全体を指す参照（L2の印） | 参照先にできない（REF-05）。セルのIDは行の中の位置で決まり、法令全体は同じ版パッケージの中で必ず解決するため |
| 布告等の配布本との照合 | loj-glyphs/v1alpha1では官報創刊前の公布本文を定めていない。v1alpha2では配布本との照合状態を版単位で記録する。照合した範囲と `glyphCheck` の値が合うかは機械で検査しない。一部だけを照合した場合の範囲は、各Evidenceの箇所と資料から読み取る。頒布による公布の正誤の扱いは定めていない（GLYPH-07） |
| L3の原典照合（SRCM-01） | [common/v1alpha3の草案](../spec/common/v1alpha3/03-validation.md#srcm-01-l3の原典照合)で定めた。組13ではノード単位で照合できる。翻字の独立性、画像との一致、注記の判断は人が確かめる。頁内の領域やノード内の頁の境目は記録しない。組11では照合記録を持てず、本文のある版は未完了である |
| L4の条項参照の解決（XREF-04） | [組11・13の草案](../spec/common/v1alpha3/10-cross-record.md)で定める。印は任意で、網羅性や語句との対応を保証しない。立法上の誤りで当初から存在しない条は印を付けずに記録できる。登録空間を指定する構文はない。以前の組では予約であり、v1alpha3は`lojxref:`をL1で拒む |
| 再構築報告を持つリポジトリ | 組1・2・4・7では再構築報告v1alpha1、ほかのすべての組では再構築報告v1alpha2で報告を保持できる（[再構築報告の版](../spec/README.md#再構築報告の版)）。組11への[移行](../spec/v1alpha4/06-semantic-model.md#旧版からのastの対応表)には全版の比較可能なASTが必要である。v1alpha2で予約スキームのリンクを持つ入力は先に直す。[調査した7件](design-decisions/039-migration.md)のうち民法はL1不合格で、移行の判定は未完了になる |
| 号の順位表示 | 「第」と漢数字一成分だけ。枝番号や算用数字との組合せを順位表示として受け付けない。通常の号との混在を許す（[DISP-01](../spec/v1alpha3/05-directives.md)） |
| 表の参照と字体注記 | 不透明な附属資料では内部の行を指せない。構造を記録してもセルはL2の参照先にならない。構造化に伴い注記のノードと位置を見直す（[DDR-036](design-decisions/036-appendix-tables.md)） |
| K0単独出典の判定 | 組4〜7・11・13ではUnicode 15.1の出典で判定する。K0とJ3の併存には適用しない。出典の更新だけで選択基準を変えない（[loj-glyphs/v1alpha2](../spec/loj-glyphs/v1alpha2/01-glyphs.md)） |
| 改正の指示の意味（操作の種類、改正の対象、改正後の本文） | 型付けしない（AMEND-03）。改正の指示は本文として保持し、改正の対象の解決と改正の実行は行わない。被改正法令との関係は、履歴マニフェストの関係（HIST-03）で別に記録する |
| AMEND-03で未対応とした改正規定（改正内容の中の改正規定、二つ以上の群からなる改正内容、改正前後の対照表による改正等）、ルビの意味型、図、表のセルの中の項・号・表、入れ子の表 | 版パッケージで未対応。`unsupportedFeatures`に記録し、L1は不合格。その版を持つRecordは、字体注記とScopeの`nodes`を判定できず、L3（根拠）が未完了になる。L3（履歴構造）は影響を受けない（VAL-05、TYPE-07、GLYPH-11）。L1のほかの規則の診断は、参考の集計として報告できるが、適合の主張に使えない（BASIC-03） |
| 別表の内部構造（表の行・セル、見出しの行、結合） | v1alpha2では不透明な附属資料。v1alpha3では、附属資料ごとに全表の構造を記録するか、不透明なままにする。見出しの列は型付けしない。斜線の欄、罫線に囲まれた空欄、矩形でない表、セル内の項・号・表は構造を記録する場合に未対応（[DDR-036](design-decisions/036-appendix-tables.md)） |
| ローマ数字等、DISP-01の表にない細分の表示と、いろは・括弧付きの十進の細分の枝番号 | 未対応（DISP-01）。`unsupportedFeatures`に記録し、L1は不合格。記録がなければ、DISP-01の違反としてL1は不合格 |
| 号・細分と列記が同じ親に並ぶもの、入れ子の列記、段に分けた列記 | 未対応（LIST-02、[law-of-japan/loj-spec#142](https://github.com/law-of-japan/loj-spec/issues/142)）。`unsupportedFeatures`に記録し、L1は不合格。号・細分と列記の混在は、記録がなければLIST-02の違反としてL1は不合格。入れ子の列記は、記録がなくてもDIR-02の違反になる |
| 目次と本文の見出しの一致 | 検査しない（TOC-01）。目次は不透明な本文で、一致は原典照合で確かめる |
| 矩形でない表 | 未対応（TABLE-04、[law-of-japan/loj-spec#73](https://github.com/law-of-japan/loj-spec/issues/73)）。`unsupportedFeatures`に記録し、L1は不合格。実在の法令に矩形でない表があるかは、網羅的には確かめていない |
| 原典で罫線に囲まれた空の表の欄 | 未対応（TABLE-03、[law-of-japan/loj-spec#57](https://github.com/law-of-japan/loj-spec/issues/57)）。`unsupportedFeatures`に記録し、L1は不合格。上の欄・左の欄が続く箇所は、結合したセルとして書ける |
| 項の見出しがかかる範囲（一つの見出しが続く項にかかる場合） | 記録しない。見出しは最初の項にだけ書く（PARA-02、[law-of-japan/loj-spec#56](https://github.com/law-of-japan/loj-spec/issues/56)）。属性のない第1項と`numbering=implicit`の項では、最初の行に見出しを書いて属性を書き落としても、L1では検出せず、原典照合で確かめる。附則の第1項の`（施行期日）`は最も出やすい形なので、収録の際に注意する |
| 範囲の削除条の中にどの条があったか、結ぶ語の選択 | 記録しない・L1では検査しない（HEAD-04、[law-of-japan/loj-spec#153](https://github.com/law-of-japan/loj-spec/issues/153)）。範囲の削除条は範囲の番号だけを持ち、範囲の中の条（枝番号の条を含む）を列挙しない。結ぶ語を原典どおりに書いたか、条ごとの削除条をまとめて書いていないかは、原典照合で確かめる |
| 改行が引用元の行の区切りか組版か（複数行にわたる引いた字句、二行割りの行の区切り等）、改正の指示の文のない改正規定の範囲 | L1では検査しない（MD-04、AMEND-01、[law-of-japan/loj-spec#143](https://github.com/law-of-japan/loj-spec/issues/143)）。L1は改行を本文として保持すること、`instruction=implicit`の改正規定の形だけを確かめる。改行を書くか、原典に指示の文がないか、どこまでが掲げた規定かは、原典照合で確かめる |
| 番号のない第1項で、本文が数字のtokenで始まるもの | 未対応（DISP-01）。`unsupportedFeatures`に記録し、L1は不合格。記録がなければ、DISP-01（またはPARA-01）の違反としてL1は不合格 |
| 明治6年1月1日より前の日付のグレゴリオ暦への換算 | 規則を定めない。`unknown`とし、原表記を記録する（TIME-02） |
| `space.yaml`（登録空間の識別子のファイル）の形 | 定めない（REG-01）。登録空間の識別子は検査器への入力だけで確定し、`space.yaml`は読まない。入力がなければ、識別子を要する判定は判定不能（VAL-03、[law-of-japan/loj-spec#68](https://github.com/law-of-japan/loj-spec/issues/68)） |
| 時点照会（指定した日・対象・条件に適用されるRevisionを求めること） | 規範にしない（HIST-07、[law-of-japan/loj-spec#69](https://github.com/law-of-japan/loj-spec/issues/69)）。履歴構造の合格は、ある日に適用されるRevisionが一つに決まることを保証しない。照会を提供する実装への禁止は、HIST-07にある |
| 複数の登録空間 | 一度に一つの登録台帳だけを入力とする。他の登録空間のRecordへの参照は未取得になる（VAL-03、XREF-01） |
| 原典資料の実体（画像・PDF等）の識別と保管 | 本版では見送り、次の版で扱う（[law-of-japan/loj-spec#130](https://github.com/law-of-japan/loj-spec/issues/130)）。Sourceは`uri`と`fixed`で所在と固定の手段を書くだけで、実体の内容識別子（ハッシュ）・メディアタイプ・保存先を構造として持たず、同じ実体を複数のRecordで共有する形もない（TYPE-02）。LoJの外の資料の`fixed`は記述の文字列であり、本版には、実体を取得して照合する検査がない。実体を法令リポジトリに置く書き方と、外に置いて`fixed`に固定の手段を書く書き方は、本版のまま使える |
| 官報正誤の前の本文を、正誤の後の本文と並べて参照すること | 定めない。官報正誤は、同じRevisionの記録版を更新し、本文を正誤の後の文言にする（CHG-01の表、GLYPH-07）。正誤の前の本文は、更新の前のcommitを指す固定参照で、当時の記録版として指せる（FIXREF-03）。正誤の前と後の本文を、別のRevisionとして並べて指す手段はない |
| 撤回・統合・分割したRevisionの項目そのものを、別のRevisionの内容に書き換えて旧IDを使うこと | 検出しない。撤回の取り消しと宣言した版の訂正と区別できないので、変更検査の旧IDの再利用の検査の対象にしない（CHG-02、[law-of-japan/loj-spec#189](https://github.com/law-of-japan/loj-spec/issues/189)）。レビューで確かめる |
| 本文のある版を、本文のない版（`text.status: absent`）に改めること | 変更の種類を定めない。`correction`・`officialCorrection`（`text.status`の変更が範囲の外）でも`restoration`（本文を補う変更でない）でも行えない（CHG-02）。記録した本文が誤りで本文を収録しない記録に改める場合の扱いは、次の版で定める |
| 名称（法令略称・通称）が使われた期間、名称の字体 | 記録しない（`loj-registry/v1alpha2`のREG-06）。題名の改正の前の名前が通称として残る場合も、期間を持たない。名称の表記は出典（e-Gov等）の字体のままで、番号主張の`glyphs`に当たる字体注記を持たない |
| 同じ組の法令の間に`amends`と`totallyRevises`を重ねて登録すること、関係から別の関係を導くこと | 規則を定めない。HIST-03は関係ごとのフィールド、置き場所、撤回だけを定め、同じ組の法令の間の関係どうしの規則を持たない。本版の要件は、重ねた登録を禁じも求めもせず、関係の推論の規則も持たない |
| Scopeの`nodes`がないときの照合、内容で指す部分・ほかの条項を受けて指す語・「全部」の照合 | `nodes`のないScopeは照合しない（判定不能にもしない）。`nodes`は任意で、番号で指す部分を含むScopeに書くことはSHOULDにとどまるので、`nodes`のないデータではTYPE-07の機械検査は行われない。内容で指す部分（「成人の日の項」）、「同条」等のほかの条項を受けて指す語、「全部」は判定不能とし、前の内訳から補わない（common/v1alpha3の[TYPE-07](../spec/common/v1alpha3/05-types.md#type-07-scopeとノードの照合)、[law-of-japan/loj-spec#265](https://github.com/law-of-japan/loj-spec/issues/265)） |
| 組の違うRecordを一緒に読むL4（組1〜7） | 公開した共通の型（v1alpha1・v1alpha2）はRecordごとに組を決める規則を持たない。それらの組で判定するものは、判定が読むすべてのRecordが同じ組に当たるときにだけ判定し、そうでなければ処理不能になる。移行の途中の法令リポジトリを含む登録空間では、組ごとにRecordを分けてL4にかける。組11・13ではRecordごとに組を決める（common/v1alpha3の[CORE-05](../spec/common/v1alpha3/01-overview.md#core-05-種類ごとの版と対応表)、[law-of-japan/loj-spec#267](https://github.com/law-of-japan/loj-spec/issues/267)） |

公開した版では、この表の対象を扱うことが意味の変更に当たる場合、版番号を上げた新しい版で扱う（CORE-04）。統合案の§15の論点のうち、上の表にないもの（原典の入手経路等）は、本版のデータの意味に関わらないので、運用か、版を上げるときに決める。

## 検証の境界

- このリポジトリのCIは、仕様の資料の自己整合の検査である（[CONTRIBUTING](../CONTRIBUTING.md#検査)）。schema、正例の意味木と位置、L0正例のManifest、L0負例の拒否、負例の診断の位置が行の境界にあること（規則が指すべき行かは判定せず、別の人による期待結果で確かめる）、正例のYAMLのschema、`rejectedBy: schema`の印のある負例がschemaで落ちること（印のない負例はschemaを通ること）、写しで作った入力（索引の`derivedFrom`）が元に変更を適用し直した結果と一致することを検査する。
- L1負例と、L3・L4・登録台帳・再構築・変更・参照のケースは、形だけを検査する。このリポジトリのCIは、期待どおりの結果になるかを確かめない。組1の6つの版を公開する前に（2026-11-26）、規範のケースをすべて検査器（`loj-validator` `1be397e`）で一度実行し、すべて期待どおりであった。結果は公開のPR（[law-of-japan/loj-spec#193](https://github.com/law-of-japan/loj-spec/pull/193#issuecomment-7184444138)）に添付し、このリポジトリには置かない。その後の確かめ方（別の人による期待結果、検査器からの報告）は、[CONTRIBUTING](../CONTRIBUTING.md#期待結果の確かめ方)にある。schemaで落ちる負例で、schemaの誤りが期待する規則の違反と対応するかは、人が確かめる。変更・参照のケースの`git bundle`の中のYAMLは、印の検査の対象外である。
- 機械で検査できる要件のうち、ケースのないものと理由は[要件との対応表](coverage.md)にある。
- `loj-registry/v1alpha2`の名称の7件には検査器が対応済みである。従来の規則と名称の境界、L4と変更検査を加えた30件も下記の試行で一致した。v1alpha3にはv1alpha2の規範のL0・L1の232件を移し、共通の型のうち変えていない規則は既存の索引を共用する（[要件との対応表](coverage.md)）。
- 公開した`common/v1alpha1`の適合ケースの索引のschemaは、2026-11-26まで`suite`を公開した6つの版の列挙で定めており、次の版のケースの索引を受け入れなかった。パターンに直した。期待結果と実装の報告のschemaの`schemaVersion`も、共通の型の次の版（`common/v1alpha2`等）を受け入れるようにそろえた（[DDR-032](design-decisions/032-record-names.md#公開した共通の型のschemaの修正)）。法令データの検査の結果は変わらない。
- L3の根拠の検査は、出典の記載とその形式を確かめるだけである。出典の内容が判断を裏付けるかは判定しない。L3の合格は、記録の正しさを保証しない。
- 未申告の構造を本文に隠すことを、機械で完全に検出する手段はない。原典照合で確かめる。
- 実際のGitHubの表示、e-Gov XMLとの往復、大規模な性能は検証しない。
- 法令の改正を跨いだ条の同一性は、IDでは保証しない。
- 記録・判断の日時は、commitの日時だけから得る（REG-04、HIST-06）。commitの日時は作者が設定でき、rebaseで変わる。squashで統合すると、ホスティングによっては統合のcommitの日時が統合の時点になり、作業の日時が残らないことがある（統合の操作は、[リポジトリ管理ガイドライン](https://github.com/law-of-japan/loj-repository-management-guideline)で定める）。本仕様は、ホスティングの統合の記録を根拠にしない。commitの日時を法的な時点には使わない。
- 複数のリポジトリにまたがる変更（改正法の登録、被改正法令の関係と版の追加、改正法の版の追加）は、同時に統合できない。途中の状態は、L4で未取得として現れ、不合格にはならない（VAL-06）。統合の順序と、レビュー中の固定参照を統合の後のcommitに付け替える手順は、運用（リポジトリ管理ガイドライン）で定める（[law-of-japan/loj-spec#33](https://github.com/law-of-japan/loj-spec/issues/33)）。
- 名称の`id`の一意性と、`kind`と`value`の組の重複（REG-06）は、schemaでは確かめられず、検査器の責務である。負例（reg-002・003）は、このリポジトリでは形だけを検査する。
- 字体注記の`ivd`の必須・禁止と、`sequence`と`recorded`の一致は、schemaでは確かめられず、検査器の責務である。正例（glyph-028）と負例（glyph-029〜031）は、このリポジトリでは形だけを検査する（[要件との対応表](coverage.md)）。
- 正本ブランチのGitのオブジェクト形式は、本版では変えられない（FIXREF-04）。SHA-256への移行の規則は、将来の版で定める。

### 組3・5・6の公開に向けた試行（2026-12-03）

[検査器の実装 ea3299e](https://github.com/law-of-japan/loj-validator/commit/ea3299e000fd51c225f3a35d6e5ee3b34d4a4099)の固定仕様と識別子を、[移植のPR](https://github.com/law-of-japan/loj-spec/pull/235)の[仕様 caf2d55](https://github.com/law-of-japan/loj-spec/commit/caf2d551f667650a28eec96a74535223465706ab)に差し替え、`next_conformance`で実行した。v1alpha3は284件中261件が一致した。ほかの索引の規範の498件はすべて一致した。以下は公開判定前の比較である。実行結果は、このリポジトリの資料の検査では確かめない。

| 不一致 | この時点の制限 |
|---|---|
| pkg-028〜031・033、277・279・280 | 附属資料のマーカー、見出しの行、表や行への参照をまだ扱えない |
| pkg-035〜043・278 | 予約したリンクの診断がない |
| pkg-101・102・167 | 未知の版やYAMLの重複キーで版を選べず、診断に示す規則の版がv1alpha2になる。入力の宣言を読めない場合も、適合ケースの対象版は索引で決まる |
| pkg-283・284 | Scopeのノードの存在だけでは、範囲に含まれる一条の判定不能と番号の不一致を区別できない（[TYPE-07](../spec/common/v1alpha2/05-types.md)） |

[検査器 651f603](https://github.com/law-of-japan/loj-validator/commit/651f603d5a9e2b477626b40bb0da5ae07e5e51c8)と[仕様 2c47c8d](https://github.com/law-of-japan/loj-spec/commit/2c47c8d543e8bf254425f187da698677259c7d50)で再検証した。上の23件を含め、回帰検査も合わせた9索引の規範の782件すべてが期待結果と一致した。この組み合わせで未解決の食い違いはない。

公開の前に（2026-12-03）、検査器の`main`（[efbe34d](https://github.com/law-of-japan/loj-validator/commit/efbe34d9870f312ae126d31ab5345764d0b864c6)。651f603の後に、附属資料のマーカーの判定の順とScopeの照合の区別の修正を含む）で、規範のケースをすべて実行し直した。検査器が固定する仕様の写しは2c47c8dで、置き換えずに実行した。2c47c8dから公開のPRの元のcommitまでの差は、制限一覧と変更履歴だけである。9索引の規範の782件すべてが期待結果と一致した。結果は公開のPR（[law-of-japan/loj-spec#237](https://github.com/law-of-japan/loj-spec/pull/237#issuecomment-7378405418)）に添付し、このリポジトリには置かない（[公開の手順](../CONTRIBUTING.md#版の状態と公開)）。

## 凍結した版（loj/v1alpha1）

`loj/v1alpha1`は凍結した。前文、制定文、表、無番号の項、改正・施行の履歴を扱わない。正式な範囲はL0・L1だけである。内容は変えず、検査器と適合データが対応し続けることも求めない。
