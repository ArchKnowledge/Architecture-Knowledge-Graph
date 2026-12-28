---
id: DA-PAT-0004
type: pattern
title: Event Sourcing
domain: Data Modeling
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
version: 0.3.0
created: 2026-09-29
updated: 2026-12-28
sources:
  - "Microsoft, Event Sourcing pattern, Azure Architecture Center, page dated 2026-03-27, https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing"
  - "Fowler, Event Sourcing, 2005, https://martinfowler.com/eaaDev/EventSourcing.html"
evidence:
  - {type: source-check, ref: "Microsoft, Event Sourcing pattern, sections Solution, Issues and considerations, When to use", date: 2026-12-23, note: "Grade C. Supports: immutable events in an append-only store, current state derived by replay, use when the reason for a change matters, conflict with erasure duties; and that ordinary data management is sufficient for most systems, and that moving to or from event sourcing is costly. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "Fowler 2005, introduction and How it Works", date: 2026-12-23, note: "Grade C; the author calls it a draft. Supports: every change stored as a sequence of events, past states rebuilt from the log. No archived copy saved yet. Checked by an AI assistant."}
summary: Persist every state change as an immutable domain event in an append-only log and derive current and past states by replaying events.
realizes:
- '[[Temporal Data Management]]'
- '[[Data Integration]]'
alternative-to:
- '[[System-Versioned History Table]]'
---

# Event Sourcing

## Problem

The *reason* and *sequence* of changes matter, not just resulting states; state must be reconstructable and changes shared with other systems.

## Context

Domain-driven systems with rich business events; audit-heavy processes.

## Forces

- Complete audit and replay versus query simplicity.
- Event schema evolution over long periods.

## Solution

Store each change as an immutable event (e.g. `AddressChanged`) in an append-only store. Current state is a projection built by replaying events; other projections serve queries and other systems.

## Architecture

```text
Command → Aggregate → Event Store (append-only) → Projections (read models) → Consumers
```

## Advantages

- Full history with intent.
- Natural integration via events.
- New read models can be derived retroactively.

## Disadvantages

- Querying current state requires projections.
- Event versioning and replay complexity; see [[Select Schema Change Policy]].

## Risks

- Events designed as CRUD deltas lose business meaning.
- Personal data in immutable logs complicates erasure obligations ([[GDPR]]). [[Crypto-Shredding]] is a way to prepare for this.

## When to Use

- The events themselves must be kept and replayed, and the reason for each change matters.

## When Not to Use

- Simple CRUD applications; teams without event modeling experience.
- Only the reason for each change is needed → [[System-Versioned History Table]] with a field for the reason.
- Other systems only have to react to what happened → [[Event-Driven Integration]].

## Alternatives

[[System-Versioned History Table]], [[Bitemporal Data Model]], [[Change Data Capture]] (for integration only).

## Examples

- A registration system storing `VehicleRegistered`, `OwnerChanged`, `RegistrationSuspended`.

## Related Decisions

- [[Select Historical Data Strategy]]
- [[Select Data Integration Style]]
