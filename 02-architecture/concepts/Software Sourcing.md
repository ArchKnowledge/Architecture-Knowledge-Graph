---
id: DA-CON-0040
type: concept
title: Software Sourcing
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
version: 0.3.0
created: 2026-12-24
updated: 2026-12-31
sources:
  - "UK Government, Define your purchasing strategy (Technology Code of Practice, point 11), page updated 2026-09-03, https://www.gov.uk/guidance/define-your-purchasing-strategy"
  - "18F, De-risking Government Technology, Understanding and choosing a software solution, archived 2025-01-20, https://guides.18f.org/derisking-government-tech/software-solutions/"
evidence:
  - {type: source-check, ref: "UK Government 2026, purchasing strategy", date: 2026-12-24, note: "Grade B. Supports: an organisation can build, buy or combine the two, and has to look at the full costs over the whole life. Checked by an AI assistant."}
  - {type: source-check, ref: "18F, Understanding and choosing a software solution", date: 2026-12-24, note: "Grade B, a guide that is no longer maintained. Supports: a system is almost always a mix of bought and custom parts, so the question is asked for each part. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/254", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/275", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
aliases:
- Make or Buy
- Software Acquisition
definition: The way in which an organisation gets the software for a task — use what is there, improve it, take a ready-made product, have it made, or combine these.
maturity: 1
related-to:
- '[[Architecture Decision]]'
---

# Software Sourcing

## Definition

Software Sourcing is the way in which an organisation gets the software for a task: use what is there, improve it, take a ready-made product, have it made, or combine these.

## Explanation

Ask first whether you need new software at all. For a short list or a simple form, the office programs that you have can be enough; see [[One Shared Spreadsheet]]. [[Select Build or Buy]] helps with this.

When there is software that falls short, see first whether a small change is enough; see [[Existing Software Improved]]. Replacing is more than buying: data, connections and people have to move too.

The choice is made for each part of a system, not once for the whole. A web shop can have its own search page, a bought payment service and a customer database that another department already runs.

Buying is not the end of the work, and building is not either. Both have costs for as long as the software is used:

| | Buying | Building |
|---|---|---|
| Before the start | compare, contract, set up, connect | design, make, test |
| Each year | fees, new versions, checking the connections | repairs, security updates, people who know the software |
| At the end | get your data out, move away | move away |

## Distinctions

- Settings ≠ changes. Settings stay when the supplier brings out a new version. Changes in the program have to be made again, or stop you from updating.
- Open source ≠ free of costs. Anyone may use and change it, but somebody has to run and update it.
- Who builds ≠ who owns. Another company can build software that is yours.

## Examples

- E-mail is bought by nearly everyone. A calculation that only one insurer uses is often custom.
