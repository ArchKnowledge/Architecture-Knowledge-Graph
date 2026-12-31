---
id: DA-CTL-0002
type: control
title: Naming Standard Control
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
version: 0.1.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/262", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Names of concepts, model elements and objects conform to the naming standard and controlled terminology.
validates:
- '[[Controlled Vocabulary]]'
part-of:
- '[[Architecture Governance Model]]'
---

# Naming Standard Control

## Control

Names of concepts, model elements and objects conform to the naming standard and controlled terminology.

## Purpose

Consistent, unambiguous naming across layers.

## Scope

Concept terms; model element names; knowledge object titles.

## Owner

[[Data Steward]] (terms); [[Platform Architect]] (physical naming).

## Trigger

Model check-in; pull request.

## Evidence

Validator terminology warnings (W050, W011); model naming check output.

## Validation

Automated terminology scan; physical naming linters (organisation-specific).

## Exception Process

Exception recorded on the object with rationale.

## Consequences

Warning (knowledge); blocking for physical naming if the organisation decides so.
