---
title: ""
date: 2026-06-15
type: landing

sections:
  - block: biography
    id: about
    content:
      title: Profile
      username: me
    design:
      columns: "2"

  - block: markdown
    id: research-overview
    content:
      title: Research Overview
      text: |
        Our research group (Hirano Lab) focuses on **canonical molecular orbital calculations of proteins** as our primary scientific target. To achieve this breakthrough, we develop advanced software and automation platforms:

        ### 1. Developing "ProteinDF" for High-Accuracy Protein Calculations
        To perform rigorous all-electron molecular orbital calculations on entire protein molecules, we develop the massively parallel quantum chemistry software "ProteinDF". Our code leverages supercomputers to obtain canonical molecular orbitals without relying on severe approximations.

        ### 2. Streamlining Simulations with the "QCLObot" Automation System
        Achieving complex protein calculations requires complex setup and execution control. We build "QCLObot," an intelligent automation and execution support bot, to manage job generation, scheduling, and autonomous error recovery.

        ### 3. Harnessing High-Performance Computing (HPC)
        To support the heavy computational requirements of protein molecular orbital calculations, we study parallel optimization and porting techniques for modern heterogeneous architectures such as GPUs and many-core processors.
    design:
      columns: "1"

  - block: collection
    id: projects
    content:
      title: Projects
      text: "Key research projects and software tools we develop."
      filters:
        folders:
          - projects
    design:
      view: card
      columns: "2"

  - block: collection
    id: publications
    content:
      title: Publications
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
      title: News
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
      title: Contact
      text: |
        For questions regarding collaboration, student admission, or other inquiries, please feel free to reach out using the details below.

        - **Affiliation & Address**: Tokyo Metropolitan College of Industrial Technology, Shinagawa Campus, 8-14-5 Higashi-Ohi, Shinagawa, Tokyo 140-0011, Japan
        - **E-mail**: `your-email@example.com`
        - **Office Hours**: Weekdays 9:00 - 17:00
    design:
      columns: "1"
---

