# scripts

サイトのコンテンツを生成するスクリプトです。どれも Python の標準ライブラリだけで動きます。

## 研究業績・講演の更新（`achievements/`）

元データは Google Drive の `10_work/9999_CV/` にある研究業績リスト（`YYYYMMDD_研究業績リスト.md`）です。

```bash
# 1. 研究業績リストを区分ごとの JSON にする
python3 -I scripts/achievements/parse_list.py <研究業績リスト.md> scripts/achievements/cache/list.json

# 2. 査読付き論文・会議録・著書の DOI と巻号を Crossref で補う（ネットワークが必要、数分かかる）
python3 -I scripts/achievements/crossref.py scripts/achievements/cache/list.json scripts/achievements/cache/publications.json

# 3. ページを生成する
python3 -I scripts/achievements/gen_publications.py scripts/achievements/cache/publications.json content/publication
python3 -I scripts/achievements/gen_talks.py scripts/achievements/cache/list.json content/talks
```

- `cache/` には照合済みのデータを置いています。生成の仕方だけを変えたいときは、手順 3 だけを実行すれば済みます。
- `gen_publications.py` は論文ごとのフォルダを作り直します。一覧ページ（`content/publication/_index.*.md`）は消しません。
- 業績リストの誤記は、`gen_publications.py` の `CORRECTIONS` に追加すると生成時に直ります。
- 生成後は `git diff` で変更を確認してください。

## 等値線の図（`orbital_figure.py`）

トップページの分子軌道の模式図（SVG）を描きます。原子の位置や等値線の値はスクリプト冒頭で変えられます。

```bash
python3 -I scripts/orbital_figure.py layouts/_partials/orbital/figure.html
```
