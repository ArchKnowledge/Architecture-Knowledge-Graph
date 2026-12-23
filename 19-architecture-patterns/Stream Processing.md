---
id: DA-PAT-0027
type: pattern
title: Stream Processing
domain: Data Integration
layer:
- logical
- technical
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-23
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-22
sources:
  - "Akidau et al., The Dataflow Model, PVLDB 8(12), 2015, https://www.vldb.org/pvldb/vol8/p1792-Akidau.pdf"
  - "Carbone et al., Apache Flink: Stream and Batch Processing in a Single Engine, IEEE Data Engineering Bulletin 38(4), 2015, https://asterios.katsifodimos.com/assets/publications/flink-deb.pdf"
evidence:
  - {type: source-check, ref: "Akidau et al. 2015, abstract and section 1", date: 2026-12-23, note: "Grade B. Supports: data keeps arriving without end and out of order, you never know if all data has been seen, and correct results, delay and cost have to be balanced. Checked by an AI assistant."}
  - {type: source-check, ref: "Carbone et al. 2015", date: 2026-12-23, note: "Grade B. Supports: a batch is a stream with an end, late data is handled with progress marks (watermarks), and an engine can guarantee that each record changes its state exactly once. Checked by an AI assistant."}
summary: Process each record as it arrives, without waiting for a complete set of data.
aliases:
- Streaming
realizes:
- '[[Data Integration]]'
---

# Stream Processing

## Problem

A result is worth much less after a few minutes, but data never stops arriving and often comes late or out of order.

## Context

Fraud detection, monitoring of machines, alerts, prices that change all the time.

## Forces

- Correct results vs. short delay vs. cost. You cannot have the best of all three.

## Solution

A program that always runs handles each record when it arrives and keeps intermediate results. It works with the time at which something happened, not the time at which it arrived. It decides how long to wait for late records, and how to correct a result that was already given.

## Architecture

```text
Events → processor that always runs (keeps state, handles late events) → result or action
```

## Advantages

- Results within seconds.
- The same logic can also process old data, because a batch is a stream with an end.

## Disadvantages

- Harder to build, test and repair than a batch.
- Runs day and night, and so does the support for it.

## Risks

- Late or repeated events give wrong totals when nobody planned for them.
- "Exactly once" holds inside the engine. A payment or e-mail outside it can still happen twice after a failure.

## When to Use

- A person or system acts on the result within seconds.

## When Not to Use

- Nobody acts on the result that fast → [[Micro-Batch Processing]] or [[Batch Extract-Transform-Load]].
- The team cannot support a system that always runs.

## Alternatives

[[Micro-Batch Processing]], [[Batch Extract-Transform-Load]].

## Examples

- A bank checks each card payment for fraud before it approves it.

## Related Decisions

- [[Select Data Processing Style]]
