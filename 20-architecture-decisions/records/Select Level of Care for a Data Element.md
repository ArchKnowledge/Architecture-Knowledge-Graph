---
id: DA-ADR-0049
type: decision
title: Select Level of Care for a Data Element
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
summary: Reusable decision record for finding out whether a piece of data is critical, and how much care it needs - full care, a check where it is used, or the basic rules for all data.
aliases:
- Is This Data Element Critical
- Critical Data Element Test
decision_status: proposed
decided-by:
- '[[Data Owner]]'
supported-by:
- '[[Level of Care for a Data Element Decision Tree]]'
depends-on:
- '[[Data Has an Accountable Owner]]'
decides:
- '[[Critical Data Element]]'
---

# Select Level of Care for a Data Element

## Context

An organisation cannot guard all its data equally well. For a field that somebody calls important, it must be decided how much care it gets. Decision archetype, used for one data element and one use at a time.

## Problem

Is this piece of data critical, and what do we do for it?

## Options

1. [[Full Care for Critical Data]]
2. [[Check Where the Data Is Used]]
3. [[Basic Rules for All Data]]

## Evaluation Criteria

Faults found before they do harm; being able to show how a figure came about; little work; quick to arrange; also protects other uses.

## Trade-offs

Full care finds the most faults and asks the most work, for as long as the data is used. A check at the end is quick, and protects only that use. The basic rules cost almost nothing, and leave most faults where they are.

## Decision

Pending — per element and per use. **Ask what happens when it is wrong, and whether somebody would notice in time.** "It is important" is not enough as a reason.

A mark as critical is worth something only with an owner and a check. Without those, it changes nothing.

## Consequences

- An element with full care goes into the [[Critical Data Element Register]], with the use, the harm and a date to look again.
- The other elements are not forgotten: the basic rules hold for them.
- When the use changes, the question is asked again.

## Assumptions

- The use is known, and somebody answers for it.
- The person who answers knows what goes wrong in practice, and not only on paper.

## Constraints

- A law or supervisor can demand full care for certain data, whatever these questions say. The European Central Bank expects large banks to name the elements behind their most important risk figures.

## Related Architecture

- [[Critical Data Element Reference Architecture]]: how detecting, recognising, registering and managing fit together.
- [[Finding Critical Data Elements]]: the questions for a meeting.
- [[Select Where Data Quality Is Checked]]: where the checks are placed.

## Open Questions

- When is harm serious? That differs for each organisation. Agree beforehand on an amount of money, a number of people or a duty that may not be broken.
- We found no study that measures how many elements an organisation can guard well.
