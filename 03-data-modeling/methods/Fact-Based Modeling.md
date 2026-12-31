---
id: DA-MTH-0003
type: method
title: Fact-Based Modeling
domain: Data Modeling
layer:
- conceptual
- information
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
  - "Halpin, Augmenting UML with Fact-orientation, 2001, https://www.xml.coverpages.org/halpin-HICSS.pdf"
evidence:
  - {type: source-check, ref: "Halpin 2001, abstract and sections 1 to 3", date: 2026-12-31, note: "Grade C, written by a developer of this method. Supports: facts in sentences with examples let people from the business check a model, facts are used in place of attributes, and drawings without attributes often take more space. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/278", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Write the facts and rules of the business as short sentences with examples, let people check those, and derive the model from them.
aliases:
- Object-Role Modeling
- ORM Fact Modeling
- FCO-IM
- NIAM
- Fact-Oriented Modeling
produces:
- '[[Information Model]]'
---

# Fact-Based Modeling

## Purpose

Let people check a data model who cannot read diagrams, such as lawyers or nurses. They check sentences and examples instead.

## Steps

1. Collect real examples: a form, a report, a list.
2. Say what they mean in short sentences: "Patient 12 has an appointment with doctor Smit on 3 May."
3. Find the pattern in the sentences: "Patient has an appointment with Doctor on Date."
4. Write each rule as a sentence too, and give an example that is allowed and one that is not.
5. Let people from the business say of each sentence: true or not true?
6. Derive the tables or classes from the approved sentences.

## Inputs

Real examples, and people who may decide which rule is right.

## Outputs

Checked sentences and rules, and an [[Information Model]] that follows from them.

## When to Use

- Many rules, and a mistake is costly, as with laws, benefits or insurance.
- The people who know the rules do not read technical drawings.

For a simple system, [[Entity-Relationship Modeling]] is enough. You can also borrow only steps 2 and 5, and use them beside another method.

The name Object-Role Modeling is often shortened to ORM. Developers use the same letters for something else: a library that connects program code to tables.

## Disadvantages

- It costs more time than an ER diagram, and the drawings often need more space.
- Few people know the method, so somebody has to learn it.
