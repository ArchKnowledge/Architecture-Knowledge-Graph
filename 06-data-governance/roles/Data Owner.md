---
id: DA-ROL-0001
type: role
title: Data Owner
domain: Data Governance
layer:
- business
- semantic
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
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
summary: 'Business role accountable for a defined set of data: its meaning, quality requirements, access and lifecycle.'
realizes:
- '[[Data Ownership]]'
part-of:
- '[[Governance Roles]]'
---

# Data Owner

## Purpose

Carry accountability for owned data so decisions about it have a legitimate decider ([[Data Has an Accountable Owner]]).

## Responsibilities

- Approve definitions of owned [[Business Concept|concepts]].
- Set quality requirements and accept residual quality risk.
- Decide on access and sharing within policy.
- Decide retention within legal limits, with the [[Privacy Specialist]].

## Decision Rights

Semantic level approver in the [[Decision Rights Model]]: meaning, quality requirements, access. No technical design rights.

## Inputs

Proposals from [[Data Steward]]; impact analyses; quality reports.

## Outputs

Approved definitions; quality requirements; access decisions.

## Required Competencies

Business domain authority; data literacy; ability to weigh risk.

## Escalation Paths

Cross-domain conflicts → [[Architecture Board]] or data governance council.

## Related Governance Processes

- [[Decision Rights Model]]
- [[Architecture Change Process]]
- [[Governance Lifecycle]]
