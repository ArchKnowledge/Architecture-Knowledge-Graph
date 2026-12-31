---
id: DA-PAT-0142
type: pattern
title: Work List in the Database
domain: Data Integration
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
created: 2026-12-31
updated: 2026-12-31
sources:
  - "PostgreSQL documentation, SELECT, The Locking Clause, https://www.postgresql.org/docs/current/sql-select.html"
evidence:
  - {type: source-check, ref: "PostgreSQL, SELECT, on SKIP LOCKED", date: 2026-12-31, note: "Grade A for PostgreSQL. Supports: skipping locked rows can be used when several programs take work from a table that is used like a queue. It also warns that this is not suitable for general work. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/249", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Put work for later in a table of the database that you already have, instead of a separate queue.
realizes:
- '[[Interaction Style]]'
aliases:
- Job Table
- Database as a Queue
no_example_product: It is a way to use the database that you already have.
---

# Work List in the Database

## Problem

Some work can wait, such as sending an e-mail. A separate queue would be one more system to run and to watch.

## Context

One application or one team, one database, and little work: at most a few items per second.

## Forces

- Nothing extra to run vs. more work for the database.

## Solution

Make a table with one line for each piece of work: what to do, since when, and whether it is done. Write that line together with the data itself, in one step, so that both are saved or neither. A small program takes the oldest open line, does the work, and marks it as done. When it fails, it writes down why, and tries again later. After a few times it stops, and warns somebody. Delete old lines.

## Architecture

```text
application → data + line with work (one step) → database ← small program → does the work → done
```

## Advantages

- The work and the data can never disagree.
- You can see with one question what is still waiting.

## Disadvantages

- Sender and receiver share a database, so they cannot change apart from each other.
- It gives the database more to do, all day.

## Risks

- Two programs take the same line. Lock the line while you work on it.
- The program stops after the work and before "done". Then the work happens twice, so make sure that this does no harm; see [[Idempotent Receiver]].
- Nobody sees that work is piling up. Warn somebody when the oldest open line is too old.

## When to Use

- A few hundred reminders a day, sent by the same team.

## When Not to Use

- Sender and receiver are different systems or teams → [[Message Queue]].
- Several systems must react → [[Event-Driven Integration]].
- The table becomes a bottleneck in a test → [[Message Queue]].

## Alternatives

[[Message Queue]].

## Examples

- A dentist's application puts reminders in a table. A small program sends them every five minutes.

## Related Decisions

- [[Select Interaction Style Between Systems]]
