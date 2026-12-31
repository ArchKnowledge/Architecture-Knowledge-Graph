---
id: DA-PAT-0149
type: pattern
title: Modernisation Before New Features
domain: Architecture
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
version: 0.1.0
created: 2026-12-31
updated: 2026-12-31
sources:
  - "Spolsky, Things You Should Never Do, Part I, 2000, https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/"
  - "Budzier and Flyvbjerg, Overspend? Late? Failure? What the Data Say About IT Project Risk in the Public Sector, 2013, https://arxiv.org/abs/1304.4525"
evidence:
  - {type: source-check, ref: "Spolsky 2000", date: 2026-12-31, note: "Grade C, the opinion of one author with examples of companies. Supports: rewriting everything from scratch can stop new releases for years, and throws away knowledge that is in the old code. Checked by an AI assistant."}
  - {type: source-check, ref: "Budzier and Flyvbjerg 2013, abstract", date: 2026-12-31, note: "Grade B, 1,355 projects of governments. Supports: 18 percent go more than a quarter over budget, and a longer project adds risk. It does not compare ways to modernise. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/291", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Replace the whole landscape first, and hold back new features until that is finished.
aliases:
- Full Modernisation
- Big Bang Modernisation
- Rewrite From Scratch
realizes:
- '[[Modernisation]]'
no_example_product: It is a way to divide time and money. No product does that.
---

# Modernisation Before New Features

## Problem

The old systems hang together so much that no part can be renewed separately, and everything new that is added has to be made twice.

## Context

A landscape that is small enough to replace soon, or that has to stop as a whole.

## Forces

- One clean new whole vs. a long time without anything new.

## Solution

Stop adding to the old systems, apart from what is needed to keep them safe and legal. Build the new landscape, move everything and switch the old one off.

- Ask for each function who still needs it. Do not copy everything.
- Fix the scope, and make the new landscape work for one real group of users as early as possible.
- Test the move and the way back with real data.
- Agree beforehand who may stop the project, and at which sign.

## Architecture

```text
old landscape (frozen) ──────────────┐ move
new landscape: build → test → try out ┴→ in use → new features
```

## Advantages

- One design, without a time in which old and new live side by side.
- Nothing is built twice.

## Disadvantages

- The business waits a long time for new features, and gets value only at the end.
- A lot of money before anybody knows whether it works.

## Risks

- The project takes longer than planned. In a study of 1,355 projects of governments, 18 percent went more than a quarter over budget, and longer projects had more risk.
- Knowledge hidden in the old systems is lost.
- The business cannot wait and adds to the old systems after all. Then you chase a moving target.

## When to Use

- No part can be loosened from the rest at a reasonable cost, or the supplier stops with the platform under everything.
- It is small enough to be finished within months rather than years.
- The money for the whole is certain, and the business really agrees to wait.

## When Not to Use

- Parts can be replaced one by one → [[Modernisation Alongside New Features]].
- The reason is only that the technology is old.

## Alternatives

[[Modernisation Alongside New Features]]; for one system on which others depend, [[Replacement in Steps]].

## Examples

- A small foundation runs three connected programs on a platform that stops next year. It replaces all three in four months, and builds nothing new in that time.

## Related Decisions

- [[Select Modernisation Strategy]]
- [[Select Data Migration Approach]]: how the data moves.
