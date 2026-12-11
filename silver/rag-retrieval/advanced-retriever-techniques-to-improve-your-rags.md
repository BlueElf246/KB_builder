---
doc_id: advanced-retriever-techniques-to-improve-your-rags
title: "Advanced Retriever Techniques to Improve Your RAGs"
bronze: "bronze/Advanced Retriever Techniques to Improve Your RAGs.md"
bronze_sha1: 8d8f7d522008
source_url: https://towardsdatascience.com/advanced-retriever-techniques-to-improve-your-rags-1fac2b86dd61/
doc_type: article
topic: rag-retrieval
topics_secondary: [knowledge-graphs]
language: en
indexed: 2026-12-09
---

# Advanced Retriever Techniques to Improve Your RAGs

Bài của Damian Gil trên Towards Data Science hướng dẫn 4 kỹ thuật retriever của LangChain trên một RAG về review phim John Wick: Naive, Parent Document, Self Query và Contextual Compression (reranking). Bài đi từ việc dựng vector store bằng Chroma, so sánh cách lấy top-K, lọc theo metadata, tái xếp hạng bằng cross-encoder của Cohere, và gợi ý dùng RAGAS + LangSmith để đánh giá RAG.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Master Advanced Information Retrieval: Cutting-edge Techniques to Optimize the Selection of Relevant Documents with Langchain to Create Excellent RAGs | L12-15 | prose | Subtitle of the article, announcing advanced information-retrieval techniques built with LangChain to select relevant documents for RAGs. | skip: tiêu đề phụ |
| s2 | Content Table | L16-21 | prose | Table of contents linking Introduction, Vectore Store Creation, the four retriever methods (Naive, Parent Document, Self Query, Contextual Compression) and Conclusion. | skip: mục lục |
| s3 | Introduction | L22-75 | prose, list, image | Defines the three R-A-G acronyms (Retrieval, Augmented, Generation), states the post covers only the Retrieval step, introduces the vector store as a vector database built with transformers, and lists the four methods (Naive, Parent Document, Self-Query, Contextual Compression) with a link to the GitHub project. | [[advanced-retriever-techniques#RAG và bước Retrieval]] |
| s4 | Vectore Store Creation | L76-147 | prose, image, code:text | Builds the John Wick review use case: CSV files are read with `CSVLoader` (metadata columns Review_Date, Review_Title, Review_Url, Author, Rating; Movie_Title added and Rating cast to int) and stored in a Chroma vector store using `OpenAIEmbeddings(model="text-embedding-3-small")`. | [[advanced-retriever-techniques#Dựng vector store với dữ liệu John Wick]] |
| s5 | Method: Naive Retriever | L148-265 | prose, image, code:text, list | The simplest method: the query is embedded with the same transformer, cosine/distance similarity ranks chunks and the top K are returned. Shows how to configure top K plus the score-threshold and MMR variants, then assembles the full RAG with a prompt template, ChatOpenAI and an LCEL chain. | [[advanced-retriever-techniques#Naive Retriever]] |
| s6 | Method: Parent Document Retriever | L266-373 | prose, list, image, code:text | Splits parent chunks into child chunks so small chunks give precision while parents keep context: only child chunks are embedded in the vector store, parents are kept in `InMemoryStore`, and top-K child matches return their parents. Shows `ParentDocumentRetriever` with `RecursiveCharacterTextSplitter(chunk_size=200)` and counts 75 parent vs 3701 child chunks. | [[advanced-retriever-techniques#Parent Document Retriever]] |
| s7 | Method: Self Query Retriever | L374-404 | prose, list | Filters chunks by metadata before computing similarity, cutting computational and time cost. Illustrates with a leisure-offers example whose metadata is Date, price and place (price under $50, in California) and names the two steps: Query Constructor and Query Translater. | [[advanced-retriever-techniques#Self Query Retriever]] |
| s8 | Method: Self Query Retriever › Query Constructor | L405-420 | prose, list | Uses an LLM to decide which metadata filters to apply; the prompt holds three parts — Context, Metadata and Query. The LLM output cannot go straight into the database, so a Query Translater is needed. | [[advanced-retriever-techniques#Query Constructor]] |
| s9 | Method: Self Query Retriever › Query Translater | L421-531 | prose, image, code:text, list | The Query Translater (ChromaTranslator for Chroma) turns the LLM's Query + Filter output into the database query format. Shows the metadata list built with AttributeInfo (Movie_Title, Review_Date, Review_Title, Review_Url, Author, Rating 1-10), the SelfQueryRetriever configured with ChromaTranslator, and an example where the naive chain answers "I don't know the answer." but the self-query chain summarises John Wick 3 reviews scoring above 7. | [[advanced-retriever-techniques#Query Translater]] |
| s10 | Method: Contextual Compression Retriever (Reranking) | L532-629 | prose, list, image, code:text | Two steps: a Bi-Encoder retrieves top-K chunks, then a cross-encoder (Cohere, `CohereRerank(top_n=3)`) rescores the query against each chunk and keeps the best. Wrapped in `ContextualCompressionRetriever(base_compressor=..., base_retriever=naive_retriever)`; in the example, document 16 moves from 3rd to 1st after reranking. | [[advanced-retriever-techniques#Contextual Compression Retriever (Reranking)]] |
| s11 | Conclusion | L630-648 | prose | The retriever choice depends on the case; when unsure which retriever to use, evaluate RAGs with libraries — the post recommends RAGAS combined with LangSmith. | [[advanced-retriever-techniques#Kết luận]] |
