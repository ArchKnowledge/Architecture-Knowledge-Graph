---
id: DA-ADR-0009
type: decision
title: Select Data Migration Approach
domain: Data Migration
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
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_cycle: semiannual
review_date: 2027-03-29
sources: []
evidence: []
summary: Reusable decision record for choosing between big-bang and phased migration, including history migration and reconciliation strategy.
decision_status: proposed
decided-by:
- '[[Data Architect]]'
supported-by:
- '[[Data Migration Approach Decision Tree]]'
---

# Select Data Migration Approach

## Context

Data must be moved to a new system. Decision archetype.

## Problem

Which cut-over approach and which scope of history migration?

## Options

1. [[Big Bang Data Migration]]
2. [[Phased Data Migration]]
Sub-decision on history: migrate full history / recent history + archive / current state + archive.

## Evaluation Criteria

Downtime tolerance; partitionability of data; volume; coexistence feasibility; regulatory history obligations; reconciliation effort.

## Trade-offs

Big bang: simple, concentrated risk. Phased: lower per-event risk, coexistence cost.

## Decision

Pending — per context; [[Data Architect]] proposes, business owner accepts the risk.

## Consequences

Reconciliation and [[Data Quality Gate|quality gates]] are mandatory in both approaches.

## Assumptions

- Source data is profiled (avoid [[Migration Without Data Profiling]]).

## Constraints

- Contractual end dates of legacy systems.

## Related Architecture

- None yet; candidate reference architecture "Data Migration Factory" (next batch).
