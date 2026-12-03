# DDR-038 再構築報告を残して版パッケージの版を上げる

2026-12-03採用（[判断の記録](https://github.com/law-of-japan/loj-spec/issues/238#issuecomment-7379775016)）。[DDR-020](020-rebuild.md)の再構築の手順に加え、再構築後の記録版と仕様の版の関係をここで扱う。

## これから再構築するRecord

旧commitからRevisionへの対応は、旧リポジトリを指すリンクから引き続き使う。原典と旧本文の差も残り、未再構築の改正（`pending`）があれば報告を外す時点も決まらない。そこで正本の再構築報告を残す。報告を外しても既存の版パッケージを移す問題は残る。

[公開したREB-01](../../spec/loj-rebuild/v1alpha1/01-rebuild.md)は`loj/v1alpha2`を指定する。対応表にそのまま`loj/v1alpha3`の行を足すとこの指定に反する。[再構築報告v1alpha2](../../spec/loj-rebuild/v1alpha2/01-rebuild.md)で同じ組の版を使うこととし、組8〜10を設ける。履歴マニフェストと再構築報告の項目は変えない。

再構築報告の検査で版パッケージが指定と異なる場合、対応表にない組になる。各ファイルの版が既知でも[VAL-04](../../spec/common/v1alpha2/03-validation.md)によって処理不能であり、結果は未完了である。

## 既に再構築したRecord

同じ記録版で複数の版パッケージの仕様を混ぜると、共通の型とL2の適合をどの版で判定するかを一つの組で決められない。全Revisionの版パッケージを一つのcommitで移す方針とした。移すまでは組7でも字体注記と登録台帳のv1alpha2を併用できる。

[CHG-01・02](../../spec/common/v1alpha2/07-changes.md)では意味ASTの`schemaVersion`も比較するため、`format`では移せない。`migration`には移行先の規範にASTの対応表が要る。公開済みの`loj/v1alpha3`に対応表を足すと変更検査の判定が変わる。そこで`loj/v1alpha2`と`loj/v1alpha3`の両方からの対応表を次の`loj/v1alpha4`で定める（[#241](https://github.com/law-of-japan/loj-spec/issues/241)）。この判断だけでは移行できない。
