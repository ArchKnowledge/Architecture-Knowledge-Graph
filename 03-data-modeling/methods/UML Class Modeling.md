---
id: DA-MTH-0004
type: method
title: UML Class Modeling
domain: Data Modeling
layer:
- information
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
  - "OMG, Unified Modeling Language 2.5.1, 2017, https://www.omg.org/spec/UML/2.5.1/About-UML"
  - "Bavota et al., Identifying the Weaknesses of UML Class Diagrams during Data Model Comprehension, 2011, https://people.lu.usi.ch/bavotg/papers/models2011.pdf"
  - "Halpin, Augmenting UML with Fact-orientation, 2001, https://www.xml.coverpages.org/halpin-HICSS.pdf"
evidence:
  - {type: source-check, ref: "OMG, about UML 2.5.1", date: 2026-12-31, note: "Grade A for the standard itself; only the page about the specification was read. Supports: a graphical language to specify and document parts of software systems. Checked by an AI assistant."}
  - {type: source-check, ref: "Bavota et al. 2011, abstract and results", date: 2026-12-31, note: "Grade B, scientific research with 156 students. Supports in part: people understood UML class diagrams generally better than ER diagrams, except for a few parts. One of its own tests, and earlier experiments that it names, found no significant difference. Checked by an AI assistant."}
  - {type: source-check, ref: "Halpin 2001, abstract and sections 1 to 3", date: 2026-12-31, note: "Grade C, written by a developer of this method. Supports: facts in sentences with examples let people from the business check a model, facts are used in place of attributes, and drawings without attributes often take more space. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/278", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Draw things, their attributes and how they relate as classes, in the same language as the drawings of the software.
aliases:
- UML Class Diagram
- Class Diagram
- Class Model
produces:
- '[[Information Model]]'
---

# UML Class Modeling

## Purpose

Describe data in the same drawing language as the software around it.

## Steps

1. Draw a class for each thing, with a sentence that says what it means.
2. Add attributes. Leave out the behaviour: that belongs to the software, not to the data.
3. Draw the relations, with how many on both sides.
4. Say how you recognise the same one again. UML does not ask for this, so it is easily forgotten.
5. Test the drawing with real records.

## Inputs

People who know the work, and the drawings of the software, if there are any.

## Outputs

An [[Information Model]], or a [[Logical Data Model]] when it follows the form of the storage.

## When to Use

- The team already draws its software in UML.
- You need general and special kinds of the same thing, such as a person and a company that are both customers.

Compared with [[Entity-Relationship Modeling]] there is no clear winner. Experiments with students point in different directions. Choose what your readers know.

## Disadvantages

- How to recognise the same one again is easily forgotten, because UML does not ask for it.
- The drawing often follows the program code, and not the words of the business.
