---
id: DA-PRI-0005
type: principle
title: Quality Is Managed at the Source
domain: Data Quality
layer:
- business
- cross-layer
status: proposed
quality: draft
confidence: high
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "UK Government, The Government Data Quality Framework: guidance, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance"
evidence:
  - {type: source-check, ref: "UK Government Data Quality Framework, guidance, root cause analysis", date: 2026-12-30, note: "Grade B. Supports: fix problems as close to the source as possible; a short-term fix elsewhere may be needed. Correcting in one place and keeping the original value is our own advice. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/231", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Data quality issues are prevented and corrected as close as possible to where data is created, rather than repaired downstream.
assessed-by:
- '[[Data Quality Rules Are Defined and Measured]]'
---

# Quality Is Managed at the Source

## Statement

Data quality issues shall be prevented and corrected as close as possible to where data is created, rather than repaired downstream.

## Rationale

Downstream repairs multiply (every consumer fixes the same problem differently) and hide root causes.

## Implications

- Quality rules are owned by the producing domain and enforced at entry or at the producer interface ([[Data Contract]]).
- Downstream [[Data Quality Gate|quality gates]] detect and report, and route issues back to the source.

## Consequences

- Positive: single fix, consistent data.
- Negative: sources may be legacy or external systems that cannot be changed; then the correction downstream is a documented exception.

## Applicability

All shared data.

## Exceptions

External data sources beyond organisational control; migration cleansing ([[Data Migration]]) as a one-time activity. When the source cannot be changed, correct the data in one place for everyone, and keep the original value. For an external source this can be permanent.

## Related Principles

- [[Data Has an Accountable Owner]]
