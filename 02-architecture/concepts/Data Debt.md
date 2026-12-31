---
id: DA-CON-0051
type: concept
title: Data Debt
domain: Architecture
layer:
- logical
- technical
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
  - "Foidl, Felderer and Biffl, Technical Debt in Data-Intensive Software Systems, 2019, https://arxiv.org/abs/1905.13455"
evidence:
  - {type: source-check, ref: "Foidl et al. 2019, abstract", date: 2026-12-31, note: "Grade C, a position paper. Supports: debt can arise in three parts, the software, the storage of data and the data itself. It does not use the term data debt. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/291", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
aliases:
- Data Quality Debt
- Information Debt
definition: Data that was not kept right, unique or described, so that everybody who uses it has to repair or check it again.
maturity: 1
specializes:
- '[[Debt in Systems and Data]]'
related-to:
- '[[Data Quality]]'
---

# Data Debt

## Definition

Data Debt is data that was not kept right, unique or described, so that everybody who uses it has to repair or check it again.

## Explanation

The interest is paid by the users of the data, and mostly not by those who caused it. So it often stays unseen: the repairs are done in a spreadsheet, every month again; see [[Repair in Every Report]].

| Form | Example | What helps |
|---|---|---|
| Wrong or missing values | Addresses without a postcode | [[Select Where Data Quality Is Checked]] |
| The same thing twice | One customer in three systems | [[Select Record Matching Approach]] and [[Select Master Data Hub Style]] |
| Meaning not written down | Nobody knows what status 7 is | [[Business Glossary]] |
| Nobody decides | Two departments each keep their own version | [[Data Has an Accountable Owner]] |
| Kept too long | Files of customers who left years ago | [[Select Retention and Archiving Approach]] |
| History not kept | The old price is overwritten | [[Select Historical Data Strategy]] |

**Stop the cause first.** Cleaning data without changing the way it comes in, is work that returns next year. See [[Quality Is Managed at the Source]].

History that was not kept is the one form that you cannot pay back.

## Distinctions

- Data debt ≠ technical debt. A new system does not solve it. When you move, the wrong data moves along; see [[Migration Without Data Profiling]].
- Data debt ≠ personal data kept too long. That is debt too, but it can also break the law. Solve it first.

## Examples

- Every quarter, somebody in finance spends two days on matching customer names from two systems.

## Open Questions

- We found no fixed definition of data debt. This one is our own. The source shows that debt can sit in the data itself, but does not use the term.
