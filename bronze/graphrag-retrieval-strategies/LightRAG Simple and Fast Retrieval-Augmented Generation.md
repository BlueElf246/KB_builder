---
title: "LightRAG: Simple and Fast Retrieval-Augmented Generation"
source: "https://graphrag.com/appendices/research/2410.05779"
author:
  - "[[Zirui Guo]]"
published: 2024-10-08
created: 2026-12-09
description: ""
tags:
  - "clippings"
  - "graphrag"
  - "retrieval"
---
[arXiv:2410.05779](http://arxiv.org/abs/2410.05779v3) \[ cs.IR, cs.AI \] [github:HKUDS/LightRAG](https://github.com/HKUDS/LightRAG)

## Abstract

> Retrieval-Augmented Generation (RAG) systems enhance large language models (LLMs) by integrating external knowledge sources, enabling more accurate and contextually relevant responses tailored to user needs. However, existing RAG systems have significant limitations, including reliance on flat data representations and inadequate contextual awareness, which can lead to fragmented answers that fail to capture complex inter-dependencies. To address these challenges, we propose LightRAG, which incorporates graph structures into text indexing and retrieval processes. This innovative framework employs a dual-level retrieval system that enhances comprehensive information retrieval from both low-level and high-level knowledge discovery. Additionally, the integration of graph structures with vector representations facilitates efficient retrieval of related entities and their relationships, significantly improving response times while maintaining contextual relevance. This capability is further enhanced by an incremental update algorithm that ensures the timely integration of new data, allowing the system to remain effective and responsive in rapidly changing data environments. Extensive experimental validation demonstrates considerable improvements in retrieval accuracy and efficiency compared to existing approaches. We have made our LightRAG open-source and available at the link: https://github.com/HKUDS/LightRAG
