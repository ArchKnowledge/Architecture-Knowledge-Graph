---
id: DA-PAT-0026
type: pattern
title: Micro-Batch Processing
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
version: 0.1.0
created: 2026-12-23
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-15
sources:
  - "Akidau et al., The Dataflow Model, PVLDB 8(12), 2015, https://www.vldb.org/pvldb/vol8/p1792-Akidau.pdf"
evidence:
  - {type: source-check, ref: "Akidau et al. 2015, abstract and section 1", date: 2026-12-23, note: "Grade B. Supports: small batches are one of three common ways to process data that keeps arriving, beside batch and streaming, and the choice is a balance of correct results, delay and cost. Checked by an AI assistant."}
summary: Process new data in small groups every few minutes, with the tools and habits of batch processing.
aliases:
- Mini-Batch
realizes:
- '[[Data Integration]]'
specializes:
- '[[Batch Extract-Transform-Load]]'
---

# Micro-Batch Processing

## Problem

A nightly load is too late, but nobody needs results within seconds.

## Context

Dashboards during the day, stock levels, daily operations that look at figures every few minutes.

## Forces

- Fresher data vs. more runs to watch.
- Known tools vs. the shortest possible delay.

## Solution

Run a small load every few minutes. Each run takes only what is new since the last one, and can be repeated without creating duplicates.

## Architecture

```text
Source → new records since the last run → small job every few minutes → target
```

## Advantages

- Much fresher than a nightly load, with the same tools and skills.
- A failed run is simply repeated.

## Disadvantages

- The delay is at least the time between two runs.
- Starting a job many times a day costs computing time.

## Risks

- A run that takes longer than the interval overlaps with the next one.
- Records that arrive late are missed when a run looks only at the time of the event.

## When to Use

- Results may be some minutes old.
- The team knows batch processing and has no streaming platform.

## When Not to Use

- Someone or something must react within seconds → [[Stream Processing]].
- Once a day is enough → [[Batch Extract-Transform-Load]].

## Alternatives

[[Batch Extract-Transform-Load]], [[Stream Processing]].

## Examples

- A call centre dashboard is refreshed every ten minutes.

## Related Decisions

- [[Select Data Processing Style]]
