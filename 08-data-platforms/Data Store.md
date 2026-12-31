---
id: DA-CON-0037
type: concept
title: Data Store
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
updated: 2026-12-31
sources:
  - "Microsoft, Understand data models, Azure Architecture Center, page dated 2025-08-21, https://learn.microsoft.com/en-us/azure/architecture/data-guide/technology-choices/understand-data-store-models"
  - "Amazon Web Services, DynamoDB Developer Guide, Scanning tables, https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Scan.html"
evidence:
  - {type: source-check, ref: "Microsoft, Understand data models", date: 2026-12-24, note: "Grade A for Azure services, grade C in general. Supports: there are several kinds of stores, such as relational, document, key-value and graph, each made for another way of using data. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, DynamoDB, Scanning tables", date: 2026-12-31, note: "Grade A for this product. Supports: without a key, a scan reads every item in the table. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/252", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
aliases:
- Database Type
- Storage Technology
definition: A system that keeps data and gives it back on request, built for certain ways of storing and asking.
maturity: 1
part-of:
- '[[Data Platform]]'
---

# Data Store

## Definition

A Data Store is a system that keeps data and gives it back on request, built for certain ways of storing and asking.

## Explanation

Every kind of store makes some questions easy and others hard. A key-value store finds one item very fast, but may have to read all of them to tell how many have a certain property. So the question comes first: what will people and systems ask, and how do they change the data?

One product often covers several kinds. Many relational databases can also store documents and search in text.

## Distinctions

- A data store ≠ a [[Data Model]]. The model says how data is structured; the store keeps it. A [[Normalised Model]] usually goes in a [[Relational Database]], but the two are separate choices.
- A data store ≠ a [[Data Platform]]. A platform combines stores with processing, integration and management.

## Examples

- A relational database for orders, with a search index beside it for the product search.
