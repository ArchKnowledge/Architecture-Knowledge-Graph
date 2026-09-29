---
id: DA-DTR-0002
type: decision-tree
title: Data Integration Pattern Decision Tree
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
summary: Guides the choice of an integration style based on copy permission, latency and the need for business intent.
recommends:
- '[[Batch Extract-Transform-Load]]'
- '[[Change Data Capture]]'
- '[[Event Sourcing]]'
- '[[Data Virtualization]]'
- '[[Data Contract]]'
---

# Data Integration Pattern Decision Tree

## Purpose

Select candidate integration patterns for a data flow; input to [[Select Data Integration Style]].

## Entry Question

**Q1. May the data be physically copied to the consumer's environment?**

## Decision Logic

- **Q1 = NO** → evaluate [[Data Virtualization]].
- **Q1 = YES** → **Q2. Is latency below ~15 minutes required?**
  - **NO** → evaluate [[Batch Extract-Transform-Load]].
  - **YES** → **Q3. Do consumers need business events (intent), not row changes?**
    - **YES** → evaluate event-based integration ([[Event Sourcing]] or published domain events).
    - **NO** → evaluate [[Change Data Capture]].
- **In all cases** → **Q4. Is the interface cross-team or multi-consumer?** → **YES** → add a [[Data Contract]].

## Outcomes

| Condition | Evaluate |
|---|---|
| no copy allowed | [[Data Virtualization]] |
| latency tolerant | [[Batch Extract-Transform-Load]] |
| low latency, row changes | [[Change Data Capture]] |
| low latency, business events | [[Event Sourcing]] |
| cross-team | + [[Data Contract]] |

## Assumptions

- The 15-minute threshold is illustrative; set per organisation.

## Limitations

- Does not address API-based request/response integration (candidate for a next batch).
