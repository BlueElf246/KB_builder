---
doc_id: book
title: "Book"
bronze: "bronze/book.md"
bronze_sha1: 7156f7d4c627
source_url: https://example.com/book
doc_type: book
topic: t
topics_secondary: []
language: en
indexed: 2026-12-02
---

# Book

Fixture verify.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Chapter 1 | L5-27 | prose, table, code:sql, code:python, code:bash | Ingests 3,000 rows into `stg_orders`; `load_fact` writes fact_orders. | [[a#Chương 1]] |
| s2 | About the Authors | L28-31 | prose | Back-of-book alphabetical index of terms with page references. | skip: index |
| s3 | Colophon | L32-34 | prose | Back-of-book alphabetical index of terms with page references. | skip: index |
