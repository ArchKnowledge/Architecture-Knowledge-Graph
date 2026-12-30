---
id: DA-STD-0002
type: standard
title: OWL 2
domain: Standards & Regulations
status: proposed
quality: draft
confidence: high
epistemic_status: external-standard
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "W3C, OWL 2 Web Ontology Language Document Overview (Second Edition), Recommendation of 11 December 2012, https://www.w3.org/TR/owl2-overview/"
  - "W3C, OWL 2 Web Ontology Language Primer (Second Edition), https://www.w3.org/TR/owl2-primer/"
  - "W3C, OWL 2 Web Ontology Language Profiles (Second Edition), https://www.w3.org/TR/owl2-profiles/"
  - "W3C, OWL 2 Web Ontology Language Document Overview, Recommendation of 27 October 2009, https://www.w3.org/TR/2009/REC-owl2-overview-20091027/"
evidence:
  - {type: source-check, ref: "OWL 2 Overview, status and introduction", date: 2026-12-23, note: "Grade A. Supports: the date, and an ontology language with formally defined meaning. Checked by an AI assistant."}
  - {type: source-check, ref: "OWL 2 Primer, section 2", date: 2026-12-23, note: "Grade A. Supports: missing information is not false, the open-world assumption. Checked by an AI assistant."}
  - {type: source-check, ref: "OWL 2 Profiles, introduction", date: 2026-12-23, note: "Grade A. Supports: three profiles that give up expressive power for efficient reasoning. Checked by an AI assistant."}
  - {type: source-check, ref: "OWL 2 Primer, section 4.7", date: 2026-12-30, note: "Grade A. Supports: different names are not assumed to stand for different things. Checked by an AI assistant."}
  - {type: source-check, ref: "OWL 2 Overview of 2009", date: 2026-12-30, note: "Grade A. Supports: the date of the first Recommendation. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/217", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Web Ontology Language 2 — a W3C language for ontologies with formally defined semantics, enabling reasoning over classes, properties and individuals.
aliases:
- Web Ontology Language
issuing_organization: W3C
standard_version: OWL 2 (Second Edition)
standard_date: 2012-12-11
depends-on:
- '[[RDF 1.1]]'
---

# OWL 2

## Scope

Formal ontologies: classes, object and data properties, individuals, axioms (subclass, equivalence, disjointness, cardinality restrictions), with profiles (EL, QL, RL) trading expressiveness for reasoning performance.

## Requirements

Not a compliance standard; defines language syntax and semantics. OWL semantics are open-world: absence of a statement does not imply its negation. Two names can also mean the same thing, unless you say that they differ. So a rule such as "exactly one owner" does not report two owners as an error by itself.

## Applicability

Domain ontologies requiring inference or consistency checking; semantic integration.

## Related Architecture Concepts

[[Ontology]], [[Semantic Model]].

## Related Controls

[[Model Validation Control]] (ontology consistency checks).

## Verification Notes

The date of the Second Edition, the open-world assumption and the profiles were read in the specifications. OWL 2 first became a Recommendation on 27 October 2009.
