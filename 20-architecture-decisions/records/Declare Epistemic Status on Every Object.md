---
id: DA-ADR-0005
type: decision
title: Declare Epistemic Status on Every Object
domain: Foundations
layer:
- cross-layer
status: proposed
quality: draft
confidence: high
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Every knowledge object declares epistemic_status (verified fact, external standard, common practice, expert interpretation, recommendation, hypothesis, experimental) and confidence, and leaves sources empty when no verified source exists.
decision_status: proposed
---

# Declare Epistemic Status on Every Object

## Context

The first design asked to distinguish facts, standards, practice, interpretation, recommendation, hypothesis and experiment, and forbade invented sources.

## Problem

How to make uncertainty explicit and machine-checkable?

## Options

1. Object-level `epistemic_status` + `confidence` fields.
2. Inline claim-level annotations only.
3. Both.

## Evaluation Criteria

Simplicity, machine-readability, granularity.

## Trade-offs

- Object-level is coarse: a pattern may mix common practice with recommendations. Claim-level is precise but heavy.

## Decision

Proposed: option 1 now, claim-level annotation later where needed (e.g. "Open Questions" sections and explicit "flagged" statements in body text).

## Consequences

- On 31 December 2026, about two thirds of the topics name a source. The others, mostly decision trees, scoring models and decisions about this project, have `sources: []`, and their `confidence` is the author's judgement. Standards objects carry a "Verification Notes" section: bibliographic details must be checked by a human before approval.

## Assumptions

- A human reviewer will attach verified sources during review.

## Constraints

- The LLM never invents sources.

## Related Architecture

- [[Knowledge Quality Model]]
