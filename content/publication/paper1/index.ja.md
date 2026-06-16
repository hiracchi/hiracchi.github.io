---
title: "並列量子化学計算プログラムを用いたタンパク質全電子計算の高速化"
authors:
  - me
  - "山田 太郎"
  - "佐藤 花子"
date: "2026-06-01T00:00:00Z"
hugoblox:
  ids:
    doi: "10.1000/xyz123"
publishDate: "2026-06-01T00:00:00Z"
publication_types: ["article-journal"]
publication:
  name: "Journal of Computational Chemistry Japan"
  short_name: "JCCJ"
abstract: "本論文では、生体高分子、特にタンパク質を対象とした全電子分子軌道計算の並列処理パフォーマンスを大幅に向上させる新しいアプローチを提案します。超並列コンピューティングシステム上での並列量子化学計算プログラム ProteinDF の並列化効率を評価し、数千個のCPUコアを用いた大規模並列計算における新しい負荷分散手法について論じます。"
summary: "ProteinDF を用いたタンパク質全電子DFT計算の負荷分散アルゴリズムに関する論文。"
featured: true
tags:
  - ProteinDF
  - DFT
  - HPC
links:
  - type: pdf
    url: "https://example.com/paper.pdf"
  - type: code
    url: "https://github.com/hiracchi"
---

### 概要
本研究では、大規模生体分子に対する高精度DFT計算の実現に向け、並列処理の最適化を行いました。従来の負荷分散アルゴリズムにおけるボトルネックを解消するため、局所分子軌道の積分計算ステップにおいて動的なスレッド・プロセス割り当て機構を導入し、特に数万原子規模の系で顕著な高速化を実証しました。
