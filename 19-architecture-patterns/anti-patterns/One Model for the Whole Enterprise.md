---
id: DA-APT-0019
type: anti-pattern
title: One Model for the Whole Enterprise
domain: Data Integration
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Tilkov, Why You Should Avoid a Canonical Data Model, INNOQ, 2015, https://www.innoq.com/en/blog/2015/03/thoughts-on-a-canonical-data-model/"
  - "Fowler, Multiple Canonical Models, 2003, https://martinfowler.com/bliki/MultipleCanonicalModels.html"
  - "Fowler, Bounded Context, 2014, https://martinfowler.com/bliki/BoundedContext.html"
evidence:
  - {type: source-check, ref: "Tilkov, Why You Should Avoid a Canonical Data Model", date: 2026-12-24, note: "Grade C, a consultant with a strong opinion. Supports: one model for everybody takes endless meetings, collects optional fields, and is liked by nobody. Checked by an AI assistant."}
  - {type: source-check, ref: "Fowler, Multiple Canonical Models", date: 2026-12-24, note: "Grade C, a recognised author. Supports: a model of a whole large enterprise becomes very large, very abstract, or both, and hardly anyone understands it. Checked by an AI assistant."}
  - {type: source-check, ref: "Fowler, Bounded Context", date: 2026-12-24, note: "Grade C, a recognised author who summarises the book by Evans. Supports: complete unification of the model of a large system is not feasible or not worth its cost. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/239", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: One model has to describe every customer, order and product for all departments, before systems may exchange data.
aliases:
- Enterprise-Wide Canonical Model
mitigated-by:
- '[[Shared Exchange Model]]'
- '[[Published Source Format]]'
---

# One Model for the Whole Enterprise

## Problem

One team designs a model for everything the organisation does. Each connection has to use it.

## Symptoms

- The word "customer" has been discussed for months.
- Most fields are optional, and nobody dares to remove one.
- Projects wait for the model, or quietly work around it.

## Root Causes

- The idea that differences in meaning are mistakes, while they often belong to the work of a department.
- A drawing of everything looks like control.

## Consequences

- A small change needs agreement from people who do not use the data.
- The model is either too large or too vague to help anyone.

## Detection

- Count the fields that are filled in fewer than half of the messages.
- Ask two departments what a central word means.

## Remediation

- Cut the model up by subject, along the borders of meaning: [[Bounded Context]].
- Keep only what is really exchanged: [[Shared Exchange Model]].
- Let the owner of the data describe it: [[Published Source Format]].

## Alternative Patterns

[[Shared Exchange Model]], [[Published Source Format]], [[Adopted Industry Exchange Model]].

## When It May Be Acceptable

A small organisation with one kind of work. A [[Conceptual Data Model]] of the main words is also fine, as long as systems do not have to copy it. So is a [[Business Glossary]]: it puts different meanings side by side, and does not force one of them on every system.
