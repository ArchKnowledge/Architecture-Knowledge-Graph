---
id: DA-CON-0020
type: concept
title: Data Stewardship
domain: Data Governance
layer:
- business
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
maturity: 2
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "UK Government, Data ownership model, https://www.gov.uk/government/publications/data-ownership-in-government/data-ownership-model"
evidence:
  - {type: source-check, ref: "UK Government, Data ownership model, data stewards", date: 2026-12-23, note: "Grade B. Supports: stewards do the day-to-day work that supports the decisions of data owners, including quality issues. Does not split business and technical stewardship; it has a separate data custodian for the systems. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
definition: The operational care for data on behalf of its owner — maintaining definitions, metadata, quality rules and issue resolution.
part-of:
- '[[Data Governance]]'
depends-on:
- '[[Data Ownership]]'
---

# Data Stewardship

## Definition

Data Stewardship is the operational care for data on behalf of its owner — maintaining definitions, [[Metadata|metadata]], [[Data Quality|quality]] rules and issue resolution.

## Explanation

Stewards turn owner decisions into maintained reality: they propose definitions, monitor quality, triage issues and coordinate with custodians. Stewardship without [[Data Ownership|ownership]] lacks authority; ownership without stewardship lacks execution.

In a small team, the owner can do this work too. Then let somebody else look at a new definition or rule before it counts.

## Distinctions

- Business stewardship (meaning, rules) vs technical stewardship (structures, pipelines) — some organisations split the role.

## Examples

- A steward maintains the rule "policy end date ≥ policy start date" and follows up violations.
