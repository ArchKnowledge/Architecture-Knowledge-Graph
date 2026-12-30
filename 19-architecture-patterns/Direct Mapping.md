---
id: DA-PAT-0085
type: pattern
title: Direct Mapping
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
  - "Hohpe & Woolf, Message Translator, Enterprise Integration Patterns, https://www.enterpriseintegrationpatterns.com/patterns/messaging/MessageTranslator.html"
  - "Hohpe & Woolf, Canonical Data Model, Enterprise Integration Patterns, https://www.enterpriseintegrationpatterns.com/patterns/messaging/CanonicalDataModel.html"
evidence:
  - {type: source-check, ref: "Enterprise Integration Patterns, Message Translator", date: 2026-12-24, note: "Grade C, a much used book by recognised authors. Supports: a translator between two systems turns one data format into the other. Checked by an AI assistant."}
  - {type: source-check, ref: "Enterprise Integration Patterns, Canonical Data Model", date: 2026-12-24, note: "Grade C, the same book. Supports: with two systems that send to each other, direct translation needs two translators and a common model four; with six systems it is thirty against twelve. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/207", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Translate straight from the format of one system to that of the other, with one translation per connection.
realizes:
- '[[Data Integration]]'
aliases:
- Point-to-Point Mapping
- Message Translator
no_example_product: It is a way to design your data or software, and works with any product.
---

# Direct Mapping

## Problem

One system needs data from another, and the two use different formats.

## Context

Only a few systems, and few new connections in sight.

## Forces

- Ready quickly vs. work that grows with each connection.

## Solution

Make one translation for this connection. Write down for each field where it comes from, what changes, and what it means on both sides. Keep the translation in one place that both teams can find, not hidden in a program. Put some real cases with the expected result next to it, with made-up data for people, and test them automatically with each change. Count the connections now and then, and choose again when the same data goes to a third or fourth system.

## Architecture

```text
System A (format A) → translation A to B → system B (format B)
```

## Advantages

- No meetings with parties that have nothing to do with it.
- Nothing is lost through a format in the middle.

## Disadvantages

- Two systems that send to each other need two translations; six need thirty.
- A change in one system touches every translation it is part of.

## Risks

- The connections grow into [[Point-to-Point Integration Sprawl]] without anyone deciding so.

## When to Use

- Two or three systems, or a connection that will soon disappear.

## When Not to Use

- One source with several receivers → [[Published Source Format]].
- Many systems that all send and receive the same data → [[Shared Exchange Model]].

## Alternatives

[[Published Source Format]]; [[Shared Exchange Model]].

## Examples

- The planning tool gets its list of employees from the staff system.

## Related Decisions

- [[Select Canonical Model or Direct Mappings]]
