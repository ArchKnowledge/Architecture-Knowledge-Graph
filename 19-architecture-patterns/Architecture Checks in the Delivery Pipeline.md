---
id: DA-PAT-0119
type: pattern
title: Architecture Checks in the Delivery Pipeline
domain: Architecture Governance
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
version: 0.1.3
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Kiran Prakash, Governing data products using fitness functions, martinfowler.com, 2024, https://martinfowler.com/articles/fitness-functions-data-products.html"
  - "Paul and Wang, Fitness function-driven development, Thoughtworks, 2019, https://www.thoughtworks.com/insights/articles/fitness-function-driven-development"
  - "Li et al., Understanding Software Architecture Erosion: A Systematic Mapping Study, Journal of Software: Evolution and Process, 2022, https://arxiv.org/abs/2112.10934"
evidence:
  - {type: source-check, ref: "Prakash, Governing data products using fitness functions", date: 2026-12-24, note: "Grade C, named author on an expert's site. Supports: small tests on the metadata of data products, run automatically, so that teams find problems themselves before an inspection. Most of these tests need only what a catalogue already knows. Checked by an AI assistant."}
  - {type: source-check, ref: "Paul and Wang, Fitness function-driven development", date: 2026-12-24, note: "Grade C, a consultancy. Supports: a test can measure how close a system is to an architectural goal, and give feedback during the work instead of afterwards. Checked by an AI assistant."}
  - {type: source-check, ref: "Li et al. 2022, abstract", date: 2026-12-24, note: "Grade B, peer-reviewed; only the abstract was read. Supports: an architecture that drifts from its design also has causes that are not technical, and more research in companies is needed. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/262", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Test a few architecture rules automatically at the moment that somebody changes something, and leave the rest to a conversation.
realizes:
- '[[Governance Is Embedded in Delivery]]'
aliases:
- Architecture Fitness Functions
- Automated Architecture Checks
---

# Architecture Checks in the Delivery Pipeline

## Problem

An architecture is agreed on, and a year later the systems look different. Nobody decided that. It is found during a review, when changing it is expensive.

## Context

Teams change systems and data flows every week. There are a few rules that everybody agrees on.

## Forces

- Find a deviation early vs. do not stop work for something small.
- Check much vs. checks that people keep reading.

## Solution

Choose a few rules that a computer can judge without discussion. Run them where somebody can still fix the problem. Show for each finding what is wrong, why it matters and who can help. Allow an exception, with a reason, the person who decided it, and an end date. Start with warnings, and only block when the rule has been right for a while.

A sensible order to start with, from what gives most for the least work. This is an estimate, not a measurement:

| | Check | Needs | When |
|---|---|---|---|
| 1 | Each set of data has one owner and one source | a list or catalogue | each change of the list |
| 2 | A change of shared data does not break its users | the old and the new structure | each pull request |
| 3 | Personal data is only in approved systems | data flows, and which data is personal | each new flow, and a scan each month |
| 4 | Every copy comes from the source | data flows | each new flow |
| 5 | Software still gets updates | a list of versions with end dates | each month |
| 6 | Code follows the agreed layers | the code | each pull request |
| 7 | A decision is written down for each large change | a template in the pull request | by a person, in the design review |

Checks 1, 3 and 4 can be tried with `dakb.py conformance`; see [[Architecture Check Example]]. Check 2 can be tried with `dakb.py impact`; see [[Shared Data Change Example]]. The manual `docs/CHECK-YOUR-ARCHITECTURE.md` shows how to run checks 1, 3 and 4 on each pull request on GitHub.

## Architecture

```text
change ──► automatic checks ──► fine ──► live
                 │
                 ├─ finding ──► repair, or an exception with an end date
                 └─ cannot be judged ──► conversation with an architect
```

## Advantages

- People hear about a problem while they are still working on it.
- Reviews are about the difficult questions, and not about missing names.

## Disadvantages

- Somebody has to maintain the rules, and the description that they check.

## Risks

- Too many findings, so nobody reads them any more.
- The description is right and the real system is not. Compare them with each other now and then.
- A rule that a computer can check gets more attention than one that matters more.

## When to Use

- Several teams change systems, and agree on at least a few rules.

## When Not to Use

- There is one small team that talks every day.
- The rules are still being discussed. Agree on them first.

## Alternatives

A design review before the start, and a yearly inspection. They find things that no check sees, such as a wrong goal. Use them beside each other.

## Examples

- A pull request adds a flow of customer data to a newsletter tool. The check says that this tool may not hold personal data, and names who can decide otherwise.

## Related Decisions

- [[Keep a Small Format for Architecture Rules]]

## Open Questions

- What do organisations miss today, and what does that cost? No figures were found. The order in the table is therefore an estimate.
