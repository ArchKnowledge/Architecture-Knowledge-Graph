---
id: DA-PAT-0045
type: pattern
title: Natural Identifier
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
version: 0.2.0
created: 2026-12-23
updated: 2026-12-30
sources:
  - "Kimball Group, Natural, Durable, and Supernatural Keys, https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/natural-durable-supernatural-key/"
  - "Kimball Group, Dimension Surrogate Keys, https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/dimension-surrogate-key/"
  - "GDPR, Article 87, Processing of the national identification number, https://gdpr-info.eu/art-87-gdpr/"
evidence:
  - {type: source-check, ref: "Kimball Group, natural and durable keys", date: 2026-12-23, note: "Grade B. Supports the warning: a number from a source system follows business rules that you do not control and can change. Checked by an AI assistant."}
  - {type: source-check, ref: "Kimball Group, surrogate keys", date: 2026-12-23, note: "Grade B. Supports the warning: such numbers from several systems can clash or be badly managed. Written about data warehouses. Checked by an AI assistant."}
  - {type: source-check, ref: "GDPR, Article 87", date: 2026-12-30, note: "Grade A, read in an unofficial copy. Supports: each country can set its own conditions for the use of a national identity number. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/221", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Use a number or code that already exists outside your systems, such as a country code.
realizes:
- '[[Identifier]]'
aliases:
- Natural Key
- Business Key
no_example_product: It is a way to design your data or software, and works with any product.
---

# Natural Identifier

## Problem

A thing already has a recognised code. A second number of your own would only need translating.

## Context

Code lists and things that a recognised body numbers.

## Forces

- Everybody understands it vs. somebody else controls it.

## Solution

Use the existing code as the identifier, after checking three things: every item has one, it never changes, and it is never used again for something else.

## Architecture

```text
Recognised body → code → your records and those of others
```

## Advantages

- Data from different organisations fits together without translation.
- People can read it.

## Disadvantages

- You depend on the body that gives out the codes.

## Risks

- "Never changes" turns out to be wrong. Employee numbers, e-mail addresses and phone numbers all change.
- The code is personal data, such as a national identity number. Its use may be restricted by law.

## When to Use

- Country codes, currency codes and similar lists.

## When Not to Use

- The number can change, be missing or be reused. Keep it as an ordinary field, and use a [[Sequence Number]] or a [[Time-Ordered UUID]].

## Alternatives

[[Sequence Number]], [[Time-Ordered UUID]].

## Examples

- A table of countries uses the two-letter ISO code.

## Related Decisions

- [[Select Identifier Strategy]]
- [[Select Reference Data Management Style]]
