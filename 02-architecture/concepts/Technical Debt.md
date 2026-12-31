---
id: DA-CON-0047
type: concept
title: Technical Debt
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
version: 0.2.0
created: 2026-12-31
updated: 2026-12-31
sources:
  - "Fowler, Technical Debt, 2019, https://martinfowler.com/bliki/TechnicalDebt.html"
  - "Tornhill and Borg, Code Red: The Business Impact of Code Quality, 2022, https://arxiv.org/abs/2203.04374"
evidence:
  - {type: source-check, ref: "Fowler 2019, Technical Debt", date: 2026-12-31, note: "Grade C, experience. Supports: the extra work for each new feature is the interest, and cleaning up only pays where more changes will follow. Checked by an AI assistant."}
  - {type: source-check, ref: "Tornhill and Borg 2022, abstract", date: 2026-12-31, note: "Grade B, 39 codebases, measured with a tool that one of the authors helped to make. Supports: solving an issue in code of low quality takes 124 percent more time on average, and such code has 15 times more defects. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/291", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
aliases:
- Tech Debt
- Legacy Debt
- Architectural Debt
definition: The state of the technology that an organisation uses, when that state makes every later change take more work than needed.
maturity: 1
specializes:
- '[[Debt in Systems and Data]]'
related-to:
- '[[Architecture Decision]]'
---

# Technical Debt

## Definition

Technical Debt is the state of the technology that an organisation uses, when that state makes every later change take more work than needed.

## Explanation

The word compares technology with a loan. The extra work for each change is the interest. Cleaning up is paying back; see [[Debt in Systems and Data]].

It can sit in different places:

- **in the program**: see [[Software Debt]];
- **between programs**: connections that nobody dares to touch; see [[Point-to-Point Integration Sprawl]];
- **under the programs**: old versions of databases and servers;
- **around them**: installing by hand, or no place to test.

These are examples. There are other ways to divide it.

That gives a simple rule: debt costs money only where you change something. An untidy part that nobody touches, and that is safe, hardly costs anything. An untidy part that changes every week is expensive.

In a study of 39 code bases, solving an issue in code of low quality took 124 percent more time on average.

## Distinctions

- Old ≠ debt. A program of twenty years old can be easy to change, and one of last year can be a mess.
- Debt ≠ a security problem. Software that can no longer be kept secure is a risk for today, also when nobody changes it.
- On purpose ≠ by accident. A quick solution for a deadline can be a good choice, when you write down what it costs and when you repair it.

## Examples

- Adding a field to a form takes a day in one system, and three weeks in another, because five other systems break.
