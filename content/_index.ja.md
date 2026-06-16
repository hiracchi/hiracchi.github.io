---
title: ""
date: 2026-06-15
type: landing

sections:
  - block: biography
    id: about
    content:
      title: プロフィール
      username: me
    design:
      columns: "2"

  - block: markdown
    id: research-overview
    content:
      title: 研究概要
      text: |
        本研究室（平野研究室）では、**タンパク質の正準分子軌道計算**の実現をメインテーマとし、その目的を達成するためにソフトウェア開発や自動化技術の構築を行っています。
        主な研究・開発内容は以下の通りです：

        ### 1. タンパク質正準分子軌道計算の達成に向けた「ProteinDF」の開発
        タンパク質など超大規模な生体分子の電子状態を厳密に扱うため、全電子正準分子軌道計算プログラム「ProteinDF」の開発を行っています。スーパーコンピュータの計算資源を極限まで活用し、近似を最小限に抑えた高精度な分子軌道計算を可能にします。

        ### 2. 計算実行を支える自動化ワークフローシステム「QCLObot」の構築
        大規模な正準分子軌道計算の効率的な実行には、計算パラメータの設定や実行制御の最適化が不可欠です。本研究室では、計算の自動化・投入・エラー自己回復を行うシステム「QCLObot」を開発し、複雑な計算ワークフローの効率化を実現しています。

        ### 3. 超並列・高性能計算（HPC）技術の探求
        「ProteinDF」を用いた大規模計算を支えるため、GPUやメニーコアプロセッサなど最新の計算機アーキテクチャへの対応や並列最適化技術の研究を行っています。
    design:
      columns: "1"

  - block: collection
    id: projects
    content:
      title: プロジェクト
      text: "現在進めている主要な研究プロジェクトおよび開発ソフトウェアです。"
      filters:
        folders:
          - projects
    design:
      view: card
      columns: "2"

  - block: collection
    id: publications
    content:
      title: 主要な業績
      text: ""
      filters:
        folders:
          - publication
    design:
      view: citation
      columns: "1"

  - block: collection
    id: posts
    content:
      title: お知らせ
      text: ""
      filters:
        folders:
          - post
    design:
      view: card
      columns: "1"

  - block: markdown
    id: contact
    content:
      title: 連絡先
      text: |
        共同研究、進学の相談、その他お問い合わせは、以下の連絡先またはメールにてお気軽にご連絡ください。

        - **所属・住所**: 〒140-0011 東京都品川区東大井8-14-5 東京都立産業技術高等専門学校 品川キャンパス
        - **E-mail**: `your-email@example.com`
        - **オフィスアワー**: 平日 9:00 - 17:00
    design:
      columns: "1"
---

