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
version: 0.1.1
created: 2026-09-29
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-02-01
sources: []
evidence: []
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
2. [[System-Versioned History Table]] (transaction time).
3. [[Slowly Changing Dimension Type 2]] (analytical attribute history).
4. [[Bitemporal Data Model]] (valid + transaction time).
5. [[Event Sourcing]] (history with business intent).

## Evaluation Criteria

- Required reconstruction questions ("as was", "as known at", "why changed").
- Frequency of retroactive corrections.
- Regulatory reproducibility.
- Query complexity acceptable to consumers.
- Storage and retention ([[Data Lifecycle]], [[GDPR]]).
- Team skills and platform support.

## Trade-offs

| Option | Reconstructs | Cost |
|---|---|---|
| None | — | lowest |
| System-versioned | as recorded | low (DBMS) |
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
