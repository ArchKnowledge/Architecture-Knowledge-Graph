---
id: DA-CON-0043
type: concept
title: Retired Code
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
version: 0.1.0
created: 2026-12-24
updated: 2026-12-31
sources:
  - "European Commission, Guidelines for the Use of Code Lists v1.00, 2018, https://interoperable-europe.ec.europa.eu/sites/default/files/document/2018-05/Guidelines%20for%20the%20Use%20of%20Code%20Lists%20v1.00.pdf"
  - "UK Cabinet Office, Use consistent country codes, Open standards for government, https://www.gov.uk/government/publications/open-standards-for-government/country-codes"
evidence:
  - {type: source-check, ref: "Guidelines for the Use of Code Lists", date: 2026-12-24, note: "Grade B. Supports: a code is almost never removed, only marked as retired; a period of validity and a successor can be added; a retired code should never get another meaning. Section 3.4. Checked by an AI assistant."}
  - {type: source-check, ref: "GOV.UK, Use consistent country codes", date: 2026-12-24, note: "Grade B. Supports: the standard for country codes has dates for each code, and a code may be used again for another country after a long time. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
aliases:
- Deprecated Code
- Expired Code
definition: A code that is no longer used for new data, but keeps its meaning for the data that already has it.
maturity: 1
part-of:
- '[[Reference Data]]'
---

# Retired Code

## Definition

A Retired Code is a code that is no longer used for new data, but keeps its meaning for the data that already has it.

## Explanation

Countries split, products stop, and departments merge. The old code disappears from the screens, but not from the data. Somebody who was born in Czechoslovakia was still born there.

A list that can deal with this has for each code:

| Field | Example |
|---|---|
| Code and name | CS, Czechoslovakia |
| Valid from and until | until the end of 1992 |
| Followed by | CZ and SK |

Three rules follow. Do not delete a code that is used somewhere. Do not give an old code a new meaning. And show only the codes that are valid on the date the data is about, not on the date of today.

## Distinctions

- Retired ≠ deleted. A deleted code leaves data behind that nobody can explain.
- Retired ≠ wrong. A wrong code is corrected in the data itself.

## Examples

- CS once stood for Czechoslovakia, and later for Serbia and Montenegro. A file that contains CS cannot be read without its date.

## Open Questions

- What if a recognised body uses an old code again? Then the code alone is not enough; keep the date or the version of the list with it. See [[Natural Identifier]].
