---
id: DA-PAT-0005
type: pattern
title: Change Data Capture
domain: Data Integration
layer:
- logical
- technical
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
publication_tier: community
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
summary: Detect inserts, updates and deletes in a source database (typically from its transaction log) and propagate them as a change stream to targets.
aliases:
- CDC
realizes:
- '[[Data Integration]]'
alternative-to:
- '[[Batch Extract-Transform-Load]]'
---

# Change Data Capture

## Problem

Targets need source changes with low latency, without heavy load on the source and without modifying the source application.

## Context

Replication to warehouses/lakes, cache invalidation, phased migrations.

## Forces

- Low latency vs. source impact.
- Technical change events vs. business meaning.

## Solution

Read the database transaction log (or triggers/timestamps as weaker variants), emit ordered change events per row, and apply them to targets.

## Architecture

```text
Source DB log → CDC connector → change stream (topic/queue) → target appliers / consumers
```

## Advantages

- Near-real-time; low source impact (log-based).
- Captures deletes (log-based).

## Disadvantages

- Exposes the source's physical schema as an implicit contract.
- Row-level changes lack business intent.

## Risks

- Source schema changes break consumers → mitigate with a [[Data Contract]].
- Log retention and connector outages cause gaps; needs reconciliation.

## When to Use

- Low-latency replication; [[Phased Data Migration]] synchronization.

## When Not to Use

- Consumers need business events → [[Event Sourcing]] / domain events.
- Daily latency suffices → [[Batch Extract-Transform-Load]].

## Alternatives

[[Batch Extract-Transform-Load]], [[Event Sourcing]], [[Data Virtualization]].

## Examples

- Streaming CRM customer changes into a lakehouse bronze layer ([[Layered Data Refinement]]).

## Related Decisions

- [[Select Data Integration Style]]
