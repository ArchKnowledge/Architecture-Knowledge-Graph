---
id: DA-PAT-0083
type: pattern
title: Published Code List
domain: Reference Data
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
created: 2026-12-24
updated: 2026-12-30
sources:
  - "UK Government Digital Service and Central Digital and Data Office, Publish reference data for use across government, 2021, https://www.gov.uk/guidance/publish-reference-data-for-use-across-government"
  - "European Commission, Guidelines for the Use of Code Lists v1.00, 2018, https://interoperable-europe.ec.europa.eu/sites/default/files/document/2018-05/Guidelines%20for%20the%20Use%20of%20Code%20Lists%20v1.00.pdf"
  - "Microsoft, Keeping leading zeros and large numbers, https://support.microsoft.com/en-us/office/keeping-leading-zeros-and-large-numbers-1bf7b935-36e1-4985-842f-5dfa51f85fe7"
evidence:
  - {type: source-check, ref: "GOV.UK, Publish reference data for use across government", date: 2026-12-24, note: "Grade B. Supports: an owner and a steward, one trusted source, a history of changes with old versions still available, a form that machines and people can read, a contact for errors, and knowing who uses it. Checked by an AI assistant."}
  - {type: source-check, ref: "Guidelines for the Use of Code Lists", date: 2026-12-24, note: "Grade B. Supports: publishing in simple formats such as CSV and HTML, one place that counts as the source, and users who keep a copy and replace it when it suits them. Sections 3.3, 3.5 and 4.2. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Keeping leading zeros and large numbers", date: 2026-12-30, note: "Grade A for Excel. Supports: leading zeros are removed unless the column is read as text. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/219", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: One owner keeps the list, and publishes it in one known place, from which the systems take a copy.
realizes:
- '[[Reference Data]]'
alternative-to:
- '[[Reference Data Hub]]'
governed-by:
- '[[Data Owner]]'
aliases:
- Shared Code List File
- Reference Data as Files
no_example_product: It is an agreement between systems or teams, and works with any product.
---

# Published Code List

## Problem

Several systems need the same list, but a special system to manage it would be too much.

## Context

A handful of lists, with a few changes a year.

## Forces

- One truth vs. little technology.

## Solution

Appoint a [[Data Owner]] who decides what is on the list, and a [[Data Steward]] who does the work. Publish the list in one place, as a file or a table that machines and people can read. Give each version a number and a date, and say in one sentence what changed. Keep the old versions. Add a name to ask questions to. Announce a change before it starts, and know which systems have a copy.

## Architecture

```text
Owner decides → steward makes version 7 → known place (file, table) → systems take a copy
                                                                     → announcement of the change
```

## Advantages

- Works within a week, with what you already have.
- Systems keep working when the known place is down.

## Disadvantages

- Copies are not all replaced on the same day.
- Nobody sees by itself which system is behind. Keep the version number in each copy, so that a simple check shows it.

## Risks

- Somebody changes the copy instead of the source.
- The steward leaves, and the list stands still.
- A spreadsheet removes leading zeros, so that code 007 becomes 7. Read codes as text.

## When to Use

- A few lists that change now and then, shared by several systems.

## When Not to Use

- Many lists, many changes, or translations between lists → [[Reference Data Hub]].

## Alternatives

[[Reference Data Hub]]; [[Adopted Standard Code List]], if there is one that fits.

## Examples

- The list of departments is a table on the data platform. Each night, six systems read it.

## Related Decisions

- [[Select Reference Data Management Style]]
