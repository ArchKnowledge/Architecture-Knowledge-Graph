---
id: DA-DTR-0004
type: decision-tree
title: Data Migration Approach Decision Tree
domain: Architecture Decisions
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
publication_tier: professional
owner: unassigned
reviewer: unassigned
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_date: 2027-03-29
sources: []
summary: Guides the choice between big-bang and phased migration and the history scope to migrate.
recommends:
- '[[Big Bang Data Migration]]'
- '[[Phased Data Migration]]'
- '[[Change Data Capture]]'
- '[[Data Quality Gate]]'
---

# Data Migration Approach Decision Tree

## Purpose

Select a migration approach; input to [[Select Data Migration Approach]].

## Entry Question

**Q0 (precondition). Has the source data been profiled?** If not, profile first — see [[Migration Without Data Profiling]].

## Decision Logic

- **Q1. Can the business tolerate the downtime of a single cut-over (incl. rollback margin)?**
  - **NO** → evaluate [[Phased Data Migration]] (synchronise with [[Change Data Capture]]).
  - **YES** → **Q2. Can the data be partitioned into independent waves?**
    - **NO** → evaluate [[Big Bang Data Migration]].
    - **YES** → **Q3. Is the risk of one event acceptable (after rehearsals)?**
      - **YES** → evaluate [[Big Bang Data Migration]].
      - **NO** → evaluate [[Phased Data Migration]].
- **History sub-decision. Must history be operationally available in the target?**
  - **YES** → migrate history in its temporal form (see [[Select Historical Data Strategy]]).
  - **NO** → migrate current state; archive history read-only with [[Data Lineage|lineage]].
- **Always** → reconciliation and [[Data Quality Gate|quality gates]] per load.

## Outcomes

| Path | Evaluate |
|---|---|
| no downtime tolerance | [[Phased Data Migration]] |
| inseparable data | [[Big Bang Data Migration]] |
| separable, risk acceptable | [[Big Bang Data Migration]] |
| separable, risk not acceptable | [[Phased Data Migration]] |

## Assumptions

- Rehearsals with production-like data are possible.

## Limitations

- Does not cover package-specific migration tools.
