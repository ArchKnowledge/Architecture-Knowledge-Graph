---
id: DA-CON-0018
type: concept
title: Data Governance
domain: Data Governance
layer:
- business
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
maturity: 3
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.1
created: 2026-09-29
updated: 2026-12-31
sources:
  - "CNSSI 4009 (2022), definition of data governance, as quoted in the NIST CSRC Glossary, https://csrc.nist.gov/glossary/term/data_governance"
evidence:
  - {type: source-check, ref: "NIST CSRC Glossary, data governance", date: 2026-12-23, note: "Grade B. Supports in part: formal management of data assets, and authority and decision-making over data. Not covered: shared decision-making and compliance. The original CNSSI 4009 was not opened. No archived copy saved yet. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/252", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
definition: The exercise of authority, control and shared decision-making over the management of data assets — who may decide what about data, on which basis, and how compliance is ensured.
governs:
- '[[Metadata]]'
realized-by:
- '[[Decision Rights Model]]'
constrained-by:
- '[[Governance Is Embedded in Delivery]]'
derived-from:
- '[[DAMA-DMBOK]]'
---

# Data Governance

## Definition

Data Governance is the exercise of authority, control and shared decision-making over the management of data assets: who may decide what about data, on which basis, and how compliance is ensured.

## Explanation

Data governance answers these questions:

- Who can decide? What can they decide? At which [[Architecture Layer|layer]]?
- Based on which standards? What evidence is required?
- Who approves? What is generated after approval?
- How is the decision recorded and how can it be changed?

These questions are answered structurally in [[Decision Rights Model]], [[Governance Roles]], [[Governance Lifecycle]] and the [[Architecture Governance Model]]. Governance is not an [[Architecture Layer]] of its own. It is part of the work on every layer from the start, and not a document that is written at the end ([[Governance Is Embedded in Delivery]]; anti-pattern: [[Governance as Afterthought]]).

## Distinctions

- Governance vs **management**: governance decides and oversees; data management executes.
- Who makes the rules can be arranged in different ways: [[Select Data Governance Model]].
- Data governance vs **architecture governance**: data governance is about data assets; architecture governance is about architecture decisions and artifacts. They share roles and decision rights and are modeled together in [[Architecture Governance Model]].

## Examples

- A data owner approves the definition of "Active Customer"; a steward maintains the related quality rules.
