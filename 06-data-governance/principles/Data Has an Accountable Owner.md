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
