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
version: 0.1.2
created: 2026-09-29
updated: 2026-12-24
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-26, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/137"}
summary: Reusable decision record for choosing a master data implementation style — registry, consolidation, coexistence or centralized.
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

Which [[Master Data Hub]] style fits the organisation's authoring model and ambition?

## Options

Registry, consolidation, coexistence, centralized — see [[Master Data Hub]]. For code lists: [[Reference Data Hub]] or something simpler, see [[Select Reference Data Management Style]].

## Evaluation Criteria

Where authoring must happen; need for operational (vs analytical) consistency; tolerance for source changes; latency; organisational readiness for ownership.

## Trade-offs

Invasiveness and cost increase from registry to centralized; so do consistency and control.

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
