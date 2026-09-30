---
id: DA-CON-0021
type: concept
title: Data Quality
domain: Data Quality
layer:
- cross-layer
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
definition: The degree to which data is fit for its intended uses, assessed against explicit requirements along defined quality dimensions.
aliases:
- DQ
measured-by:
- '[[Data Quality Dimension]]'
governed-by:
- '[[Data Governance]]'
constrained-by:
- '[[Quality Is Managed at the Source]]'
- '[[ISO 8000 Data Quality]]'
- '[[ISO IEC 25012 Data Quality Model]]'
supported-by:
- '[[Data Quality Gate]]'
---

# Data Quality

## Definition

Data Quality is the degree to which data is fit for its intended uses, assessed against explicit requirements along defined [[Data Quality Dimension|quality dimensions]].

## Explanation

Quality is **relative to use**: the same data can be adequate for trend reporting and inadequate for invoicing. Therefore quality requirements must be explicit, owned and measurable. Architecture contributes by: placing controls near the source ([[Quality Is Managed at the Source]]), building [[Data Quality Gate|quality gates]] into flows, providing lineage for root-cause analysis, and designing models that prevent invalid states.

Relevant standards include [[ISO IEC 25012 Data Quality Model]] (a quality model for data) and [[ISO 8000 Data Quality]] (a series on data quality and master data exchange).

## Distinctions

- Data quality vs **data validation**: validation is one mechanism to check quality rules.
- Data quality vs **metadata quality**: metadata has quality too (completeness of definitions, accuracy of lineage).

## Examples

- "99.5% of active policies have a valid postal code" as a measurable requirement.
