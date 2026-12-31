---
id: DA-APT-0006
type: anti-pattern
title: Physical-Model-First Design
domain: Data Modeling
layer:
- physical
status: proposed
quality: draft
confidence: medium
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.1
created: 2026-09-29
updated: 2026-12-31
sources:
  - "NIST, FIPS 184, Integration Definition for Information Modeling (IDEF1X), 1993, https://nvlpubs.nist.gov/nistpubs/Legacy/FIPS/fipspub184.pdf"
  - "Sadalage and Fowler, Evolutionary Database Design, 2016, https://martinfowler.com/articles/evodb.html"
evidence:
  - {type: source-check, ref: "FIPS 184, annex A2.2 and A2.3", date: 2026-12-26, note: "Grade B. Supports: data defined from the storage side for one application is hard to reuse for the next, which leads to redundant and inconsistent definitions, and a database structure is too limited to serve as the conceptual definition. Not covered: the symptoms, and when this approach is acceptable. The standard was withdrawn in 2008 (73 FR 51276). Checked by an AI assistant."}
  - {type: source-check, ref: "Sadalage and Fowler, Evolutionary Database Design", date: 2026-12-31, note: "Grade C, recognised authors. Supports: designing everything beforehand is impractical when the requirements still change; a database design can grow with the application. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/239", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Data structures are designed directly as database tables, skipping the conceptual, semantic and information layers.
violates:
- '[[Meaning Before Representation]]'
- '[[Decisions Belong to Their Layer]]'
causes:
- '[[Implicit Semantics]]'
mitigated-by:
- '[[Concept-to-Model Traceability]]'
---

# Physical-Model-First Design

## Problem

Somebody starts with tables in the database. What the data means, and which history is needed, is never written down.

## Symptoms

- The only description of the data is a drawing that was made from the tables afterwards.
- People explain a word of the business by pointing at a column.

## Root Causes

- Building starts before anyone has asked what the data is about.
- The tool that is used only knows tables.

## Consequences

- Two teams use the same table in a different way, and nobody notices; see [[Implicit Semantics]].
- History that was not kept from the start cannot be added later.
- The next application cannot reuse the data, and makes its own version.

## Detection

- Ask what one row of an important table stands for. If people have to look at the code, or give different answers, it was never written down.

## Remediation

- For data that others will use too, first write down what one row stands for, what it means, who owns it, and whether you need its history.
- For tables that already exist, begin with the data that is shared most, and describe it in a [[Data Dictionary]].
- Link the fields to the words of the business; see [[Concept-to-Model Traceability]].
- For a new project, see [[Small Start with a Data Model]].
- Do not design everything beforehand. The design can grow with the software, as long as the description grows with it.

## Alternative Patterns

[[Concept-to-Model Traceability]].

## When It May Be Acceptable

Technical data that nobody else uses, and a trial version that will be thrown away.
