---
id: DA-MTH-0001
type: method
title: Layered Model Derivation
domain: Architecture
layer:
- semantic
- information
- logical
- physical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
publication_tier: community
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
summary: Derive models layer by layer - governed concepts, then information model, then logical, then physical - keeping a traceability link at every step.
realizes:
- '[[Meaning Before Representation]]'
produces:
- '[[Information Model]]'
- '[[Logical Data Model]]'
- '[[Physical Data Model]]'
supports:
- '[[Concept-to-Model Traceability]]'
---

# Layered Model Derivation

## Purpose

A repeatable way to go from business meaning to implementation without taking decisions at the wrong layer.

## Steps

1. Identify and govern the [[Business Concept|business concepts]] in scope (semantic layer).
2. Represent them in an [[Information Model]], stating history and quality requirements.
3. Realize the information model in a [[Logical Data Model]] for the chosen paradigm; record paradigm and history decisions as ADRs.
4. Realize the logical model in a [[Physical Data Model]] for the chosen store.
5. At each step, link every element to the element it realizes ([[Concept-to-Model Traceability]]) and run model validation ([[Model Validation Control]]).

## Inputs

Governed concepts, requirements, principles, platform constraints.

## Outputs

Information, logical and physical models with traceability links; ADRs per layer.

## When to Use

Shared, governed or regulated data. For throw-away prototypes, steps may be compressed but concepts are backfilled.
