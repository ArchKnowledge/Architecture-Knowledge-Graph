---
id: DA-APT-0002
type: anti-pattern
title: Overloaded Attribute
domain: Data Modeling
layer:
- information
- logical
- physical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "Bob Lambert, A Field Guide to Overloaded Data, 2014, updated 2021, https://robertlambert.net/2014/09/a-field-guide-to-overloaded-data"
  - "Joe Celko, The DIS-Information Principle: A Splitting Headache, Simple Talk, 17 August 2010, https://www.red-gate.com/simple-talk/databases/sql-server/t-sql-programming-sql-server/the-dis-information-principle-a-splitting-headache/"
evidence:
  - {type: source-check, ref: "Lambert, A Field Guide to Overloaded Data, section Multipurpose Fields", date: 2026-12-30, note: "Grade C, an independent expert. Supports: a field that means something else in another context, the extra code to find out which meaning applies, the cause in weak design, and the advice to separate the meanings when data comes in. Checked by an AI assistant."}
  - {type: source-check, ref: "Celko, The DIS-Information Principle, section Column Overloading", date: 2026-12-30, note: "Grade C, an independent expert. Supports: a column holds one attribute with one scale, without a second column or rule that tells what the value means; an empty value with several meanings is the most common form. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/233", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: One attribute carries different meanings depending on context, record type or time, instead of separate, well-defined attributes.
aliases:
- Column Overloading
- Multipurpose Field
violates:
- '[[Meaning Before Representation]]'
---

# Overloaded Attribute

## Problem

A field such as `date_1` holds the start date for policies and the birth date for persons; `code` means different code lists per record type.

## Symptoms

- Interpretation depends on another column's value.
- Many CASE expressions in consumers.
- Quality rules that differ per record type for the same field.
- An empty value means "unknown" in one row and "does not apply" in another.

## Root Causes

- Avoiding schema changes; generic "flexible" designs; reuse of legacy fields.

## Consequences

- Ambiguous reports; failed validations; migration mapping errors.

## Detection

- Profiling: value distributions differing strongly by record type; comments like "if type = X then …".

## Remediation

- Record separately why a value is empty, for example unknown or not applicable.
- Split into distinct attributes linked to distinct concepts; during migration, map per context.

## Alternative Patterns

[[Concept-to-Model Traceability]].

## When It May Be Acceptable

Generic key-value stores where the key explicitly identifies the meaning (then it is metadata-driven, not overloaded).
