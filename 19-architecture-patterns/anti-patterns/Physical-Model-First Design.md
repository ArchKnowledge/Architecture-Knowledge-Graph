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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-09-29
updated: 2026-12-26
sources:
  - "NIST, FIPS 184, Integration Definition for Information Modeling (IDEF1X), 1993, https://nvlpubs.nist.gov/nistpubs/Legacy/FIPS/fipspub184.pdf"
evidence:
  - {type: source-check, ref: "FIPS 184, annex A2.2 and A2.3", date: 2026-12-26, note: "Grade B. Supports: data defined from the storage side for one application is hard to reuse for the next, which leads to redundant and inconsistent definitions, and a database structure is too limited to serve as the conceptual definition. Not covered: the symptoms, and when this approach is acceptable. The standard was withdrawn in 2008 (73 FR 51276). Checked by an AI assistant."}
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
