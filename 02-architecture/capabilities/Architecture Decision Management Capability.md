---
id: DA-CAP-0002
type: capability
title: Architecture Decision Management Capability
domain: Architecture
status: proposed
quality: draft
confidence: medium
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/262", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: The ability to take, record, govern and trace architecture decisions consistently across teams.
requires:
- '[[Architecture Decision]]'
supported-by:
- '[[Decision Approval Control]]'
---

# Architecture Decision Management Capability

## Description

Taking decisions with explicit criteria and options, recording them, approving them with the right decision rights, and tracing them to implementation.

## Outcomes

Fewer re-debated decisions; auditable architecture; faster onboarding.

## Enablers

[[Architecture Decision Framework]], [[Decision Rights Model]], decision trees and scoring models.

## Maturity Indicators

| Level | Indicator |
|---|---|
| 1 Fragmented | Decisions in meeting notes and e-mail |
| 2 Documented | ADRs written for some decisions |
| 3 Structured | ADRs linked to principles, patterns and architectures |
| 4 Governed | Approval per decision rights, recorded and auditable |
| 5 Executable | Decision logic and rules executed by tools; decisions validated against implementations |
