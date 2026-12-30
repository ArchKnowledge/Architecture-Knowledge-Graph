---
id: DA-PAT-0065
type: pattern
title: Tolerant Reader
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
  - "Martin Fowler, Tolerant Reader, https://martinfowler.com/bliki/TolerantReader.html"
  - "Microsoft, Web API design best practices, Azure Architecture Center, page dated 2025-03-27, https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design"
  - "Thomson & Schinazi, RFC 9413 Maintaining Robust Protocols, Internet Architecture Board, 2023, https://www.rfc-editor.org/rfc/rfc9413.html"
evidence:
  - {type: source-check, ref: "Fowler, Tolerant Reader", date: 2026-12-24, note: "Grade C, an independent expert. Supports: read only what you need, ignore the rest, and expect as little as possible of the structure. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Web API design, section on versioning", date: 2026-12-24, note: "Grade C, a supplier. Supports: a new field does no harm if programs ignore fields that they do not know. Checked by an AI assistant."}
  - {type: source-check, ref: "RFC 9413, on tolerating the unexpected", date: 2026-12-30, note: "Grade B for data formats, because it is about internet protocols. Supports: tolerating errors postpones the work, and can make the total cost of problems between systems higher. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/205", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: The reader uses only the fields that it needs, and ignores everything that it does not know.
realizes:
- '[[Compatible Change]]'
supports:
- '[[Compatible Changes Only]]'
aliases:
- Ignore Unknown Fields
- Robust Reader
no_example_product: It is an agreement between systems or teams, and works with any product.
---

# Tolerant Reader

## Problem

Somebody adds a field, and a program that does not even use it stops working.

## Context

Every program that reads data from others.

## Forces

- Strict checks find mistakes vs. strict checks break with every change.

## Solution

Read only the fields that you need, by name and not by position. Ignore fields that you do not know. Decide what to do with an unknown value in a list, for example treat it as "other" and report it. Stay strict about the fields that you do use. Report what does not follow the agreement, also when you can still read it.

## Architecture

```text
message { number, date, amount, new field } → reader takes number and amount → ignores the rest
```

## Advantages

- The other side can add things without asking.

## Disadvantages

- You do not notice that something new and useful is available.

## Risks

- Being tolerant about fields that you do need. Then errors go in unnoticed.
- Errors that everybody silently accepts pile up, until they are part of the format and new readers must know them all.

## When to Use

- Whenever you read data that somebody else manages.

## When Not to Use

- When unknown content is itself a danger, such as in security checks.

## Alternatives

None. This goes together with every way of changing.

## Examples

- A program reads a file by column name. A new column in the middle does no harm.

## Related Decisions

- [[Select Schema Change Policy]]
