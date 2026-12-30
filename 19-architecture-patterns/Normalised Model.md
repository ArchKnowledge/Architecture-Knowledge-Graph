---
id: DA-PAT-0029
type: pattern
title: Normalised Model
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
  - "Codd, A Relational Model of Data for Large Shared Data Banks, Communications of the ACM 13(6), 1970, https://doi.org/10.1145/362384.362685"
  - "Microsoft, Database normalization description, page dated 2025-05-26, https://learn.microsoft.com/en-us/troubleshoot/microsoft-365-apps/access/database-normalization-description"
evidence:
  - {type: source-check, ref: "Codd 1970, sections 1 and 2", date: 2026-12-23, note: "Grade B. Supports: the relational model, a normal form, and the link between redundancy and inconsistent data. Does not describe third normal form, which came later. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Database normalization description", date: 2026-12-23, note: "Grade A for Access, grade C in general. Supports: normalisation removes redundancy, and third normal form is enough for most applications. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/199", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Store every fact once, in the table where it belongs, so that a change is made in one place.
realizes:
- '[[Logical Data Model]]'
aliases:
- Third Normal Form
- 3NF
- Relational Model
no_example_product: It is a way to design your data or software, and works with any product.
---

# Normalised Model

## Problem

The same fact is stored in several places. After a change, the copies no longer agree.

## Context

Systems in which people and processes change data all day: orders, policies, accounts.

## Forces

- Safe changes vs. easy reading.

## Solution

Give each kind of thing its own table with a key. Store each fact only with the key it depends on, and refer to other things by their key. Third normal form is enough for most applications.

## Architecture

```text
Customer ← Order ← Order line → Product
```

## Advantages

- A change is made in one place, so copies cannot disagree.
- The database can guard keys and references.
- New questions can be asked that nobody planned for.

## Disadvantages

- Reports have to join many tables.
- People outside IT find the model hard to read.

## Risks

- Someone copies data for speed, and nobody keeps the copy in line.
- A changed value replaces the old one, and the old one is gone. Decide separately which history you need; see [[Select Historical Data Strategy]].

## When to Use

- Data is changed often, by several processes, and must stay correct.

## When Not to Use

- The model is mainly for reports → [[Dimensional Model]].
- Data is always read and written as one whole → [[Document Model]].

## Alternatives

[[Document Model]], [[Property Graph Model]]. [[Data Vault]] to bring many sources together in a warehouse.

## Examples

- A customer's address is stored once. All orders refer to the customer.

## Related Decisions

- [[Select Data Modeling Paradigm]]
