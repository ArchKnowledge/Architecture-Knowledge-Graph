---
id: DA-CON-0012
type: concept
title: Semantic Model
domain: Semantic Architecture
layer:
- semantic
status: proposed
quality: draft
confidence: medium
epistemic_status: expert-interpretation
maturity: 3
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.1
created: 2026-09-29
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-29
sources:
  - "W3C, SKOS Primer, Working Group Note, 2009, https://www.w3.org/TR/2009/NOTE-skos-primer-20090818/"
  - "W3C, OWL 2 Web Ontology Language Document Overview (Second Edition), Recommendation, 2012, https://www.w3.org/TR/2012/REC-owl2-overview-20121211/"
evidence:
  - {type: source-check, ref: "SKOS Primer, abstract", date: 2026-12-23, note: "Grade A. Supports the table of forms: SKOS covers taxonomies and thesauri. Does not support the definition. Checked by an AI assistant."}
  - {type: source-check, ref: "OWL 2 Overview, abstract", date: 2026-12-23, note: "Grade A. Supports the table of forms: ontologies in OWL 2, exchanged as RDF. Does not support the definition. Checked by an AI assistant."}
definition: An explicit, governed representation of meaning — concepts, their definitions, identity criteria and semantic relationships such as specialization, generalization, part-whole and equivalence.
represented-by:
- '[[Information Model]]'
constrained-by:
- '[[Meaning Before Representation]]'
governed-by:
- '[[Semantic Architect]]'
---

# Semantic Model

## Definition

A Semantic Model is an explicit, governed representation of meaning: concepts, their definitions and identity criteria, and semantic relationships such as specialization, generalization, part-whole and equivalence.

## Explanation

The semantic model answers **"what does something mean?"** — deliberately separated from **"how is that meaning represented in an information model?"** ([[Information Model]]) and **"how is it technically implemented?"** (physical and technical layers).

Semantic models range in formality:

| Form | Formality | Typical standard |
|---|---|---|
| [[Controlled Vocabulary]] | list of approved terms | — |
| [[Taxonomy]] | hierarchy (broader/narrower) | [[SKOS]] |
| Thesaurus | hierarchy + associative relations + synonyms | [[SKOS]] |
| [[Ontology]] | classes, properties, axioms, reasoning | [[OWL 2]] on [[RDF 1.1]] |

Choosing the formality is supported by [[Semantic Modeling Approach Decision Tree]].

## Distinctions

- A semantic model is not a [[Semantic Layer]]. The model says what things mean; the layer calculates metrics for reports. Power BI uses the name "semantic model" for the second.
- Versus [[Conceptual Data Model]]: the conceptual model scopes data; the semantic model defines meaning, including concepts that never become data.
- Semantic relationships (specializes, equivalent-to) are different from data relationships (foreign keys).

## Examples

- "Natural Person" specializes "Party"; "Client" is equivalent to "Customer" in the sales vocabulary.

## Open Questions

- Database research uses "semantic model" for something else: a data model with richer constructs than the relational model, used to specify database schemas (Hull & King, *Semantic Database Modeling*, ACM Computing Surveys 19(3), 1987, https://doi.org/10.1145/45072.45073). That is closer to what this knowledge base calls a [[Conceptual Data Model]]. No source for the definition used here has been verified.
