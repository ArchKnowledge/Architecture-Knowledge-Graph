---
id: DA-CON-0008
type: concept
title: Logical Data Model
domain: Data Modeling
layer:
- logical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
maturity: 3
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources:
- IBM, What is data modeling?, https://www.ibm.com/think/topics/data-modeling
- Oracle, Database Data Warehousing Guide 19c, Logical design, https://docs.oracle.com/en/database/oracle/oracle-database/19/dwhsg/data-warehouse-logical-design.html
evidence:
  - {type: source-check, ref: "IBM, What is data modeling?, logical data models", date: 2026-12-24, note: "Grade C, a vendor on a wide subject. Supports: a logical model shows entities, attributes and relationships, without technical requirements of a system. It does not say that a logical model chooses between relational, graph and other forms. Checked by an AI assistant."}
  - {type: source-check, ref: "Oracle, Data Warehousing Guide, 2.1 and 2.2", date: 2026-12-24, note: "Grade C, a vendor on a subject wider than its product. Supports: logical design leaves out how data is stored. Checked by an AI assistant."}
  - {type: source-check, ref: "IBM, What is data modeling?, logical data models, read again", date: 2026-12-31, note: "Grade C, a vendor on a wide subject. Supports: this stage is often left out in agile work, and is useful for projects about data, such as a data warehouse. Several teams or products as a reason is our own advice. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/252", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
definition: A data model that structures information in a chosen data paradigm (e.g. relational, dimensional, graph, document) with keys, relationships and constraints, independent of a specific product.
aliases:
- LDM
specializes:
- '[[Data Model]]'
realizes:
- '[[Information Model]]'
---

# Logical Data Model

## Definition

A Logical Data Model structures information in a chosen data paradigm — relational, dimensional, graph, document — with keys, relationships and constraints, independent of a specific database product.

## Explanation

Decisions at this layer include normalization level, identifier strategy, the temporal modeling approach (e.g. [[Bitemporal Data Model]] versus [[Slowly Changing Dimension Type 2]]) and paradigm-specific structures. It [[Information Model|realizes the information model]] and is realized by the [[Physical Data Model]].

Many teams leave this model out and go straight to tables, mostly when they work in short steps. It is worth making when the data is the heart of the project, as in a data warehouse, or when several teams or products use the same structure.

## Distinctions

- Not product-specific: data types are logical (e.g. "date", "amount"), not `DATETIME2(7)`.
- Not paradigm-independent: that is the [[Information Model]]. [[Select Data Modeling Paradigm]] helps to choose one.

## Examples

- A third-normal-form relational model of orders with surrogate and natural keys.
- A dimensional model with a Sales fact and conformed Customer dimension.
