---
doc_id: dbxdoc-unity-catalog-best-practices
title: "Unity Catalog best practices"
bronze: "bronze/databricks-docs-de-associate/Unity Catalog best practices.md"
bronze_sha1: 0da15190718b
source_url: https://docs.databricks.com/aws/en/data-governance/unity-catalog/best-practices
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Unity Catalog best practices

Trang tài liệu chính thức Databricks (AWS). Learn best practices for setting up data governance and data isolation in Databricks using Unity Catalog. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | This document provides recommendations for using Unity Catalog to meet your data governance needs most effectively. | [[dbx-unity-catalog-best-practices#Giới thiệu]] |
| s1 | Identities | L15-30 | prose, list | Principals (users, groups, and service principals) must be defined at the Databricks account level in order to be assigned privileges on Unity Catalog securable objects. | [[dbx-unity-catalog-best-practices#Identities]] |
| s2 | Admin roles and powerful privileges | L31-41 | prose, list | Assigning admin roles and powerful privileges like ALL PRIVILEGES and MANAGE requires care: Understand the privileges of account admins, workspace admins, and metastore admins before you assign them. | [[dbx-unity-catalog-best-practices#Admin roles and powerful privileges]] |
| s3 | Privilege assignment | L42-71 | prose, list | Securable objects in Unity Catalog are hierarchical, and privileges are inherited downward. | [[dbx-unity-catalog-best-practices#Privilege assignment]] |
| s4 | Metastores | L72-82 | prose, list, callout | The following are rules and best practices for creating and managing metastores: You can have only one metastore per region. | [[dbx-unity-catalog-best-practices#Metastores]] |
| s5 | Catalogs and schemas | L83-95 | prose, list | Catalogs are the primary unit of data isolation in the typical Unity Catalog data governance model. | [[dbx-unity-catalog-best-practices#Catalogs and schemas]] |
| s6 | Managed storage | L96-108 | prose, list | Managed tables and volumes, objects whose lifecycle is fully managed by Unity Catalog, are stored in default storage locations, known as *managed storage*. | [[dbx-unity-catalog-best-practices#Managed storage]] |
| s7 | Managed and external tables | L109-142 | prose, list | Managed tables* are fully managed by Unity Catalog, which means that Unity Catalog manages both the governance and the underlying data files for each managed table. | [[dbx-unity-catalog-best-practices#Managed and external tables]] |
| s8 | Managed and external volumes | L143-168 | prose, list, callout | Managed volumes* are fully managed by Unity Catalog, which means that Unity Catalog manages access to the volume's storage location in your cloud provider account. | [[dbx-unity-catalog-best-practices#Managed and external volumes]] |
| s9 | External locations | L169-197 | prose, list | External location securable objects, by combining storage credentials and storage paths, provide strong control and auditability of storage access. | [[dbx-unity-catalog-best-practices#External locations]] |
| s10 | › External locations vs. external volumes | L198-201 | prose | Before volumes were released, some Unity Catalog implementations assigned READ FILES access directly to external locations for data exploration. | [[dbx-unity-catalog-best-practices#External locations vs. external volumes]] |
| s11 | Cross-region and cross-platform sharing | L202-216 | prose, list | You can have only one metastore per region. | [[dbx-unity-catalog-best-practices#Cross-region and cross-platform sharing]] |
| s12 | Compute configurations | L217-224 | prose | Databricks recommends using compute policies to limit the ability to configure clusters based on a set of rules. | [[dbx-unity-catalog-best-practices#Compute configurations]] |
| s13 | Unity Catalog REST APIs | L225-234 | prose, list | When you call Unity Catalog REST APIs directly, follow the general REST API guidance so that your integrations stay fast and reliable as your metastore grows: Paginate LIST calls. | [[dbx-unity-catalog-best-practices#Unity Catalog REST APIs]] |
