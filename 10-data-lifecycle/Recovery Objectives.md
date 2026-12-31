---
id: DA-CON-0046
type: concept
title: Recovery Objectives
domain: Data Lifecycle
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-12-24
updated: 2026-12-31
sources:
  - "NIST, SP 800-34 Rev. 1, Contingency Planning Guide for Federal Information Systems, 2010, https://doi.org/10.6028/NIST.SP.800-34r1"
evidence:
  - {type: source-check, ref: "NIST SP 800-34 Rev. 1, definitions of RTO and RPO", date: 2026-12-24, note: "Grade B, a government agency. Supports both definitions: the longest time that a system may be unavailable, and the moment to which data must be recovered after an outage. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: How much recent data may be lost after an accident, and how long recovery may take.
definition: 'Two limits for a set of data or a system: how much of the latest data may be lost after an accident, and how long it may take before people can work again.'
maturity: 1
aliases:
- RPO and RTO
- Recovery Point Objective
- Recovery Time Objective
---

# Recovery Objectives

## Definition

Recovery Objectives are two limits for a set of data or a system: how much of the latest data may be lost after an accident, and how long it may take before people can work again.

## Explanation

| Question | Known as | Example |
|---|---|---|
| How much recent work may be lost? | recovery point objective (RPO) | the orders of the last hour |
| How long may it take? | recovery time objective (RTO) | half a day |

The two are separate. A payroll may be away for two days, while no change may be lost. A public website must be back within minutes, while losing an hour of changes does no harm.

People who use the data set the limits, and not the technical team. "Nothing and never" is an expensive answer. Ask what an hour without the system costs, and what people do on paper in the meantime.

[[Select Backup and Recovery Approach]] uses the answers.

## Distinctions

- Objective ≠ measurement. Only a test shows whether you reach the limit.
- Recovery ≠ history. Showing how a customer looked last year belongs to [[Temporal Data Management]].

## Examples

- Web shop: lose at most five minutes of orders, back within an hour.
- Reports: lose at most one day, back within two days.
