---
id: DA-CON-0015
type: concept
title: Controlled Vocabulary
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
  - {type: source-check, ref: "ANSI/NISO Z39.19-2005 (R2010), section 4, controlled vocabulary", date: 2026-12-23, note: "Grade A for the standard's own term. Supports: an explicit list of terms, controlled by an authority, each with an unambiguous definition, to describe content consistently. The standard adds that the definitions are a design goal that practice may not reach. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "ANSI/NISO Z39.19-2005 (R2010), section 6.2.3, history notes", date: 2026-12-30, note: "Grade A for the standard. Supports: a note can record how a term changed, when it ended and which term came after it. That a term is never deleted is our advice. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/217", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
definition: A governed list of approved terms, each with a defined meaning, used to label and classify information consistently.
specializes:
- '[[Semantic Model]]'
governed-by:
- '[[Terminology Governance]]'
supported-by:
- '[[SKOS]]'
---

# Controlled Vocabulary

## Definition

A Controlled Vocabulary is a governed list of approved terms, each with a defined meaning, used to label and classify information consistently.

## Explanation

It is the simplest form of [[Semantic Model]]. Its key properties are: preferred terms, definitions, synonyms mapped to preferred terms, forbidden terms, and a change process. Never delete an old term: mark it as ended, and name the term that replaces it. This knowledge base itself uses a controlled vocabulary (`00-system/terminology/terminology.yaml`), governed by [[Terminology Governance]].

## Distinctions

- Versus [[Reference Data]]: reference data are the *coded values* used in data (e.g. `NL`, `DE`); a controlled vocabulary governs *terms and meanings*. A code list is often the data realization of a controlled vocabulary.
- Versus [[Taxonomy]]: no hierarchy required.

## Examples

- The list of approved document types in a records management system.
