---
id: DA-CON-0022
type: concept
title: Data Quality Dimension
domain: Data Quality
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
maturity: 2
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-29
sources:
  - "UK Government, The Government Data Quality Framework, 2020, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework"
evidence:
  - {type: source-check, ref: "UK Government 2020, core data quality dimensions", date: 2026-12-23, note: "Grade B. Supports: the same six dimensions as in the table, taken from DAMA UK, used to measure quality. Checked by an AI assistant."}
definition: A named aspect of data quality — such as completeness, accuracy, consistency, timeliness, validity or uniqueness — along which quality requirements are specified and measured.
derived-from:
- '[[ISO IEC 25012 Data Quality Model]]'
- '[[DAMA-DMBOK]]'
---

# Data Quality Dimension

## Definition

A Data Quality Dimension is a named aspect of data quality along which requirements are specified and measured.

## Explanation

Commonly used dimensions (lists differ between sources; this is common practice, not a single standard):

| Dimension | Question |
|---|---|
| Completeness | Are required values present? |
| Validity | Do values conform to the defined domain/format? |
| Accuracy | Do values correctly represent reality? |
| Consistency | Do related values agree across records and systems? |
| Timeliness | Is data available and current when needed? |
| Uniqueness | Is each real-world entity represented once? |

[[ISO IEC 25012 Data Quality Model]] defines its own set of characteristics (inherent and system-dependent); names and definitions differ from the list above. Mapping between the two is an open task.

## Distinctions

- A dimension is not a rule: rules are concrete, testable checks that measure a dimension.

## Examples

- Rule "email matches pattern" measures *validity*; "customer has exactly one active record" measures *uniqueness*.

## Open Questions

- Map the common-practice dimensions to the ISO/IEC 25012 characteristics after verification against the standard text.
