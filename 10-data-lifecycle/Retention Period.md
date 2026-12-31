---
id: DA-CON-0041
type: concept
title: Retention Period
domain: Data Lifecycle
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
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Regulation (EU) 2016/679 (GDPR), Official Journal of the European Union, https://eur-lex.europa.eu/eli/reg/2016/679/oj"
  - "The National Archives (UK), Disposing of records, https://www.nationalarchives.gov.uk/information-management/manage-information/policy-process/disposal/"
evidence:
  - {type: source-check, ref: "GDPR, article 5(1)(e) and article 17", date: 2026-12-24, note: "Grade A for personal data in the European Union. Supports: keep data that points to a person no longer than its purpose needs, with exceptions such as archives in the public interest and research. Read in the text of the EU Publications Office (CELEX 32016R0679). Checked by an AI assistant."}
  - {type: source-check, ref: "The National Archives, Disposing of records", date: 2026-12-24, note: "Grade B. Supports: define how long records are needed, dispose of them after that, and be able to explain why they are gone; keep only for business, legal or historical reasons. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
aliases:
- Retention Time
- Storage Period
definition: The time for which a kind of data is kept, with the moment at which it starts, the reason for it, and what happens at the end.
maturity: 1
related-to:
- '[[Data Lifecycle]]'
---

# Retention Period

## Definition

A Retention Period is the time for which a kind of data is kept, with the moment at which it starts, the reason for it, and what happens at the end.

## Explanation

"Seven years" is not enough. A usable period has four parts:

| Part | Example |
|---|---|
| Which data | invoices |
| Starts when | the end of the financial year |
| How long, and why | the period in the tax law of the country |
| At the end | delete, or keep totals only |

There are two kinds of limits, and data can have both. A **minimum** says how long you must keep it, for example because of a tax law. A **maximum** says how long you may keep it. For personal data the maximum follows from the purpose; see [[GDPR]].

Periods differ per country and per kind of data. This knowledge base does not list them; ask a lawyer or the [[Privacy Specialist]].

## Distinctions

- Archive ≠ backup. A backup helps you to repair a system after an accident. An archive keeps data that you may need for its content.
- Kept ≠ in use. Data that must be kept for the tax office does not have to stay in the screen of every employee.

## Examples

- Applications of people who were not hired: start at the rejection, keep for a short time that the applicant knows, then delete.

## Open Questions

- What if the minimum of one law is longer than the maximum of another? The [[Data Owner]] decides with the [[Privacy Specialist]]; it is not solved in the design.
