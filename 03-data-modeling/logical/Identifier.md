---
id: DA-CON-0036
type: concept
title: Identifier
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
version: 0.1.1
created: 2026-12-23
updated: 2026-12-31
sources:
  - "Kimball Group, Natural, Durable, and Supernatural Keys, https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/natural-durable-supernatural-key/"
evidence:
  - {type: source-check, ref: "Kimball Group, natural and durable keys", date: 2026-12-23, note: "Grade B. Supports: a key from a source system can change, for example when an employee leaves and returns, so a key of your own must stay the same. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
aliases:
- Unique Identifier
- Primary Key
definition: A value that points to exactly one thing in a set and keeps pointing to it, whatever else changes.
maturity: 1
part-of:
- '[[Logical Data Model]]'
---

# Identifier

## Definition

An Identifier is a value that points to exactly one thing in a set and keeps pointing to it, whatever else changes.

## Explanation

Other records and systems refer to an identifier. That makes it hard to change later, and it is the reason to choose with care at the start.

A good identifier has no meaning that can change. If a customer number contains the region, a customer who moves has the wrong number.

[[Select Identifier Strategy]] helps to choose one.

## Distinctions

- An identifier ≠ a name. Two customers can have the same name, and a name can change.
- An identifier ≠ permission. Knowing the number of an invoice must not be enough to see it.

## Examples

- An order number, a country code, or a random value for each patient.
