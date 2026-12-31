---
id: DA-ARL-0001
type: architecture-rule
title: Technology Implements a Generic Pattern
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
summary: Every technology object implements at least one technology-neutral pattern, so technology knowledge never stands on its own.
rule:
  scope: knowledge-graph
  for_type: technology
  assert:
    relationship: implements
    min: 1
    target_types:
    - pattern
  severity: warning
realizes:
- '[[Technology-Neutral Architecture First]]'
---

# Technology Implements a Generic Pattern

## Rule

For every object of type `technology`: at least one `implements` relationship to a `pattern`. Machine-readable in `rule`; evaluated by `dakb.py rules` and during validation (W100).

## Rationale

[[Technology-Neutral Architecture First]]: technology-specific knowledge must reference the generic concept or pattern it realizes.

## Enforcement

Warning during validation. Scope today: this knowledge graph. The same rule shape is intended for the architectures of an organisation (architecture-as-code).

## Exceptions

None known.
