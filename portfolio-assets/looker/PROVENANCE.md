# looker ポートフォリオ代表画像

## ファイル

- `looker-main.png` — 主画像（メイン）
- `looker-dryrun.png` — 補足画像（ドライラン実行画面）

## 出典・再現手順

- 撮影対象: Looker CLI（`target/release/Looker`、macOS arm64）による Record フォルダ整理の実実行結果
- 撮影対象版/SHA: `master` @ `183b90749fb7c3aad1612b4418f222162416e598`（2026-09-27 時点の最新コミット。`cargo build --release` でビルドしたローカルバイナリ。GitHub Release の公開版と同一ソース）
- 撮影対象データ: 使い捨ての合成デモフォルダ `/Users/rebui/looker-demo`（実際の個人記録は不使用。`setup-looker-demo.sh` で再生成可能）
- 撮影方法:
  1. `script(1)` で疑似端末の typescript（ANSI 色付き生ログ）を取得 → `looker-main.typescript` / `looker-dryrun.typescript` として保存
  2. `render.py` で typescript をターミナル風 HTML に変換
  3. Google Chrome `--headless=new --force-device-scale-factor=2 --window-size=1920,1120` でスクリーンショット
  4. 画像外周の背景余白のみをトリミング（内容の改変なし）
- 再現コマンド例:

  ```bash
  # 1. デモフォルダ作成（実際の個人記録は使わない）
  bash portfolio-assets/looker/setup-looker-demo.sh

  # 2. Looker をビルド
  cargo build --release

  # 3. 主画像: apply 実行を typescript 採取
  script -q /tmp/looker-main.typescript \
    target/release/Looker --record-path /Users/rebui/looker-demo --apply --yes --verbose

  # 4. 補足: dry-run（--apply なし）を typescript 採取
  script -q /tmp/looker-dryrun.typescript \
    target/release/Looker --record-path /Users/rebui/looker-demo --verbose

  # 5. typescript → HTML → PNG（render.py + headless Chrome、上記撮影方法参照）
  ```

- 撮影日: 2026-11-25

## 仕様

- `looker-main.png`: 3840 x 2128 px（約 16:9、PNG）。`--apply --yes --verbose` の実行画面。分類・リネーム計画（✎/⇢ 行）→ フォルダ作成・ファイル移動の進捗ログ → 処理サマリ → 整理後フォルダ一覧まで 1 画面に収録
- `looker-dryrun.png`: 3840 x 1032 px（横長、PNG）。`--apply` なしのドライラン実行画面。同一の計画出力の末尾に「--apply を付けると、上記の変更を適用します。」と表示され、適用前のプレビューであることが判別できる
- 端末ウィンドウのモック装飾（信号機ボタン・タイトルバー）のみ。ブラウザ/OS UI なし。実際の CLI 出力をそのまま描画しており、未実装 UI・架空の実行結果は含まない
- dry-run と apply の違いは実際のフラグ差（`--apply --yes` の有無）に基づく。デモフォルダ以外への適用は行っていない

## alt / caption 案

- main alt: `Looker CLI を --apply --yes --verbose で実行した画面。スクリーンショット・画面収録・音声メモの振り分けとリネーム計画、フォルダ作成とファイル移動の進捗ログ、処理サマリ、整理後のフォルダ一覧が表示されている`
- main caption: `Looker による Record フォルダ整理の適用実行（合成デモデータ）`
- supplement alt: `Looker CLI のドライラン実行画面。同じ整理計画のプレビューと「--apply を付けると変更を適用します」という案内が表示されている`
- supplement caption: `Looker のドライラン（適用前プレビュー）`

## 権利・公開境界

- すべて自作の CLI 出力と合成デモデータで構成され、個人情報・秘密・非公開プロジェクト/パス・許諾不明の第三者素材は含まない
- 表示されるパス `/Users/rebui/looker-demo` は撮影用に作成した使い捨てデモフォルダであり、実在の個人記録ではない
- ソースコードはプライベートリポジトリ rebuildup/Looker の `master` ブランチ。画像はポートフォリオ紹介目的の利用を想定し、掲載可否の最終判断は監督側で行う
