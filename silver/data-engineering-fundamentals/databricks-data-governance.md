---
doc_id: databricks-data-governance
title: "Data Governance"
bronze: "bronze/Data Governance.md"
bronze_sha1: 7df1d8bbdc90
source_url: https://www.databricks.com/discover/data-governance
doc_type: article
topic: data-engineering-fundamentals
topics_secondary: []
language: en
indexed: 2026-11-27
---

# Data Governance

Databricks "Discover" page on data governance: definition, five business benefits, eight key elements, what a governance framework is (4 pillars, 3 models, principles and challenges), capabilities of a lakehouse governance solution, governance roles, and 14 implementation steps.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (intro) What is data governance? | L11-14 | prose | Definition: principles, practices and tools to manage data assets throughout their lifecycle, aligning data requirements with business strategy; makes data available for decisions while preventing unauthorized access and ensuring compliance. | [[databricks-data-governance-guide#Data governance là gì]] |
| s1 | Here's more to explore | L15-61 | prose | — | skip: thẻ quảng cáo eBook (governance guide, DASF, Big Book of Data Engineering) |
| s2 | What are the business benefits of data governance? | L62-85 | prose | Five benefits: efficiency and lower cost (single source of truth, no sprawl/silos/duplication), productivity and faster decisions (democratization), collaboration and value realization, security and privacy, compliance (HIPAA, FedRAMP, GDPR, CCPA). | [[databricks-data-governance-guide#Lợi ích nghiệp vụ]] |
| s3 | Key elements of data governance | L86-97 | prose | Heading with a diagram caption listing the key elements below. | [[databricks-data-governance-guide#Tám thành phần chính]] |
| s4 | › Data cataloging | L98-106 | prose | Catalog as centralized metadata repository and searchable index (format, structure, location, usage) for discovery, governance, analytics, access control and audit. | [[databricks-data-governance-guide#Tám thành phần chính]] |
| s5 | › Data quality | L107-115 | prose | Evaluate accuracy, completeness, freshness and compliance with data-quality rules; trace lineage, enforce rules, track changes. | [[databricks-data-governance-guide#Tám thành phần chính]] |
| s6 | › Data classification | L116-124 | prose | Organize and categorize data by sensitivity, value and criticality to apply matching security measures and policies. | [[databricks-data-governance-guide#Tám thành phần chính]] |
| s7 | › Data security | L125-133 | prose | Access controls defining which groups or individuals access what data, down to record or file; policies for sensitive data sets and tracking misuse under GDPR/CCPA. | [[databricks-data-governance-guide#Tám thành phần chính]] |
| s8 | › Auditing data entitlements and access | L134-142 | prose | Know who has access and recent access to find overentitled users or groups; an audit team in governance/security organizations. | [[databricks-data-governance-guide#Tám thành phần chính]] |
| s9 | › Data lineage | L143-151 | prose | Captures metadata and events for an end-to-end view of data flow; audit-ready compliance without manual audit trails; root cause analysis reduces debugging time. | [[databricks-data-governance-guide#Tám thành phần chính]] |
| s10 | › Data discovery | L152-160 | prose | Make data and modern assets (dashboards, ML models, queries, libraries, notebooks) discoverable for analytics/AI/ML; prevents costly duplication with governance issues. | [[databricks-data-governance-guide#Tám thành phần chính]] |
| s11 | › Data sharing and collaboration | L161-164 | prose | Secure exchange across teams, partners, clouds and regions; data cleanrooms for privacy, open interoperable multicloud sharing, data marketplaces. | [[databricks-data-governance-guide#Tám thành phần chính]] |
| s12 | What is a data governance framework? | L165-172 | prose | Framework = blueprint of policies, roles, standards and processes turning governance into practice; without it ownership is unclear, policies unenforced, quality reactive. | [[databricks-data-governance-guide#Framework và bốn trụ cột]] |
| s13 | The 4 pillars of a data governance framework | L173-194 | prose | People (data owners, data stewards, data architects, governance committee/council), Policies (classification, access controls, GDPR/CCPA/HIPAA), Processes (metadata, quality, access auditing, lineage), Technology (catalogs, lineage tools, MDM, unified governance platforms). | [[databricks-data-governance-guide#Framework và bốn trụ cột]] |
| s14 | Data governance framework models | L195-206 | prose | Centralized (one council, fits small or regulated orgs, bottleneck risk), Federated (business units own domains under shared standards), Hybrid (most common in large enterprises: central policies/catalog/access controls + domain stewardship); choose by honest assessment of maturity and compliance. | [[databricks-data-governance-guide#Ba mô hình framework]] |
| s15 | Governance principles and common challenges | L207-216 | prose | Principles accountability, transparency, data integrity, data accuracy, stewardship (Data Governance Institute, ISO data quality); challenges fragmented ownership, inconsistent definitions, low data literacy, no enforcing technology; treat the framework as a living program. | [[databricks-data-governance-guide#Nguyên tắc và thách thức]] |
| s16 | What does a good data governance solution look like? | L217-232 | prose | Lakehouse on a single copy of data; nine capabilities: centralized catalog (incl. Hive metastore), unified access controls with ABAC for PII, auditing, quality management, column-level lineage, discovery, sharing, cleanrooms, open marketplace. | [[databricks-data-governance-guide#Giải pháp governance cho lakehouse]] |
| s17 | Who oversees data governance? | L233-234 | prose | Heading for the governance roles below. | [[databricks-data-governance-guide#Ai phụ trách governance]] |
| s18 | › Chief Data Officer | L235-240 | prose | Most senior executive; responsible for security, accessibility, usability; sets up the system, secures funding and staff, checks status. | [[databricks-data-governance-guide#Ai phụ trách governance]] |
| s19 | › Data owners | L241-246 | prose | Individuals or teams responsible for technical administration of data sets, decide access, accountable for breaches; usually senior. | [[databricks-data-governance-guide#Ai phụ trách governance]] |
| s20 | › Data stewards | L247-250 | prose | Appointed by owners and CDO for day-to-day workflows; implement the program, monitor compliance, escalate issues. | [[databricks-data-governance-guide#Ai phụ trách governance]] |
| s21 | › Data governance committees | L251-256 | prose | Main policy body of senior executives and data owners; sets procedures for stewards and resolves disputes. | [[databricks-data-governance-guide#Ai phụ trách governance]] |
| s22 | Learn more about data governance and data sharing on Databricks | L257-276 | prose | — | skip: link sản phẩm (Unity Catalog, Delta Sharing, Marketplace, Cleanrooms) |
| s23 | FAQ | L277-296 | prose | Fourteen principal steps from identifying data sources, metadata, lineage, sensitive data scan, framework, compliance check, central versioned quality rules library, access audits, risks, executive go-ahead, hiring stewards, catalog distribution, reviews, to adapting the model; usually started by the CDO. | [[databricks-data-governance-guide#14 bước triển khai]] |
