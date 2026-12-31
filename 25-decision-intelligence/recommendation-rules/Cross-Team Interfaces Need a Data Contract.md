---
id: DA-RRL-0002
type: recommendation-rule
title: Cross-Team Interfaces Need a Data Contract
domain: Decision Intelligence
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Harrer & Wider, Data Contracts, martinfowler.com, 2026-11-18, https://martinfowler.com/articles/data-contracts.html"
evidence:
  - {type: source-check, ref: "Harrer & Wider 2026, Data-first vs. Contract-first, and The Story of Versioning and Breaking Changes", date: 2026-12-31, note: "Grade C; one author helps to steer a standard for this. Supports: data that is shared with other teams can be put under contract, to make promises explicit and to find breaking changes early. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/264", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: If a data interface is used across teams or by several consumers, recommend governing it with a data contract.
rule:
  when:
  - fact: integration.cross_team
    equals: true
  recommend:
  - '[[Data Contract]]'
  because:
  - '[[Quality Is Managed at the Source]]'
recommends:
- '[[Data Contract]]'
derived-from:
- '[[Quality Is Managed at the Source]]'
supports:
- '[[Select Data Integration Style]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Cross-Team Interfaces Need a Data Contract

## Rule

<!-- BEGIN GENERATED -->
- **IF** all of:
  - `integration.cross_team` equals `True`
- **THEN** recommend: [[Data Contract]]
- **BECAUSE**: [[Quality Is Managed at the Source]]
<!-- END GENERATED -->

## Rationale

Cross-team interfaces change without notice unless producer obligations are explicit and enforced.

## Evidence

Harrer and Wider describe the same: when data is already shared with other teams, a contract makes the promises of the provider explicit, and helps to find a breaking change before users are affected.

## Limitations

Contracts covering schema only, without semantics, give false assurance.
