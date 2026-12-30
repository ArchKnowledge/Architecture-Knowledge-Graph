---
id: DA-PAT-0033
type: pattern
title: Property Graph Model
domain: Data Modeling
layer:
- logical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-23
updated: 2026-12-30
sources:
  - "Microsoft, Understand data models, Azure Architecture Center, page dated 2025-08-21, https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/data-store-overview"
  - "Neo4j, Comparing relational to graph database, https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/graphdb-vs-rdbms/"
  - "ISO/IEC JTC 1, GQL Database Language, 18 April 2024, https://jtc1info.org/slug/gql-database-language/"
evidence:
  - {type: source-check, ref: "Microsoft, Understand data models", date: 2026-12-23, note: "Grade A for Azure services, grade C in general. Supports: strong at following connections of varying length, less suited to shallow connections and to analysis of all data at once. Checked by an AI assistant."}
  - {type: source-check, ref: "Neo4j, relational and graph compared", date: 2026-12-23, note: "Grade C, a supplier of graph databases. Supports: relationships are stored as such, so following them needs no joins. Checked by an AI assistant."}
  - {type: source-check, ref: "JTC 1, GQL Database Language", date: 2026-12-30, note: "Grade A for the existence of the standard, from the committee that publishes it. The standard itself is paid and was not read. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/199", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Store things and the connections between them as equals, so that questions can follow a path of any length.
realizes:
- '[[Logical Data Model]]'
aliases:
- Graph Data Model
- Labelled Property Graph
---

# Property Graph Model

## Problem

The important questions are about connections through other connections. In tables, each extra step is another join.

## Context

Fraud rings, networks, supply chains, dependencies between systems.

## Forces

- Easy to follow connections vs. easy to add up everything.

## Solution

Store things as nodes and connections as relationships with a type and a direction. Both can have properties. Questions describe a path.

## Architecture

```text
(Person) -[OWNS]-> (Account) -[PAID]-> (Account) <-[OWNS]- (Person)
```

## Advantages

- Questions over many steps stay short and fast.
- New kinds of connections can be added easily.

## Disadvantages

- Slower for totals over all data.
- Fewer people have experience with it.

## Risks

- A graph database is added for data with simple connections, and brings only an extra system to run.
- Queries are written in the language of one product. Since 2024 there is an international standard language, GQL (ISO/IEC 39075). Check whether your product supports it.

## When to Use

- The number of steps between things is not known in advance.

## When Not to Use

- Connections are one or two steps → [[Normalised Model]].
- Meaning must be exchanged between organisations, or conclusions drawn from it → [[Select Semantic Modeling Formalism]].

## Alternatives

[[Normalised Model]] with recursive queries.

## Examples

- Find all companies that share an owner with a suspect company, through any number of others.

## Related Decisions

- [[Select Data Modeling Paradigm]]
