---
id: DA-MTH-0008
type: method
title: Normalisation of Existing Data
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
version: 0.1.0
created: 2026-12-31
updated: 2026-12-31
sources:
  - "Microsoft, Database normalization description, https://learn.microsoft.com/en-us/office/troubleshoot/access/database-normalization-description"
evidence:
  - {type: source-check, ref: "Microsoft, Database normalization description", date: 2026-12-31, note: "Grade C, a supplier. Supports: the three steps, and that the third is enough for most applications. Its warning that many small tables can be slow is not repeated as a rule. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/278", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Take a spreadsheet, form or table with real data, and split it step by step until each fact is stored once.
aliases:
- Normalization
- Bottom-Up Data Modeling
- First, Second and Third Normal Form Steps
- From Spreadsheet to Database
produces:
- '[[Normalised Model]]'
---

# Normalisation of Existing Data

## Purpose

Turn data that exists into tables in which a change is made in one place.

## Steps

1. Take a table with real data, and say what one row stands for.
2. **Split off groups that repeat.** Columns such as "product 1", "product 2" and "product 3" become rows of their own table.
3. **Move what depends on only part of the key.** With the key order and product, the name of the product belongs to the product.
4. **Move what depends on something other than the key.** The city of the customer belongs to the customer, not to the order.
5. Compare the result with the words of the business. Tables that nobody can name are a sign that you missed something.

Steps 2 to 4 are the first, second and third normal form.

## Inputs

Spreadsheets, forms or tables, with real data.

## Outputs

A [[Normalised Model]] of the data that is there.

## When to Use

- You replace a spreadsheet.
- As a check on a model that you made in another way.

Combine it with [[Entity-Relationship Modeling]].

## Disadvantages

- It only finds what is in the existing data, and not what is missing.
- It repeats old mistakes when nobody asks what the words mean.
