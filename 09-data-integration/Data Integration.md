---
id: DA-CON-0029
type: concept
title: Data Integration
domain: Data Integration
layer:
- logical
- physical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
maturity: 2
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.2
created: 2026-09-29
updated: 2026-12-24
review_cycle: biennial
review_date: 2027-04-05
sources: []
evidence: []
definition: The combination of data from different sources, and its movement between systems, so that it can be used consistently for a shared purpose.
part-of:
- '[[Data Architecture]]'
governed-by:
- '[[Data Contract]]'
decided-by:
- '[[Select Data Integration Style]]'
---

# Data Integration

## Definition

Data Integration is the combination of data from different sources, and its movement between systems, so that it can be used consistently for a shared purpose.

## Explanation

Integration styles differ in latency, coupling, and where transformation happens:

| Style | Latency | Coupling | Pattern |
|---|---|---|---|
| Batch | hours–days | low runtime coupling | [[Batch Extract-Transform-Load]] |
| Change-based | seconds–minutes | medium | [[Change Data Capture]] |
| Event-based | seconds | domain events as contract | [[Event Sourcing]] / event streaming |
| Virtual | query-time | high runtime coupling | [[Data Virtualization]] |

The semantic side of integration (do these fields mean the same?) is often the harder part; see [[Meaning Before Representation]]. Interfaces should be governed by explicit [[Data Contract|data contracts]]. Anti-pattern: [[Point-to-Point Integration Sprawl]].

## Distinctions

- Integration vs [[Interaction Style]]: bringing data together, or one system that needs something from another.
- Integration vs [[Data Migration]]: permanent vs transitional.

## Examples

- Replicating customer changes from CRM to the data warehouse via CDC every minute.
