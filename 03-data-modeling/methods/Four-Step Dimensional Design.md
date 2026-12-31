---
id: DA-MTH-0006
type: method
title: Four-Step Dimensional Design
domain: Data Modeling
layer:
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
  - "Kimball Group, Four-Step Dimensional Design Process, https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/four-4-step-design-process/"
evidence:
  - {type: source-check, ref: "Kimball Group, Four-Step Dimensional Design Process", date: 2026-12-31, note: "Grade C, the firm of the person who developed the method. Supports: the four decisions in this order, and that people from the business take part. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/278", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Design a model for reports in four steps - the process, what one row stands for, the dimensions and the facts.
aliases:
- Kimball Method
- Four-Step Design Process
- Star Schema Design
- Dimensional Modeling Process
produces:
- '[[Dimensional Model]]'
---

# Four-Step Dimensional Design

## Purpose

Make a [[Dimensional Model]] that answers the questions of the business and can grow with new reports.

## Steps

1. **Choose the process** that you want to measure, such as selling or repairing. Choose a process, not a department or a report.
2. **Say what one row stands for**, such as one line of a receipt. Do this before anything else, and choose the most detailed level that you have.
3. **Choose the dimensions**: by what do people want to filter and group? For example date, product and shop.
4. **Choose the facts**: which numbers do you measure at the level of step 2? For example quantity and amount.

Then look at the real data of the source, and check whether it can give what you designed.

## Inputs

The questions people ask, and real data from the source systems.

## Outputs

A [[Dimensional Model]] for one process. Use the same dimensions for the next process, so that you can compare them.

## When to Use

For a model that is mainly for reports and analysis. For a system in which people change data all the time, use [[Entity-Relationship Modeling]].

## Disadvantages

- It does not suit a system in which data changes all the time.
- When the level of one row is chosen wrongly, you have to start again.
