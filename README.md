# Toshiyuki Hirano Research Portal (Hugo + Hugo Blox)

このリポジトリは Hugo Blox Builder を使った平野 敏行の研究者ポータルサイトです。
日本語/英語の多言語切り替えに対応しています。

## ローカル開発

前提:
- [mise](https://mise.jdx.dev/) (推奨)
- または Hugo Extended / Node.js / Go を手動でインストール

開発環境のセットアップ (mise を使う場合):

```bash
mise install
npm install
```

ローカルサーバーの起動:

```bash
hugo server -D
```

公開用ビルド:

```bash
hugo --gc --minify
npx pagefind --site public  # サイト内検索の索引を作成
```

`hugo server` ではサイト内検索は動きません（索引は上の手順で作る `public/pagefind/` にあるため）。

## 多言語構成

- 言語設定: `config/_default/languages.toml`
- 日本語トップ: `content/_index.ja.md`
- 英語トップ: `content/_index.en.md`
- 著者プロフィール・経歴・学歴（`resume-biography` と `resume-experience` ブロックが参照）:
	- `data/authors/me.yaml`（英語・既定）
	- `data/ja/authors/me.yaml`（日本語で上書き）
- 研究業績（査読付き論文・会議録・著書）: `content/publication/<slug>/index.{ja,en}.md`（Google Drive の研究業績リストから生成し、DOI と巻号は Crossref で補完）
- 講演・その他の業績: `content/talks/index.{ja,en}.md`（同じ研究業績リストから生成）
- 生成の手順: `scripts/README.md`

ヘッダー/フッターの言語スイッチャーは `config/_default/params.toml` で有効化しています。

## GitHub Pages デプロイ

`main` ブランチへ push すると、`.github/workflows/hugo.yml` が実行されて GitHub Pages にデプロイされます。

GitHub 側の設定:
1. Settings > Pages
2. Source を `GitHub Actions` に設定
## デザイン

Hugo Blox の既定ブロックは使わず、独自のテーマ・フォント・ブロックで組んでいます。

- 配色: `data/themes/orbital.yaml`（分子軌道の位相色。正 = 青、負 = 赤）
- 書体: `data/fonts/plex.yaml`（IBM Plex Sans JP）
- ブロック:
	- `layouts/_partials/hbx/blocks/orbital-hero/`（名前・所属と等値線の図）
	- `layouts/_partials/hbx/blocks/cv/`（左に見出し、右に内容を置く CV 形式。本文・年表・経歴・学歴・研究業績・お知らせ）
- 等値線の図: `layouts/_partials/orbital/figure.html`（模式的な分子軌道の等値線を描いた SVG）
- スタイル: `assets/css/hbx/blocks/orbital/style.css`

`hugo server` の実行中に新しい Tailwind クラスを使い始めた場合は、サーバーを再起動しないと CSS に反映されません。
