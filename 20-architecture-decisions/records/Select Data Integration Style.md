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
version: 0.1.3
created: 2026-09-29
updated: 2026-12-24
sources: []
evidence: []
summary: Reusable decision record for choosing between batch ETL/ELT, change data capture, event-based integration and data virtualization for a data flow.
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
2. [[Change Data Capture]]
3. Event-based integration ([[Event Sourcing]] or [[Event-Driven Integration]])
4. [[Data Virtualization]]

Cross-cutting: govern the interface with a [[Data Contract]].

## Evaluation Criteria

Latency; volume; need for deletes; need for business intent; source load; coupling; history requirement; privacy (copy or not).

## Trade-offs

See the comparison in [[Data Integration]].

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
