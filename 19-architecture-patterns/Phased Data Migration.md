---
id: DA-PAT-0015
type: pattern
title: Phased Data Migration
domain: Data Migration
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
summary: Migrate data in successive waves (by product, region or entity), with source and target coexisting and synchronised during the transition.
aliases:
- Incremental Migration
- Trickle Migration
realizes:
- '[[Data Migration]]'
alternative-to:
- '[[Big Bang Data Migration]]'
depends-on:
- '[[Change Data Capture]]'
---

# Phased Data Migration

## Problem

A single cut-over is too risky or impossible within the available downtime.

## Context

Large or business-critical migrations; systems that can coexist.

## Forces

- Risk reduction vs. cost and complexity of coexistence.

## Solution

Partition the data into waves. For each wave: migrate, reconcile, switch users/processes. Keep source and target synchronised (e.g. [[Change Data Capture]] or dual write) for data shared across waves.

## Architecture

```text
Legacy ──wave 1..n migration──▶ Target
   ▲  ◀──── synchronisation (bidirectional where needed) ────┘
```

## Advantages

- Smaller blast radius; learning between waves.

## Disadvantages

- Coexistence complexity; longer total duration; temporary interfaces.

## Risks

- Synchronisation errors; wave boundaries that cut through shared entities.

## When to Use

- High risk, limited downtime, separable data.

## When Not to Use

- Tightly coupled data that cannot be partitioned; small volumes.

## Alternatives

[[Big Bang Data Migration]].

## Examples

- Migrating policies product line by product line.

## Related Decisions

- [[Select Data Migration Approach]]
