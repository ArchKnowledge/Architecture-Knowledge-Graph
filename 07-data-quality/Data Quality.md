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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.1
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Wang & Strong, Beyond Accuracy: What Data Quality Means to Data Consumers, Journal of Management Information Systems 12(4), 1996, pp. 5-33, https://doi.org/10.1080/07421222.1996.11518099"
  - "UK Government, The Government Data Quality Framework, 2020, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework"
evidence:
  - {type: source-check, ref: "Wang & Strong 1996, section Related Research, read in the copy at web.mit.edu/tdqm", date: 2026-12-23, note: "Grade B. Supports: data quality as fitness for use by data consumers, divided into dimensions, and judged in the context of the task. Not covered: assessment against explicit requirements. Checked by an AI assistant."}
  - {type: source-check, ref: "UK Government 2020, principles 2 and 3", date: 2026-12-31, note: "Grade B. Supports: data has to be fit for its purpose, that depends on what users need, and requirements for quality are made clear. It does not use the word degree. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/252", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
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

Not all data needs the same care. [[Select Level of Care for a Data Element]] helps to find the few pieces that do.

Quality is **relative to use**: the same data can be adequate for trend reporting and inadequate for invoicing. Therefore quality requirements must be explicit, owned and measurable. Architecture contributes by: placing controls near the source ([[Quality Is Managed at the Source]]), building [[Data Quality Gate|quality gates]] into flows, providing lineage for root-cause analysis, and designing models that prevent invalid states.

Relevant standards include [[ISO IEC 25012 Data Quality Model]] (a quality model for data) and [[ISO 8000 Data Quality]] (a series on data quality and master data exchange).

## Distinctions

- Data quality vs **data validation**: validation is one mechanism to check quality rules.
- Data quality vs **metadata quality**: metadata has quality too (completeness of definitions, accuracy of lineage).

## Examples

- "99.5% of active policies have a valid postal code, so that letters arrive": a use, and a requirement that you can measure. For a count per country, the same data would be good enough with far fewer postal codes.
