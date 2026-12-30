---
id: DA-PAT-0049
type: pattern
title: Relational Database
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
  - "AWS, Choosing an AWS database service, AWS decision guide, https://docs.aws.amazon.com/decision-guides/latest/decision-guides/databases-on-aws-how-to-choose.html"
  - "PostgreSQL documentation, JSON Types, https://www.postgresql.org/docs/current/datatype-json.html"
  - "PostgreSQL documentation, Using EXPLAIN, https://www.postgresql.org/docs/current/using-explain.html"
evidence:
  - {type: source-check, ref: "Microsoft, Understand data models", date: 2026-12-24, note: "Grade A for Azure services, grade C in general. Supports: changes to several rows succeed or fail together, many kinds of questions and strong rules; spreading over servers takes extra work. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, Choosing an AWS database service", date: 2026-12-24, note: "Grade A for AWS services, grade C in general. Supports: fits when the questions are hard to predict; one database keeps the work low for a small team. Checked by an AI assistant."}
  - {type: source-check, ref: "PostgreSQL, JSON Types, designing JSON documents", date: 2026-12-24, note: "Grade A for PostgreSQL. Supports: documents and tables can be combined in one database, and it is wise to keep the structure of documents fairly fixed. Checked by an AI assistant."}
  - {type: source-check, ref: "PostgreSQL, Using EXPLAIN", date: 2026-12-30, note: "Grade A for PostgreSQL. Supports: the right plan is critical for good performance, and a command shows which plan the database chose. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/201", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Keep data in tables with rules that the database guards, and ask any question with SQL.
realizes:
- '[[Data Store]]'
implements:
- '[[Normalised Model]]'
mitigates:
- '[[A New Database for Every Need]]'
aliases:
- RDBMS
- SQL Database
---

# Relational Database

## Problem

Several processes change connected data, and nobody knows yet which questions will come later.

## Context

Most business applications: orders, customers, contracts, payments.

## Forces

- Freedom to ask new questions vs. the highest speed for one question.
- Rules that the database guards vs. freedom of structure.

## Solution

Store the data in tables that refer to each other. Let the database guard the rules, such as "every order has a customer". Changes that belong together succeed or fail together. Use the extra features of the product, such as a JSON column or text search, before adding another product.

## Architecture

```text
Application → SQL → tables with keys and rules
                    + JSON column for the part that varies
```

## Advantages

- New questions need no new design.
- The database refuses data that breaks the rules.
- Many people know it, and there are many tools.

## Disadvantages

- Spreading writes over many servers takes extra work.
- A question that combines many tables can become slow.

## Risks

- It is blamed for being slow, while an index is missing. First let the database show how it runs the query, for example with `EXPLAIN` in [[PostgreSQL]].
- Large reports and daily work slow each other down in one database. Give the reports their own copy; see [[Reporting Database]].

## When to Use

- Unless there is proof that something else is needed.

## When Not to Use

- Large files → [[Object Storage]].
- Reports that add up very many rows → [[Column-Oriented Database]].

## Alternatives

[[Document Database]], [[Key-Value Store]], [[Graph Database]].

## Examples

- An insurer keeps policies, customers and payments in one relational database, with the answers to a form that differs per product in a JSON column.

## Related Decisions

- [[Select Data Store]]
