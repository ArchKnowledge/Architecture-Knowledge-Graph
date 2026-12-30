---
id: DA-ADR-0015
type: decision
title: Select Data Processing Style
domain: Data Integration
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-12-23
updated: 2026-12-30
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/185", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
summary: Reusable decision record for choosing between batch, small batches and streaming, and for deciding whether an event log is needed.
decision_status: proposed
decided-by:
- '[[Solution Architect]]'
supported-by:
- '[[Data Processing Style Decision Tree]]'
decides:
- '[[Governed Analytical Data Platform]]'
---

# Select Data Processing Style

## Context

New data has to be processed for a report, a system or an alert. Decision archetype.

## Problem

How quickly must the result be there, and is that speed worth its cost?

## Options

1. [[Batch Extract-Transform-Load]]
2. [[Micro-Batch Processing]]
3. [[Stream Processing]]

If several consumers use the same events: add [[Event-Driven Integration]].

## Evaluation Criteria

Oldest acceptable result; what happens with the result; late and repeated data; skills; support outside office hours; cost.

## Trade-offs

A shorter delay costs more to build and to run, and makes correct results harder. Batch is the simplest, and easy to repeat.

## Decision

Pending — per context. The [[Solution Architect]] decides together with the people who use the result.

## Consequences

Streaming needs people who can repair it at any hour. Small batches need checks that runs do not overlap.

## Assumptions

- The limits of 60 minutes and 2 minutes in the tree are this knowledge base's own choice. Set your own limits for your tools.

## Constraints

- How often the source can deliver new data.

## Related Architecture

- [[Governed Analytical Data Platform]]
- [[Select Pipeline Orchestration]]
