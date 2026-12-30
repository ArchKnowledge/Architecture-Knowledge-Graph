---
id: DA-APT-0001
type: anti-pattern
title: Implicit Semantics
domain: Semantic Architecture
layer:
- semantic
status: proposed
quality: draft
confidence: medium
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "Halevy et al., Goods: Organizing Google's Datasets, SIGMOD 2016, https://doi.org/10.1145/2882903.2903730"
  - "UK Government Data Quality Hub, The Government Data Quality Framework, 2020, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework"
evidence:
  - {type: source-check, ref: "Halevy et al. 2016, section 2.6", date: 2026-12-26, note: "Grade B. Supports: working out from the data itself what it means is hard, because the data rarely holds enough information. Checked by an AI assistant."}
  - {type: source-check, ref: "Government Data Quality Framework, principle 4.2 and the data lifecycle", date: 2026-12-26, note: "Grade B. Supports: sharing metadata reduces ambiguity, and a lack of informative metadata is a possible quality problem. Neither source covers the other symptoms and consequences listed here. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/233", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: The meaning of data exists only implicitly in column names, application code or people's heads, instead of in governed definitions.
violates:
- '[[Meaning Before Representation]]'
causes:
- '[[Overloaded Attribute]]'
---

# Implicit Semantics

## Problem

Data meaning is inferred from names (`status`, `date1`, `klant_type`) and code, never stated.

## Symptoms

- Recurring discussions about "what this field really means".
- Two reports with the same KPI name and different numbers.
- Migration mappings based on column names only.

## Root Causes

- Delivery pressure; no semantic role; modeling starts at the physical layer ([[Physical-Model-First Design]]).

## Consequences

- Integration errors, misreporting, costly migrations, regulatory risk.

## Detection

- Sample columns of key tables: can a definition, owner and concept link be found for each? Coverage below an agreed threshold indicates the anti-pattern.

## Remediation

- Introduce governed [[Business Concept|concepts]] for high-value data first; link models ([[Concept-to-Model Traceability]]); require definitions in [[Data Contract|data contracts]].
- An AI tool may propose a meaning. A person who knows the data confirms it before others use it.

## Alternative Patterns

[[Concept-to-Model Traceability]], [[Data Contract]].

## When It May Be Acceptable

Local, short-lived data with a single producer and consumer.
