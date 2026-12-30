---
id: DA-PRI-0010
type: principle
title: Historical Requirements Are Explicit
domain: Data Lifecycle
layer:
- business
- information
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
  - "General Data Protection Regulation, article 5, https://gdpr-info.eu/art-5-gdpr/"
evidence:
  - {type: source-check, ref: "GDPR, article 5(1)(e)", date: 2026-12-30, note: "Grade A, the law. Supports: personal data is kept no longer than the purpose needs, with exceptions for archives, research and statistics. It says nothing about time dimensions. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/231", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Requirements for history — which data, which time dimensions, which reconstruction questions and retention — are stated explicitly at the information layer before a history mechanism is chosen.
assessed-by:
- '[[History Requirements Are Specified]]'
---

# Historical Requirements Are Explicit

## Statement

Requirements for history — which data, which time dimensions (valid time, transaction time), which reconstruction questions and which retention — shall be stated explicitly at the information layer before a history mechanism is chosen.

## Rationale

History mechanisms are expensive to change after go-live. Choosing [[System-Versioned History Table|system versioning]] when the business needs valid-time corrections — or vice versa — is a common and costly mistake.

## Implications

- Information models annotate history requirements per entity/attribute.
- Record for personal data how long it may be kept. The law does not allow keeping it for longer than the purpose needs.
- When you are not sure whether history is needed, and it is not personal data, keep the changes. They cannot be recovered later. Compare this with the cost of storing them.
- The mechanism is selected with [[Database History Pattern Decision Tree]].

## Consequences

- Positive: right-sized history, fewer rebuilds.
- Negative: requires business stakeholders to answer temporal questions they rarely consider.

## Applicability

Operational and analytical data subject to audit, correction or regulatory reconstruction.

## Exceptions

Data without any history requirement is explicitly marked as "current-state only".

## Related Principles

- [[Decisions Belong to Their Layer]]
