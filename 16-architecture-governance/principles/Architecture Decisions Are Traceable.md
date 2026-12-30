---
id: DA-PRI-0007
type: principle
title: Architecture Decisions Are Traceable
domain: Architecture Governance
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
updated: 2026-12-30
sources:
  - "Nygard, Documenting Architecture Decisions, 2011, https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions"
evidence:
  - {type: source-check, ref: "Nygard, Documenting Architecture Decisions", date: 2026-12-30, note: "Grade C, the expert who proposed short decision records. Supports: record significant decisions with their context and consequences; keep a reversed decision and mark it as superseded. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/231", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Significant architecture decisions are recorded with their context, options and rationale, and are traceable from source knowledge to implementation.
validated-by:
- '[[Traceability Control]]'
assessed-by:
- '[[Architecture Decisions Are Recorded]]'
---

# Architecture Decisions Are Traceable

## Statement

Significant architecture decisions shall be recorded with their context, options and rationale, and be traceable along the chain *Source → Knowledge → Decision → Architecture → Implementation*.

## Rationale

Unrecorded decisions are re-debated, silently reversed, or cannot be defended to auditors.

## Implications

- Decisions use the ADR structure (see `00-system/templates/ADR Template.md`).
- Keep a decision that has been replaced, and mark it as replaced, with a link to the new one.
- Decisions link to the patterns and principles considered and to the architectures they affect.

## Consequences

- Positive: institutional memory, auditable architecture.
- Negative: documentation effort; mitigated by lightweight ADRs.

## Applicability

Decisions that are costly to reverse, cross team boundaries or affect governed data.

## Exceptions

Easily reversible local decisions.

## Related Principles

- [[Decisions Belong to Their Layer]]
