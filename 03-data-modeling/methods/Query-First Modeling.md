---
id: DA-MTH-0007
type: method
title: Query-First Modeling
domain: Data Modeling
layer:
- logical
- physical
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
  - "AWS, NoSQL design for DynamoDB, https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-general-nosql-design.html"
  - "Apache Cassandra documentation, Data modeling introduction, https://cassandra.apache.org/doc/latest/cassandra/developing/data-modeling/intro.html"
  - "MongoDB, Designing Your Schema, https://www.mongodb.com/docs/manual/data-modeling/schema-design-process/"
evidence:
  - {type: source-check, ref: "AWS, NoSQL design for DynamoDB", date: 2026-12-31, note: "Grade C, a supplier. Supports: with a relational database you can design without knowing the searches, and with this kind of database you should know them first. Checked by an AI assistant."}
  - {type: source-check, ref: "Apache Cassandra, Data modeling introduction", date: 2026-12-31, note: "Grade C, the documentation of a product. Supports: the searches determine the structure, and data is repeated in several tables. Checked by an AI assistant."}
  - {type: source-check, ref: "MongoDB, Designing Your Schema", date: 2026-12-31, note: "Grade C, the documentation of a product. Supports: first the most frequent operations, then the relations. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/278", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: List first which data is read and written together and how often, and shape the data after that.
aliases:
- Access Pattern Modeling
- Query-Driven Modeling
- NoSQL Data Modeling
- Access Patterns First
produces:
- '[[Physical Data Model]]'
---

# Query-First Modeling

## Purpose

Shape the data for a database that is only fast for searches that you planned.

## Steps

1. List every search and every change that the application needs: "show the last ten orders of a customer".
2. Note for each: how often, how fast, and how much data.
3. Draw the things and how they relate; see [[Entity-Relationship Modeling]]. Meaning comes first here too.
4. Decide per search what to keep together and what to repeat.
5. Say for each repeated field where the original is, and how the copies are updated.
6. Test with the amounts of data that you expect.

## Inputs

The list of searches and changes, and the expected amounts.

## Outputs

A design for this product, and the list of searches that it is made for.

## When to Use

For key-value and document databases, see [[Key-Value Store]] and [[Document Database]], and for products such as Cassandra.

Do not use it for an ordinary relational database: start there with storing each fact once.

## Disadvantages

- A search that nobody planned can be slow, or need another copy of the data.
- Facts are repeated, and the copies have to be kept the same.
