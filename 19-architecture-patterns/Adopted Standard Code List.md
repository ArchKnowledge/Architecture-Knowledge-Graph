---
id: DA-PAT-0082
type: pattern
title: Adopted Standard Code List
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
  - "European Commission, Guidelines for the Use of Code Lists v1.00, 2018, https://interoperable-europe.ec.europa.eu/sites/default/files/document/2018-05/Guidelines%20for%20the%20Use%20of%20Code%20Lists%20v1.00.pdf"
  - "W3C, Data on the Web Best Practices, https://www.w3.org/TR/dwbp/"
  - "UK Cabinet Office, Use consistent country codes, Open standards for government, https://www.gov.uk/government/publications/open-standards-for-government/country-codes"
  - "Council Directive 2006/112/EC on the common system of value added tax, Article 215, https://www.legislation.gov.uk/eudr/2006/112/article/215"
evidence:
  - {type: source-check, ref: "Guidelines for the Use of Code Lists", date: 2026-12-24, note: "Grade B. Supports: look for an existing list before you make one; judge whether it fits, is clear, is kept up, comes from a publisher you can trust, and may be used; keep additions in a separate list. Sections 2 and 3.5. Checked by an AI assistant."}
  - {type: source-check, ref: "W3C, Data on the Web Best Practices, Best Practice 15", date: 2026-12-24, note: "Grade A for data on the web, grade B in general. Supports: use terms that others already use, preferably from a standard, so that data fits together. Checked by an AI assistant."}
  - {type: source-check, ref: "GOV.UK, Use consistent country codes", date: 2026-12-24, note: "Grade B. Supports: one standard for country codes makes data of different systems fit; the body behind it announces its changes. Checked by an AI assistant."}
  - {type: source-check, ref: "Directive 2006/112/EC, Article 215", date: 2026-12-30, note: "Grade A, read in the copy of the UK government. Supports: VAT numbers start with the ISO country code, but Greece may use EL. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/219", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Use the list of a recognised body as it is, such as ISO country codes, and take over its changes.
realizes:
- '[[Reference Data]]'
related-to:
- '[[Natural Identifier]]'
aliases:
- External Code List
- Standard Code List
- ISO Codes
no_example_product: You adopt a standard here, and not a product.
---

# Adopted Standard Code List

## Problem

You need a list that thousands of others need too, such as countries, currencies, languages or professions.

## Context

A recognised body keeps such a list, and publishes its changes.

## Forces

- Fits with others vs. no say in what is on it.

## Solution

Check five things: does the list fit your use, is it clear, is it kept up, can you trust the publisher, and may you use it? Then use the codes exactly as they are. Let one person watch for changes and pass them on. Do you need something extra, such as "unknown" or a part of a country? Put it in a separate list that is clearly your own, so that nobody takes it for the standard. Save the date or version of the list that you use.

## Architecture

```text
Recognised body → changes → one person checks → your systems
                             + own additions, in a separate list
```

## Advantages

- Data of others fits without translation.
- Somebody else does the work of keeping it up.

## Disadvantages

- You wait for others when something is missing.
- The list is often longer than you need.

## Risks

- Nobody follows the changes, and after five years you use an old list.
- Own codes are mixed with the standard, and clash with a later version.
- A code gets another meaning; see [[Retired Code]].
- An organisation makes an exception to the standard. Greece is GR in the ISO list, but its VAT numbers may start with EL.
- The licence does not allow what you do with it.

## When to Use

- A standard list fits, even if a few values are missing.

## When Not to Use

- The list describes your own way of working → [[Published Code List]].

## Alternatives

[[Published Code List]], with a translation to the standard: [[Code List Mapping]].

## Examples

- All systems use the two-letter ISO codes for countries.

## Related Decisions

- [[Select Reference Data Management Style]]
