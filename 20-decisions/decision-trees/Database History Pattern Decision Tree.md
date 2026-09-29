---
id: DA-DTR-0001
type: decision-tree
title: Database History Pattern Decision Tree
domain: Architecture Decisions
layer:
- information
- logical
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
summary: Guides the choice of a history mechanism from explicit reconstruction requirements.
recommends:
- '[[System-Versioned History Table]]'
- '[[Bitemporal Data Model]]'
- '[[Slowly Changing Dimension Type 2]]'
- '[[Event Sourcing]]'
depends-on:
- '[[Historical Requirements Are Explicit]]'
---

# Database History Pattern Decision Tree

## Purpose

Select a history pattern for a data set. Input: the information-level history requirement ([[Historical Requirements Are Explicit]]). Output: patterns to evaluate in [[Select Historical Data Strategy]].

## Entry Question

**Q1. Do you need to reconstruct historical states of this data?**

## Decision Logic

- **Q1 = NO** → current state only; record "no history" explicitly in the [[Information Model]].
- **Q1 = YES** → **Q2. Is the history used for analytical reporting on descriptive attributes only?**
  - **YES** → evaluate [[Slowly Changing Dimension Type 2]].
  - **NO** → **Q3. Is historical data operationally queried (by applications/users in the operational system)?**
    - **YES** → **Q4. Must backdated (retroactive) business corrections be reconstructable "as known at" a past time?**
      - **YES** → evaluate [[Bitemporal Data Model]] (optionally physically realized with a [[System-Versioned History Table]] for transaction time).
      - **NO** → evaluate [[System-Versioned History Table]] (e.g. [[SQL Server Temporal Tables]]).
    - **NO** → **Q5. Is the reason/intent of each change required (audit with business meaning, replay)?**
      - **YES** → evaluate [[Event Sourcing]].
      - **NO** → evaluate an audit trail via [[System-Versioned History Table]] or [[Change Data Capture]] into an archive.

## Outcomes

| Path | Evaluate |
|---|---|
| no history | current state only |
| analytical attributes | [[Slowly Changing Dimension Type 2]] |
| operational, with retroactive corrections | [[Bitemporal Data Model]] |
| operational, recorded state only | [[System-Versioned History Table]] |
| audit/event, intent required | [[Event Sourcing]] |
| audit, intent not required | [[System-Versioned History Table]] / [[Change Data Capture]] |

## Assumptions

- The tree produces candidates to **evaluate**, not decisions. Decisions are recorded as ADRs.

## Limitations

- Does not cover retention and erasure conflicts ([[Data Lifecycle]]); does not cover history of reference data code lists.
