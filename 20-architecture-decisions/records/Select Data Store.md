---
id: DA-ADR-0023
type: decision
title: Select Data Store
domain: Data Platforms
layer:
- physical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/187", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/247", note: "Prepared by an AI assistant. Verdict: good, given on a description. The reviewer saw one small situation with the advice before and after, not the wording of the new question."}
summary: Reusable decision record for choosing the kind of database for an application, or for staying with the database that is already there.
aliases:
- Database Selection
- SQL or NoSQL
- Choose a Database
decision_status: proposed
decided-by:
- '[[Solution Architect]]'
supported-by:
- '[[Data Store Decision Tree]]'
decides:
- '[[Physical Data Model]]'
---

# Select Data Store

## Context

An application or a part of it needs a place to keep its data. Moving to another kind of store later is expensive, because the code depends on it. Decision archetype.

## Problem

Which kind of data store fits the way the data is used, without more products than the team can run?

## Options

1. [[Relational Database]]
2. [[Document Database]]
3. [[Key-Value Store]]
4. [[Graph Database]]
5. [[Column-Oriented Database]]
6. [[Search Index]], next to a main database
7. [[Object Storage]], for files
8. [[Time-Series Database]], for very many measurements
9. [[Reporting Database]], a copy for reports
10. [[One Shared Spreadsheet]], for one simple list

## Evaluation Criteria

New questions later; rules that the database guards; speed for the main question; growth; work and knowledge to run it.

## Trade-offs

A relational database can do most things reasonably well. The others do one thing much better and give something up for it: freedom to ask, rules or knowledge in the team. For one simple list, a spreadsheet costs least, but it guards almost nothing.

## Decision

Pending — per context. Decide per application or part of it, not once for the whole organisation.

## Consequences

- Each extra store needs backups that are tested, monitoring, access rules and somebody who knows it.
- A second store with the same data runs behind. Agree which one is right.

## Assumptions

- The structure of the data is known: see [[Select Data Modeling Paradigm]].
- "Relational" also means the extra features of the product, such as JSON columns and text search.

## Constraints

- Products that the organisation already has, and rules on where data may be kept.

## Related Architecture

- [[Data Platform]]
- [[Select Data Platform Architecture]]: choosing a warehouse, lake or lakehouse for the whole organisation is a separate decision.
