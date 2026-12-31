---
id: DA-MTH-0009
type: method
title: Ontology Modeling with Questions
domain: Data Modeling
layer:
- semantic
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
  - "Noy and McGuinness, Ontology Development 101, 2001, https://protege.stanford.edu/publications/ontology_development/ontology101-noy-mcguinness.html"
evidence:
  - {type: source-check, ref: "Noy and McGuinness 2001, sections 2 and 3", date: 2026-12-31, note: "Grade B, a guide of a university that is often cited. Supports: questions decide the scope and are the test later, there is no single right model, and you work in rounds. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/278", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: List the questions that a model of meaning must answer, and add only the terms and relations that those questions need.
aliases:
- Competency Questions
- Ontology Development
- Ontology Engineering
produces:
- '[[Semantic Model]]'
---

# Ontology Modeling with Questions

## Purpose

Describe what terms mean so precisely that computers can work with it, without describing the whole world.

## Steps

1. Write ten to twenty questions that the model must be able to answer.
2. Look for terms that others published already, and use those where the meaning is the same.
3. List the terms that the questions need.
4. Order them: what is a special kind of what?
5. Add relations and rules, and a few real examples.
6. Try to answer the questions. Add only what is missing, and repeat.

## Inputs

The questions, published terms, and people who know the field.

## Outputs

A [[Semantic Model]], in a form that you choose with [[Select Semantic Modeling Formalism]].

## When to Use

- Several organisations must mean exactly the same.
- A computer must derive new facts from the meaning.

For most systems this is more than you need. A list of terms with one sentence each, beside an ER diagram, is enough there.

## Disadvantages

- It is more than most systems need.
- It needs somebody with knowledge of formal meaning.
