---
id: DA-ADR-0012
type: decision
title: Select Data Platform Architecture
domain: Data Platforms
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-12-23
updated: 2026-12-31
sources:
  - "Google, Introduction to AI and ML in BigQuery, https://cloud.google.com/bigquery/docs/bqml-introduction"
evidence:
  - {type: source-check, ref: "Google, BigQuery ML introduction", date: 2026-12-30, note: "Grade A for BigQuery, grade C for warehouses in general. Supports: models can be made and used inside a warehouse with SQL. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/185", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/249", note: "Prepared by an AI assistant. Verdict: good, given on a description. The reviewer saw one small situation with the advice before and after, not the wording of the new question."}
summary: Reusable decision record for choosing between a data warehouse, a data lakehouse, a data lake, a lake with a warehouse, and leaving the data in the sources.
decision_status: proposed
decided-by:
- '[[Platform Architect]]'
supported-by:
- '[[Data Platform Architecture Decision Tree]]'
decides:
- '[[Governed Analytical Data Platform]]'
---

# Select Data Platform Architecture

## Context

An organisation wants to use data from several systems for reports, analysis or machine learning. Decision archetype.

## Problem

Which kind of platform fits the data and its uses, without building more than needed?

## Options

1. [[Data Virtualization]]: no separate platform, query the sources
2. [[Reporting Database]]: a copy in one ordinary database, for a small amount of data in tables
3. [[Data Warehouse]]
4. [[Data Lakehouse]]
5. [[Data Lake]]
6. [[Data Lake]] in front of a [[Data Warehouse]]
7. No platform: the reports that your systems already have

## Evaluation Criteria

Size and history of the analyses; kinds of data; reports or machine learning; open formats; control over quality; skills and effort; what is already there.

## Trade-offs

The reports inside a system cost nothing extra, but each shows only its own data. One ordinary database is the least to look after, until the data grows too large for it. A warehouse is simple and strong for reports, but weak for other kinds of data. A lakehouse serves both from one copy, but has more parts to run. A lake with a warehouse keeps an existing warehouse, but copies data twice. Machine learning alone is no reason to leave out a warehouse: when all data is in tables, a warehouse can be enough.

## Decision

Pending — per context. The [[Platform Architect]] decides, together with the main users of the data.

## Consequences

Every option except querying the sources creates a copy that needs an owner, quality checks, access rules and rules for deletion.

## Assumptions

- The platform is for analysis. It does not replace operational systems.

## Constraints

- Rules on where personal or confidential data may be stored.
- Skills of the team that will run the platform.

## Related Architecture

- [[Governed Analytical Data Platform]]
- [[Layered Data Refinement]]
