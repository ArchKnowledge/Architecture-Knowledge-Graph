---
id: DA-PAT-0068
type: pattern
title: Data Quality Monitoring
domain: Data Quality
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
version: 0.2.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "Schelter et al., Automating Large-Scale Data Quality Verification, PVLDB 11(12), 2018, pp. 1781-1794, https://doi.org/10.14778/3229863.3229867"
  - "UK Government, The Government Data Quality Framework: guidance, 2020, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance"
  - "AWS, AWS Glue Data Quality, https://docs.aws.amazon.com/glue/latest/dg/glue-data-quality.html"
  - "Google, Site Reliability Engineering, chapter 6, Monitoring Distributed Systems, https://sre.google/sre-book/monitoring-distributed-systems/"
evidence:
  - {type: source-check, ref: "Schelter et al. 2018, sections 3.2 to 3.4", date: 2026-12-24, note: "Grade B. Supports: keep the measurements of each run, follow them over time, and look for values that differ from what is usual. Checked by an AI assistant."}
  - {type: source-check, ref: "UK Government 2020, guidance", date: 2026-12-24, note: "Grade B. Supports: write down the results of each check, so that you can compare later, and automate the checks. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, Glue Data Quality", date: 2026-12-24, note: "Grade A for AWS Glue, grade C in general. Supports: data can be checked while it moves and while it is stored, and unusual values can be found automatically. Checked by an AI assistant."}
  - {type: source-check, ref: "Google, Site Reliability Engineering, chapter 6", date: 2026-12-30, note: "Grade B, about systems and not about data. Supports: every alarm must ask for action, or people stop reading them. Checked by an AI assistant."}
  - {type: source-check, ref: "The Government Data Quality Framework: guidance, on reporting", date: 2026-12-30, note: "Grade B. Supports: tell the users about the quality of the data, so that they can use it in the right way. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/221", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Let data through, measure its quality regularly, and warn somebody when it differs from normal.
realizes:
- '[[Data Quality]]'
aliases:
- Data Observability
- Data Quality Dashboard
- Anomaly Detection on Data
---

# Data Quality Monitoring

## Problem

Nobody knows whether the data gets better or worse, and strange values are found by chance.

## Context

Much data with small mistakes, or mistakes that no fixed rule describes.

## Forces

- Seeing everything vs. too many warnings.

## Solution

Measure the same things after every load: how much is empty, how many rows there are, how old the data is. Keep the results. Show them to the users too, next to the data. Warn when a value differs clearly from normal. Give each warning to one person, and use it to find the cause at the source.

## Architecture

```text
Data → measure → history of measurements → different from normal? → message to the owner → cause at the source
```

## Advantages

- Nothing stops, so the work goes on.
- Finds problems that nobody made a rule for.

## Disadvantages

- The wrong data has already been used when the warning comes.

## Risks

- So many warnings that nobody reads them. Start with a few, and delete warnings that nobody acts on.
- Slowly growing mistakes start to look normal.

## When to Use

- Beside every other check, and by itself when a mistake does little harm.

## When Not to Use

- As the only check on data that is used to pay people or to decide about them.

## Alternatives

A yearly inspection by hand. That finds other things, but late.

## Examples

- The share of customers without an e-mail address goes from 4% to 19% in one night. A new form turned out to be the cause.

## Related Decisions

- [[Select Where Data Quality Is Checked]]
