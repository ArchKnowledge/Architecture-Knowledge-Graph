---
id: DA-CON-0044
type: concept
title: Bounded Context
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
version: 0.1.1
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Fowler, Bounded Context, 2014, https://martinfowler.com/bliki/BoundedContext.html"
evidence:
  - {type: source-check, ref: "Fowler, Bounded Context", date: 2026-12-24, note: "Grade C, a recognised author who summarises the book by Evans. Supports: a large area is divided into parts that each have one consistent model; the same word can mean something slightly different in another part, and a mapping connects them; differences in language usually draw the border. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/254", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
aliases:
- Model Boundary
definition: A part of an organisation or system in which each word has one meaning and one model is used without contradictions.
maturity: 1
related-to:
- '[[Business Concept]]'
---

# Bounded Context

## Definition

A Bounded Context is a part of an organisation or system in which each word has one meaning and one model is used without contradictions.

## Explanation

For sales, a customer is anyone who might buy something. For the finance department, a customer is someone with an unpaid invoice. Both are right, each for their own work. A model that tries to serve both gets vague, or full of exceptions.

So do not ask for one meaning everywhere. Ask where the border is within which one meaning holds, and write down how the words on both sides of it relate. The border often follows the departments, because people who work together talk alike.

## Distinctions

- A bounded context ≠ an application. One context can have several applications, and an old application can cover several contexts.
- Different meanings ≠ poor quality. See [[Implicit Semantics]] for differences that nobody has written down. Those are a problem.

## Examples

- At an energy company, "meter" meant the device to one department, and the connection of a customer to another.

## Related Decisions

- [[Select Canonical Model or Direct Mappings]]
- [[Select One Application or Separate Services]]
