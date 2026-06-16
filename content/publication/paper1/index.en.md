---
title: "Accelerating All-Electron Calculations of Proteins Using Massively Parallel Quantum Chemistry Software"
authors:
  - me
  - "Taro Yamada"
  - "Hanako Sato"
date: "2026-06-01T00:00:00Z"
hugoblox:
  ids:
    doi: "10.1000/xyz123"
publishDate: "2026-06-01T00:00:00Z"
publication_types: ["article-journal"]
publication:
  name: "Journal of Computational Chemistry Japan"
  short_name: "JCCJ"
abstract: "This paper presents a novel approach to significantly enhance the parallel computing performance of all-electron molecular orbital calculations for large biomolecules, specifically proteins. We evaluate the parallel efficiency of the ProteinDF software package on high-performance computing platforms and propose a new dynamic load-balancing algorithm designed for large-scale calculations utilizing thousands of CPU cores."
summary: "A paper proposing a dynamic load-balancing algorithm for all-electron DFT calculations of proteins using ProteinDF."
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

### Summary
In this research, we optimized the parallel processing framework of ProteinDF to achieve high-accuracy DFT calculations for large biomolecules. By introducing a dynamic thread and process allocation scheme to the molecular orbital integration step, we resolved major communication bottlenecks, demonstrating notable speedups especially for systems exceeding tens of thousands of atoms.
