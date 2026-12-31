---
id: DA-ARL-0002
type: architecture-rule
title: Pattern Realizes a Concept or Principle
domain: Decision Intelligence
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Every pattern realizes at least one concept or principle, keeping solutions traceable to the knowledge they serve.
rule:
  scope: knowledge-graph
  for_type: pattern
  assert:
    relationship: realizes
    min: 1
    target_types:
    - concept
    - principle
  severity: warning
supports:
- '[[Traceability Control]]'
---

# Pattern Realizes a Concept or Principle

## Rule

For every object of type `pattern`: at least one `realizes` relationship to a `concept` or `principle`.

## Rationale

Traceability from principle to pattern to decision ([[Architecture Decisions Are Traceable]]) breaks when a pattern floats free of what it serves.

## Enforcement

Warning during validation (W100) and via `dakb.py rules`.

## Exceptions

None known.
