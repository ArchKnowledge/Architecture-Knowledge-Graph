---
id: DA-CON-0009
type: concept
title: Physical Data Model
domain: Data Modeling
layer:
- physical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
maturity: 3
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.2
created: 2026-09-29
updated: 2026-12-31
sources:
- IBM, What is data modeling?, https://www.ibm.com/think/topics/data-modeling
- Oracle, Database Data Warehousing Guide 19c, Physical design, https://docs.oracle.com/en/database/oracle/oracle-database/19/dwhsg/data-warehouse-physical-design.html
evidence:
  - {type: source-check, ref: "IBM, What is data modeling?, physical data models", date: 2026-12-24, note: "Grade C, a vendor on a wide subject. Supports: a physical model describes how data is stored, and can contain properties of one database product. Checked by an AI assistant."}
  - {type: source-check, ref: "Oracle, Data Warehousing Guide, 3.1 and 3.2", date: 2026-12-24, note: "Grade C, a vendor on a subject wider than its product. Supports: physical design turns the logical design into tables, partitions, indexes and constraints. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
definition: A data model that specifies how a logical data model is realized in a specific data store, including data types, storage structures, indexing, partitioning and physical history mechanisms.
aliases:
- PDM
specializes:
- '[[Data Model]]'
realizes:
- '[[Logical Data Model]]'
implemented-by:
- '[[SQL Server Temporal Tables]]'
- '[[Apache Iceberg]]'
---

# Physical Data Model

## Definition

A Physical Data Model specifies how a [[Logical Data Model]] is realized in a specific data store: data types, tables/files, indexing, partitioning, compression and physical history mechanisms.

## Explanation

The physical model is where technology enters. Choices here should be traceable to logical and information-level requirements, e.g. a [[System-Versioned History Table]] realizing a transaction-time requirement.

## Distinctions

- Versus [[Logical Data Model]]: logical says *what structure*, physical says *how it is stored*.
- Versus technical implementation: deployment, pipelines and operations belong to the technical layer.

## Examples

- A table `customer` with `customer_id BIGINT`, clustered index, partitioned by region.
- An [[Apache Iceberg]] table partitioned by day with snapshot retention of 30 days.
