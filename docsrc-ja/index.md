# RK3588 ビジョンデプロイメントキット

**セットアップの2週間を、まるごと省略。** 本キットは Rockchip RK3588
向けに実機検証済みの ONNX → RKNN デプロイメントパイプラインです。
変換済みモデル成果物、実測されたバージョン対応表、演算子単位の CPU
フォールバックデータ、そして実ハードウェアでの計測値が入っています。
エミュレータでも、データシートの転記でもありません。

このドキュメントは**無料かつ完全版**です。まず全部読んで、数値を
確認して、無料サンプルを動かしてください。有料パッケージの中身は、
実行可能な成果物、全量の生計測データ、調整済み変換スクリプトです。

## 内容比較

| | 無料（本サイト＋サンプル） | Starter（$79） | Complete（$115） |
|---|---|---|---|
| 完全なドキュメント（手法・対応表・結果・失敗記録） | ✅ | ✅ | ✅ |
| MobileNetV2 一式サンプル（FP＋INT8 成果物） | ✅ | ✅ | ✅ |
| 変換パイプライン（全モデル） | — | ✅ | ✅ |
| 変換済み成果物 12 点（FP＋INT8） | — | ✅ | ✅ |
| サンプル実装（分類・検出・顔） | — | ✅ | ✅ |
| OCR＋自前モデル用サンプル | — | — | ✅ |
| 生計測レポート全量（25 件） | — | — | ✅ |
| 変換ノート・キャリブレーション詳細 | — | — | ✅ |
| アップデート期間 | — | 6 か月 | 12 か月 |

## 計測環境

本サイトの数値はすべて、記録された同一構成で計測されています。

- **SoC／ボード：** Rockchip RK3588
- **OS：** Ubuntu 22.04.5 LTS、カーネル 6.1.118
- **ランタイム：** librknnrt 2.3.2 ・ **ドライバ：** rknpu 0.9.8
- **変換：** rknn-toolkit2 2.3.2（x86_64 ホスト）

正確なバージョンの組み合わせは[バージョン対応表](version-matrix.md)、
計測プロトコルは[ベンチマーク](benchmarks.md)を参照してください。
対応表の範囲外で測った数値には、その旨を明記します。

## 自分でやればいいのでは？

できます。公式ガイドも無料です。ただし、そこには次のものは
ありません。

- **ハードウェアで検証済みの成果物**（SHA-256 ハッシュ付き）。
- **失敗の記録**——どの INT8 キャリブレーションが検出器の信頼度を
  静かに潰すか、どの成果物がコンパイラのメモリ計画の都合で 18 MB に
  膨らむか、どの演算子がどれだけ CPU に落ちるか。
  [既知の問題](known-issues.md)参照。
- **一式で動作することが分かっているバージョン対応表**。
  ツールキット/ドライバ/ランタイムの不一致デバッグに3日溶かす代わり
  に済みます。

このパッケージが売っているのは、その2週間です。すでに費やしました。

## 購入

- [無料サンプル $0](https://edgemodellab.gumroad.com/l/jxvowh?utm_source=docsite&utm_medium=referral&utm_campaign=rk3588-kit) ・ [Starter $79](https://edgemodellab.gumroad.com/l/mygom?utm_source=docsite&utm_medium=referral&utm_campaign=rk3588-kit) ・ [Complete $115](https://edgemodellab.gumroad.com/l/arxffz?utm_source=docsite&utm_medium=referral&utm_campaign=rk3588-kit)、Gumroad（EdgeModelLab ストア）
- 無料サンプル：上記 GitHub リポジトリ（MobileNetV2 フルパイプライン）
- サポートと14日返金（対応表内の構成でドキュメント通りに動かない
  場合）は[FAQ](faq.md)参照。

```{toctree}
:hidden:
:maxdepth: 2

quickstart
version-matrix
benchmarks
known-issues
faq
```

```{raw} html
<p><strong>言語：</strong> <a href="../" onclick="sessionStorage.setItem('lang-chosen','1')">English</a> &middot; <a href="../zh/" onclick="sessionStorage.setItem('lang-chosen','1')">简体中文</a> &middot; 日本語</p>
```
