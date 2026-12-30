---
id: DA-PAT-0052
type: pattern
title: Graph Database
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
  - "Neo4j documentation, Comparing relational to graph database, https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/graphdb-vs-rdbms/"
evidence:
  - {type: source-check, ref: "Microsoft, Understand data models", date: 2026-12-24, note: "Grade A for Azure services, grade C in general. Supports: strong at following connections of varying length; extra work without benefit when connections are shallow, and not suited to totals over everything. Checked by an AI assistant."}
  - {type: source-check, ref: "Neo4j, relational and graph compared", date: 2026-12-24, note: "Grade A for Neo4j, grade C in general, a supplier of graph databases. Supports: connections are stored as such, so following them needs no search at query time. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/201", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Store connections as data of their own, so that following many of them stays fast.
realizes:
- '[[Data Store]]'
implements:
- '[[Property Graph Model]]'
aliases:
- Graph DBMS
---

# Graph Database

## Problem

Questions follow connections through other connections, and the number of steps is not known beforehand.

## Context

Fraud, networks, and dependencies between systems or suppliers, with more steps or more data than the existing database can follow in time.

## Forces

- Fast at connections vs. one more system with its own language.

## Solution

Store the things and the connections between them in a database made for that. Ask questions as paths. Usually another system stays the source, and the graph gets a copy. Make sure that you can rebuild the graph from that source at any time.

## Architecture

```text
Source systems → copy → graph database → "who is connected to X, in any number of steps?"
```

## Advantages

- Following many steps stays fast.
- Questions are short to write.

## Disadvantages

- Slower at totals over all data.
- Fewer people know it.

## Risks

- The connections turn out to be one or two steps, which a relational database does well.
- Connections can reveal more than separate records do, for example who knows whom. Decide who may see them.

## When to Use

- Paths of unknown length are the main question, and a test showed that the existing database is too slow.

## When Not to Use

- The data is only drawn as a network, but not asked that way → [[Relational Database]].

## Alternatives

Recursive queries or a graph extension in a [[Relational Database]].

## Examples

- A bank looks for accounts that are connected to a suspect through any number of payments.

## Related Decisions

- [[Select Data Store]]
