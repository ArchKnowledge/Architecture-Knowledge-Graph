---
id: DA-ADR-0020
type: decision
title: Rank Options With a Weighted Sum and Show What It Hides
domain: Decision Intelligence
layer:
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-23
updated: 2026-12-31
sources:
  - "Department for Communities and Local Government (UK), Multi-criteria analysis: a manual, 2009, https://eprints.lse.ac.uk/12761/1/Multi-criteria_Analysis.pdf"
evidence:
  - {type: source-check, ref: "DCLG 2009", date: 2026-12-23, note: "Grade B, sections 4.3.3, 4.7, 4.8 and 6.2.14. Supports: the weighted sum fits when criteria are independent; good scores can make up for bad ones; the Analytic Hierarchy Process can reverse a ranking when an option is added; test whether other weights change the order. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Keep the weighted sum for scoring models, and always show the lowest scores of an option and which criteria would change the first place.
aliases:
- Scoring Method
decision_status: proposed
governed-by:
- '[[Knowledge Repository Governance]]'
---

# Rank Options With a Weighted Sum and Show What It Hides

## Context

A scoring model gives each option a score per criterion. One total per option is easy to read, and can look more certain than it is.

## Problem

How should scoring models rank options, so that people see the weak points as well?

## Options

1. Weighted sum, as it was.
2. Weighted sum that also shows the lowest scores and what would change the first place.
3. Weighted product, which punishes low scores.
4. TOPSIS, which measures the distance to the best and the worst scores.
5. Weighted sum that leaves out options with the lowest score on an important criterion.

The Analytic Hierarchy Process was not tried. It asks people to compare everything in pairs, and adding an option can reverse the order of two others.

## Evaluation Criteria

People can recalculate it; weak points are visible; small changes do not flip the result; little work for the author.

## Trade-offs

Measured on 23 December 2026 on the 11 scoring models, with 2,000 random sets of weights each:

| Method | Same first option as the weighted sum | First option has the lowest score on something important | First place changes when one weight grows by a quarter |
|---|---|---|---|
| Weighted sum | – | 5% | 11% |
| Weighted product | 76% | 2% | 6% |
| TOPSIS | 75% | 2% | 10% |
| Sum with exclusion | 95% | 0% | 12% |

With equal weights, the option that comes first has the lowest score on some criterion in 6 of the 11 models.

## Decision

Proposed: option 2. The other methods hide less, but few people can recalculate them. Exclusion belongs in the decision tree, where a question makes it visible.

## Consequences

- The score commands and the MCP server name the lowest scores of every option.
- They also say which criterion would change the first place if it counted double.
- Scores remain input for a discussion. The advice comes from the tree.

## Assumptions

- The criteria of a model do not overlap much. The authors of a model have to check that.

## Constraints

- The scores are a judgement, not a measurement. One person accepted them in December 2026, on a description of the scores. Nobody else has checked them.

## Related Architecture

- [[Knowledge Repository Governance]]

## Open Questions

- Should decision trees follow DMN, the standard for decision models of the Object Management Group? It would make them interchangeable with other tools. Not investigated yet.
