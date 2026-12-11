---
doc_id: databricks-de-associate-exam-guide-2026-08
title: "Databricks Certified Data Engineer Associate — Exam Guide (August 2026)"
bronze: "bronze/Databricks Certified Data Engineer Associate Exam Guide - August 2026.md"
bronze_sha1: d17ff55ed814
source_url: Databricks-Certified-Data-Engineer-Associate-Exam-Guide-August-2026.pdf
doc_type: article
topic: de-learning-resources
topics_secondary: [data-engineering-fundamentals]
language: en
indexed: 2026-11-30
---

# Databricks Certified Data Engineer Associate — Exam Guide (August 2026)

Official Databricks exam guide (exam published 2026-05-04, guide updated 2026-08-06), converted from PDF: exam facts (45 scored questions, 90 minutes, USD 200, 2-year validity), recommended training and preparation, a 7-section outline with weights, and 10 sample questions with an answer key and explanations.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Databricks Certified Data Engineer Associate — Exam Guide | L14-17 | prose | Title page with "Provide Exam Guide Feedback" link. | skip: trang tiêu đề |
| s2 | Update Information | L18-26 | table, prose | Exam published May 4, 2026; guide updated August 6, 2026; check the guide two weeks before the exam date. | [[databricks-de-associate-exam-guide#Thông tin kỳ thi]] |
| s3 | Purpose of this Exam Guide | L27-30 | prose | Guide gives an overview to judge readiness, is updated on every exam change and covers the version live as of the effective date. | [[databricks-de-associate-exam-guide#Thông tin kỳ thi]] |
| s4 | Audience Description | L31-34 | prose | Assesses foundational data engineering on Databricks: platform/workspace/architecture, ingestion, loading, transformation and modeling, ETL with PySpark, Lakeflow Jobs, CI/CD, troubleshooting/monitoring/optimization, governance and security. | [[databricks-de-associate-exam-guide#Thông tin kỳ thi]] |
| s5 | About the Exam | L35-54 | table, prose | 45 scored multiple-choice items, up to 10 unscored, 90 minutes, USD 200 + tax, online proctored or test center, 4 languages, no aides, no prerequisite, 6 months hands-on recommended, valid 2 years; recertify every two years via Renewal Exam or full exam; unscored items not identified. | [[databricks-de-associate-exam-guide#Thông tin kỳ thi]] |
| s6 | Recommended Preparation | L55-56 | — | Heading for training, AI Prep Guide, hands-on practice, documentation. | skip: heading only |
| s7 | › Training | L57-66 | prose | Instructor-led "Data Engineering with Databricks"; 5 self-paced Databricks Academy courses (Lakeflow Connect ingestion, Lakeflow Jobs, DevOps Essentials, Spark Declarative Pipelines, Governance). | [[databricks-de-associate-exam-guide#Chuẩn bị]] |
| s8 | › AI Prep Guide - Any Databricks Exam | L67-70 | prose | AI Prep Guide turns an AI chatbot into a tutor: prime with exam guide, catch outdated answers, find weak spots, pair with hands-on practice. | [[databricks-de-associate-exam-guide#Chuẩn bị]] |
| s9 | › Hands-On Practice | L71-74 | prose | "Step 5 -- Hands-on minimum" prompt generates 6–10 hands-on tasks mapped to objectives, doable in Databricks Free Edition. | [[databricks-de-associate-exam-guide#Chuẩn bị]] |
| s10 | › Databricks Documentation | L75-78 | prose | Official docs are the most current source; use them to judge depth and avoid deprecated features. | [[databricks-de-associate-exam-guide#Chuẩn bị]] |
| s11 | Exam Outline | L79-80 | — | Heading for the 7 weighted sections. | skip: heading only |
| s12 | › Section 1: Databricks Intelligence Platform (6%) | L81-85 | prose | Core components (architecture, Delta Lake, Unity Catalog); compute services, limitations, cost models and choosing per workload. | [[databricks-de-associate-exam-guide#Đề cương 7 phần]] |
| s13 | › Section 2: Data Ingestion and Loading (21%) | L86-95 | prose | Batch/streaming/incremental patterns; COPY INTO from ADLS/S3/GCS; Auto Loader with schema enforcement/evolution (directory listing, file notification); Lakeflow Connect; JDBC/ODBC/REST in notebooks; choosing ingestion method; semi-/unstructured data. | [[databricks-de-associate-exam-guide#Đề cương 7 phần]] |
| s14 | › Section 3: Data Transformation and Modeling (22%) | L96-105 | prose | Bronze→silver cleaning; join/union types; column/row manipulation incl. explode; dedup and aggregates; 4 tuning parameters; gold objects (MV, view, streaming table, table); data quality checks. | [[databricks-de-associate-exam-guide#Đề cương 7 phần]] |
| s15 | › Section 4: Working with Lakeflow Jobs (16%) | L106-112 | prose | Control flow (retries, branching, looping); notebook/SQL/dashboard/pipeline tasks in DAG; triggers scheduled, file arrival, table update; time-based vs data-driven. | [[databricks-de-associate-exam-guide#Đề cương 7 phần]] |
| s16 | › Section 5: Implementing CI/CD (10%) | L113-119 | prose | Git folders (branches, commit, push, PR); DAB variables and overrides across dev/test/prod; deploying DABs; Databricks CLI to validate/deploy. | [[databricks-de-associate-exam-guide#Đề cương 7 phần]] |
| s17 | › Section 6: Troubleshooting, Monitoring, and Optimization (10%) | L120-127 | prose | Run history trends; Jobs UI health (statuses, DAG, run times, failure rates); skew/shuffle/spill in Spark UI; Liquid Clustering and predictive optimization; startup failures, library conflicts, OOM. | [[databricks-de-associate-exam-guide#Đề cương 7 phần]] |
| s18 | › Section 7: Governance and Security (15%) | L128-134 | prose | Managed vs external tables and conversions; GRANT/REVOKE/DENY to users, groups, service principals; column masking and row-level security; ABAC policies. | [[databricks-de-associate-exam-guide#Đề cương 7 phần]] |
| s19 | Sample Questions | L135-138 | prose | Sample questions illustrate objectives; best preparation is the full outline. | [[databricks-de-associate-exam-guide#Câu hỏi mẫu và đáp án]] |
| s20 | › Question 1 | L139-151 | prose | groupBy on customer_id with max shuffle read >5 GB vs ~400 MB median, AQE on; options: more executors, AQE skew-join, fewer shuffle partitions, salt key. | [[databricks-de-associate-exam-guide#Câu hỏi mẫu và đáp án]] |
| s21 | › Question 2 | L152-164 | prose | Rollback, audit trail and single source of truth for AI/BI; options DBFS CSV, Delta+UC, object storage only, in-memory DataFrames. | [[databricks-de-associate-exam-guide#Câu hỏi mẫu và đáp án]] |
| s22 | › Question 3 | L165-177 | prose | Audit log delivery format, latency and overwrite behavior in customer S3 bucket. | [[databricks-de-associate-exam-guide#Câu hỏi mẫu và đáp án]] |
| s23 | › Question 4 | L178-190 | prose | Compute for many concurrent ad hoc SQL analysts with fast startup and cost control. | [[databricks-de-associate-exam-guide#Câu hỏi mẫu và đáp án]] |
| s24 | › Question 5 | L191-203 | prose | Modular, versioned, CI/CD deployment of ETL pipelines. | [[databricks-de-associate-exam-guide#Câu hỏi mẫu và đáp án]] |
| s25 | › Question 6 | L204-216 | prose | Handling a database password in a DAB without hardcoding. | [[databricks-de-associate-exam-guide#Câu hỏi mẫu và đáp án]] |
| s26 | › Question 7 | L217-229 | prose | Only finance_team sees full credit_card_number; others masked. | [[databricks-de-associate-exam-guide#Câu hỏi mẫu và đáp án]] |
| s27 | › Question 8 | L230-242 | prose | Undo an external→managed table conversion. | [[databricks-de-associate-exam-guide#Câu hỏi mẫu và đáp án]] |
| s28 | › Question 9 | L243-255 | prose | Task "Timed Out" at 45 min, needs up to 60 min. | [[databricks-de-associate-exam-guide#Câu hỏi mẫu và đáp án]] |
| s29 | › Question 10 | L256-268 | prose | Trigger for vendor JSON files landing at unpredictable intervals without idle compute. | [[databricks-de-associate-exam-guide#Câu hỏi mẫu và đáp án]] |
| s30 | Answer Key & Explanations | L269-282 | table | Answers 1D 2B 3A 4C 5D 6A 7C 8A 9B 10B with explanations (salting vs AQE join-only skew, Delta+UC, JSON audit logs ≤15 min with overwrites, serverless SQL warehouse, DABs, BUNDLE_VAR_, is_account_group_member, UNSET MANAGED 14-day window, task timeout, file arrival trigger). | [[databricks-de-associate-exam-guide#Câu hỏi mẫu và đáp án]] |
