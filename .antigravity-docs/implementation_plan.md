# 研究者ポータルサイトの構築計画 (Researcher Portal Site Implementation Plan)

研究者（平野 俊行 准教授）としての実績や活動を効果的に発信するためのポータルサイト構築プランです。
学術的な信頼性とアクセシビリティを高めるため、日本語・英語の多言語対応を維持しつつ、HugoBlox (Academic) の機能を活かした構成にします。

---

## 1. ポータルサイトに掲載する推奨項目リスト

研究者のポータル（ポートフォリオ）サイトとして、一般的に必要とされる項目と、本サイトでの配置計画は以下の通りです。

| 項目名 | 内容 | サイト内での表現方法 |
| :--- | :--- | :--- |
| **1. 自己紹介 / プロフィール (About Me)** | 氏名、所属、職位、学位、略歴、所属学会など。 | トップページのメインセクション。`biography` ブロックを用いて、写真、ソーシャルリンク（GitHub, Researchmap, Google Scholar等）、学歴（Education）を一体表示します。 |
| **2. 研究分野 / テーマ (Research Interests)** | 並列量子化学計算、HPC（高性能計算）、ソフトウェア開発など、現在取り組んでいる主要な研究テーマの概要。 | トップページの概要セクションに視覚的なカード、または概要テキストとして配置します。 |
| **3. プロジェクト / ソフトウェア (Projects)** | 開発しているソフトウェア（`ProteinDF`, `QCLObot` 等）や、獲得している競争的資金（科研費等）。 | `projects` フォルダ内のコンテンツをカード形式（`collection` ブロック）で一覧表示します。 |
| **4. 研究業績 (Publications)** | 学術論文（査読あり・なし）、国際会議発表、国内学会発表、著書など。 | 各論文を `publication` フォルダに個別登録し、トップページや専用ページでリスト表示します。 |
| **5. お知らせ / 新着情報 (News & Updates)** | 論文採択、学会発表予定、受賞、イベント等の最新情報。 | `post` フォルダを用いてブログ形式で管理し、トップページに最新数件を表示します。 |
| **6. 連絡先 (Contact)** | 研究室の場所、メールアドレス（スパム対策付き）、オフィスアワーなど。 | トップページ下部の `contact` ブロックで綺麗にレイアウトします。 |

---

## 2. 提案する変更点 (Proposed Changes)

HugoBlox (Academic) の仕様に基づき、多言語（日・英）に対応した形で各セクションを追加・整理します。

### `config` (設定)

#### [MODIFY] [languages.toml](file:///Volumes/SSD_CrucialP3/home/toshi/work/dev/hiracchi.github.io/config/_default/languages.toml)
- ナビゲーションメニューに「研究業績 (Publications)」「お知らせ (News)」「連絡先 (Contact)」を追加し、日・英それぞれの表示順（`weight`）を調整します。

---

### `content` (コンテンツ)

#### [MODIFY] [content/_index.ja.md](file:///Volumes/SSD_CrucialP3/home/toshi/work/dev/hiracchi.github.io/content/_index.ja.md)
#### [MODIFY] [content/_index.en.md](file:///Volumes/SSD_CrucialP3/home/toshi/work/dev/hiracchi.github.io/content/_index.en.md)
- トップページのセクション構成を刷新します。
  1. **Biography / Profile セクション**: `biography` ブロックを導入し、プロフィール情報を表示。
  2. **Research Interests (研究概要) セクション**: `markdown` ブロックを用いて簡潔かつ美しい見出しと概要を設置。
  3. **Projects (プロジェクト) セクション**: 既存の `collection` ブロックを活用（ProteinDF, QCLObot）。
  4. **Publications (研究業績) セクション**: `collection` ブロックを追加し、最新の論文を表示。
  5. **News (新着情報) セクション**: `collection` ブロックを追加し、最新の活動状況を表示。
  6. **Contact (連絡先) セクション**: `contact` ブロックを追加。

#### [MODIFY] [content/authors/me/_index.ja.md](file:///Volumes/SSD_CrucialP3/home/toshi/work/dev/hiracchi.github.io/content/authors/me/_index.ja.md)
#### [MODIFY] [content/authors/me/_index.en.md](file:///Volumes/SSD_CrucialP3/home/toshi/work/dev/hiracchi.github.io/content/authors/me/_index.en.md)
- `interests`（研究関心）、`education`（学歴・職歴）、`social`（外部IDリンク：Researchmap, ORCID, Google Scholar, GitHub 等）のメタデータを追加します。
- プロフィール文（日・英）を拡充します。

#### [MODIFY] [content/projects/proteindf.md](file:///Volumes/SSD_CrucialP3/home/toshi/work/dev/hiracchi.github.io/content/projects/proteindf.md)
- `ProteinDF`（タンパク質分子軌道計算プログラム）の紹介ページの下書きを作成（下書き解除 `draft = false`）。

#### [NEW] [content/projects/qclobot.md](file:///Volumes/SSD_CrucialP3/home/toshi/work/dev/hiracchi.github.io/content/projects/qclobot.md)
- `QCLObot`（量子化学計算自動化・支援システム）の紹介ページの下書きを作成。

#### [NEW] [content/publication/paper1/index.md](file:///Volumes/SSD_CrucialP3/home/toshi/work/dev/hiracchi.github.io/content/publication/paper1/index.md)
- 代表的な学術論文（または学会発表）のダミーデータ（叩き台）を作成し、多言語対応の構成を示します。

#### [NEW] [content/post/welcome/index.md](file:///Volumes/SSD_CrucialP3/home/toshi/work/dev/hiracchi.github.io/content/post/welcome/index.md)
- サイト開設などを知らせる最初のお知らせ記事を作成。

---

## 3. 動作検証プラン (Verification Plan)

### 自動テスト / ビルド
- ローカル環境で `hugo` を実行し、ビルドエラーや警告が出ないことを確認します。
  ```bash
  hugo
  ```

### 手動確認
- `hugo server` を起動し、ブラウザで以下の点を確認します。
  - 日本語（`localhost:1313/`）と英語（`localhost:1313/en/`）の各言語でナビゲーションメニュー、プロフィール、各セクションが正しく表示されること。
  - プロフィール内のソーシャルアイコン、プロジェクトカード、論文リンクが崩れずに配置されていること。
  - プロフィール内の学歴（Education）タイムラインが正しく出力されていること。
