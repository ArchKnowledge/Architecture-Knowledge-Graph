---
id: DA-PAT-0014
type: pattern
title: Concept-to-Model Traceability
domain: Semantic Architecture
layer:
- semantic
- information
- logical
- physical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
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
summary: Link every model element at each layer to the governed concept it represents and to the model element it realizes, so meaning and impact can be traced across layers.
realizes:
- '[[Meaning Before Representation]]'
mitigates:
- '[[Implicit Semantics]]'
- '[[Overloaded Attribute]]'
supported-by:
- '[[Traceability Control]]'
---

# Concept-to-Model Traceability

## Problem

Nobody can tell which business concept a table or column represents, or which models are affected when a definition changes.

## Context

Organisations with governed business concepts and models at multiple layers.

## Forces

- Traceability value vs. maintenance effort.

## Solution

Maintain explicit links: `physical column → realizes → logical attribute → realizes → information attribute → represents → concept`. Store the links as metadata (e.g. concept IRIs in model annotations) and validate them automatically.

## Architecture

```text
Concept (semantic) ◀─represents─ Information element ◀─realizes─ Logical element ◀─realizes─ Physical element
```

## Advantages

- Impact analysis of definition changes; shared meaning in integration and migration.

## Disadvantages

- Needs tooling and discipline.

## Risks

- Links created mechanically without semantic review.

## When to Use

- Governed, shared or regulated data.

## When Not to Use

- Throw-away prototypes.

## Alternatives

Glossary-only linking (catalog term to column) — weaker, skips intermediate layers.

## Examples

- Column `klant.ingangsdatum` linked to concept "Customer Since Date" through the information model.

## Related Decisions

- [[Select Semantic Modeling Formalism]]
