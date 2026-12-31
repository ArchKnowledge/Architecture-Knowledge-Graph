---
id: DA-CON-0016
type: concept
title: Metadata
domain: Metadata Management
layer:
- cross-layer
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
maturity: 3
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Riley, Understanding Metadata: What Is Metadata, and What Is It For?, NISO Primer, 2017, https://groups.niso.org/higherlogic/ws/public/download/17446/Understanding%20Metadata.pdf"
evidence:
  - {type: source-check, ref: "Riley 2017, Introduction and Types of Metadata", date: 2026-12-23, note: "Grade B. Supports the general definition: information created to describe things. Does not support the nine categories. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "Riley 2017, Types of Metadata, read again", date: 2026-12-31, note: "Grade B. Supports the four types in the comparison: descriptive, administrative with technical, preservation and rights, structural, and markup languages. The comparison itself is our own. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/252", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
definition: Data that describes other data or data-related assets — their meaning, structure, origin, quality, ownership, usage, security and processing.
supports:
- '[[Data Quality]]'
governed-by:
- '[[Mandatory Metadata Control]]'
constrained-by:
- '[[Metadata Is Captured by Design]]'
- '[[ISO IEC 11179 Metadata Registries]]'
---

# Metadata

## Definition

Metadata is data that describes other data or data-related assets — their meaning, structure, origin, quality, ownership, usage, security and processing.

## Explanation

This knowledge base distinguishes nine metadata categories. The categories overlap; a single attribute may serve several.

| Category | Describes | Examples | Typical owner |
|---|---|---|---|
| Business | meaning and business context | definitions, business rules, owner | [[Data Owner]] / [[Data Steward]] |
| Technical | structure and storage | schemas, data types, keys | [[Data Custodian]] |
| Operational | runtime behaviour | load times, row counts, job status | platform operations |
| Process | processes that create/use data | producing process, SLA | process owner |
| Semantic | meaning formally | concept links, ontology IRIs | [[Semantic Architect]] |
| Governance | decisions and accountability | status, approvals, policies | [[Data Steward]] |
| Quality | fitness for use | DQ rules, scores | [[Data Steward]] |
| Security | protection | classification, access policies | [[Security Architect]] |
| Lineage | origin and flow | source-to-target mappings | [[Data Architect]] |

Architectural concerns: metadata **ownership**, **lifecycle** (metadata also goes through [[Governance Lifecycle|draft → approved → deprecated]]), **standards** ([[ISO IEC 11179 Metadata Registries]]), **quality**, **repositories and APIs**, and **automation** ([[Metadata Harvesting]]). See [[Metadata Management Reference Architecture]].

The NISO primer *Understanding Metadata* (2017) uses four types. This is our own comparison; the primer does not make it:

| Type in the primer | Closest categories here |
|---|---|
| Descriptive: to find and understand something | Business, Semantic |
| Administrative: to manage something, or about its creation (technical, preservation, rights) | Technical, Process, Governance, Security, Lineage |
| Structural: how parts belong together | part of Technical, such as keys |
| Markup languages: marks inside a text | none |

Operational and Quality have no clear place in the primer, which is written for libraries and archives.

## Distinctions

- Metadata vs [[Reference Data]]: reference data are values used *in* business data; metadata *describes* data.
- The distinction is role-based, not intrinsic: a data dictionary is data to its own maintenance system.

## Examples

- A column's business definition, its classification "confidential" and its lineage from a source system.

## Open Questions

- The nine categories are this knowledge base's own. No source with the same nine has been found.
