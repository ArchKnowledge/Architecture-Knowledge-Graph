---
id: DA-ADR-0006
type: decision
title: Select Historical Data Strategy
domain: Data Modeling
layer:
- information
- logical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.4.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-28, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/149", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Not all situations were asked; the scores were not judged."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/249", note: "Prepared by an AI assistant. Verdict: good, given on a description. The reviewer saw one small situation with the advice before and after, not the wording of the new question."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.4.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/273", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Reusable decision record for choosing how history is kept for a data set — none, system-versioned, SCD2, bitemporal or event-sourced — based on explicit reconstruction requirements.
decision_status: proposed
addresses:
- '[[Temporal Data Management]]'
depends-on:
- '[[Historical Requirements Are Explicit]]'
decided-by:
- '[[Data Architect]]'
supported-by:
- '[[Database History Pattern Decision Tree]]'
decides:
- '[[Governed Analytical Data Platform]]'
---

# Select Historical Data Strategy

## Context

A data set (entity, domain, platform layer) needs a history strategy. This record is a **decision archetype**: copy it into a project decision and fill in the specifics.

## Problem

Which history mechanism satisfies the stated reconstruction requirements at acceptable cost?

## Options

1. Current state only (no history).
2. [[System-Versioned History Table]] (transaction time), if needed with a field for the reason of each change. For an audit trail, [[Change Data Capture]] can also pass the changes on to another place that keeps them.
3. [[Slowly Changing Dimension Type 2]] (analytical attribute history).
4. [[Bitemporal Data Model]] (valid + transaction time).
5. [[Event Sourcing]] (history with business intent, when the events themselves must be replayed).
6. [[Dated Copy]] (the state at a few fixed moments, for reports).

## Evaluation Criteria

- Required reconstruction questions ("as was", "as known at", "why changed").
- Frequency of retroactive corrections.
- Regulatory reproducibility. Without backdated corrections, one time dimension is enough; keep the report together with the figures it used.
- Query complexity acceptable to consumers.
- Storage and retention ([[Data Lifecycle]], [[GDPR]]).
- Team skills and platform support.

## Trade-offs

| Option | Reconstructs | Cost |
|---|---|---|
| None | — | lowest |
| Dated copy | as was, at fixed moments only | very low |
| System-versioned | as recorded; the reason only from a field that the application fills in | low (DBMS) |
| SCD2 | as was (analytical) | low–medium |
| Bitemporal | as was, as known | high |
| Event sourcing | as was + intent, replay | high, paradigm shift |

## Decision

Pending — to be made per context by the [[Data Architect]], after the information-level requirement is approved (see [[Decision Rights Model]]).

## Consequences

Depends on option; record retention and query patterns accordingly.

## Assumptions

- History requirements are specified per [[Historical Requirements Are Explicit]].

## Constraints

- Platform capabilities (e.g. [[SQL Server Temporal Tables]] available or not).

## Related Architecture

- [[Governed Analytical Data Platform]]
- [[Select Data Modeling Paradigm]]: the structure of the model limits which history patterns fit
