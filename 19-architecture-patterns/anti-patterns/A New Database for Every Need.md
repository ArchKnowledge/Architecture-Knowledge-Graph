---
id: DA-APT-0011
type: anti-pattern
title: A New Database for Every Need
domain: Data Platforms
layer:
- physical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "Microsoft, Understand data models, Azure Architecture Center, page dated 2025-08-21, https://learn.microsoft.com/en-us/azure/architecture/data-guide/technology-choices/understand-data-store-models"
  - "Martin Fowler, Polyglot Persistence, 2011, https://martinfowler.com/bliki/PolyglotPersistence.html"
evidence:
  - {type: source-check, ref: "Microsoft, Understand data models", date: 2026-12-24, note: "Grade A for Azure services, grade C in general. Supports: use one store as long as it meets the needs, and do not add a kind of store without monitoring and backups for it. Checked by an AI assistant."}
  - {type: source-check, ref: "Fowler, Polyglot Persistence", date: 2026-12-24, note: "Grade C, an independent expert. Supports: every extra kind of store adds complexity and something to learn. The author expects that it is often worth it. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/235", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Each new need gets its own kind of database, until the team runs more products than it can look after.
aliases:
- Database Sprawl
---

# A New Database for Every Need

## Problem

Every new need gets the database that fits it best on paper. Nobody counts what it costs to run them all.

## Symptoms

- A small team runs five kinds of databases.
- One person knows how to restore a certain database.
- The same data is in several stores and differs.

## Root Causes

- Products are compared on speed, and not on the work they bring.
- Nobody tested whether the existing database could do it.

## Consequences

- More updates, backups, access rules and knowledge to maintain.
- Copies have to be kept the same.

## Detection

- List the stores, and ask for each one: who can restore it, and when was that last tested?

## Remediation

- Start with the database you have, and test it with realistic data.
- Add another kind only when the way of using the data clearly differs, and name who will run it. A database managed by a supplier saves maintenance, but the team still needs the knowledge, and copies still have to match.

## Alternative Patterns

[[Relational Database]] with its extra features.

## When It May Be Acceptable

Large organisations with teams that each run one kind of store for others.

## Open Questions

- Fowler expected in 2011 that most larger organisations would use several kinds of stores, and that this is worth the cost. Microsoft advises to combine kinds only where the use clearly differs. How many are too many depends on the team.
