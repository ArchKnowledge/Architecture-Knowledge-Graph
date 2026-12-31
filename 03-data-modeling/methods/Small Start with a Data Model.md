---
id: DA-MTH-0010
type: method
title: Small Start with a Data Model
domain: Data Modeling
layer:
- conceptual
- logical
- physical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-31
updated: 2026-12-31
sources:
  - "Sadalage and Fowler, Evolutionary Database Design, 2016, https://martinfowler.com/articles/evodb.html"
evidence:
  - {type: source-check, ref: "Sadalage and Fowler, Evolutionary Database Design", date: 2026-12-31, note: "Grade C, practitioners. Supports: the design of a database can grow in small steps, if every change is kept and checked together with the software. The questions, the numbers and the order are our own advice. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/278", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Start a new project with one page about what the data means, make the database schema for one small part right after it, and let both grow together.
aliases:
- How to Start a Data Model
- Where to Start with Data Modelling in a New Project
- Start with the Database Schema or Not
- First Steps of Data Modeling
realizes:
- '[[Meaning Before Representation]]'
produces:
- '[[Conceptual Data Model]]'
- '[[Physical Data Model]]'
---

# Small Start with a Data Model

## Purpose

Give a new project a good basis for its data, without a long design phase.

**Do not start with the database schema, but do not wait long with it either.** A schema hides choices that are hard to repair later: what one record stands for, and which history you need. See [[Physical-Model-First Design]].

## Steps

1. **Choose one small, real part** of the work, not the whole project.
2. **Answer these questions** for the five to ten most important things in it:

| Question | Example |
|---|---|
| What is it, in one sentence? | "A customer is somebody with a running contract" |
| What does one record stand for? | One person, or one contract? |
| How do you recognise the same one again? | A number that never changes; see [[Select Identifier Strategy]] |
| How do they relate? | One customer, several contracts |
| Must you know later what was true earlier? | "Which address did we have in March?"; see [[Select Historical Data Strategy]] |
| Who decides about it? | The head of sales |
| Is it about people? | Then ask which rules hold; see [[Data Protection by Design]] |

3. **Draw it**, mostly as an ER diagram. [[Select Data Modeling Method]] tells when to draw in another way.
4. **Choose the form**, with [[Select Data Modeling Paradigm]], and make the schema for this part.
5. **Test it** with real records and with the five questions that people will ask most.
6. **Let both grow.** Change the page and the schema in the same step, and do the next part in the same way.

Two cheap habits, also when nobody asks for history: record when each record was made and last changed, and copy values that must stay as they were, such as the price at the moment of an order.

## Inputs

People who know the work, a few real records, and the questions that people will ask. If data exists already, look at the real records first, and do not copy its old structure without thinking.

## Outputs

One page with meaning, a drawing, and a schema for one part that works.

## When to Use

At the start of a new project, and for each new part of it. When many teams share the data, or when rules demand it, the longer way is worth it; see [[Layered Model Derivation]].

You can start with the schema when it is a trial version that you will throw away, or technical data that nobody else uses.
