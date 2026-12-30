---
id: DA-PAT-0062
type: pattern
title: Parallel Change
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
  - "Danilo Sato, Parallel Change, martinfowler.com, https://martinfowler.com/bliki/ParallelChange.html"
  - "Google, AIP-185 API versioning, https://google.aip.dev/185"
evidence:
  - {type: source-check, ref: "Sato, Parallel Change", date: 2026-12-24, note: "Grade C, an independent expert. Supports: three phases, namely add the new form, let users move, and remove the old form; without the last phase you end up worse off. Checked by an AI assistant."}
  - {type: source-check, ref: "Google, AIP-185", date: 2026-12-24, note: "Grade C, a company about its own rules. Supports: old and new must work at the same time during a reasonable period, and the end is announced well. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/205", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Offer the old and the new form together for a while, let users move, and then remove the old form.
realizes:
- '[[Compatible Change]]'
mitigates:
- '[[Unannounced Breaking Change]]'
aliases:
- Expand and Contract
- Expand Migrate Contract
no_example_product: It is an agreement between systems or teams, and works with any product.
---

# Parallel Change

## Problem

A change breaks existing users, and they cannot all change at the same moment.

## Context

Shared tables, messages and interfaces with users that you know and can reach.

## Forces

- Getting rid of the old form vs. giving users time.

## Solution

Work in three steps.

1. **Add** the new form next to the old one, and fill both. Agree which of the two leads.
2. **Move** the users one by one. Measure who still uses the old form.
3. **Remove** the old form on the agreed date, when nobody uses it any more.

Agree on the date before you start, and name who is responsible for the last step.

## Architecture

```text
          add                move users             remove
old  ██████████████████████████████████████████|
new            |███████████████████████████████████████████
```

## Advantages

- Users choose their own moment within the period.
- Each step is small and can be undone.

## Disadvantages

- For a while, two forms must be filled and kept the same.

## Risks

- The last step never happens, and both forms stay for years.
- Old and new values start to differ. Compare them automatically, for example each day, and repair the one that does not lead.

## When to Use

- A breaking change, with users that you know and that will move.

## When Not to Use

- You do not know the users, or cannot ask them to move → [[Versions Side by Side]].
- One team owns everything → [[Coordinated Change]].

## Alternatives

[[Versions Side by Side]].

## Examples

- "Name" is split into first name and last name. For three months the table has all three fields.

## Related Decisions

- [[Select Schema Change Policy]]
