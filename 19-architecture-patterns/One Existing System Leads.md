---
id: DA-PAT-0137
type: pattern
title: One Existing System Leads
domain: Master Data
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
  - "Digitale Overheid, 12 eisen stelsel van basisregistraties, https://www.digitaleoverheid.nl/overzicht-van-alle-onderwerpen/stelsel-van-basisregistraties/12-eisen-stelsel-van-basisregistraties/"
  - "Microsoft, Master Data Management in Microsoft Dynamics AX 2012, https://learn.microsoft.com/en-us/dynamicsax-2012/appuser-itpro/master-data-management-in-microsoft-dynamics-ax"
evidence:
  - {type: source-check, ref: "Digitale Overheid, 12 eisen, requirements 2 and 3", date: 2026-12-31, note: "Grade A for Dutch base registers, in Dutch. Supports: everybody uses the register, may not collect the same data again, and reports mistakes to it. About registers of the government, not about systems within one organisation. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Master Data Management in Dynamics AX 2012, single-master", date: 2026-12-31, note: "Grade C, the documentation of an old product. Supports: one system may change the data, and all others can only read it. In this product, the changes still travel through a hub. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/243", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Let one of the systems that you already have be the only place where the data is changed, and let all others take a copy.
realizes:
- '[[Master Data]]'
- '[[Each Data Element Has an Authoritative Source]]'
aliases:
- System of Record
- Leading System
- Leading Version
no_example_product: It is an agreement about systems that you already have.
---

# One Existing System Leads

## Problem

The same data is in two or more places, and it is corrected in each of them. After a while nobody knows which version is right.

## Context

One of the places already has most of the data, and the people who know it best work there.

## Forces

- Nothing new to buy vs. others have to give up editing.

## Solution

Choose one place that leads. Change the data only there. All others take a copy, and cannot change it. Refresh the copies automatically when you can, and show how recent they are. Whoever finds a mistake in a copy reports it, and it is corrected in the leading place. Before you start, compare the versions once and bring the right values together in the leading place.

## Architecture

```text
people → leading system → copy → other systems (read only)
              ↑ report a mistake ────────┘
```

## Advantages

- Always clear which version is right.
- Nothing new to buy or to maintain.

## Disadvantages

- People in other departments can no longer correct the data themselves.
- The leading system is made for one department, and may miss fields that others need.

## Risks

- Somebody changes a copy after all, and loses the change at the next refresh. Block it, or say so clearly on the screen.
- The leading system holds personal data that others do not need. Pass on only what they do need.

## When to Use

- One existing system can hold all the data, and the others can live with a copy.
- Something small, such as a list or a document that is kept in two places.

## When Not to Use

- Several departments have to keep entering the data in their own system → [[Master Data Hub]].
- The same customer exists many times in the leading system itself. First merge those; see [[Select Record Matching Approach]].

## Alternatives

[[Master Data Hub]].

## Examples

- Sales and invoicing both kept addresses. Now only sales changes them, and invoicing takes a copy each night.
- A club kept its member list in two files. The file of the secretary now leads. The treasurer gets a copy that cannot be edited.

## Related Decisions

- [[Select Master Data Hub Style]]
