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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.1
created: 2026-09-29
updated: 2026-12-31
sources:
  - "UK Government, Data ownership model, https://www.gov.uk/government/publications/data-ownership-in-government/data-ownership-model"
evidence:
  - {type: source-check, ref: "UK Government, Data ownership model, data owners", date: 2026-12-31, note: "Grade B. Supports: a senior person who is accountable for the meaning, content and quality of a group of data, decides about definitions, and works with stewards. It leaves deletion partly to another role, the information asset owner. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: 'Business role accountable for a defined set of data: its meaning, quality requirements, access and lifecycle.'
realizes:
- '[[Data Ownership]]'
part-of:
- '[[Governance Roles]]'
---

# Data Owner

## Purpose

Carry accountability for owned data so decisions about it have a legitimate decider ([[Data Has an Accountable Owner]]).

This is a role, not a job. One person can have several; see [[Governance Roles]].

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

Cross-domain conflicts → [[Architecture Board]] or data governance council; see [[Settling a Disagreement about Shared Data]].

## Related Governance Processes

- [[Decision Rights Model]]
- [[Architecture Change Process]]
- [[Governance Lifecycle]]
