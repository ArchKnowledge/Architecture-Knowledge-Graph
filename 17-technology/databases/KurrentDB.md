---
id: DA-TEC-0032
type: technology
title: KurrentDB
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Kurrent documentation, Introduction, https://docs.kurrent.io/getting-started/introduction.html"
evidence:
  - {type: source-check, ref: "Kurrent, Introduction", date: 2026-12-24, note: "Grade A for the product itself. Supports: a database made to store changes as events, in a log to which can only be added. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/258", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Database made for storing every change as an event.
vendor: Kurrent
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Event Sourcing]]'
---

# KurrentDB

## Purpose

Store what happened, instead of only the latest state.

## Capabilities

- Keeps events in a log to which can only be added.
- Passes new events on to other programs.

## Limitations

- It has a licence of its own (Kurrent License v1): you may use and change it, but you may not offer it to others as a hosted service. Read it before you choose.
- Questions about the latest state need a separate table that is kept up to date.

## Architecture Role

Store of one application that works with events.

## Applicable Patterns

[[Event Sourcing]]

## Alternatives

A table with events in a [[Relational Database]].

## Integration

Programs subscribe to new events.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
