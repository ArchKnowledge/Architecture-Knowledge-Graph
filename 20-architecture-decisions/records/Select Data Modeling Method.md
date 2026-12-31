---
id: DA-ADR-0046
type: decision
title: Select Data Modeling Method
domain: Data Modeling
layer:
- conceptual
- information
- logical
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
  - "Bavota et al., Identifying the Weaknesses of UML Class Diagrams during Data Model Comprehension, 2011, https://people.lu.usi.ch/bavotg/papers/models2011.pdf"
evidence:
  - {type: source-check, ref: "Bavota et al. 2011, abstract and results", date: 2026-12-31, note: "Grade B, scientific research with 156 students. Supports in part: people understood UML class diagrams generally better than ER diagrams, except for a few parts. One of its own tests, and earlier experiments that it names, found no significant difference. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/278", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked. The default and the order of the questions were named as our own advice."}
summary: Reusable decision record for choosing how to make a data model - with an ER diagram, facts in sentences, UML, a workshop about events, or a method made for reports or for one kind of database.
aliases:
- ER Diagram or UML
- Which Data Modelling Method
- Difference Between a Modelling Method and a Paradigm
decision_status: proposed
decided-by:
- '[[Data Architect]]'
supported-by:
- '[[Data Modeling Method Decision Tree]]'
depends-on:
- '[[Meaning Before Representation]]'
decides:
- '[[Conceptual Data Model]]'
---

# Select Data Modeling Method

## Context

You are going to make a data model, and there are many methods with their own drawings and supporters. Decision archetype.

A **method** is how you find out and draw what the data is. A **paradigm** is the form in which you store it: tables, documents or a graph. Choose the method first; the form is a separate choice, see [[Select Data Modeling Paradigm]].

## Problem

Which method finds the mistakes that matter, with the people and the time you have?

## Options

1. [[Entity-Relationship Modeling]]
2. [[Fact-Based Modeling]]
3. [[UML Class Modeling]]
4. [[Event Storming]]
5. [[Four-Step Dimensional Design]]
6. [[Query-First Modeling]]
7. [[Normalisation of Existing Data]]
8. [[Ontology Modeling with Questions]]

## Evaluation Criteria

What the model is for; which people have to check it; how many rules there are; what exists already; what your readers know.

## Trade-offs

| Method | Strong in | Price |
|---|---|---|
| Entity-relationship | Many people can read it; close to tables | Shows few rules |
| Fact-based | People from the business check sentences | More time, fewer people know it |
| UML classes | Fits drawings of the software | Easily forgets how to recognise the same one again |
| Event storming | Finds out how the work really goes | No data model yet |
| Four-step dimensional | Reports | Not for work in which data changes all the time |
| Query-first | Databases that need planned searches | New searches are hard to add |
| Normalisation | Putting existing lists in order | Finds only what is there |
| Ontology with questions | Meaning that computers use | More than most systems need |

Methods can be combined. Event storming and normalisation nearly always need another method beside them.

## Decision

Pending — per context. **Without a clear reason for another method, use an ER diagram.** It is no better in every respect, but it asks the questions that matter, and most people learn to read it quickly. This advice is our own.

## Consequences

The method decides which mistakes you find early. It does not decide where the data is stored. Changing the method later costs little, as long as the meaning is described in words.

## Assumptions

- People from the business have time to check the model.

## Constraints

- The skills of the team, and drawing tools that are there already.

## Related Architecture

- [[Small Start with a Data Model]]: the first steps in a new project, with any of these methods.
- [[Select Data Modeling Paradigm]]: the form in which the data is stored.
- [[Select Semantic Modeling Formalism]]: how formal the meaning is.
