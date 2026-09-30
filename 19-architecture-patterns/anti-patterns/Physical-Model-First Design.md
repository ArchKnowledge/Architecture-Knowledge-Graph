---
id: DA-APT-0006
type: anti-pattern
title: Physical-Model-First Design
domain: Data Modeling
layer:
- physical
status: proposed
quality: draft
confidence: medium
epistemic_status: expert-interpretation
publication_tier: community
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_cycle: semiannual
review_date: 2027-03-29
sources: []
evidence: []
summary: Data structures are designed directly as database tables, skipping the conceptual, semantic and information layers.
violates:
- '[[Meaning Before Representation]]'
- '[[Decisions Belong to Their Layer]]'
causes:
- '[[Implicit Semantics]]'
mitigated-by:
- '[[Concept-to-Model Traceability]]'
---

# Physical-Model-First Design

## Problem

Design starts with `CREATE TABLE`. Meaning, scope and history requirements are implicit in the physical design.

## Symptoms

- No conceptual or information model exists; ER diagrams are reverse-engineered.
- Technology choices dictate business definitions.

## Root Causes

- Developer-led delivery without architecture roles; tools that start physical.

## Consequences

- Semantic drift; hard-to-change history mechanisms; poor reuse.

## Detection

- Models exist only at physical level; no concept links.

## Remediation

- Introduce lightweight conceptual and information models for shared data; add traceability.

## Alternative Patterns

[[Concept-to-Model Traceability]].

## When It May Be Acceptable

Technical/internal data with no semantic sharing; prototypes that will be redesigned.
