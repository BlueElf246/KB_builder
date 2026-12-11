---
title: "Data Engineering with Databricks"
source: "https://www.databricks.com/training/catalog/data-engineering-with-databricks-911"
author:
published: Fri
created: 2026-11-30
description: "This is an introductory course that serves as an appropriate entry point to learn Data Engineering with Databricks. Below, we describe each of the four, four-hour modules included in this course.Note: For the following four modules, the Databricks Academy is transitioning to a notebook-based format for classroom sessions within the Databricks environment, discontinuing the use of slide decks for lectures. You can access the lecture notebooks in the Vocareum lab environment."
tags:
  - "clippings"
---
This is an introductory course that serves as an appropriate entry point to learn Data Engineering with Databricks.

Below, we describe each of the four, four-hour modules included in this course.

***Note:** For the following four modules, the Databricks Academy is transitioning to a notebook-based format for classroom sessions within the Databricks environment, discontinuing the use of slide decks for lectures. You can access the lecture notebooks in the Vocareum lab environment.*

**1\. Data Ingestion with Lakeflow Connect**

This course provides a comprehensive introduction to Lakeflow Connect, a scalable and simplified solution for ingesting data into Databricks from a wide range of sources. You’ll begin by exploring the different types of Lakeflow Connect connectors (Standard and Managed) and learn various data ingestion techniques, including batch, incremental batch, and streaming ingestion. You'll also review the key benefits of using Delta table and the Medallion architecture

Next, you’ll develop practical skills for ingesting data from cloud object storage using Lakeflow Connect Standard Connectors. This includes working with methods such as CREATE TABLE AS SELECT (CTAS), COPY INTO, and Auto Loader, with an emphasis on the benefits and considerations of each approach. You’ll also learn how to append metadata columns to your bronze-level tables during ingestion into the Databricks Data Intelligence Platform. The course then covers how to handle records that don’t match your table schema using the rescued data column, along with strategies for managing and analyzing this data. You’ll also explore techniques for ingesting and flattening semi-structured JSON data.

Following this, you’ll explore how to perform enterprise-grade data ingestion using Lakeflow Connect Managed Connectors to bring in data from databases and Software-as-a-Service (SaaS) applications. The course also introduces Partner Connect as an option for integrating partner tools into your ingestion workloads.

Finally, the course wraps up with alternative ingestion strategies, including MERGE INTO operations and leveraging the Databricks Marketplace, equipping you with a strong foundation to support modern data engineering use cases.

**2\. Deploy Workloads with Lakeflow Jobs**

Deploy Workloads with Lakeflow Jobs course teaches how to orchestrate and automate data, analytics, and AI workflows using Lakeflow Jobs as a unified orchestration platform within the Databricks ecosystem.

• You will learn to design and implement data workloads using Directed Acyclic Graphs (DAGs), configure various scheduling options, and implement advanced workflow features such as conditional task execution, run-if dependencies, and for each loops.

• The course covers best practices for creating robust, production-ready pipelines with proper compute selection, modular orchestration, error handling techniques, and fault-tolerant design-all natively integrated within the Databricks Data Intelligence Platform.

**3\. Build Data Pipelines with Apache Spark Declarative Pipelines**

This course introduces users to the essential concepts and skills needed to build data pipelines using Apache Spark Declarative Pipelines (SDP) in Databricks for incremental batch or streaming ingestion and processing through multiple streaming tables and materialized views. Designed for data engineers new to Spark Declarative Pipelines, the course provides a comprehensive overview of core components such as incremental data processing, streaming tables, materialized views, and temporary views, highlighting their specific purposes and differences.

**Topics covered include:**

• Developing and debugging ETL pipelines with the multi-file editor in Spark Declarative Pipelines using SQL (with Python code examples provided)

• How Spark Declarative Pipelines track data dependencies in a pipeline through the pipeline graph

• Configuring pipeline compute resources, data assets, trigger modes, and other advanced options

Next, the course introduces data quality expectations in Spark Declarative Pipelines, guiding users through the process of integrating expectations into pipelines to validate and enforce data integrity. Learners will then explore how to put a pipeline into production, including scheduling options, and enabling pipeline event logging to monitor pipeline performance and health.

Finally, the course covers how to implement Change Data Capture (CDC) using the AUTO CDC INTO syntax within Spark Declarative Pipelines to manage slowly changing dimensions (SCD Type 1 and Type 2), preparing users to integrate CDC into their own pipelines.

**4\. DevOps Essentials for Data Engineering**

This course explores software engineering best practices and DevOps principles, specifically designed for data engineers working with Databricks. Participants will build a strong foundation in key topics such as code quality, version control, documentation, and testing. The course emphasizes DevOps, covering core components, benefits, and the role of continuous integration and delivery (CI/CD) in optimizing data engineering workflows.

