---
id: DA-TPL-0005
type: template
title: Critical Data Element Register
domain: Data Governance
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
  - "European Central Bank, Guide on effective risk data aggregation and risk reporting, 2024, https://www.bankingsupervision.europa.eu/ecb/pub/pdf/ssm.supervisory_guides240503_riskreporting.en.pdf"
evidence:
  - {type: source-check, ref: "ECB 2024, sections 3.3 to 3.5", date: 2026-12-31, note: "Grade A for what this supervisor expects of large banks. Supports: owners for critical data elements from beginning to end, uniform definitions, the origin of data down to the field, checks from the first system to the report, tolerances, and control over work by hand. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/294", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: What to write down about each critical data element - why it is critical, who owns it, where it is, when it is good enough and which check guards it.
aliases:
- CDE Register
- Fields for a Critical Data Element
- Critical Data List
schema_ref: none
supports:
- '[[Critical Data Element Reference Architecture]]'
---

# Critical Data Element Register

## Purpose

Keep everything that is needed to guard a critical data element in one place.

## Template

| Field | What to fill in | Example |
|---|---|---|
| Name | One name for the whole organisation | Bank account number for refunds |
| Meaning | One sentence | The account to which we pay money back to a customer |
| Critical for | The use, and who answers for it | Refunds; head of finance |
| Harm when wrong | What happens, and how soon | Money goes to the wrong person, on the same day |
| Owner | One [[Data Owner]] | Head of customer service |
| Places | Every system, with the leading one first | Customer system (leads); payment program |
| Origin | How it gets to its use, and where people change it by hand | Web form → customer system → payment program, each night |
| Made from | For a calculated element: the elements behind it | Not calculated |
| Good enough when | A limit that you can measure | Passes the check on the number, and was confirmed by the customer |
| Check | What, where and how often | At entry, and again before each payment |
| When it fails | Warn or stop, who acts, and how soon | Stop the refund; customer service calls within two days |
| Confidential | The class of [[Security Classification Control]] | Personal data |
| Since, and look again on | Two dates, with the name of who decided | 1 March; next year on 1 March |

## Usage Guidance

- Begin with the first six fields. A line without an owner or without a use is not finished.
- Never put real values in the register, such as the account number of a customer.
- With a catalogue, add these fields there. Do not keep a second list next to it.
- Remove an element when its use stops.
