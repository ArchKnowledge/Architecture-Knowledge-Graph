---
id: DA-CON-0009
type: concept
title: Physical Data Model
domain: Data Modeling
layer:
- physical
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
maturity: 3
publication_tier: community
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_cycle: semiannual
review_date: 2027-03-29
sources: []
evidence: []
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
