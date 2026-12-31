---
id: DA-ADR-0008
type: decision
title: Select Master Data Hub Style
domain: Master Data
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
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-28, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/137"}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/241", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The change was accepted as one sentence."}
summary: Reusable decision record for choosing whether one existing system leads, or a master data hub in registry, consolidation, coexistence or centralized style.
aliases:
- Which System Leads
decision_status: proposed
decided-by:
- '[[Enterprise Architect]]'
supported-by:
- '[[Master Data Architecture Decision Tree]]'
decides:
- '[[Master Data Management Reference Architecture]]'
---

# Select Master Data Hub Style

## Context

Shared business entities are inconsistent across systems. Decision archetype.

## Problem

Can one of the existing systems lead? If not, which [[Master Data Hub]] style fits the organisation's authoring model and ambition?

## Options

1. [[One Existing System Leads]]: the others take a copy, and no hub is needed.
2. A hub in registry, consolidation, coexistence or centralized style; see [[Master Data Hub]].

For code lists: [[Reference Data Hub]] or something simpler, see [[Select Reference Data Management Style]].

## Evaluation Criteria

Where authoring must happen; need for operational (vs analytical) consistency; tolerance for source changes; latency; organisational readiness for ownership.

## Trade-offs

A leading system costs least, but the others have to stop editing. Within the hub styles, invasiveness and cost increase from registry to centralized; so do consistency and control.

## Decision

Pending — per context; decided by [[Enterprise Architect]] with the [[Data Owner|data owners]] of the entity.

## Consequences

Chosen style determines distribution interfaces and stewardship workload.

## Assumptions

- Entity definitions are governed ([[Business Concept]]).

## Constraints

- Package applications that cannot consume external master data.

## Related Architecture

- [[Master Data Management Reference Architecture]]
- [[Select Record Matching Approach]]
