# Hirano Lab Website (Hugo + Hugo Blox)

このリポジトリは Hugo Blox Builder を使った研究室サイトです。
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
```

## 多言語構成

- 言語設定: `config/_default/languages.toml`
- 日本語トップ: `content/_index.ja.md`
- 英語トップ: `content/_index.en.md`
- 著者プロフィール:
	- `content/authors/me/_index.ja.md`
	- `content/authors/me/_index.en.md`

ヘッダー/フッターの言語スイッチャーは `config/_default/params.toml` で有効化しています。

## GitHub Pages デプロイ

`main` ブランチへ push すると、`.github/workflows/hugo.yml` が実行されて GitHub Pages にデプロイされます。

GitHub 側の設定:
1. Settings > Pages
2. Source を `GitHub Actions` に設定