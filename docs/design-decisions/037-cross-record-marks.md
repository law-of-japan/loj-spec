# DDR-037 L4の条項参照の印と解決への引き渡し

2026-12-03採用（設計）。[loj-spec#222](https://github.com/law-of-japan/loj-spec/issues/222)の判断である。印の構文の対象は`loj/v1alpha4`、解決は`common/v1alpha3`とする。[解決の判断](https://github.com/law-of-japan/loj-spec/issues/224)も本書にまとめる。`common/v1alpha1`・`common/v1alpha2`のXREF-04は予約のままである。`loj/v1alpha3`のスキームの予約も維持する。

## 電波法の語句を四通りで比べる

制定時の[附則第10項](https://github.com/law-of-japan/19500502-law-131/blob/5e6ae1c2c175bf0c3acc32b53243e7fc0f6be808/versions/6w3k9q2p/supplement.md#L35)には「旧法」と「船舶安全法第四條」がある。以下、船舶安全法を`7qx2m4d9ab`、無線電信法を`8ab2m4d9cd`と仮置きする。IDと版は構文の説明用であり、登録済みであることを示さない。

| 案 | 「船舶安全法第四條」の記録例 | 判断 |
|---|---|---|
| 専用のインラインリンク | `[船舶安全法第四條](lojxref:7qx2m4d9ab#main/article/4)` | 採用。語句と印を同じ差分で確認でき、スキームから必要な入力が分かる |
| L2の拡張 | `[船舶安全法第四條](lojref:7qx2m4d9ab#main/article/4)` | 同じ版だけで完結するL2の構文に台帳・履歴を要する処理が混ざる |
| 固定参照 | `[船舶安全法第四條](loj:loj/7qx2m4d9ab/6w3k9q2p@<commit>#<node>)`（模式図） | 法文から版やcommitを特定できない場合が多い。記録訂正のたびに本文の参照を更新することになる |
| 別ファイル | `{node, offset, length: 8, target: "7qx2m4d9ab#main/article/4"}`（模式図） | 前の語句を直すと位置がずれ、本文の差分から参照の変更が見えない |

印は任意である。印のない語句の検出、法文との対応、網羅性は主張しない。法令全体も登録台帳で確かめる意味があるので、`[旧法](lojxref:8ab2m4d9cd)`を許す。廃止と登録の不存在は区別する。

## 構文の判断

```text
destination = "lojxref:", record, [ "/", revision ], [ "#", node, [ "..", node ] ] ;
```

- `record`は[RID-02](../../spec/loj-registry/v1alpha1/02-record-ids.md)のRecord IDである。既存のIDの大小文字も保つ。[RecordRef](../../spec/common/v1alpha2/05-types.md)の`id`に当たり、登録空間は参照元から補う。URL、登録空間、表示名は書かない。
- `revision`は[revision_id](../../spec/loj-history/v1alpha1/02-revision-ids.md)である。通常は省く。改正前の版など、特定の版を指す場合にだけ書く。版を指定してもcommitは固定しない。
- `node`は[参照の文法](../../grammar/v1alpha3/references.ebnf)の`node_ref`と同じ相対形である。参照先の`law.id`は含めない。範囲の両端はRecordと版の指定を共有する。両端が同じ親、同じ種類で、始点が終点より前にあるかは解決後に調べる（[REF-05・06](../../spec/v1alpha3/08-references.md)と同じ考え方）。
- CommonMarkが解いたリンク先の先頭でスキームを大小文字を区別せず認識し、小文字の`lojxref:`だけを正しい綴りとする。表示語句は空でないものとし、titleのないインラインリンクを使う。

## 表示語句と正例

[制定時の本則](https://github.com/law-of-japan/19500502-law-131/blob/5e6ae1c2c175bf0c3acc32b53243e7fc0f6be808/versions/6w3k9q2p/main.md)から次のように語句を切り出せる。

```markdown
[船舶安全法（昭和八年法律第十一号）第十四條](lojxref:7qx2m4d9ab#main/article/14)
[船舶安全法第四條](lojxref:7qx2m4d9ab#main/article/4)（[同法第十四條](lojxref:7qx2m4d9ab#main/article/14)の規定に基く政令において準用する場合を含む。以下同じ。）
[船舶安全法第四條第一項第三号](lojxref:7qx2m4d9ab#main/article/4/paragraph/1/item/3)
```

第五条第二項第二号のように法令名と条の間にある法令番号は語句に含める。第十三条第二項では準用の括弧の前で印を閉じる。括弧内の「同法第十四條」は別の印にしてリンクの入れ子を避ける。第三十四条第二項の号まで続く語句は一つにする。

次は列挙、範囲、版の指定、L2との併記を示す架空の正例である。列挙では法令名を補って原文を変えずに、二つ目の印にも同じRecord IDを書く。

```markdown
[船舶安全法第二條](lojxref:7qx2m4d9ab#main/article/2)及び[第四條](lojxref:7qx2m4d9ab#main/article/4)
[同法第二條から第四條まで](lojxref:7qx2m4d9ab#main/article/2..main/article/4)
[改正前の同法第四條](lojxref:7qx2m4d9ab/6w3k9q2p#main/article/4)
[第一條](lojref:main/article/1)及び[旧法](lojxref:8ab2m4d9cd)
```

## 負例と検査の境界

| 入力 | 判断 |
|---|---|
| `[旧法][old]`に`[old]: lojxref:8ab2m4d9cd`を定義、または`<lojxref:8ab2m4d9cd>` | 参照リンク・自動リンクの印は構文違反 |
| `[](lojxref:8ab2m4d9cd)`、`[旧法](lojxref:8ab2m4d9cd "旧法")` | 空の語句、title付きは構文違反 |
| `lojxref:7qx2m4d9ab#19330315-law-11/main/article/4` | 完全形のノードIDは構文違反 |
| `lojxref:7qx2m4d9ab#..main/article/4`、`lojxref:7qx2m4d9ab#main/article/2..` | 端の欠落は構文違反 |
| 附則第14項の改正指示の「船舶安全法」に印を付ける | 改正規定・改正内容と子孫は配置違反。被改正法令は[HIST-03](../../spec/loj-history/v1alpha1/01-history.md)で示す |
| 条の見出しに印を付ける | 見出しの装飾の違反 |

構文はASTがなくても検査できる。`lojxref:abc/6w3k9q2p`は、登録空間付きのつもりでもRecord IDと版の形に読める。字句で拒まず、その組として解決する。自Recordの同じ版や版を省いた自Recordへの印は解決時の違反であり、同じ版内には`lojref:`を使う。明記した自Recordの別の版は許す。

## 本文の保存と解決の入力

[AST-01](../../spec/v1alpha3/06-semantic-model.md)でのL2と同様に、インラインの印は表示語句の原文だけを`text`に残す。参照リンクと自動リンクは置き換えない。`loj:`と通常のリンクも原文のままである。語句を保った印だけの追加・除去は`format`であり、字体注記の位置は変わらない。

| 解決に渡すもの | 取得元と意味 |
|---|---|
| 参照元 | 登録空間、Record ID、Revision、語句を持つノードの完全なID |
| 語句の位置 | [REF-07](../../spec/v1alpha3/08-references.md)と同じく子を除いた自身のtextを出現順につなぎ、置換後の先頭から0始まりのコードポイントで`offset`と`length`を求める |
| 参照先 | 印の原綴り、同じ登録空間のRecordRef、明記された場合のrevision_id、相対形のノードID一つまたは範囲の両端。法令全体ならノードなし |
| 参照元の施行の時点 | 履歴マニフェストから解決時に得る。版を省いたときの候補の判定に使う |

[DDR-035](035-l2-references.md)の留保に対し、条項参照は[FIXREF-01](../../spec/common/v1alpha2/08-references.md)の分類に独立の種類として加える。番号の経路は法文にある位置を示す補助であり、記録訂正をまたぐノードの同一性を主張しない。FIXREF-07が禁じるRevision参照へのノードの付加は引き続き禁じ、条項参照にはその制限を適用しない。特定の記録版の同じノードを再現する用途には固定参照を使う。

## 版を指定しない印の判定

[解決の規則](../../spec/common/v1alpha3/10-cross-record.md)では、Record、版、ノードの順に絞る。旧法全体なら台帳で止める。指定した版の撤回は誤りであり、統合先を明示し、分割先を一つに決めない。

版を省いた場合は参照元の施行時点で判定する。日付だけで一つを選ぶと、基礎状態から分岐した版や適用関係が未調査の版を落とす。そこで施行済みの系列の先端をすべて調べ、答えが分かれれば判定不能とした。これは印の検査だけに使うため、HIST-07が留保する時点照会の答えにはならない。

施行時点で存在した条が後で消えても、原文を忠実に記録したデータを改正漏れのために不合格にしない。期間中の消失と削除条は警告とする。一方、施行時点の完全な本文にないノードは違反である。未取得、欠落、L1の不合格では不存在を立証できないため、それぞれ理由を分けて未完了とする。

### 候補から除く版の範囲（2026-12-14）

[law-of-japan/loj-spec#284](https://github.com/law-of-japan/loj-spec/issues/284)。XREF-08は、T以前に施行された版から「他の版の基礎状態」になっている版を除くとしていたが、「他の版」がT以前に施行された版に限るかが読み分けられなかった。すべての版と読むと、Tより後の改正の基礎状態になっている版も除かれ、後の改正がある法令への版を省いた印は候補が空になり、すべて`uncertainTime`となる。系列の先端を「施行済みの」系列について取るという上の判断に合わせ、集めた版のうちの他の版に限ると明記し、Tより後に施行された版の基礎状態であることでは除かないと書いた。common-001（Tの後の改正の基礎状態になっている版が候補に残る）が、この読み方を確かめる。
