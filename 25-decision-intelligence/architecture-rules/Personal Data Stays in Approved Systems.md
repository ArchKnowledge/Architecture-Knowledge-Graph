---
id: DA-ARL-0006
type: architecture-rule
title: Personal Data Stays in Approved Systems
domain: Decision Intelligence
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Personal data is only in systems that may hold personal data.
rule:
  scope: architecture
  for_type: data
  when: {personal: true}
  assert: {held_in: {may_hold_personal_data: true}}
  severity: error
related-to:
- '[[GDPR]]'
---

# Personal Data Stays in Approved Systems

## Rule

Every system that has personal data, as source or through a flow, has `may_hold_personal_data: true`. If the file does not say so, the answer is unknown.

## Rationale

Personal data often spreads through a report or an export, further than anyone decided. The rule finds those places. It cannot say whether the use is allowed by law. That stays a question for the [[Privacy Specialist]].

## Enforcement

`dakb.py conformance FILE` checks a described architecture on your own computer. The rule does not apply to this knowledge graph itself.

## Exceptions

Write an exception in the file, with the reason, who decided it and an end date. After that date, it counts as a violation again.
