---
id: DA-PAT-0081
type: pattern
title: Code List Inside One Application
domain: Reference Data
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
  - "PostgreSQL documentation, Enumerated Types, https://www.postgresql.org/docs/current/datatype-enum.html"
evidence:
  - {type: source-check, ref: "PostgreSQL, Enumerated Types", date: 2026-12-24, note: "Grade A for PostgreSQL. Supports: a fixed set of values can be part of the design of the database; it is meant for sets that do not change, and a value cannot be removed. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/219", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Keep a short list of values inside the only application that uses it, without a separate process.
realizes:
- '[[Reference Data]]'
aliases:
- Local Code List
- Enumeration
no_example_product: It is a way to design your data or software, and works with any product.
---

# Code List Inside One Application

## Problem

One application needs a few fixed values, such as "open", "in progress" and "closed".

## Context

No other system, report or organisation sees the values.

## Forces

- Simple vs. ready for later use by others.

## Solution

Put the list in the application. Use a small table if the values may change, and a fixed type if they never will. Write down what each value means. Store a short code and not the text on the screen, so that you can change or translate the text later. If another system or a report starts to use the values, choose again.

## Architecture

```text
Application → own table of values → own data
```

## Advantages

- No meetings, no copies and no extra system.
- The team can change it at once.

## Disadvantages

- Nobody else knows the list, or its meaning.

## Risks

- The values end up in a report or an interface after all, and others begin to depend on them.
- A fixed type is hard to change later.

## When to Use

- The values never leave the application.

## When Not to Use

- Others use the values too → [[Published Code List]].

## Alternatives

[[Published Code List]].

## Examples

- The steps on the screen of a planning tool.

## Related Decisions

- [[Select Reference Data Management Style]]
