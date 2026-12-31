---
id: DA-MTH-0012
type: method
title: Finding Critical Data Elements
domain: Data Governance
layer:
- business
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
  - "UK Government, The Government Data Quality Framework: guidance, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance"
  - "European Central Bank, Guide on effective risk data aggregation and risk reporting, 2024, https://www.bankingsupervision.europa.eu/ecb/pub/pdf/ssm.supervisory_guides240503_riskreporting.en.pdf"
evidence:
  - {type: source-check, ref: "UK Government, guidance, identify your critical data", date: 2026-12-31, note: "Grade B. Supports: not all data is critical, critical data is what success and important decisions depend on, ask what happens when its quality is low, and pick out the fields with the most impact. Checked by an AI assistant."}
  - {type: source-check, ref: "ECB 2024, section 3.2 and footnote 19", date: 2026-12-31, note: "Grade A for what this supervisor expects of large banks. Supports: critical data elements are the ones used to calculate key risk indicators, with a direct or significant impact on them, and the institution must name them. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/294", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: The questions to detect, recognise, register and manage critical data elements, working back from an important use to the fields behind it.
aliases:
- Questions About Critical Data
- Critical Data Element Identification
related-to:
- '[[Critical Data Element]]'
supports:
- '[[Data Quality]]'
---

# Finding Critical Data Elements

## Purpose

Find the few pieces of data that really must be right, in one or two meetings. Do not start with a list of all fields: start with what may not go wrong.

## Steps

### 1. Detect: where can wrong data do harm?

Ask people who decide, pay, report or help customers:

1. Which decision, report or payment may really not go wrong?
2. What did it cost the last time that a figure was wrong?
3. Which figures do a supervisor, a court, the board or the public hold us to?
4. For what would we have to stop the work, if the data was not there tomorrow?
5. Which figure do you check again yourself, because you do not trust it?

Take **one** answer, and work back: from which fields is it made, and where do they come from?

Systems can give hints as well: a field that is used in many reports, that is in a legal report, or that often causes faults. A hint is not proof. A program or an AI assistant may propose, and a person decides.

### 2. Recognise: is this one really critical?

Ask for each field:

1. For which use is it needed?
2. What happens when it is wrong? And when it is missing, or a day late?
3. Would somebody notice in time? How?
4. Is there another field that could be used instead?
5. Is it calculated? Then ask the same about what it is made of.

[[Select Level of Care for a Data Element]] leads from these answers to an advice. If more than about one in ten fields passes, the questions were answered too mildly.

### 3. Register: what must we know about it?

1. What does it mean, in one sentence that everybody understands?
2. Who decides what is right, and who solves a fault?
3. In which systems is it stored, and which one leads?
4. How does it get from there to its use? Where does somebody change it by hand?
5. When is it good enough? For example: filled in for 99 of 100 customers, and not older than a day.

Write the answers in the [[Critical Data Element Register]].

### 4. Manage: does it stay right?

1. Which check runs, how often, and who sees the result?
2. What do we do when a check fails: warn, or stop the use?
3. How soon must a fault be solved?
4. Who hears it before the field changes?
5. When do we look again whether it is still critical?

## Inputs

One important use, somebody who answers for it, somebody who knows the systems, and the known faults.

## Outputs

A list of at most ten elements for each use, each with a reason, an owner, a limit and one check.

## When to Use

- With a new report, law or system, after a serious fault, and when nobody knows where to begin with data quality.

The numbers of ten elements and one in ten fields are our own rule of thumb.
