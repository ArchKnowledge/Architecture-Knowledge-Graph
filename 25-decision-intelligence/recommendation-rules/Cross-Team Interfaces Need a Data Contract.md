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
version: 0.2.0
created: 2026-09-29
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-22
sources: []
evidence: []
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

Common practice; no verified source attached yet.

## Limitations

Contracts covering schema only, without semantics, give false assurance.
