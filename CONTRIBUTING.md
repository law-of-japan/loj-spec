# 仕様への貢献

## 規範を変えるとき

- 要件の本文、JSON Schema、EBNF、固定の正例・負例、必要なDDRを同時に更新する。
- 意味モデルの変更は差分を説明し、既存の期待値を実装の都合だけで変えない。
- 新しい要件には、原則として適合ケースを加える。機械で検査できない要件、ケースを作れない要件は、理由を[要件との対応表](docs/coverage.md#ケースのない要件)に記録する。どちらもない要件（凍結した版を除く）は`verify.py`が失敗とする。
- alphaの版の中の変更も[CHANGELOG](CHANGELOG.md)に書き、公開した版の意味を黙って差し替えない。
- 変えてよい範囲は、版の状態（次の節）で決まる。変更の前に、[規範仕様の入口](spec/README.md#規範とするもの)の表で状態を確かめる。
- 凍結した`spec/v1alpha1`、`schemas/v1alpha1`、`grammar/v1alpha1`、`conformance/v1alpha1`は変えない。
- 新しい用語を定めたとき、用語の意味や定める要件を変えたときは、[用語集](docs/glossary.md)も更新する。用語集は参考であり、定義は要件に書く。
- 特定の機能を対象とする要件は、要件の本文の最初（章のすべてに及ぶときは章の冒頭）で、対象の機能を示す（[要件の適用対象](spec/README.md#要件の適用対象)）。`verify.py`は検査しないので、レビューで確かめる。
- 要件を加えた・変えたときは、[要件との対応表](docs/coverage.md#要件の名宛人と確かめ方)の名宛人と確かめ方の行も見直す。要件IDの過不足は`verify.py`が検査するが、区分と括弧書き（引く検査の名前等）は人が保つ。
- 一つの規則のMUST・MUST NOT・SHOULD・MAYは、一つの要件（規則の正）にだけ書く。ほかの要件が同じ規則に触れるときは、要求の語を使わずに、要約と正の要件IDへのリンクだけを書く（例: 「無番号の項は表示番号を持たない（[PARA-01](spec/v1alpha2/09-structures.md)）。」）。正の選び方と理由は[DDR-022](docs/design-decisions/022-spec-structure.md)にある。
- 規則を変えるときは、正の要件を直し、それを引く要約が古くならないかを確かめる。`verify.py`は、要求の語と別の要件IDを同じ文に含む箇所を警告として挙げる（失敗にしない）。警告が増えたら、要約に直すか、正当な引用であることを確かめる。
- 適合ケースを加えた・除いたときは、[要件との対応表](docs/coverage.md#次期仕様lojv1alpha2と新しい4種類)のケースの表の範囲と内容も直す。範囲（最初と最後のケースID）と索引の食い違いは`verify.py`が失敗とする。内容の列は人が保つ。
- schemaの`if`/`then`/`else`で、条件の外のフィールドを禁止した・禁止をやめたときは、[要件との対応表](docs/coverage.md#条件の外で禁止するフィールド)の行と、禁止を書いた要件の本文も直す。表とschemaの食い違いは`verify.py`が失敗とする。禁止の文が本文にないフィールドは警告として挙げる（失敗にしない）。`verify.py`は挙げた要件の節にフィールドの名前があるかだけを見るので、警告が出ないことは禁止の文があることを示さない。禁止の文は、表の行を書く人とレビューで確かめる。

## 版の状態と公開

版の状態（草案・公開・凍結）の定義は、[規範仕様の入口](spec/README.md#版の状態)にある。理由は[DDR-023](docs/design-decisions/023-version-states.md)にある。

| 状態 | 変えてよい範囲 |
|---|---|
| 草案 | 版番号を上げずに、意味を変えてよい。要件IDの番号も付け直してよい |
| 公開 | 意味を変えない修正（誤字、リンク、説明の補足）だけ。意味を変えるときは、版番号を上げた新しい版を草案として作る |
| 凍結 | 変えない |

- 意味を変えるとは、いずれかの入力について、適合の結果、診断の規則、ASTのいずれかが変わることをいう。
- 草案の版の変更も、適合ケースと[CHANGELOG](CHANGELOG.md)を同じ変更で更新する。

版を公開するときは、次の順に行う。

1. その版に対する欠陥のissueを閉じる。残すものは、[制限](docs/limitations.md)に書く。
2. 公開する版の規範のケース（索引の`normative: true`）をすべて、検査器（`loj-validator`）で一度実行する。検査器のcommitと、ケースごとの結果の一覧を、公開のPRに添付する（このリポジトリには結果のファイルを置かない）。期待結果と食い違ったケースは、すべて「[検査器と期待結果が食い違ったとき](#検査器と期待結果が食い違ったとき)」の手続きで決着させる。決着しないものは[制限](docs/limitations.md)に書いたうえで公開できる。すべてのケースが期待どおりであることは、公開の条件にしない。あわせて、[要件との対応表](docs/coverage.md)で「機械で検査できるが、まだケースがない」とした要件と、「一部だけ」とした要件に、ケースを加えておく。
3. 公開の後では版番号を上げないと直せない論点（表現できる法令の範囲等）を、解決するか、見送ることを[制限](docs/limitations.md)に書く。
4. 一つのPRで、[規範仕様の入口](spec/README.md#規範とするもの)の表の状態を「公開」に変え、[CHANGELOG](CHANGELOG.md)に公開の日付を書く。組み合わせて使う版は、同時に公開する。
5. PRを統合したcommitに、schemaVersionと同じ名前のタグを打つ（共通の型は`common/<版>`）。打ったタグは、動かさず、削除しない。

### 版の凍結

版を凍結するときは、次の順に行う。凍結の条件と理由は、[規範仕様の入口](spec/README.md#凍結した版)と[DDR-023](docs/design-decisions/023-version-states.md#凍結と変更検査)にある。

1. 後継の版が公開されていること、凍結する版から後継の版へ移る道（版パッケージでは`migration`の対応表または再構築、ほかの種類では`metadata`による版の変更）があることを確かめる。
2. 知られている法令リポジトリと登録台帳について、凍結する版を使っているか、移行を終えたか、移行のcommitを変更検査で検査したかを調べ、凍結のPRに添える。移行を終えていないリポジトリがあっても凍結できるが、PRに挙げる。
3. 一つのPRで、版の行を「[規範とするもの](spec/README.md#規範とするもの)」の表から「[凍結した版](spec/README.md#凍結した版)」の表へ移し、[CHANGELOG](CHANGELOG.md)に凍結の日付を書く。[組み合わせて使える版](spec/README.md#組み合わせて使える版)の表の行は除かない。

凍結した後は、その版の`spec/`、`schemas/`、`grammar/`、`conformance/`を変えない。

## 役目を終えた文書

- 採用・却下が済んだ案、凍結した版を作ったときの報告などは、[docs/archive](docs/archive/README.md)に移す。冒頭（見出しの直後）に`状態:`の行を置き、規範ではないことと、採用の結果がどこにあるかを書く。
- `spec/`から`docs/archive/`へリンクしない。要件を引くときは規範を、設計の理由を引くときはDDRを引く。
- 要件IDの見出しは`spec/`の中だけに置く。案の要件を見出しにするときは「案」を付ける（`#### 案VIEW-01 …`）。
- 移した文書は削除せず、内容も変えない。直すのは状態の行、リンク先、要件IDの見出しの形（「案」を付ける等）だけとする。

## 要件ID

- 付け方は[規範仕様の入口](spec/README.md)の「要件ID」に従う。一つの系列は一つのディレクトリに属し、番号は読む順に振る。
- 一度公開した番号を、別の意味に使わない。廃止した番号は欠番として残す。草案の版の番号は、付け直してよい。
- 要件IDは診断の規則（`rule`）でもある。新しい規則を診断に使うときは、要件の見出しを先に作る。

## 適合ケースの作り方

期待結果は、規範の本文を読んで人が書く。検査器やパーサーの出力を写して正解にしない（[CONF-01](spec/common/v1alpha1/04-conformance.md)）。共通のデータを組み立てる処理は使ってよいが、その入力（ケースの入力と期待結果のデータ）は人が定義し、処理は規範の判定を行わないものに限る。入力を解析して診断やASTを求める処理（検査器、パーサー等）の出力は、期待結果に取り込まない。次のスクリプトは、人が書いた入力と期待結果をファイルに展開し、正例の写しに人が定めた変更を加える補助であり、パーサーではない。CIはこれらを実行せず、チェックインしたファイルを読む。変更したときだけ手で実行し、生成された差分をレビューする。

| スクリプト | 対象 | 注意 |
|---|---|---|
| `scripts/port_v1alpha2_cases.py` | `conformance/v1alpha2`のpkg-001〜106（v1alpha1のケースの機械的な移植） | 一度だけの移植。実行すると索引を作り直すので、続けて`author_v1alpha2_cases.py`を実行する |
| `scripts/author_v1alpha2_cases.py` | `conformance/v1alpha2`のpkg-107以降（v1alpha2で加えた構造） | 索引のpkg-107以降と、その入力と期待結果を置き換える。pkg-107以降のケースは、加えるときも直すときも、このスクリプトに定義を書いて実行する。ケースの番号は定義の順で決まるので、新しいケースは最後に加える。途中に加えると、後のケースの番号が変わる。手でファイルを加えたり直したりすると、次に実行したときに消えるか上書きされる。`tests/test_artifacts.py`は、このスクリプトを読み込み（ファイルは書かない）、スクリプトが書く索引とファイルが、チェックインしたものと一致することを確かめる |
| `scripts/author_l2_cases.py` | `conformance/v1alpha3`のpkg-008以降（L2の参照、別表、予約、v1alpha2のL0・L1の移植） | 索引のpkg-008以降と、その入力と期待結果を置き換える。pkg-001〜007は手で保守し、このスクリプトは変えない。pkg-282〜284は範囲の削除条を持つ版を含む履歴のL3根拠を確かめる。pkg-045〜276はv1alpha2の規範の入力と期待結果を版の表記だけ変えて写す。負例は正例（またはv1alpha2のケース）のディレクトリの写しに変更を加えて作り、元と変更を索引の`derivedFrom`に書く。新しいケースは最後に加える。`tests/test_artifacts.py`は、このスクリプトが書く索引とファイルが、チェックインしたものと一致することを確かめる |
| `scripts/author_clause_cases.py` | v1alpha4のpkg-001〜014とcommon/v1alpha3のcommon-001〜013 | 条項参照の固定入力と手書きの期待結果を展開する |
| `scripts/author_display_length_cases.py` | v1alpha4のpkg-015〜021 | 区切りのない表示番号の`display-length`のケースを展開する。`author_clause_cases.py`が索引を書き直すので、その後に実行する |
| `scripts/author_heading_marker_cases.py` | v1alpha4のpkg-022〜030 | 底本の誤植の見出しの`heading`のマーカーのケースを展開する。`author_display_length_cases.py`の後に実行する |
| `scripts/author_byte_cases.py` | v1alpha4のpkg-031〜041 | 入力のバイトのケース（`law.yaml`のBOM・NUL・単独のCR・デコードできないバイトの列と、`schemaVersion`の行のバイトの違反で版を読めない処理不能）を展開する。`author_heading_marker_cases.py`の後に実行する |
| `scripts/author_child_count_cases.py` | v1alpha4のpkg-042〜043 | 分類と附則の子の数（AST-01）の負例を展開する。`author_byte_cases.py`の後に実行する |
| `scripts/author_single_file_cases.py` | v1alpha4のpkg-044〜045 | 一つのファイルで書く本則・附則（MAN-03）の負例を展開する。`author_child_count_cases.py`の後に実行する |
| `scripts/author_manifest_cases.py` | v1alpha4のpkg-046〜049 | `law.yaml`の形（MAN-01）の負例を、v1alpha3の負例の写しとして展開する。`author_single_file_cases.py`の後に実行する |
| `scripts/author_yaml_model_cases.py` | v1alpha4のpkg-050〜053 | YAMLのデータモデルの違反のある`law.yaml`（空のファイルを含む）の版の読み方（VAL-04）の負例を展開する。`author_manifest_cases.py`の後に実行する |
| `scripts/author_migration_cases.py` | common/v1alpha3のcommon-014〜020 | 条項参照の後に実行する。移行前後のcommitをbundleにし、索引と期待結果を更新する。生成後は差分とbase・headを確かめる。以後のケースは末尾に加える |
| `scripts/author_glyph_shift_cases.py` | common/v1alpha3の字体注記の位置のずれの変更検査（common-036〜039） | 訂正の前後のcommitをbundleにし、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま作り直す。生成後は差分とbase・headを確かめる |
| `scripts/author_l4_combination_cases.py` | common/v1alpha3のRecordごとの組のL4（common-040〜042） | 入力と期待結果を書き出し、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_interval_order_cases.py` | common/v1alpha3の月の精度の時点の順序（common-043〜045） | 入力と期待結果を書き出し、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_collation_change_cases.py` | common/v1alpha3の照合記録を従属して変える変更検査（common-046〜048） | rebuild-001の二つの版を組13にした入力のcommitをbundleにし、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま作り直す。生成後は差分とbase・headを確かめる |
| `scripts/author_registry_v3_cases.py` | loj-registry/v1alpha3のreg-001〜014 | loj-registry/v1alpha2のreg-001の写しの正例と、それを変えた負例を書き出す。索引を書き直す |
| `scripts/author_pair_common_cases.py` | common/v1alpha3の組の共通の型の版で公開した種類の版のファイルを判定するケース（common-054・055） | 入力と期待結果を書き出し、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_xref_time_cases.py` | common/v1alpha3の版を省いた条項参照の施行時点の比べ方（common-049〜053） | 入力と期待結果を書き出し、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_xref_successor_cases.py` | common/v1alpha3の期間中の後続版の再検査（common-070） | `author_xref_unprocessable_cases.py`の後に実行する。入力と期待結果を書き出し、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_xref_gap_cases.py` | common/v1alpha3の`partial`の版の欠落範囲に当たる条項参照（common-071〜075） | `author_xref_successor_cases.py`の後に実行する。入力と期待結果を書き出し、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_alias_cases.py` | common/v1alpha3のRecordの別名で書いた参照（common-076・077） | `author_xref_gap_cases.py`の後に実行する。入力と期待結果を書き出し、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_record_file_cases.py` | common/v1alpha3のファイル名と`id`が違うRecordのある登録台帳での関係の解決（common-080・081） | `author_chg_shape_cases.py`の後に実行する。入力と期待結果を書き出し、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_registry_version_cases.py` | common/v1alpha3の組の共通の型と違う版の登録台帳と、版の混ざる登録台帳の関係の解決（common-082〜084） | `author_record_file_cases.py`の後に実行する。入力と期待結果を書き出し、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_missing_glyphs_cases.py` | common/v1alpha3の`glyphNotes`の指す`glyphs.yaml`がない法令リポジトリ（common-085〜087） | `author_registry_version_cases.py`の後に実行する。入力と期待結果を書き出し、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_missing_package_cases.py` | common/v1alpha3の`law.yaml`がない版のある法令リポジトリのL0〜L2（common-088〜093） | `author_missing_glyphs_cases.py`の後に実行する。入力と期待結果を書き出し、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_repository_package_cases.py` | common/v1alpha3のRevisionの一覧を得られない法令リポジトリのL0〜L2（common-094〜100）と、版ごとのL2の参照の結果（common-101・102） | `author_missing_package_cases.py`の後に実行する。入力と期待結果を書き出し、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_repository_revision_cases.py` | common/v1alpha3の版によって事情の違う法令リポジトリのL0〜L2（common-103〜111） | `author_repository_package_cases.py`の後に実行する。入力と期待結果を書き出し、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_omitted_structure_cases.py` | v1alpha4のpkg-054と、common/v1alpha3のcommon-112（申告のない、不透明な附属資料の内部構造と、未対応の構造を除いた`partial`の版） | `author_yaml_model_cases.py`と`author_repository_revision_cases.py`の後に実行する。入力と期待結果を書き出し、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_ruby_cases.py` | v1alpha4のpkg-055〜072と、common/v1alpha3のcommon-113（本文のルビと、ルビのタグを持つ版の移行） | `author_omitted_structure_cases.py`の後に実行する。入力と期待結果を書き出し、common-113の入力のcommitはbundleにして、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す。生成後は差分とbase・headを確かめる |
| `scripts/author_applicability_cases.py` | common/v1alpha3の適用の条件（common-114〜118） | `author_ruby_cases.py`の後に実行する。入力と期待結果を書き出し、索引の末尾に加える。負例は正例の写しに変更を加えて作り、元と変更を索引の`derivedFrom`に書く。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_figure_cases.py` | v1alpha4のpkg-073〜089（図の位置）と、common/v1alpha3のcommon-120（図の実体を加える変更） | `author_ruby_cases.py`と`author_collation_cases.py`の後に実行する（common-120は、coll-030のファイルを読んで`git bundle`を作る）。入力と期待結果を書き出し、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す。図の原典照合のケース（coll-027〜031）は`author_collation_cases.py`が作る |
| `scripts/author_partial_change_cases.py` | common/v1alpha3の、本文の一部が欠けた版の変更検査（common-121〜124） | `author_figure_cases.py`の後に実行する。coll-030のファイルを読んで`git bundle`を作り、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_range_scope_cases.py` | common/v1alpha3の、Scopeの範囲のラベルの形の部分の照合（common-125〜130） | `author_partial_change_cases.py`の後に実行する。入力と期待結果を書き出し、索引の末尾に加える。写しで作る入力は、元と変更を索引の`derivedFrom`に書く。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_source_id_cases.py` | common/v1alpha3の、履歴マニフェストの中で重複するSourceの`id`（common-131） | `author_range_scope_cases.py`の後に実行する |
| `scripts/author_chg_shape_cases.py` | common/v1alpha3の正本ブランチのmergeのcommitと、実行可能にした版パッケージのファイル（common-078・079） | `author_alias_cases.py`の後に実行する。入力のcommitをbundleにし、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま作り直す。生成後は差分とbase・headを確かめる |
| `scripts/author_xref_unprocessable_cases.py` | common/v1alpha3の参照先のファイルを読めない条項参照の印（common-067〜069） | `author_xref_time_cases.py`の後に実行する。入力と期待結果を書き出し、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま書き直す |
| `scripts/author_frozen_change_cases.py` | common/v1alpha3の検査器が処理しない版のcommitの変更検査（common-059〜061） | 知らない版（`loj/v9alpha9`）の版パッケージで処理しない版を表す。入力のcommitをbundleにし、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま作り直す。生成後は差分とbase・headを確かめる |
| `scripts/author_base_change_cases.py` | common/v1alpha3の条件に合わない`base`を与えた変更検査（common-062〜064） | 入力のcommitと`head`から到達できない枝`side`をbundleにし、索引の末尾に加える。索引にあるケースは題で見つけて同じ番号のまま作り直す。生成後は差分とbase・headを確かめる |
| `scripts/author_collation_cases.py` | 照合記録のcoll-001〜031（010は欠番）、組11の`fixed`の文字列だけの原典照合（common/v1alpha3のcommon-066）、図の欠落範囲の番号（同common-119）と字体注記v1alpha3のglyph-001〜013 | 合成したバイト列と手書きの期待結果を展開する。common-066とcommon-119は、common/v1alpha3の索引にあれば題で見つけて同じ番号のまま書き直し、なければ末尾に加える。末尾に追加し、生成後はハッシュと差分を確認する |
| `scripts/author_next_cases.py` | 共通・履歴・字体注記・登録台帳・再構築の索引 | 負例は正例の写しに一か所の変更を加えて作り、元と変更を索引の`derivedFrom`に書く。正例のファイルは手で書いて保守する。正例を直したら、このスクリプトを実行して写しを揃える |
| `scripts/author_data.py` | v1alpha1の資料 | v1alpha1は凍結したので実行しない |

- 索引の`rejectedBy`と`derivedFrom`は、資料の管理の情報であり、ケースを満たすかの判定を変えない（[CONF-01](spec/common/v1alpha1/04-conformance.md)）。次のとおりに付け、`verify.py`が検査する。
  - `rejectedBy: schema`: 版パッケージのケースを除くケースで、入力のYAMLのファイルのいずれかがその`schemaVersion`のschemaに合わないとき、そのときに限り付ける。`schemaVersion`がない、または未知のYAMLのファイルと、YAMLのデータモデル（CORE-03）に合わないファイルは、schemaに合わないものとして扱う。正例の入力のYAMLはすべてschemaに合うので、印を付けるのは負例だけである。`git bundle`の中のYAMLは対象にしない。版パッケージのケースのschemaの違反は、L0の検査で扱う。
  - `derivedFrom`: 入力（ディレクトリまたはファイル）を、このリポジトリにある別の入力の写しに変更を加えて作ったときに、その入力のパス（`path`）、写しの元（`from`）、変更の列（`edits`）を挙げる。挙げる入力は、そのケースのディレクトリの中にあるものに限る。`edits`は順に適用する。`{file, old, new}`は、ファイルの中の`old`の最初の出現を`new`に置き換え、`{file, content}`は、ファイルの内容全体を`content`とする。`file`は、元のディレクトリからの相対パスである。`path`・`from`・`file`は、`.`と`..`の区間を持たない。元がファイルのときは、`edits`は空である。元の写しに`edits`を順に適用した結果は、入力とファイルの集合も各ファイルのバイト列も一致する。
- 写しで作った入力は、`verify.py`が、索引の`derivedFrom`の元に変更を適用し直して比べる。正例だけを直してスクリプトの実行を忘れると、検査が失敗する。レビューでは、写しのファイルの差分ではなく、索引の`edits`を読めばよい。
- ケースの入力は、そのケースのディレクトリ（`<索引のディレクトリ>/<valid|invalid>/<ケースID>/`）に置くか、ほかのケースの正例の入力を共有して読む。ほかのケースの負例の入力は読まない。共有の正例の入力だけを読むケースは正例に限り、共有の正例だけの組で負例を作るときは、自身のディレクトリに写しを置く。`verify.py`は、自身の入力が索引の`success`の側のディレクトリにあることと、これらを確かめる。
- 索引の`success`は、期待結果が違反（`class: error`）の診断を一件も挙げないことを表す。処理不能の理由の診断（VAL-04）を挙げるケースは、結果が未完了でも`success: false`（`invalid/`）とする。`verify.py`は、`success: true`のケースが不合格の結果も違反の診断も挙げないことを確かめる。
- 互換漢字（例: U+FA51）や異体字セレクタは、スクリプトの中で`chr(0xFA51)`のようにコードポイントで書く。エディターやツールによっては、ファイルの保存時に統合漢字へ正規化されることがある。書いた後で、ファイルのコードポイントを確かめる。
- 変更・参照のケースの`git bundle`は、`author_next_cases.py`が作者と日時を固定して作る。履歴を変えるとcommitのハッシュが変わり、索引と期待結果のハッシュも変わる。作り直したら、ハッシュを参照するすべてのファイルの差分を確かめる。法令リポジトリの最初のcommitを検査するケースは、索引の入力の`base`を省き、最初のcommit（親のないcommit）を`head`とする（[実装ガイド](docs/implementation-guide.md#適合ケースの使い方)）。旧リポジトリのcommitの上に始めた正本ブランチのケースは、索引の入力の`legacyBoundary`に旧履歴の境界を与える。
- Windowsではファイル名の大文字・小文字を区別しない。大文字・小文字だけが違うファイル名を作らない。
- CRLFのfixtureは、`.gitattributes`で改行の変換を禁止している。エディターの一括改行変換を避ける。

## 期待結果の確かめ方

L1負例と、L3・L4・登録台帳・再構築報告・変更・参照のケースの合否は、このリポジトリの検査では判定しない（[制限](docs/limitations.md#検証の境界)）。検査器ができるまで、また検査器ができた後も、次の方法を組み合わせて確かめる。理由は[DDR-023](docs/design-decisions/023-version-states.md#公開の条件と期待結果の確かめ方)にある。

- **別の人による期待結果**: 新しく加えた負例と、規則が二つ以上関係しうる負例は、期待結果を書いた人と別の人（または別のエージェントのセッション）が、規範だけを読んで期待結果を書き、索引の`expected`と突き合わせる。索引の期待結果や検査器の出力を見ずに書く。結果（一致したか、食い違った点と根拠の文）は、PRのレビューのコメントに残す。
- **schemaで落ちる負例**: schemaだけで不合格になる負例は、`scripts/verify.py`で、schemaで不合格になることを確かめる。schemaは規範であり、規範の判定を別に実装するものではない。`verify.py`が確かめるのは、schemaに合わないファイルがあることだけである。schemaの誤りが期待する規則の違反と対応するかは、印を付ける人が確かめ、上の別の人による期待結果の対象にもする。`git bundle`の中のYAMLは、`verify.py`は検査しない。
- **検査器からの報告**: 検査器の側で期待結果の疑いを見つけたら、このリポジトリにissueを作り、`期待結果の疑義`のラベルを付ける。ケースID、検査器のcommit、検査器の結果、期待結果が規範のどの文に合わないと考えるかを書く。決着は次の節の手続きによる。

参照実装をこのリポジトリに置いて期待結果を確かめることはしない。`scripts/`のPythonは、資料の自己整合を確かめるだけとする。

## 検査器と期待結果が食い違ったとき

順に確かめる。

1. 規範の本文を読み、期待結果と検査器のどちらが本文に合うかを決める。決めるのは、このリポジトリのPRのレビュー（またはissueの議論）である。検査器の出力を根拠にしない。
2. 本文に合うのが期待結果なら、検査器を直す。このリポジトリは変えない。
3. 本文に合うのが検査器なら、期待結果を規範から書き直す。PRに、本文のどの文によるかを書く。検査器の出力を貼って直さない（[CONF-01](spec/common/v1alpha1/04-conformance.md)）。
4. 本文が曖昧または矛盾していて決められないなら、仕様の欠陥のissueにする。期待結果も本文も、どちらかに合わせて黙って直さない。草案の版なら本文を直し、公開した版なら[制限](docs/limitations.md)に書いて次の版で直す。

## 検査

```sh
python scripts/verify.py
python -m unittest discover -s tests -v
```

- このリポジトリのCIは、仕様の資料の自己整合の検査である。schemaの検査、固定期待値の整合、例の限定的な検査、リンクの検査を行う。汎用の検査器ではない。
- CIと`verify.py`の成功を、「すべての仕様に適合済み」と表示しない。検査の範囲は[制限](docs/limitations.md#検証の境界)にある。
- ケースを加えるときは、規範の該当箇所をレビューする。

## GitHub Actions の依存の固定

ワークフローが使う Actions は、`.github/workflows/actions.lock` に記録したコミットで実行されます（[Workflow dependency lockfiles](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles)、[loj-spec#249](https://github.com/law-of-japan/loj-spec/issues/249)）。このファイルは `gh actions-lock` が生成するもので、手で編集しません。

- 準備：`gh extension install github/gh-actions-lock`
- ワークフローを加えたとき、`uses:` を変えたとき：リポジトリの根で `gh actions-lock` を実行し、ワークフローと `actions.lock` の変更を同じPRに含めます。`@v4` のような参照は、`@v4.4.0` のような完全なタグに書き換わります。
- 記録したコミットを上流の新しいコミットへ進めるとき：`gh actions-lock --relock` を実行します。
- `--accept-moved` は、記録したコミットが上流から消えた理由を確かめるまで使いません。
- PRでは、`verify-lockfile` ワークフローが `gh actions-lock --verify` で食い違いを検査します。手元では、`gh actions-lock --verify-local` でネットワークを使わずに確かめられます。
- レビューでは、`actions.lock` の差分で、加わった・変わった依存の `commit` と出所（`owner_id`・`repo_id`）が意図したものかを確かめます。lockfile は意図しない変更を防ぐもので、依存が安全であることを保証するものではありません。

## そのほか

- 独立した実装から矛盾が見つかった場合は、最小の入力、要件ID、期待する意味、実際の挙動を提出する。適合ケースの期待結果の疑いは、「[期待結果の確かめ方](#期待結果の確かめ方)」の報告の形による。
- AIエージェント向けの手引きは[AGENTS.md](AGENTS.md)にある。本書の規則や検査の手順を変えたときは、合わせて更新する。
- 原典の表記の変更、法令リポジトリの管理、ブランチの運用は、[リポジトリ管理ガイドライン](https://github.com/law-of-japan/loj-repository-management-guideline)で扱う。
