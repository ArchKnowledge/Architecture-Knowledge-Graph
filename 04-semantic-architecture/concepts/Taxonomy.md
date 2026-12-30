---
id: DA-CON-0014
type: concept
title: Taxonomy
domain: Semantic Architecture
layer:
- semantic
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
maturity: 2
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "ANSI/NISO Z39.19-2005 (R2010), Guidelines for the Construction, Format, and Management of Monolingual Controlled Vocabularies, https://groups.niso.org/higherlogic/ws/public/download/12591/z39-19-2005r2010.pdf"
evidence:
  - {type: source-check, ref: "ANSI/NISO Z39.19-2005 (R2010), section 4, taxonomy, and section 8.3", date: 2026-12-23, note: "Grade A for the standard's own term. Supports: controlled vocabulary terms in a hierarchy of broader and narrower terms; a hierarchy can be generic, instance or whole-part. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "ANSI/NISO Z39.19-2005 (R2010), section 8.3.1 and 8.3.4", date: 2026-12-30, note: "Grade A for the standard. Supports: the test with all and some, and terms with more than one broader term, with these examples. The advice to decide beforehand and the remark on totals are our own. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/217", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
definition: A hierarchical classification of concepts organised by broader/narrower relationships.
specializes:
- '[[Semantic Model]]'
depends-on:
- '[[Controlled Vocabulary]]'
supported-by:
- '[[SKOS]]'
---

# Taxonomy

## Definition

A Taxonomy is a hierarchical classification of concepts organised by broader/narrower relationships.

## Explanation

Taxonomies support classification, navigation and aggregation (e.g. product categories, document types). In [[SKOS]], a taxonomy is a concept scheme with `skos:broader`/`skos:narrower` relations. Many [[Reference Data|reference data]] sets are taxonomies.

## Distinctions

- Broader/narrower in a taxonomy is **not necessarily** class specialization ("is-a"): it may mean part-of or topical grouping. Ontologies make that distinction explicit. A test for "is a": all cacti are succulent plants, and some succulent plants are cacti.
- A term can have two broader terms: a piano is both a string and a percussion instrument. Decide beforehand whether you allow that, because totals can then count it twice.
- Versus [[Controlled Vocabulary]]: a taxonomy is a controlled vocabulary with a hierarchy. Other controlled vocabularies, such as a plain list, have none.

## Examples

- Product category hierarchy: Insurance → Non-life → Motor → Motor third-party liability.
