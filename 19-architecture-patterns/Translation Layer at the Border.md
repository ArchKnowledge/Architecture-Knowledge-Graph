---
id: DA-PAT-0089
type: pattern
title: Translation Layer at the Border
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
  - "Microsoft, Anti-Corruption Layer pattern, Azure Architecture Center, https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer"
evidence:
  - {type: source-check, ref: "Microsoft, Anti-Corruption Layer pattern", date: 2026-12-24, note: "Grade C, a supplier, after the book by Evans. Supports: a layer between two systems with different meanings translates both ways, so that one side does not have to change its design; it adds delay and something to maintain, and should hold no business rules. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/205", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Put one separate part between your system and a system with a strange structure, and translate only there.
realizes:
- '[[Data Integration]]'
aliases:
- Anti-Corruption Layer
- Adapter Layer
no_example_product: It is a way to design your data or software, and works with any product.
---

# Translation Layer at the Border

## Problem

You depend on a system with an old or strange structure. Its codes and names slowly spread through your own system.

## Context

An old system that will be replaced step by step, or a bought product or partner that you cannot change.

## Forces

- A clean own design vs. one more part to maintain.

## Solution

Let only one part of your system talk to the other one. That part translates words, codes and structure in both directions, and checks what comes in. On an unknown code it stops and reports it, and does not guess. The rest of your system knows only your own words. Keep business rules out of it. Decide whether it stays, or disappears together with the old system.

## Architecture

```text
Own system (own words) ⇄ [ translation layer ] ⇄ old or outside system (its words)
```

## Advantages

- When the other system changes or is replaced, you change one part.
- Own code stays readable.

## Disadvantages

- Some delay, and one more part to watch.

## Risks

- Business rules creep into the layer, and nobody knows where they are.
- Several teams each build their own layer around the same system. Build one layer together then, with one team that looks after it.

## When to Use

- The format of the other side would bring its structure into your own system.
- During a step-by-step replacement; see [[Select Data Migration Approach]].

## When Not to Use

- Both sides use nearly the same words. A simple translation is then enough.

## Alternatives

A [[Direct Mapping]] in the connection itself.

## Examples

- A new claims system reads policies from a mainframe. Only the layer knows that status "7Q" means "ended".

## Related Decisions

- [[Select Canonical Model or Direct Mappings]]
