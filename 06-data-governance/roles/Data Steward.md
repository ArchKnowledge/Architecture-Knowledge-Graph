---
id: DA-ROL-0002
type: role
title: Data Steward
domain: Data Governance
layer:
- semantic
- information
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
summary: 'Operational role caring for data on behalf of the owner: definitions, metadata, quality rules and issue resolution.'
realizes:
- '[[Data Stewardship]]'
part-of:
- '[[Governance Roles]]'
---

# Data Steward

## Purpose

Turn owner decisions into maintained definitions, metadata and quality rules ([[Data Stewardship]]).

## Responsibilities

- Draft and maintain definitions and synonyms.
- Define and monitor quality rules; triage issues.
- Maintain business metadata and reference data.
- Coordinate with custodians on fixes.

## Decision Rights

Proposes at the semantic level; decides on routine metadata maintenance within approved definitions.

## Inputs

Owner decisions; quality measurements; user questions.

## Outputs

Definitions (proposed); rules; issue resolutions; metadata.

## Required Competencies

Domain knowledge; data quality methods; facilitation.

## Escalation Paths

Unresolved issues → [[Data Owner]].

## Related Governance Processes

- [[Decision Rights Model]]
- [[Architecture Change Process]]
- [[Governance Lifecycle]]
