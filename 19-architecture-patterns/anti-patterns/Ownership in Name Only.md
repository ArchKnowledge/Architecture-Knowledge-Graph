---
id: DA-APT-0008
type: anti-pattern
title: Ownership in Name Only
domain: Data Governance
layer:
- business
- information
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-23
updated: 2026-12-31
sources:
  - "Bode et al., Towards Avoiding the Data Mess: Industry Insights from Data Mesh Implementations, 2024 version, https://arxiv.org/abs/2302.01713"
evidence:
  - {type: source-check, ref: "Bode et al. 2024, section 4", date: 2026-12-23, note: "Grade B, 15 interviews. Supports: teams use new terms without real change, see data products as extra work, and lack people and money. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/239", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Teams are declared owners of their data, but get no time, people or authority for it, so nothing changes except the words.
mitigated-by:
- '[[Data Has an Accountable Owner]]'
- '[[Federated Data Ownership]]'
---

# Ownership in Name Only

## Problem

An organisation announces that teams now own their data. The work, budgets and goals stay as they were.

## Symptoms

- Owners do not know that they are owners, or what they may decide.
- Data work is what remains when everything else is done.
- New words, such as "data product", for the same tables as before.

## Root Causes

- The model was copied from others without asking which problem it solves.
- Responsibility was moved, but people and money were not.

## Consequences

- Quality gets worse, because the central team has stopped and nobody has taken over.
- People lose faith in the idea.

## Detection

Ask three owners what they decided last month, and how much time they have for it.

## Remediation

Start with one or two teams that want it. Give them named people and time. Put the data work in the goals of the owner, so that other work does not always win. Show a result that others can use, and only then go on. Agree what an owner may decide: [[Decision Rights Model]].

## Alternative Patterns

[[Central Data Team]] until the teams have people. [[Federated Data Ownership]] once they do.

## When It May Be Acceptable

For a few weeks at the start, while people are being found and the date is agreed.