You will learn how to apply modularity principles in PySpark to create reusable components and structure code efficiently. Hands-on experience includes designing and implementing unit tests for PySpark functions using the pytest framework, followed by integration testing for Databricks data pipelines with Spark Declarative Pipeline and Jobs to ensure reliability.

The course also covers essential Git operations within Databricks, including using Databricks Git Folders to integrate continuous integration practices. Finally, you will take a high level look at various deployment methods for Databricks assets, such as REST API, CLI, SDK, and Declarative Automation Bundles (DABs), providing you with the knowledge of techniques to deploy and manage your pipelines.

By the end of the course, you will be proficient in software engineering and DevOps best practices, enabling you to build scalable, maintainable, and efficient data engineering solutions.

Skill Level

Associate

Duration

16h

Prerequisites

**1\. Data Ingestion with Lakeflow Connect**

• Basic understanding of the Databricks Data Intelligence platform, including Databricks Workspaces, Apache Spark, Delta Lake, the Medallion Architecture and Unity Catalog.

• Basic understanding of data ingestion workflows (batch, streaming, incremental) and general ETL principles

• Experience working with various file formats (e.g., Parquet, CSV, JSON, TXT).

• Proficiency in SQL and Python.

• Familiarity with running code in Databricks notebooks.

**2\. Deploy Workloads with Lakeflow Jobs**

• Completion of the course "Get Started with Databricks for Data Engineering", or a solid understanding of the Databricks Data Intelligence Platform

• Basic Understanding of topics like navigating a Databricks Workspace, Apache Spark, Delta Lake, Medallion Architecture, and Unity Catalog.

• Familiarity with python/pyspark

• Experience in writing intermediate-level SQL queries.

**3\. Build Data Pipelines with Apache Spark Declarative Pipelines**

• Basic understanding of the Databricks Data Intelligence platform, including Databricks Workspaces, Apache Spark, Delta Lake, the Medallion Architecture, Lakeflow Jobs and Unity Catalog.

• Experience ingesting raw data into Delta tables, including using the read\_files SQL function to load formats like CSV, JSON, TXT, and Parquet.

• Proficiency in transforming data using SQL, including writing intermediate-level queries and a basic understanding of SQL joins.

• Understanding of ETL concepts, and batch/streaming workflows.

**4\. DevOps Essentials for Data Engineering**

• Proficient knowledge of the Databricks platform, including experience with Databricks Workspaces, Apache Spark, Delta Lake and the Medallion Architecture, Unity Catalog, Delta Live Tables, and Workflows. A basic understanding of Git version control is also required.

• Experience ingesting and transforming data, with proficiency in PySpark for data processing and DataFrame manipulations. Additionally, candidates should have experience writing intermediate level SQL queries for data analysis and transformation.

• Knowledge of Python programming, with proficiency in writing intermediate level Python code, including the ability to design and implement functions and classes. Users should also be skilled in creating, importing, and effectively utilizing Python packages.

### Outline

**1.** **Data Ingestion with Lakeflow Connect**

• Data Engineering in Databricks

• Exploring the Lab Environment

• Data Ingestion from Cloud Storage

• Demo - Data Ingestion with CREATE TABLE AS and COPY INTO

• Demo - Create Streaming Tables with SQL using Auto Loader

• Appending Metadata Columns on Ingest

• Demo - Adding Metadata Columns During Ingestion

• Working with the Rescued Data Column

• Demo - Handling CSV Ingestion with the Rescued Data Column

• Lab - Creating Bronze Tables from CSV Files

• Ingesting Semi-Structured Data: JSON

• Demo - Ingesting JSON Files with Databricks

• Lab - Creating Bronze Tables from JSON Files

• Ingesting Enterprise Data Overview

• Demo - Enterprise Data Ingestion with LakeFlow Connect

• Additional Features and Ingesting into Existing Delta Tables

• Demo - BONUS - Data Ingestion with MERGE INTO

**2.** **Deploy Workloads with Lakeflow Jobs**

• Introduction to Data Engineering in Databricks

• Lakeflow Jobs Core Components

• Course Project Overview

• Demo: Creating a Job Using the Lakeflow Jobs UI

• Lab: Create your First Job

• Creating and Scheduling Jobs

• Demo: Automating Workloads with Scheduling and Triggers

• Conditional and Iterative Task

• Demo: Building Dynamic Workloads with Advanced Tasks

• Lab: Adding If-Else Task and Automating your Job

• Handling Task Failures and Monitoring Jobs Performance

• Demo: Monitoring and Repairing Task

• Lakeflow Jobs in Production and Best Practices

• BONUS LAB: Modular Orchestration

**3\. Build Data Pipelines with Apache Spark Declarative Pipelines**

• Introduction to Data Engineering in Databricks

