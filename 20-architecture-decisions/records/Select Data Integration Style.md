---
id: DA-ADR-0007
type: decision
title: Select Data Integration Style
domain: Data Integration
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-28, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/149", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Not all situations were asked; the scores were not judged."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/247", note: "Prepared by an AI assistant. Verdict: good, given on a description. The reviewer saw one small situation with the advice before and after, not the wording of the new question."}
summary: Reusable decision record for choosing between batch ETL/ELT, small batches, change data capture, event-based integration and data virtualization for a data flow.
decision_status: proposed
decided-by:
- '[[Solution Architect]]'
supported-by:
- '[[Data Integration Pattern Decision Tree]]'
decides:
- '[[Governed Analytical Data Platform]]'
---

# Select Data Integration Style

## Context

A consumer needs data from one or more producers. Decision archetype.

## Problem

Which integration style meets latency, coupling, history and governance needs?

## Options

1. [[Batch Extract-Transform-Load]]
2. [[Micro-Batch Processing]]
3. [[Change Data Capture]]
4. [[Event-Driven Integration]]. This does not require [[Event Sourcing]]; that is a choice of the publisher about its own records.
5. [[Data Virtualization]]
6. [[Small Job by Hand]], for a little data a few times a year

Cross-cutting: govern the interface with a [[Data Contract]].

## Evaluation Criteria

Latency; volume; need for deletes; need for business intent; source load; coupling; history requirement; privacy (copy or not).

## Trade-offs

See the comparison in [[Data Integration]]. Everything that you build has to be maintained as well. For a few times a year, that costs more than it saves.

## Decision

Pending — per context. [[Solution Architect]] decides within the platform standards set by the [[Platform Architect]] and data architecture principles.

## Consequences

Each style creates obligations: reconciliation (batch), contract on physical schema (CDC), event versioning (events), source capacity (virtualization).

## Assumptions

- Authoritative source is designated ([[Each Data Element Has an Authoritative Source]]).

## Constraints

- Source system capabilities (log access, APIs).

## Related Architecture

- [[Governed Analytical Data Platform]]
- [[Select Canonical Model or Direct Mappings]]: what the exchanged data looks like.
- [[Select Data Sharing Between Organisations]]: when the receiver is another organisation.
