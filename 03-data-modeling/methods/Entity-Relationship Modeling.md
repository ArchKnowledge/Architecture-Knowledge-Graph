---
id: DA-MTH-0002
type: method
title: Entity-Relationship Modeling
domain: Data Modeling
layer:
- conceptual
- logical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-31
updated: 2026-12-31
sources:
  - "Chen, The Entity-Relationship Model: Toward a Unified View of Data, ACM Transactions on Database Systems, 1976, https://www.comp.nus.edu.sg/~lingtw/papers/tods76.chen.pdf"
  - "Bavota et al., Identifying the Weaknesses of UML Class Diagrams during Data Model Comprehension, 2011, https://people.lu.usi.ch/bavotg/papers/models2011.pdf"
evidence:
  - {type: source-check, ref: "Chen 1976, abstract and section 3.2", date: 2026-12-31, note: "Grade B, the paper that introduced the method. Supports: a drawing technique for database design, the four steps, and that it can be the basis for several forms of data. The steps for a first version and the signs to stop are our own. Checked by an AI assistant."}
  - {type: source-check, ref: "Bavota et al. 2011, abstract and results", date: 2026-12-31, note: "Grade B, scientific research with 156 students. Supports in part: people understood UML class diagrams generally better than ER diagrams, except for a few parts. One of its own tests, and earlier experiments that it names, found no significant difference. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/278", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Draw which things there are, how they relate and what you want to know about them, before you choose how to store the data.
aliases:
- ER Model
- ER Diagram
- ERD
- Entity Relationship Modelling
- Crow's Foot Diagram
produces:
- '[[Conceptual Data Model]]'
- '[[Logical Data Model]]'
---

# Entity-Relationship Modeling

## Purpose

Agree on which things there are and how they relate, in a drawing that people from the business can follow.

**It is a way to think and draw, not a form of storage.** You can turn the same drawing into tables, documents or a graph. That form is the paradigm; see [[Select Data Modeling Paradigm]]. The two are easily confused, because an ER diagram leads almost directly to the tables of a [[Normalised Model]].

## Steps

1. Name the things, such as customer and order. Write one sentence for each: what is it, and what is it not?
2. Draw how they relate, and read each line aloud: "a customer places orders".
3. Ask for each line: how many on both sides, and can it be none?
4. Add what you want to know about each thing, and how you recognise the same one again; see [[Identifier]].
5. Test the drawing with real records and with questions that people ask.

## Inputs

People who know the work, a few real records, and the questions that the data must answer.

## Outputs

A drawing with one sentence for each thing. Without fields and keys it is a [[Conceptual Data Model]]; with them, and turned into tables, it becomes a [[Logical Data Model]].

## When to Use

For most systems in which people change data all the time. It is a good default, because many people can read it.

Choose something else when:

- the model is mainly for reports → [[Four-Step Dimensional Design]];
- many rules have to be checked by people from the business → [[Fact-Based Modeling]];
- nobody can say yet how the work goes → start with [[Event Storming]].

## Disadvantages

- It shows few rules. Write the others beside the drawing.
- It does not show what happens in the work, or in which order.
