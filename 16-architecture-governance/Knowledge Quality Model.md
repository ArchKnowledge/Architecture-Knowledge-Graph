---
id: DA-GOV-0006
type: governance
title: Knowledge Quality Model
domain: Architecture Governance
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Quality criteria and quality statuses for knowledge objects, and how quality relates to lifecycle status, confidence and epistemic status.
part-of:
- '[[Architecture Governance Model]]'
decided-by:
- '[[Separate Lifecycle Status from Knowledge Quality]]'
- '[[Declare Epistemic Status on Every Object]]'
---

# Knowledge Quality Model

## Purpose

Make knowledge trustworthiness explicit and assessable. Machine-readable in `00-system/governance/quality-model.yaml`.

## Scope

All knowledge objects.

## Quality Criteria

| Criterion | Question | Automatable check |
|---|---|---|
| Accuracy | Is it correct? | — (review) |
| Completeness | Are required sections and metadata present? | yes: required fields/sections |
| Consistency | Consistent terminology and relationships? | partly: terminology, link resolution |
| Traceability | Traceable to sources and related objects? | partly: sources, relationships |
| Currency | Up to date? | partly: the date of the last review |
| Applicability | Context and limits stated? | partly: "When not to use", "Exceptions" sections |
| Clarity | Understandable? | — (review) |
| Reusability | Reusable across contexts? | — (review) |
| Authority | Backed by source or authorized approval? | partly: sources, status |
| Confidence | Declared confidence matches evidence? | — (review) |

## Quality Statuses

| Quality | Meaning | Compatible lifecycle status |
|---|---|---|
| draft | unreviewed | any |
| reviewed | read by reviewer | under-review or later |
| validated | checked against criteria and sources | validated or later |
| authoritative | approved reference knowledge; not to be overwritten without explicit approval | approved, published, implemented |
| deprecated | no longer recommended | deprecated, retired |
| superseded | replaced; requires `superseded-by` | deprecated, retired |

## Review by a Person

A review is recorded in `evidence`, with who did it, on which date and for which version. It counts until the content changes (a new major or minor version), and is repeated after two years. A review does not change `quality` or `status`: a topic with a review can still be `draft` and `proposed`. The label `reviewed` only comes with the status `under-review` or later.

## Epistemic Status and Confidence

Every object also declares `epistemic_status` (verified-fact, external-standard, common-practice, expert-interpretation, recommendation, hypothesis, experimental) and `confidence` (high/medium/low). See [[Declare Epistemic Status on Every Object]].
