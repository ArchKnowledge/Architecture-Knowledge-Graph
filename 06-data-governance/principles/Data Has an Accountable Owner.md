---
id: DA-PRI-0001
type: principle
title: Data Has an Accountable Owner
domain: Data Governance
layer:
- business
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
  - "UK Government, Data ownership in government: data ownership model, https://www.gov.uk/government/publications/data-ownership-in-government/data-ownership-model"
evidence:
  - {type: source-check, ref: "UK Government, Data ownership model", date: 2026-12-30, note: "Grade B, about government data. Supports: data owners are accountable and make the major decisions; data stewards are responsible for the daily management. It does not ask for exactly one owner. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/231", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Every governed data set, concept and architecture artifact has exactly one accountable owner with decision rights over it.
applies-to:
- '[[Business Concept]]'
assessed-by:
- '[[Data Ownership Is Assigned]]'
---

# Data Has an Accountable Owner

## Statement

Every governed data set, [[Business Concept|concept]] and architecture artifact shall have exactly one accountable owner with decision rights over it.

## Rationale

Without an accountable owner, definitions drift, quality issues have no one to escalate to, and access decisions default to whoever administers the system.

## Implications

- Ownership is recorded as metadata and checked by the [[Ownership Control]].
- Objects without owner cannot pass beyond `proposed` in the [[Governance Lifecycle]] (enforced by the validator for knowledge objects).
- The owner decides and answers for the data. A [[Data Steward]] can do the daily work.
- Record the role as well as the name, so that ownership does not disappear when somebody leaves.
- Owners must have authority matching their scope; see [[Decision Rights Model]].

## Consequences

- Positive: clear escalation, faster decisions, measurable accountability.
- Negative: requires organisational commitment; nominal owners without time are a known failure mode.

## Applicability

All shared and governed data; knowledge objects of this knowledge base.

## Exceptions

Transient technical data (logs, temporary staging) may be owned collectively by the platform team. Exceptions are granted by the [[Data Governance]] body and recorded.

## Related Principles

- [[Governance Is Embedded in Delivery]]
- [[Each Data Element Has an Authoritative Source]]
