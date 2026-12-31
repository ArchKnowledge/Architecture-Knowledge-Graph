---
id: DA-PAT-0012
type: pattern
title: Master Data Hub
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
version: 0.3.1
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Vaughan & Stedman, What is master data management (MDM)?, TechTarget, 2024-07-05, https://www.techtarget.com/searchdatamanagement/definition/master-data-management"
  - "Wolter, Choosing MDM Hub styles, Microsoft Learn archive, 2008-05-27, https://learn.microsoft.com/en-us/archive/blogs/rogerwolterblog/choosing-mdm-hub-styles"
evidence:
  - {type: source-check, ref: "Vaughan & Stedman 2024, list of architectures", date: 2026-12-23, note: "Grade C. Supports: the four styles registry, consolidation, coexistence and transaction (centralized), and matching and merging duplicate records. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "Wolter 2008", date: 2026-12-23, note: "Grade C. Supports: registry (links only), a hub that holds all master data, and a hybrid; the effort rises in that order. Uses other names and has no consolidation style. No archived copy saved yet. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/219", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Manage shared master data entities in a hub that performs identity resolution, maintains golden records and cross-references, and distributes master data, in registry, consolidation, coexistence or centralized style.
aliases:
- MDM Hub
realizes:
- '[[Master Data]]'
- '[[Each Data Element Has an Authoritative Source]]'
produces:
- '[[Golden Record]]'
part-of:
- '[[Master Data Management Reference Architecture]]'
---

# Master Data Hub

## Problem

The same business entity exists in many systems with conflicting values and identifiers.

## Context

Customer, product or supplier data maintained in several applications.

## Forces

- Source system autonomy vs. central authority.
- Real-time consistency vs. implementation effort.

## Solution

A hub matches records, keeps cross-references, applies survivorship to build a [[Golden Record]] and distributes it. Four common implementation styles:

| Style | Authoring | Golden record | Invasiveness |
|---|---|---|---|
| Registry | in sources | virtual (index + cross-ref) | low |
| Consolidation | in sources | physical, read-only in hub (for analytics) | low–medium |
| Coexistence | in sources and hub | physical, synchronised back | medium–high |
| Centralized (transaction) | in hub only | physical, authoritative | high |

## Architecture

```text
Sources ⇄ match/merge + survivorship + cross-reference ⇄ Hub ⇄ distribution (API/events) → consumers
```

## Advantages

- Single identity; consistent attributes; reusable services.

## Disadvantages

- Organisational change; hub becomes critical infrastructure. Let systems keep working with their own copy when the hub is down.

## Risks

- Technology-first MDM without ownership and definitions fails.
- Two customers are merged by mistake. Keep the original records, so that a merge can be undone; see [[Merging Without a Way Back]].

## When to Use

- Shared entities with material cost of inconsistency.

## When Not to Use

- Entities used by one system only.
- One existing system can lead, and the others can take a copy → [[One Existing System Leads]].

## Alternatives

Per-attribute authoritative sources with plain integration; [[Reference Data Hub]] for code lists.

## Examples

- Consolidation-style customer hub feeding the analytics platform, later evolving to coexistence.

## Related Decisions

- [[Select Master Data Hub Style]]
- [[Select Record Matching Approach]]

## Open Questions

- The names and number of hub styles differ per source: four in Vaughan & Stedman (2024), three in Wolter (2008), who calls them registry, repository and hybrid. No source of grade A or B has been found yet.
