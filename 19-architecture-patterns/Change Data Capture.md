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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.4.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "Microsoft, What is change data capture (CDC)?, SQL Server documentation, page dated 2023-10-19, https://learn.microsoft.com/en-us/sql/relational-databases/track-changes/about-change-data-capture-sql-server"
  - "Debezium documentation, https://debezium.io/documentation/reference/stable/index.html"
  - "Debezium, Frequently asked questions, https://debezium.io/documentation/faq/"
evidence:
  - {type: source-check, ref: "Microsoft, What is change data capture, data flow", date: 2026-12-23, note: "Grade A for SQL Server, C for the pattern. Supports: inserts, updates and deletes are read from the transaction log and offered to consumers such as ETL. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "Debezium documentation, introduction and architecture page", date: 2026-12-23, note: "Grade A for Debezium, C for the pattern. Supports: row-level changes per table are published as an ordered change event stream. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "Debezium FAQ, on crashes and duplicate events", date: 2026-12-30, note: "Grade A for Debezium, C for the pattern. Supports: after a crash, consumers see every event at least once, so sometimes twice. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.4.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/197", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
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

Start with a full copy of the data, because the log does not go back to the beginning. Then read the database transaction log (or triggers/timestamps as weaker variants), emit ordered change events per row, and apply them to targets.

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
- After a failure, a change can arrive twice. Receivers have to cope with that; see [[Idempotent Receiver]].

## When to Use

- Low-latency replication; [[Phased Data Migration]] synchronization.

## When Not to Use

- Consumers need business events, not changed rows → [[Event-Driven Integration]].
- Daily latency suffices → [[Batch Extract-Transform-Load]].

## Alternatives

[[Batch Extract-Transform-Load]], [[Event-Driven Integration]], [[Data Virtualization]].

## Examples

- Streaming CRM customer changes into a lakehouse bronze layer ([[Layered Data Refinement]]).

## Related Decisions

- [[Select Data Integration Style]]
