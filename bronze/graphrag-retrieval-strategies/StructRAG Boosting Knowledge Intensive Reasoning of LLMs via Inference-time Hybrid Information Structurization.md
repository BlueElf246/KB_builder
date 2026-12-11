---
title: "StructRAG: Boosting Knowledge Intensive Reasoning of LLMs via\n  Inference-time Hybrid Information Structurization"
source: "https://graphrag.com/appendices/research/2410.08815"
author:
  - "[[Zhuoqun Li]]"
published: 2024-10-11
created: 2026-12-09
description: ""
tags:
  - "clippings"
  - "graphrag"
  - "retrieval"
---
[arXiv:2410.08815](http://arxiv.org/abs/2410.08815v2) \[ cs.CL, cs.AI \] [github:Li-Z-Q/StructRAG](https://github.com/Li-Z-Q/StructRAG)

## Abstract

> Retrieval-augmented generation (RAG) is a key means to effectively enhance large language models (LLMs) in many knowledge-based tasks. However, existing RAG methods struggle with knowledge-intensive reasoning tasks, because useful information required to these tasks are badly scattered. This characteristic makes it difficult for existing RAG methods to accurately identify key information and perform global reasoning with such noisy augmentation. In this paper, motivated by the cognitive theories that humans convert raw information into various structured knowledge when tackling knowledge-intensive reasoning, we proposes a new framework, StructRAG, which can identify the optimal structure type for the task at hand, reconstruct original documents into this structured format, and infer answers based on the resulting structure. Extensive experiments across various knowledge-intensive tasks show that StructRAG achieves state-of-the-art performance, particularly excelling in challenging scenarios, demonstrating its potential as an effective solution for enhancing LLMs in complex real-world applications.
