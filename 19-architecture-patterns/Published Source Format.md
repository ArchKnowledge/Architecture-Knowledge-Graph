---
id: DA-PAT-0086
type: pattern
title: Published Source Format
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
version: 0.2.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "Harrer & Wider, Data Contracts, martinfowler.com, 2026-11-18, https://martinfowler.com/articles/data-contracts.html"
  - "Tilkov, Why You Should Avoid a Canonical Data Model, INNOQ, 2015, https://www.innoq.com/en/blog/2015/03/thoughts-on-a-canonical-data-model/"
evidence:
  - {type: source-check, ref: "Harrer & Wider, Data Contracts", date: 2026-12-24, note: "Grade C; one author helps to steer a standard for this. Supports: the provider publishes and owns one description of the data for all its users. Checked by an AI assistant."}
  - {type: source-check, ref: "Tilkov, Why You Should Avoid a Canonical Data Model", date: 2026-12-24, note: "Grade C, a consultant with a strong opinion. Supports: let the team that is responsible for a part of the data say what it looks like, and make the models easy to find. Checked by an AI assistant."}
  - {type: source-check, ref: "Harrer & Wider 2026, on testing against the contract", date: 2026-12-30, note: "Grade C; one author helps to steer a standard for this. Supports: test the data against the contract before a change is accepted, and stop the change when it fails. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/205", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: The owner of the data publishes it in one described format, and each receiver translates that to its own.
realizes:
- '[[Data Integration]]'
mitigates:
- '[[Point-to-Point Integration Sprawl]]'
aliases:
- Published Language
- Source-Owned Format
no_example_product: It is an agreement between systems or teams, and works with any product.
---

# Published Source Format

## Problem

Several systems need the same data from one source, and each asks for its own version.

## Context

The data has one clear owner, and the receivers differ in what they do with it.

## Forces

- One format for all vs. exactly what each receiver would like.

## Solution

The owner designs one format for the outside world, in the words of its own part of the business. It is not a copy of the tables inside. Describe it in a [[Data Contract]], and say how it may change. Test automatically, with each change, that the data still matches the contract. Publish only the personal data that a receiver really needs. Each receiver translates it to its own format, and takes only the fields it needs.

## Architecture

```text
Source (own tables) → published format + contract ─→ receiver 1 translates
                                                  └→ receiver 2 translates
```

## Advantages

- The people who know the data describe it.
- A new receiver costs the source no work.
- The source can change its tables without anyone noticing.

## Disadvantages

- Each receiver has to understand and translate the words of the source.
- Somebody who combines ten sources meets ten formats.

## Risks

- The tables are published as they are, and can never change again.
- The published words stay vague, and each receiver reads them differently.

## When to Use

- One source with several receivers.
- The parties do not agree on one meaning; see [[Bounded Context]].

## When Not to Use

- Many systems that all create and change the same kind of data, and agree on what it means → [[Shared Exchange Model]].

## Alternatives

[[Direct Mapping]] for a single receiver; [[Shared Exchange Model]].

## Examples

- The orders team publishes "order placed" once. Finance, storage and reporting each take from it what they need.

## Related Decisions

- [[Select Canonical Model or Direct Mappings]]
