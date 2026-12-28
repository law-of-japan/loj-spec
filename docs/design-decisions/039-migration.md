# DDR-039 版パッケージの移行と意味ASTの対応

2026-12-03採用。[DDR-038](038-rebuild-versions.md)の方針に従い、[対応表](../../spec/v1alpha4/06-semantic-model.md#ast-03-旧版からのastの対応表)を移行先に置いた。移行前の書式のまま版名だけを替えたときに、旧版で合格する本文が別の意味に読まれるかを比較した。

## v1alpha2からv1alpha3への差

| 確かめた要件 | 旧版でL1に合格する入力への影響 |
|---|---|
| BASIC・MAN、MD・HEAD-03、TABLE-01 | 旧版の附属資料は予約マーカーを禁止する。新たに構造を作る開始マーカーがないため、不透明な本文のままである。GFMの表やコード中の字列を構造に読み替えない |
| DIR-01・02、TABLE-01〜04、AMEND-01〜03 | 旧版のTABLE-01は親の列挙に改正内容を含めないが、DIR-02とAMEND-02は改正内容の表を既に扱い、AST-01にも子の表がある。許されると読んだ場合も同じTableになる。行の属性`role`は旧版では許されず、属性なしの行に値を補わない |
| NUM-01、DISP-01、PARA・LIST | 順位表示は旧版の号の表示に合わない。通常の漢数字・十進の表示や、マーカーの外の本文を順位表示に読み替えない |
| AST-01・02、ID、SRC、PRE、TOC | 既存の種類、親子関係、順序とIDの導出は同じ。ソース位置は意味ASTの比較に含まれない。附属資料の先頭見出しは宣言した表題で、後続の本文を保つ |
| REF-01〜08 | 旧版で通常のリンクだった`lojref:`は、インラインなら表示語句だけになる。`lojxref:`は予約違反になる。リンク形式を問わず両方を移行対象から除く |

## v1alpha3からv1alpha4への差

REF-08が既に`lojxref:`のリンクを禁止していたため、L1に合格した本文にはREF-09・10で新たに置換する印がない。画像、コードと未使用の定義の除外は同じである。L2の印の置換、上表のほかの構造、AST schemaの版名以外に、旧入力の値を変える差は見つからなかった。

2026-12-29追記: 本文のルビ（RUBY-01・02、[DDR-047](047-ruby.md)）を加えたので、ルビのタグを持つ旧入力ではASTが変わる。AST-03の前提に、ルビのタグを持たないことを加えた。下の7件の調査は、この前提を調べていない。

移行先の組11でも、再構築報告はv1alpha2を使う（[再構築報告の版](../../spec/README.md#再構築報告の版)。当初は組12として再構築報告ありの行を設けたが、[DDR-038](038-rebuild-versions.md#再構築報告の版を組の列から外す)で組の列から外した）。組7では報告がv1alpha1なので、報告だけを先に変えると表外の組になる。字体注記v1alpha1からv1alpha2への変更は字の選択基準が変わるため、先に組7または組5・6などで`metadata`として行う。別表の構造化や本文の訂正は移行と分ける。

## 再構築済みの7件

各mainの下記commitから全11版のManifestと列挙された文書を一時ディレクトリに取り出した。全版がcompleteで、markdown-it-pyのCommonMark設定でリンク先を解いた結果、対象のスキームは0件であった。L1に合格した10版は、一時コピーの版名だけをv1alpha3に替えて再度L1を検査し、両ASTから最上位の版名を除いたJSONの値が一致した。使用したloj-validator 0.1.0の実行ファイルのSHA-256は`d38fb1b09b1ccaa99367ab40789e2c275bdb35cc266475675486c842a60d9c13`である。v1alpha4の実装で移行を実行した結果ではない。

| リポジトリと記録版 | revision_id | 結果 |
|---|---|---|
| [18960427-law-89（d2872cc）](https://github.com/law-of-japan/18960427-law-89/commit/d2872ccd75bf3469e8bb2344feb3d3631aca240f) | 7m3x9k2t | L1不合格 |
| [19470831-law-97（569b345）](https://github.com/law-of-japan/19470831-law-97/commit/569b34531f4fd998bf1557c5606d727e7db1f964) | grst9hg0、wykk6n1d | 全版一致 |
| [19480720-law-178（c73c4d4）](https://github.com/law-of-japan/19480720-law-178/commit/c73c4d43447fa023f00bf9b4403ffb401b2a6712) | gfah5dqe、jq7hf9nx、ry273we4 | 全版一致 |
| [19490516-law-70（e5b00fe）](https://github.com/law-of-japan/19490516-law-70/commit/e5b00fe155816d1785d15bc566b2025ef9eaab55) | kbc4dyyt、smkbt0qc | 全版一致 |
| [19500502-law-131（5e6ae1c）](https://github.com/law-of-japan/19500502-law-131/commit/5e6ae1c2c175bf0c3acc32b53243e7fc0f6be808) | 6w3k9q2p | 全版一致 |
| [19660625-act-86（36daf57）](https://github.com/law-of-japan/19660625-act-86/commit/36daf57206ccec51e4b26b3383b72433d95754e1) | 9ezns809 | 全版一致 |
| [19730412-act-10（2520cd0）](https://github.com/law-of-japan/19730412-act-10/commit/2520cd0455806fe40b3900458ccdd216077d2b2d) | 4w4q4aq4 | 全版一致 |

民法は第三百三十條第一項の順位表示を`unsupportedFeatures`に申告しており、BASIC-03・DISP-01でL1不合格となる。この状態ではCHG-04により判定不能である。ほかの6件は版パッケージの前提を満たす。移行先の組に合わせた字体注記・登録台帳の選択は別途要る。

## 対応表の要件ID（2026-12-22）

- 問題: 旧版からのASTの対応表は、AST-01（意味ASTの形）の小節にあった。変更検査で版を移すときにだけ使う規則で、版ごとに中身が変わるのに、意味ASTの形と同じ要件IDにまとまっていた（[law-of-japan/loj-spec#409](https://github.com/law-of-japan/loj-spec/issues/409)）。
- 選択肢: `loj/v1alpha4`で対応表をAST-03として分ける（採用）／AST-01の小節のまま残す。
- 判断基準: 意味ASTの形の要件を、変更検査だけが使う規則と分けて読めること。
- 採用: 本文をそのまま移し、見出しだけをAST-03とした。CHG-09のリンク、`migration`のケース（common-014〜020）の`requirements`、要件との対応表をAST-03に向けた。公開した`loj/v1alpha3`・`v1alpha2`には対応表がないので変えない。
- 再検討: 次の版で対応表を作るとき。その版でも同じ番号の要件に置く。
