---
id: DA-CON-0053
type: concept
title: Critical Data Element
domain: Data Governance
layer:
- business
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
  - "European Central Bank, Guide on effective risk data aggregation and risk reporting, 2024, https://www.bankingsupervision.europa.eu/ecb/pub/pdf/ssm.supervisory_guides240503_riskreporting.en.pdf"
  - "UK Government, The Government Data Quality Framework: guidance, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance"
  - "Microsoft, Critical data elements in Unified Catalog, https://learn.microsoft.com/en-us/purview/unified-catalog-critical-data-elements"
evidence:
  - {type: source-check, ref: "ECB 2024, section 3.2 and footnote 19", date: 2026-12-31, note: "Grade A for what this supervisor expects of large banks. Supports: critical data elements are the ones used to calculate key risk indicators, with a direct or significant impact on them, and the institution must name them. Checked by an AI assistant."}
  - {type: source-check, ref: "UK Government, guidance, identify your critical data", date: 2026-12-31, note: "Grade B. Supports: not all data is critical, critical data is what success and important decisions depend on, ask what happens when its quality is low, and pick out the fields with the most impact. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Critical data elements", date: 2026-12-31, note: "Grade C, a supplier about its own product, which it is ending. Supports: one critical data element stands for columns with different names in several tables, and guarding the quality of all data alike is impractical and costly. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/294", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
aliases:
- CDE
- Critical Data
- Key Data Element
definition: A piece of data on which an important decision, a duty or the work itself depends, and which does serious harm there when it is wrong, missing or late.
maturity: 1
related-to:
- '[[Data Quality]]'
---

# Critical Data Element

## Definition

A Critical Data Element is a piece of data on which an important decision, a duty or the work itself depends, and which does serious harm there when it is wrong, missing or late.

## Explanation

An organisation has thousands of fields, and nobody can guard them all equally well. So pick out the few that really matter, and give those more care.

Two things have to be true together:

1. **It is used for something important**: a payment, a legal report, the safety of people, or a decision of the board.
2. **A fault does serious harm**, and is not noticed by itself in time.

The same field can be critical for one use and not for another. A date of birth decides about the dose of a medicine for a child, but hardly matters for a newsletter. So always write down **for which use** it is critical.

## Distinctions

- Element ≠ column. "Date of birth" is one element. It can be a column in six systems, with six names.
- Critical ≠ confidential. The opening hours of an emergency post are public and critical. A private note can be confidential and hardly used. Confidential data has its own rules; see [[Security Classification Control]].
- Critical ≠ [[Master Data]]. Much master data is critical, but not every field of it. A measured value that is no master data can be critical too.
- Critical ≠ of bad quality. A critical element can be perfectly fine. It gets care so that it stays like that.

Supervisors can use a narrower meaning. For large banks in the euro area, the European Central Bank means the data from which the most important risk figures are calculated.

## Examples

- For an energy company: the bank account number for refunds, the meter reading for bills, and the address for a gas leak.
- Usually not critical: a fax number.
