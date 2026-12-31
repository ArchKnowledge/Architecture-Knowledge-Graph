---
id: DA-TPL-0003
type: template
title: Data Model Review Checklist
domain: Data Modeling
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Regulation (EU) 2016/679, article 5, https://gdpr-info.eu/art-5-gdpr/"
evidence:
  - {type: source-check, ref: "Regulation (EU) 2016/679, article 5, read at gdpr-info.eu", date: 2026-12-31, note: "Grade A for the text of the law, on a site that is not of the EU. Supports check 9: personal data is limited to what is necessary for the purpose. The other checks are our own. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/264", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Checklist for reviewing a data model at its layer, derived from the principles, patterns and anti-patterns in this knowledge base.
schema_ref: assessment-criterion.schema.yaml
supports:
- '[[Model Validation Control]]'
- '[[Architecture Review Control]]'
derived-from:
- '[[Meaning Before Representation]]'
- '[[Decisions Belong to Their Layer]]'
- '[[Historical Requirements Are Explicit]]'
---

# Data Model Review Checklist

## Purpose

Structured review of a [[Data Model]] submission.

## Template

| # | Check | Source knowledge | Result (yes/no/n.a.) | Note |
|---|---|---|---|---|
| 1 | The model states its layer (conceptual / information / logical / physical). | [[Architecture Layer]] | | |
| 2 | Every entity/class links to a governed concept. | [[Concept-to-Model Traceability]] | | |
| 3 | No attribute carries more than one meaning. | [[Overloaded Attribute]] | | |
| 4 | History requirements are stated per entity and the mechanism is justified. | [[Historical Requirements Are Explicit]] | | |
| 5 | Authoritative source is identified for shared entities. | [[Each Data Element Has an Authoritative Source]] | | |
| 6 | Reference data uses governed code lists. | [[Reference Data]] | | |
| 7 | Quality rules are specified for critical attributes. | [[Data Quality Rule Specification]] | | |
| 8 | Classification is set for sensitive data. | [[Security Classification Control]] | | |
| 9 | All personal data in the model is needed for its purpose. | [[Data Protection by Design]] | | |
| 10 | Decisions taken are recorded as ADRs. | [[Architecture Decisions Are Traceable]] | | |
| 11 | No decisions belonging to another layer are made implicitly. | [[Decisions Belong to Their Layer]] | | |

## Usage Guidance

Binary results are intentional: the checklist gates approval; maturity is assessed separately.
