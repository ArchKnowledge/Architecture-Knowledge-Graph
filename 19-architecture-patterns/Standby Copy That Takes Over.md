---
id: DA-PAT-0122
type: pattern
title: Standby Copy That Takes Over
domain: Data Lifecycle
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-24
updated: 2026-12-24
sources:
  - "PostgreSQL documentation, High availability, load balancing, and replication, https://www.postgresql.org/docs/current/high-availability.html"
  - "AWS, Disaster recovery options in the cloud, https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html"
evidence:
  - {type: source-check, ref: "PostgreSQL, High availability", date: 2026-12-24, note: "Grade A for PostgreSQL. Supports: a second server can take over quickly when the first one fails. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, Disaster recovery options in the cloud", date: 2026-12-24, note: "Grade C, a vendor on a subject wider than its product. Supports: continuous copying loses almost nothing, but may not protect against damaged or deleted data as a backup does. Checked by an AI assistant."}
summary: Keep a second, running copy up to date in another place, so that it can take over within minutes.
realizes:
- '[[Recovery Objectives]]'
aliases:
- Failover
- High Availability Replica
---

# Standby Copy That Takes Over

## Problem

A server or a whole location fails, and people cannot wait until a backup is restored.

## Context

Systems where every quarter of an hour without work is expensive or dangerous.

## Forces

- Continue quickly vs. pay for a second system that mostly waits.

## Solution

Run a second copy that receives every change. Put it in another building or region when a whole location may fail. Decide beforehand who or what switches over, and when. Make sure that never both copies accept changes at the same time. Practise switching over and back. Keep a [[Backup Kept Apart]] as well, because a mistake is copied along within a second.

## Architecture

```text
users ──► first copy ──every change──► standby copy
   └───────── after a failure ───────────►
```

## Advantages

- People continue within minutes.
- Maintenance is possible without closing.

## Disadvantages

- Nearly twice the costs.
- Switching over is a complicated moment.

## Risks

- The last changes are missing in the standby copy, unless the first one waits for it.
- It has never been tested, and does not start.

## When to Use

- Work must continue within minutes after a failure.

## When Not to Use

- Instead of a backup. That is [[A Second Copy Instead of a Backup]].

## Alternatives

Restore a backup on new equipment, when a few hours are acceptable.

## Examples

- An emergency room uses the standby copy after a power failure in the first building.

## Related Decisions

- [[Select Backup and Recovery Approach]]
