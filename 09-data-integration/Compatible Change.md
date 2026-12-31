---
id: DA-CON-0039
type: concept
title: Compatible Change
domain: Data Integration
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Google, AIP-180 Backwards compatibility, https://google.aip.dev/180"
  - "Confluent, Schema evolution and compatibility, https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html"
evidence:
  - {type: source-check, ref: "Google, AIP-180", date: 2026-12-24, note: "Grade C, a company about its own rules. Supports: existing programs must keep working, and that covers the form, the exchange and the meaning; adding is usually safe, removing and renaming is not. Checked by an AI assistant."}
  - {type: source-check, ref: "Confluent, Schema evolution and compatibility", date: 2026-12-24, note: "Grade A for Confluent Schema Registry, grade C in general. Supports: the difference between new readers of old data and old readers of new data. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/254", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
aliases:
- Backward Compatibility
- Non-Breaking Change
- Schema Evolution
definition: A change to shared data after which everyone who already uses the data can go on without changing anything.
maturity: 1
related-to:
- '[[Data Contract]]'
---

# Compatible Change

## Definition

A Compatible Change is a change to shared data after which everyone who already uses the data can go on without changing anything. Any other change is a breaking change.

## Explanation

| Change | Usually |
|---|---|
| Add an optional field | compatible |
| Add a required field to what others send you | breaking |
| Remove or rename a field | breaking |
| Change a type or a format | breaking |
| Add a value to a fixed list | depends on how users handle an unknown value |
| Keep the field, but change what it means | breaking, and no tool notices |

There are two directions. New programs must be able to read old data, for example messages that were kept. And old programs must be able to read new data, as long as they are not updated.

Does a change break something after all? [[Select Schema Change Policy]] helps to choose how to bring it in.

## Distinctions

- Compatible ≠ harmless. A new optional field with personal data breaks no program, but may break a privacy rule.
- Same structure ≠ compatible. If "amount" changes from without tax to with tax, every total is wrong and nothing fails.

## Examples

- Adding "preferred language" to a customer record is compatible. Splitting "name" into two fields is not.
