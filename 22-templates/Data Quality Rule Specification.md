---
id: DA-TPL-0001
type: template
title: Data Quality Rule Specification
domain: Data Quality
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/264", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Specification template for a single data quality rule, including dimension, owner, severity, gate and remediation route.
schema_ref: none
supports:
- '[[Data Quality Gate]]'
- '[[Data Quality Rules Are Defined and Measured]]'
measures:
- '[[Data Quality]]'
---

# Data Quality Rule Specification

## Purpose

Specify a data quality rule so that it is owned, testable and enforceable at a [[Data Quality Gate]].

## Template

| Field | Value |
|---|---|
| Rule ID | |
| Rule name | |
| Data set / element | |
| Concept (link) | |
| [[Data Quality Dimension]] | completeness / validity / accuracy / consistency / timeliness / uniqueness |
| Rule statement (business) | |
| Rule logic (technical) | |
| Threshold | |
| Severity | blocking / warning / info |
| Gate(s) | ingestion / conformed / consumption / migration load |
| Rule owner | ([[Data Owner]]) |
| Steward | ([[Data Steward]]) |
| Remediation route | source fix / quarantine / flag |
| Status | draft / approved / deprecated |
| Source of requirement | (regulation, contract, business need — never invented) |

## Usage Guidance

One rule per specification. Link the rule to the concept it protects. Prefer fixing at the source ([[Quality Is Managed at the Source]]).
