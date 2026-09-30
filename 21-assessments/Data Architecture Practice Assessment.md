---
id: DA-ASM-0002
type: assessment
title: Data Architecture Practice Assessment
domain: Assessments & Maturity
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
summary: Assessment of an organisation's data architecture practice, with criteria derived from the principles, patterns and controls in this knowledge base.
assesses:
- '[[Data Architecture]]'
---

# Data Architecture Practice Assessment

## Purpose

Assess a data architecture practice and derive gaps and actions linked to knowledge objects (spec §26: Assessment → Domain → Criteria → Questions → Evidence → Maturity → Gap → Recommended Action).

## Scope

One organisation or one domain.

## Structure

| Criterion | Domain | Derived from | Scoring |
|---|---|---|---|
| [[Data Ownership Is Assigned]] | Data Governance | [[Data Has an Accountable Owner]] | ordinal |
| [[Business Concepts Are Governed]] | Semantic Architecture | [[Meaning Before Representation]] | ordinal |
| [[Architecture Layers Are Separated]] | Architecture | [[Decisions Belong to Their Layer]] | qualitative |
| [[Architecture Decisions Are Recorded]] | Architecture Governance | [[Architecture Decisions Are Traceable]] | ordinal |
| [[History Requirements Are Specified]] | Data Lifecycle | [[Historical Requirements Are Explicit]] | binary |
| [[Data Quality Rules Are Defined and Measured]] | Data Quality | [[Quality Is Managed at the Source]] | ordinal |
| [[Metadata Is Captured and Maintained]] | Metadata Management | [[Metadata Is Captured by Design]] | ordinal |
| [[Data Lineage Is Available]] | Metadata Management | [[Data Lineage]] | ordinal |
| [[Authoritative Sources Are Designated]] | Architecture | [[Each Data Element Has an Authoritative Source]] | ordinal |
| [[Migration Is Reconciled]] | Data Migration | [[Data Migration]] | binary |

Maturity levels used by ordinal criteria: 1 Initial · 2 Documented · 3 Structured · 4 Governed · 5 Executable (aligned with [[Knowledge Base Maturity Model]]).

## Scoring Mechanism

Each criterion uses the simplest adequate scoring (binary, qualitative or ordinal 1–5). No overall weighted score: results are reported per criterion with evidence, because averaging hides critical gaps.

## Interpretation

A criterion below level 3 (or "no" for binary) is a gap. Gaps on ownership and authoritative sources are prioritised because other capabilities depend on them.

## Recommended Actions

Each criterion lists actions that link to patterns, controls and principles.