• Demo: Course Setup and Creating a Pipeline

• Course Project and Dataset Types Overview

• Simplified Pipeline Development and Common Pipeline Settings

• Demo: Developing a Simple Pipeline

• Ensure Data Quality with Expectations

• Demo: Adding Data Quality Expectations

• Lab: Create a Pipeline

• Streaming Joins and Deploying Pipelines to Production

• Demo: Deploying a Pipeline to Production

• Change Data Capture (CDC) Overview

• Demo: Change Data Capture with AUTO CDC with SCD TYPE 1

• Bonus Lab: AUTO CDC INTO with SCD Type 1

**4\. DevOps Essentials for Data Engineering**

**Continuous Integration (CI)**

• Introduction to Software Engineering (SWE) Best Practices

• Introduction to Modularizing PySpark Code

• Demo: Modularizing PySpark Code - REQUIRED

• Lab: Modularize PySpark Code

• DevOps Fundamentals

• The Role of CI and CD in DevOps

• Planning the Project

• Demo: Project Setup Exploration

• Introduction to Unit Tests for PySpark

• Demo: Creating and Executing Unit Tests

• Lab: Create and Execute Unit Tests

• Executing Integration Tests with SDP and Jobs

• Demo: Performing Integration Tests

• Version Control with Git Overview

• Lab: Version Control with Databricks Git Folders and GitHub

**Continuous Deployment (CD)**

• Deploying Databricks Assets Overview

• Demo: Deploying the Databricks Assets

### Public Class Registration

If your company has purchased success credits or has a learning subscription, please fill out the form. Otherwise, you can register below.

### Private Class Request

If your company is interested in private training, please submit a request.

### Upcoming Public Classes

Detected Timezone: Asia/Bangkok

<table><thead><tr><th rowspan="2"><p>Date</p></th><th rowspan="2"><p>Time</p></th><th rowspan="2"><p>Your Local Time</p></th><th rowspan="2"><p>Language</p></th><th rowspan="2"><p>Price</p></th></tr></thead><tbody><tr><td><p>Dec 01 - 02</p></td><td><p>09 AM - 05 PM (Europe/Paris)</p></td><td><p>03 PM - 11 PM (Asia/Bangkok)</p></td><td><p>English</p></td><td><p>$1500.00</p></td></tr><tr><td><p>Dec 01 - 02</p></td><td><p>09 AM - 05 PM (Europe/London)</p></td><td><p>04 PM - 12 AM (Asia/Bangkok)</p></td><td><p>English</p></td><td><p>$1500.00</p></td></tr><tr><td><p>Dec 01 - 02</p></td><td><p>09 AM - 05 PM (America/New_York)</p></td><td><p>09 PM - 05 AM (Asia/Bangkok)</p></td><td><p>English</p></td><td><p>$1500.00</p></td></tr><tr><td><p>Dec 08 - 11</p></td><td><p>01 PM - 05 PM (Europe/Paris)</p></td><td><p>07 PM - 11 PM (Asia/Bangkok)</p></td><td><p>English</p></td><td><p>$1500.00</p></td></tr><tr><td><p>Dec 15 - 16</p></td><td><p>09 AM - 05 PM (Europe/Paris)</p></td><td><p>03 PM - 11 PM (Asia/Bangkok)</p></td><td><p>English</p></td><td><p>$1500.00</p></td></tr><tr><td><p>Jan 05 - 06</p></td><td><p>10 AM - 06 PM (Asia/Singapore)</p></td><td><p>09 AM - 05 PM (Asia/Bangkok)</p></td><td><p>English</p></td><td><p>$1500.00</p></td></tr><tr><td><p>Jan 05 - 06</p></td><td><p>10 AM - 06 PM (Asia/Kolkata)</p></td><td><p>11 AM - 07 PM (Asia/Bangkok)</p></td><td><p>English</p></td><td><p>$1500.00</p></td></tr><tr><td><p>Jan 05 - 06</p></td><td><p>09 AM - 05 PM (America/New_York)</p></td><td><p>09 PM - 05 AM (Asia/Bangkok)</p></td><td><p>English</p></td><td><p>$1500.00</p></td></tr><tr><td><p>Jan 19 - 22</p></td><td><p>09 AM - 01 PM (Asia/Kolkata)</p></td><td><p>10 AM - 02 PM (Asia/Bangkok)</p></td><td><p>English</p></td><td><p>$1500.00</p></td></tr><tr><td><p>Jan 19 - 20</p></td><td><p>09 AM - 05 PM (Europe/Paris)</p></td><td><p>03 PM - 11 PM (Asia/Bangkok)</p></td><td><p>English</p></td><td><p>$1500.00</p></td></tr><tr><td><p>Jan 19 - 22</p></td><td><p>02 PM - 06 PM (America/New_York)</p></td><td><p>02 AM - 06 AM (Asia/Bangkok)</p></td><td><p>English</p></td><td><p>$1500.00</p></td></tr><tr><td><p>Jan 28 - 29</p></td><td><p>09 AM - 05 PM (America/Los_Angeles)</p></td><td><p>12 AM - 08 AM (Asia/Bangkok)</p></td><td><p>English</p></td><td><p>$1500.00</p></td></tr></tbody></table>

