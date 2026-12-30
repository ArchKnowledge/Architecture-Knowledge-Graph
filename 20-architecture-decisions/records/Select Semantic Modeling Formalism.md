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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.1
created: 2026-09-29
updated: 2026-12-30
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/185", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
summary: Reusable decision record for choosing the formality of a semantic model — controlled vocabulary, SKOS taxonomy/thesaurus, or OWL ontology — and its link to information models.
aliases:
- Glossary, Taxonomy or Ontology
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

1. [[Controlled Vocabulary]], for example a [[Business Glossary]]
2. [[Taxonomy]] / thesaurus in [[SKOS]]
3. [[Ontology]] in [[OWL 2]]
Cross-cutting: [[Concept-to-Model Traceability]] to information and data models.

Goes with each of them: rules that software can check. Use [[SHACL]] when the data is in RDF, and constraints in the database or data quality rules when it is not.

## Evaluation Criteria

Need for machine reasoning; need for hierarchy and synonyms; interoperability with external vocabularies; available skills; tooling.

## Trade-offs

Formality increases expressiveness and automation potential, and also cost and required skills.

## Decision

Pending — per context; decided by [[Semantic Architect]] with domain [[Data Owner|data owners]].

## Consequences

Drawing conclusions and checking data are two different jobs. OWL treats a missing fact as unknown, so it does not report that something is missing. Checking needs rules of its own.

OWL ontologies require an [[Ontology Engineer]] and an open-world mindset; SKOS models are easier to govern by business stewards.

## Assumptions

- Business concepts have owners.

## Constraints

- Tooling available in the organisation.

## Related Architecture

- [[Metadata Management Reference Architecture]]
