---
topic: databricks-docs
sources: [dbxdoc-what-is-unity-catalog#s0-s4]
updated: 2026-11-30
---

# What is Unity Catalog?

Trang tài liệu chính thức Databricks (AWS): Learn how to use Unity Catalog to perform unified data governance for data and AI assets across Databricks workspaces. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 0 khối code. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-what-is-unity-catalog#s0]

Unity Catalog is the unified governance layer for data and AI built into Databricks. When enabled for a workspace, Unity Catalog operates beneath every data and AI interaction in your workspaces automatically: enforcing access control when you query a table or call a model, tracking lineage as data and AI assets are used, logging activity for auditing, and more. You work with the objects Unity Catalog governs through [Catalog Explorer](https://docs.databricks.com/aws/en/catalog-explorer/), SQL, the Databricks CLI, and REST APIs.

Unity Catalog is automatically enabled for all Databricks workspaces created after November 8, 2023.

- To verify that Unity Catalog is enabled and set up properly for your workspace, see [Unity Catalog setup guide](https://docs.databricks.com/aws/en/data-governance/unity-catalog/setup-uc).
- If your workspace was created before November 8, 2023, see [Upgrade a Databricks workspace to Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/upgrade/).

Unity Catalog is also available as an open-source implementation. See [the announcement blog](https://www.databricks.com/blog/open-sourcing-unity-catalog) and the public [Unity Catalog GitHub repo](https://github.com/unitycatalog/unitycatalog/blob/main/README.md).

## The Unity Catalog object model   ^[dbxdoc-what-is-unity-catalog#s1]

Every asset you govern in Unity Catalog is modeled as a **securable object**, an object on which you can grant permissions to users, service principals, or groups. Data and AI assets such as tables, views, volumes, functions, models, and services (model services and MCP services) follow a three-level namespace (`catalog.schema.object`). Tables and volumes can be **managed**, where Unity Catalog handles both governance and the underlying file storage lifecycle, or **external**, where Unity Catalog handles governance only. Other objects, such as storage credentials, external locations, connections, and shares, sit directly under the metastore.

![[bronze/attachments/3f1f80a8f85706de59244d138d8b5a61_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/object-hierarchy-5ba1e04cccbedd84cddd2e051aa54021.png)

The following pages explain core Unity Catalog concepts and workflows in more detail.

- - [Securable objects](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects)
	- Learn about each object type in the Unity Catalog hierarchy and how permissions apply to them.
- - [Managed versus external assets](https://docs.databricks.com/aws/en/data-governance/unity-catalog/managed-versus-external)
	- Understand the difference between managed and external tables and volumes, and when to use each.
- - [Requirements and limitations](https://docs.databricks.com/aws/en/data-governance/unity-catalog/requirements)
	- Review compute requirements, supported file formats, naming constraints, and known limitations.

## Unity Catalog capabilities   ^[dbxdoc-what-is-unity-catalog#s2]

Unity Catalog provides built-in tools for governing every dimension of your data and AI environment. The following topics cover the major capability areas.

- - [Access control](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/)
	- Manage who can access what using privileges, attribute-based policies, row and column filters, and workspace bindings.
- - [Discovery](https://docs.databricks.com/aws/en/catalog-explorer/)
	- Interact with securable objects using Catalog Explorer, the Databricks UI for discovering and managing data and AI assets registered in Unity Catalog.
- - [Lineage](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-lineage)
	- Automatically track how data and AI assets flow and connect, from source data through to models, services, and dashboards.
- - [Auditing](https://docs.databricks.com/aws/en/admin/system-tables/audit-logs)
	- Maintain a complete record of all data access and system activity using the audit log system table.
- - [Data classification](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-classification)
	- Automatically classify and tag sensitive data in your catalog.
- - [Data quality monitoring](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-quality-monitoring/)
	- Proactively track data health with built-in profiling and alerts that catch anomalies before they reach downstream consumers.
- - [Data sharing](https://docs.databricks.com/aws/en/opensharing/)
	- Securely share live data and AI assets across organizations and clouds using the open OpenSharing protocol.
- - [AI governance](https://docs.databricks.com/aws/en/ai-gateway/)
	- Govern AI assets and AI traffic using Unity Catalog and AI Gateway.

## Get started   ^[dbxdoc-what-is-unity-catalog#s3]

The following resources help you get started with Unity Catalog. If your workspace was created after November 8, 2023, it is automatically enabled with Unity Catalog.

- - [Get started with Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/get-started)
	- Check if Unity Catalog is already enabled for your workspace, and configure your first catalog, schema, and data access controls.
- - [Upgrade to Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/upgrade/)
	- Learn how to upgrade a workspace that is not yet using Unity Catalog.
- - [AI governance guide](https://docs.databricks.com/aws/en/ai-gateway/ai-governance)
	- Set up governance for your AI assets, AI traffic, and AI service behavior.

## Additional resources   ^[dbxdoc-what-is-unity-catalog#s4]

- [Data governance with Unity Catalog](https://docs.databricks.com/aws/en/data-governance/)
- [Unity Catalog best practices](https://docs.databricks.com/aws/en/data-governance/unity-catalog/best-practices)

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-unity-catalog-securable-objects-reference]] — trang gốc có link tới trang *Unity Catalog securable objects reference*
- [[dbx-managed-versus-external-assets-in-unity-catalog]] — trang gốc có link tới trang *Managed versus external assets in Unity Catalog*
- [[dbx-unity-catalog-best-practices]] — trang gốc có link tới trang *Unity Catalog best practices*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-what-is-unity-catalog]] (silver) — https://docs.databricks.com/aws/en/data-governance/unity-catalog
