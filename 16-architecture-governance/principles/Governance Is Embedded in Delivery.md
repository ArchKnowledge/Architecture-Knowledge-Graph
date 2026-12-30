---
id: DA-PRI-0009
type: principle
title: Governance Is Embedded in Delivery
domain: Architecture Governance
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "DORA, Capabilities: Streamlining change approval, https://dora.dev/capabilities/streamlining-change-approval/"
evidence:
  - {type: source-check, ref: "DORA, Streamlining change approval", date: 2026-12-30, note: "Grade C, about software delivery only. Supports: review by a colleague and automated tests during the work; approval by outsiders slows delivery, and no evidence was found that it lowers the share of failed changes. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/231", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Governance controls are built into the delivery workflow as automated and review steps, rather than applied as a separate documentation phase at the end.
realized-by:
- '[[Mandatory Metadata Control]]'
---

# Governance Is Embedded in Delivery

## Statement

Governance controls shall be built into the delivery workflow as automated checks and review steps, rather than applied as a separate documentation phase at the end.

## Rationale

End-of-process governance finds problems when they are most expensive to fix and turns governance into paperwork.

## Implications

- Controls have triggers inside the workflow (pull request, model check-in, deployment).
- A colleague and automated tests check normal changes. Changes with a high risk get more attention.
- Automated validation produces VALID / WARNING / BLOCKING ERROR, as this repository does with `00-system/validation/dakb.py`.

## Consequences

- Positive: earlier feedback, less bureaucracy, evidence generated automatically.
- Negative: requires tooling and explicit, machine-checkable rules.

## Applicability

Architecture and data delivery; this knowledge base itself.

## Exceptions

Governance decisions requiring human judgement remain human ([[Knowledge Repository Governance]]); automation provides evidence, not approval.

## Related Principles

- [[Metadata Is Captured by Design]]
