---
id: DA-CON-0052
type: concept
title: Knowledge Debt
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
  - "Avelino et al., A Novel Approach for Estimating Truck Factors, 2016, https://arxiv.org/abs/1604.06766"
  - "Ahmad and Gustavsson, The Pandora's box of social, process, and people debts in software engineering, 2022, https://doi.org/10.1002/smr.2516"
evidence:
  - {type: source-check, ref: "Avelino et al. 2016, abstract", date: 2026-12-31, note: "Grade B, 133 popular open source projects. Supports: 65 percent of them would be in trouble when one or two people left. It does not use the term knowledge debt. Checked by an AI assistant."}
  - {type: source-check, ref: "Ahmad and Gustavsson 2022, abstract", date: 2026-12-31, note: "Grade B, a review of 17 studies. Supports: debt is also described for people, processes and working together, and most of those studies describe rather than measure. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/291", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
aliases:
- Documentation Debt
- Key Person Dependency
- Bus Factor
- Only One Person Knows How It Works
definition: Knowledge that an organisation needs but that was never shared or written down, so that work stops or goes wrong when one person is away.
maturity: 1
specializes:
- '[[Debt in Systems and Data]]'
---

# Knowledge Debt

## Definition

Knowledge Debt is knowledge that an organisation needs but that was never shared or written down, so that work stops or goes wrong when one person is away.

## Explanation

It grows without a sound, because everything goes well as long as that person is there. In a study of 133 popular open source projects, 65 percent would be in trouble if one or two people left.

What is mostly missing:

- **how**: the steps of a task that only one person does;
- **why**: the reason for a rule or a choice; see [[Architecture Decision]];
- **what**: the meaning of words and codes; see [[Business Glossary]];
- **where**: which programs, contracts and passwords there are, and who can reach them. Keep passwords in a safe made for that, never in a document.

**Two people is better than a thick document.** Let a second person do the task once with the first one beside them, and let the second person write the page. What is unclear shows up at once.

## Distinctions

- Knowledge debt ≠ too few documents. A hundred pages that nobody trusts is also knowledge debt.
- Knowledge debt ≠ a lack of training. Here the knowledge is in the organisation, but in one head.

## Examples

- Only one person knows how the yearly report is made. They retire in March, and the report is due in April.

## Open Questions

- The term has no fixed definition, and this one is our own. The numbers come from open source projects, and may be different in a company.
