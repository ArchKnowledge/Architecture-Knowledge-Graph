---
id: DA-PAT-0069
type: pattern
title: Reuse of Existing Software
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
version: 0.2.1
created: 2026-12-24
updated: 2026-12-31
sources:
  - "UK Government, Share, reuse and collaborate (Technology Code of Practice, point 8), page updated 2026-10-29, https://www.gov.uk/guidance/share-and-reuse-technology"
  - "UK Government, Service Manual, Choosing technology: an introduction, https://www.gov.uk/service-manual/technology/choosing-technology-an-introduction"
evidence:
  - {type: source-check, ref: "UK Government 2026, share and reuse", date: 2026-12-24, note: "Grade B. Supports: check first what already exists, and consider a shared solution before you buy or build your own. Checked by an AI assistant."}
  - {type: source-check, ref: "UK Government, Choosing technology", date: 2026-12-24, note: "Grade B. Supports: use common components and software that other departments have built. Checked by an AI assistant."}
  - {type: source-check, ref: "UK Government, Share, reuse and collaborate, on how to apply this principle", date: 2026-12-30, note: "Grade B. Supports: the depth of the search should fit the size and risk of what you want to build. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/227", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Look first at software that the organisation already has or can share, and use that.
realizes:
- '[[Software Sourcing]]'
aliases:
- Shared Solution
- Use What You Have
no_example_product: It is a choice of place or supplier. Naming one would be advertising.
---

# Reuse of Existing Software

## Problem

Departments buy or build software for a task that another department solved long ago.

## Context

Larger organisations, and organisations that work together.

## Forces

- Quick and cheap vs. depending on the plans of someone else.

## Solution

Before you compare products, ask who else has this task. Look at the list of systems, and talk to their owners. A quick look is enough for something small, while something large deserves a full search. Check that the owner wants more users, and agree who pays, who helps and who decides about changes. If a small part is missing, ask for it in the shared software rather than making a copy.

## Architecture

```text
Department A ─┐
Department B ─┼→ one shared system, with one owner
Department C ─┘
```

## Advantages

- Quick, because it already works.
- One system to update and to secure.
- Data stays in fewer places.

## Disadvantages

- You wait your turn for changes.
- The owner gets more work.

## Risks

- The software was made for one department and cannot carry the others.
- Nobody has agreed who pays, and the system gets neglected.

## When to Use

- Something that you have, or can share, does most of what is needed.

## When Not to Use

- The existing system is about to be replaced.
- Every department needs something different; one system for all then becomes very complicated.

## Alternatives

[[Existing Software Improved]], when it falls short on something; [[Ready-Made Software]], when nothing in reach fits.

## Examples

- A town wants an appointment system. The library already has one that also works for the town hall.

## Related Decisions

- [[Select Build or Buy]]
