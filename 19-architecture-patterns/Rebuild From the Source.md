---
id: DA-PAT-0123
type: pattern
title: Rebuild From the Source
domain: Data Lifecycle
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
updated: 2026-12-24
sources:
  - "Google, Site Reliability Engineering, chapter 26, Data integrity, https://sre.google/sre-book/data-integrity/"
evidence:
  - {type: source-check, ref: "Google, Site Reliability Engineering, chapter 26", date: 2026-12-24, note: "Grade C, one company about its own practice. Supports in part: recovery is the goal, whichever way it is reached. Rebuilding derived data is our own addition. Checked by an AI assistant."}
summary: Do not make backups of derived data, but keep the source and the steps, and build it again.
realizes:
- '[[Recovery Objectives]]'
aliases:
- Recompute Derived Data
no_example_product: It is a way to plan the work. The tools are the ones that you already have.
---

# Rebuild From the Source

## Problem

Reports, search indexes and copies take much storage in the backups, while everything in them comes from somewhere else.

## Context

Data that is calculated or copied from a source that has a backup itself.

## Forces

- Save storage and work vs. wait until everything has been built again.

## Solution

Write down for each set which source and which steps it comes from. Keep the steps in version control. Check that the source goes back far enough. Build the whole set again as a test, and measure how long it takes. If that takes longer than people can wait, make a backup after all.

## Architecture

```text
source (with backup) + steps in version control ──► build again ──► report, search index, copy
```

## Advantages

- Smaller backups, and fewer places with personal data.
- The test also shows that the steps still work.

## Disadvantages

- Building again can take long, and costs computing time.

## Risks

- The source has deleted or changed old data, so the result is different.
- Somebody corrected the derived data by hand, and that correction is gone.

## When to Use

- The source and the steps are complete, and building again is fast enough.

## When Not to Use

- The set contains anything that is nowhere else.

## Alternatives

[[Backup Kept Apart]].

## Examples

- A search index with product texts is filled again from the shop database in twenty minutes.

## Related Decisions

- [[Select Backup and Recovery Approach]]
