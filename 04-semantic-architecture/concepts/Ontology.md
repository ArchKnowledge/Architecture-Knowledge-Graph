---
id: DA-CON-0013
type: concept
title: Ontology
domain: Semantic Architecture
layer:
- semantic
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
maturity: 2
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "Gruber, Ontology, in: Encyclopedia of Database Systems, Springer, 2009, https://doi.org/10.1007/978-0-387-39940-9_1318"
  - "W3C, OWL 2 Web Ontology Language Document Overview (Second Edition), 2012, https://www.w3.org/TR/owl2-overview/"
evidence:
  - {type: source-check, ref: "Gruber 2009, Definition and Historical Background", date: 2026-12-23, note: "Grade B, read in the author's copy. Supports: an explicit specification of the concepts and relationships of a domain, with formal constraints on their use. Not covered: that machines must be able to reason over it. Checked by an AI assistant."}
  - {type: source-check, ref: "OWL 2 Overview, sections 1 and 2", date: 2026-12-23, note: "Grade A for OWL 2. Supports: ontologies with formally defined meaning that tools can reason over. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/217", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
definition: A formal, explicit specification of concepts in a domain, their properties and relationships, and logical axioms, expressed so that machines can reason over it.
specializes:
- '[[Semantic Model]]'
supported-by:
- '[[OWL 2]]'
depends-on:
- '[[RDF 1.1]]'
owned-by:
- '[[Ontology Engineer]]'
---

# Ontology

## Definition

An Ontology is a formal, explicit specification of the concepts in a domain, their properties and relationships, and logical axioms (e.g. disjointness, cardinality, equivalence), expressed so that machines can reason over it.

## Explanation

Ontologies are the most formal form of [[Semantic Model]]. On the web-standards stack they are typically expressed in [[OWL 2]] serialized as [[RDF 1.1]]. Their value lies in inference (deriving implicit facts), consistency checking and integration of heterogeneous sources through shared meaning. Start with the questions that the ontology must answer, and stop when it can answer them. Otherwise it keeps growing.

## Distinctions

- Versus [[Taxonomy]]: a taxonomy only has broader/narrower; an ontology has typed properties and axioms.
- Versus [[Information Model]]: an ontology describes meaning under an open-world assumption; an information model describes the structure of records, typically under a closed-world assumption. Confusing the two leads to surprising validation behaviour.

## Examples

- A domain ontology stating that every Vehicle Registration relates to exactly one Vehicle and that Natural Person and Legal Person are disjoint.

## Open Questions

- Gruber (2009) uses the word more widely: even a glossary of terms can act as an ontology. The definition here is narrower, because it requires logical axioms and machine reasoning.