### Upcoming Public Classes

#### [Building Applications on Lakebase - Mandarin Chinese](https://www.databricks.com/training/catalog/building-applications-on-lakebase-mandarin-chinese-7675?itm_source=www&itm_category=training&itm_page=data-engineering-with-databricks-911&itm_location=body&itm_component=general-asset-card&itm_offer=building-applications-on-lakebase-mandarin-chinese-7675)

应用开发者 ILT 系列（"Ship It"）的第 1 条学习路径，面向 Associate 级别。开发者将从预配置第一个 Lakebase 项目开始，直至交付以其为后端的生产级应用：涵盖两种身份验证模型、具备弹性令牌刷新机制的连接层、具有托管服务主体身份的 Databricks Apps，以及通过 SDK、手动 HTTP 或 Data API 在任意语言栈上构建的外部应用。本路径自成体系，是进入该系列的自然起点。

注意： Databricks Academy 正在将 Databricks 环境中的课堂教学过渡为基于 Notebook 的形式，不再使用幻灯片进行讲座。您可以在 Vocareum 实验室环境中访问讲座 Notebook。

Paid

4h

Lab

instructor-led

Professional

#### [Building Intelligent Applications on Lakebase - Mandarin Chinese](https://www.databricks.com/training/catalog/building-intelligent-applications-on-lakebase-mandarin-chinese-7669?itm_source=www&itm_category=training&itm_page=data-engineering-with-databricks-911&itm_location=body&itm_component=general-asset-card&itm_offer=building-intelligent-applications-on-lakebase-mandarin-chinese-7669)

专业应用开发者 ILT 系列（"Make It Smart"）的第 3 条学习路径。开发者从 Postgres 扩展模型和 pgvector 入手，通过同步表和适当的同步模式将湖仓数据导入 Lakebase，使用合适的索引和排名构建混合 RAG 检索层，并在 Lakebase 上跨框架持久化 AI 智能体的对话记忆、情节记忆和语义记忆。贯穿始终的核心理念是协同部署：将数据、检索、状态和记忆集中在一个受治理的数据库中，与事务性数据并置，共用同一套身份验证模型。

注意： Databricks Academy 正在将 Databricks 环境中的课堂教学过渡为基于 Notebook 的形式，不再使用幻灯片进行讲座。您可以在 Vocareum 实验室环境中访问讲座 Notebook。

Paid

4h

Lab

instructor-led

Professional

#### [Operating and Scaling Lakebase in Production - Mandarin Chinese](https://www.databricks.com/training/catalog/operating-and-scaling-lakebase-in-production-mandarin-chinese-7655?itm_source=www&itm_category=training&itm_page=data-engineering-with-databricks-911&itm_location=body&itm_component=general-asset-card&itm_offer=operating-and-scaling-lakebase-in-production-mandarin-chinese-7655)

专业应用开发者 ILT 系列（"Run It"）的第 2 赛道。面向将 Lakebase 支持的应用投入真实流量的团队：写时复制分支作为开发工作流的强大能力、针对成本与延迟 SLA 调优的自动扩展与缩容至零、基于高可用、只读副本和即时恢复的弹性架构，以及涵盖成本、安全与治理的完整审查并生成 SOC 2 证明材料。让一个可运行的应用成为可靠、经济、可审计的服务。

注意： Databricks Academy 正在将 Databricks 环境中的课堂教学过渡为基于 Notebook 的形式，不再使用幻灯片进行讲座。您可以在 Vocareum 实验室环境中访问讲座 Notebook。

Paid

4h

Lab

instructor-led

Professional

[![[raw/attachments/01f22eceaf706db30099f97a1ad15e41_MD5.jpg]]
[Source](https://www.databricks.com/trainings-assets/static/employees-50ed31c533c98e419f20eebf465988c1.jpg)](https://www.databricks.com/company/careers?itm_source=www&itm_category=training&itm_page=data-engineering-with-databricks-911&itm_location=body&itm_component=promo-row&itm_offer=careers)

Career Workshop

[

### Careers at Databricks

We're on a mission to help data teams solve the world's toughest problems. Will you join us?

Advance my career now

](https://www.databricks.com/company/careers?itm_source=www&itm_category=training&itm_page=data-engineering-with-databricks-911&itm_location=body&itm_component=promo-row&itm_offer=careers)