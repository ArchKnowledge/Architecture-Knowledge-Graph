---
id: DA-CON-0001
type: concept
title: Data Architecture
domain: Architecture
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
maturity: 3
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Society of American Archivists, Dictionary of Archives Terminology, data architecture (quotes US GAO 2002), https://dictionary.archivists.org/entry/data-architecture.html"
  - "IBM, What is data architecture?, https://www.ibm.com/think/topics/data-architecture"
evidence:
  - {type: source-check, ref: "SAA Dictionary, data architecture", date: 2026-12-23, note: "Grade C: no evidence found of review by others. Supports in part: the description of data and its relationships in support of the organisation's goals, and as a basis for system design. Not covered: integration, governance and realization. The GAO publication was not opened. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "IBM, What is data architecture?", date: 2026-12-31, note: "Grade C, a vendor on a wide subject. Supports: how data is collected, transformed, moved, stored, used and governed across an organisation. It says little about the meaning of data. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/254", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
definition: The discipline and resulting structures that define how an organisation's data is described, organised, integrated, governed and realized across systems, from business meaning to technical implementation.
aliases:
- DA
has-part:
- '[[Data Lifecycle]]'
governed-by:
- '[[Data Governance]]'
- '[[Architecture Governance Model]]'
supported-by:
- '[[Metadata]]'
constrained-by:
- '[[Decisions Belong to Their Layer]]'
- '[[Technology-Neutral Architecture First]]'
derived-from:
- '[[DAMA-DMBOK]]'
---

# Data Architecture

## Definition

Data Architecture is the discipline and the resulting set of structures that define how an organisation's data is described, organised, integrated, governed and realized across systems — from business meaning down to technical implementation.

## Explanation

Data Architecture spans the whole [[Architecture Layer]] stack. It is not a single model or a single platform; it is the coherent set of decisions that determine:

- which data exists and what it means (in cooperation with [[Semantic Model|semantic]] and [[Information Architecture|information architecture]]);
- how data is structured ([[Data Model|data models]] at conceptual, logical and physical level);
- where data is authoritative and how it moves ([[Data Integration]], [[Each Data Element Has an Authoritative Source]]);
- how data is stored and processed ([[Data Platform]]);
- how data changes over time ([[Data Lifecycle]], [[Temporal Data Management]]);
- how all of this is governed ([[Data Governance]], [[Architecture Governance Model]]).

Its outputs are models, principles, standards, patterns, [[Architecture Decision|architecture decisions]] and reference architectures.

## Distinctions

- **Not the same as [[Information Architecture]]**: information architecture focuses on the structure and meaning of information as used by people and processes; data architecture additionally covers realization, integration, platforms and operations. The boundary is contested (see Open Questions).
- **Not the same as a [[Data Platform]]**: a platform is one realization component of the architecture.
- **Not the same as data modeling** ([[Data Model]]): modeling is one of the core activities within data architecture.

## Examples

- Defining that customer data is authoritative in one system and replicated elsewhere via [[Change Data Capture]].
- Deciding that a claim from years ago must be explained with what was known then, although policies are corrected with a date in the past, and choosing a [[Bitemporal Data Model]] to realize that.

## Open Questions

- The boundary between data architecture and information architecture differs between frameworks. This knowledge base treats them as overlapping disciplines with different emphasis; the interpretation is `expert-interpretation` and awaits review.
