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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "UK Government, Data ownership model, https://www.gov.uk/government/publications/data-ownership-in-government/data-ownership-model"
evidence:
  - {type: source-check, ref: "UK Government, Data ownership model, data stewards", date: 2026-12-31, note: "Grade B. Supports: daily work for the owner, on quality, access requests, standards and a glossary, together with custodians. It does not mention reference data. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: 'Operational role caring for data on behalf of the owner: definitions, metadata, quality rules and issue resolution.'
realizes:
- '[[Data Stewardship]]'
part-of:
- '[[Governance Roles]]'
---

# Data Steward

## Purpose

Turn owner decisions into maintained definitions, metadata and quality rules ([[Data Stewardship]]).

This is a role, not a job. One person can have several; see [[Governance Roles]].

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
