---
id: DA-ADR-0010
type: decision
title: Select Semantic Modeling Formalism
domain: Semantic Architecture
layer:
- semantic
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
publication_tier: professional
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
summary: Reusable decision record for choosing the formality of a semantic model — controlled vocabulary, SKOS taxonomy/thesaurus, or OWL ontology — and its link to information models.
decision_status: proposed
addresses:
- '[[Semantic Model]]'
decided-by:
- '[[Semantic Architect]]'
supported-by:
- '[[Semantic Modeling Approach Decision Tree]]'
decides:
- '[[Metadata Management Reference Architecture]]'
---

# Select Semantic Modeling Formalism

## Context

Meaning must be made explicit for a domain. Decision archetype.

## Problem

How formal should the semantic model be?

## Options

1. [[Controlled Vocabulary]]
2. [[Taxonomy]] / thesaurus in [[SKOS]]
3. [[Ontology]] in [[OWL 2]]
Cross-cutting: [[Concept-to-Model Traceability]] to information and data models.

## Evaluation Criteria

Need for machine reasoning; need for hierarchy and synonyms; interoperability with external vocabularies; available skills; tooling.

## Trade-offs

Formality increases expressiveness and automation potential, and also cost and required skills.

## Decision

Pending — per context; decided by [[Semantic Architect]] with domain [[Data Owner|data owners]].

## Consequences

OWL ontologies require an [[Ontology Engineer]] and an open-world mindset; SKOS models are easier to govern by business stewards.

## Assumptions

- Business concepts have owners.

## Constraints

- Tooling available in the organisation.

## Related Architecture

- [[Metadata Management Reference Architecture]]
