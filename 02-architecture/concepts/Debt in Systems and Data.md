---
id: DA-CON-0049
type: concept
title: Debt in Systems and Data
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
  - "Fowler, Technical Debt, 2019, https://martinfowler.com/bliki/TechnicalDebt.html"
  - "Ahmad and Gustavsson, The Pandora's box of social, process, and people debts in software engineering, 2022, https://doi.org/10.1002/smr.2516"
evidence:
  - {type: source-check, ref: "Fowler 2019, Technical Debt", date: 2026-12-31, note: "Grade C, experience. Supports: the extra work for each new feature is the interest, and cleaning up only pays where more changes will follow. Checked by an AI assistant."}
  - {type: source-check, ref: "Ahmad and Gustavsson 2022, abstract", date: 2026-12-31, note: "Grade B, a review of 17 studies. Supports: debt is also described for people, processes and working together, and most of those studies describe rather than measure. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/291", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
aliases:
- Kinds of Debt
- Digital Debt
- Overdue Maintenance of Systems and Data
definition: Work on systems, data or knowledge that was left undone, and that makes later work harder until somebody does it.
maturity: 1
---

# Debt in Systems and Data

## Definition

Debt in Systems and Data is work on systems, data or knowledge that was left undone, and that makes later work harder until somebody does it.

## Explanation

The comparison is with a loan. You get something sooner, and pay a little extra each time after that:

- **the loan** is the work that was left undone;
- **the interest** is the extra work, each time that you touch it;
- **paying back** is doing the work after all.

| Kind | What was left undone | How you notice it | First question |
|---|---|---|---|
| [[Technical Debt]] | Keeping the technology up to date and easy to change | Every change takes long, or breaks something else | "What would we not dare to change?" |
| [[Software Debt]] | Keeping the program itself tidy and tested | The same faults come back | "Where do the faults come from?" |
| [[Data Debt]] | Keeping data right, unique and described | People repair figures by hand | "Which list do we correct every month?" |
| [[Knowledge Debt]] | Writing down and sharing what people know | Work stops when one person is ill | "Who cannot go on holiday?" |

Software debt is a part of technical debt. The others stand beside it, but they feed each other: when nobody knows why a rule is in the program, nobody dares to clean it up, and the wrong data stays.

**Not all debt is bad.** It is a good choice when you know what it costs, and when you pay it back or throw the thing away. It is a problem when nobody chose it, or when nobody knows it is there.

[[Small Plan to Reduce Debt]] shows how to begin, for a small, a medium and a large organisation.

## Distinctions

- Debt ≠ risk. Something that is unsafe today does not belong on a list for later.
- Debt ≠ a wish. "We would like a nicer screen" is a new feature.

## Examples

- A garage keeps its customers in two programs. Each new address is typed in twice. That is data debt, and the typing is the interest.

## Open Questions

- Other kinds are named as well, such as debt in processes, in teams or in the organisation. They are not worked out here.
- It is a comparison, and it has a limit. Nobody sends a bill, and the interest is hard to measure.
