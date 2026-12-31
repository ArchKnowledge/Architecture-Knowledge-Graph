---
id: DA-ADR-0033
type: decision
title: Select Pipeline Orchestration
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
version: 0.3.0
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/189", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/241", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The change was accepted as one sentence."}
summary: Reusable decision record for choosing how the steps of a data pipeline are started, ordered and repeated.
aliases:
- Pipeline Scheduling
- Workflow Orchestration
decision_status: proposed
decided-by:
- '[[Solution Architect]]'
supported-by:
- '[[Pipeline Orchestration Decision Tree]]'
decides:
- '[[Data Integration]]'
---

# Select Pipeline Orchestration

## Context

Data goes through several steps: collect, check, transform, publish. Something has to start each step at the right moment, and react when one fails. Decision archetype.

## Problem

Who or what starts each step, and what happens when a step fails or is late?

## Options

1. [[Separate Timers]]
2. [[Workflow Inside the Platform]]
3. [[Separate Orchestrator]]
4. [[Start When Data Arrives]]
5. [[One Script for All Steps]], for a handful of jobs

In every case: add [[Repeatable Load Step]], so that a failed step can simply run again.

## Evaluation Criteria

Order between steps; overview; repair after a failure; early results; little to maintain.

## Trade-offs

The more tools and dependencies, the more a separate orchestrator helps. It is also one more system that everything depends on. Begin with what your platform already offers. For a handful of jobs in several tools, one script is enough.

## Decision

Pending — per platform, not per pipeline. The [[Solution Architect]] decides together with the people who repair failures.

## Consequences

- Each pipeline has an owner who gets the message when it fails.
- The order of steps is written down where the machine reads it.
- For everything that starts at a fixed time, it is known what happens when summer time starts or ends. A job at night can be skipped or run twice.

## Assumptions

- The work has a clear start and end. For records that never stop coming, see [[Stream Processing]].

## Constraints

- Which tools may start work in other systems.

## Related Architecture

- [[Select Data Processing Style]]: how quickly the result must be there.
- [[Select Where Data Quality Is Checked]]: which checks stop the pipeline.
- [[Governed Analytical Data Platform]]

## Open Questions

- Not covered: the steps of a business process, such as an approval by a person. That needs other tools.
