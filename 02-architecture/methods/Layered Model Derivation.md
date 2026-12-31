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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "NIST, FIPS 184, Integration Definition for Information Modeling (IDEF1X), 1993, https://nvlpubs.nist.gov/nistpubs/Legacy/FIPS/fipspub184.pdf"
evidence:
  - {type: source-check, ref: "FIPS 184, annex A2.2 and A2.3", date: 2026-12-26, note: "Grade B. Supports in part: first make a data model that does not depend on an application, let users validate it, then transform it into a physical design for the chosen database. Not covered: the step from governed concepts, an information model, and links between the steps. The standard was withdrawn in 2008 (73 FR 51276). Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/264", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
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

Shared, governed or regulated data. In a small project, one model can cover several steps, as long as the questions of each layer get an answer; see [[Architecture Layer]]. For throw-away prototypes, steps may be compressed but concepts are backfilled.
