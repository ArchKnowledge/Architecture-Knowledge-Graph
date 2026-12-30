---
id: DA-PAT-0066
type: pattern
title: Check at Entry
domain: Data Quality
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
  - "UK Government, The Government Data Quality Framework: guidance, 2020, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance"
  - "PostgreSQL documentation, Constraints, https://www.postgresql.org/docs/current/ddl-constraints.html"
  - "OWASP, Input Validation Cheat Sheet, https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html"
  - "W3C, Personal names around the world, https://www.w3.org/International/questions/qa-personal-names"
evidence:
  - {type: source-check, ref: "UK Government 2020, guidance", date: 2026-12-24, note: "Grade B. Supports: solve problems at the source, for example with checks while data is entered, training and guidance. Checked by an AI assistant."}
  - {type: source-check, ref: "PostgreSQL, Constraints", date: 2026-12-24, note: "Grade A for PostgreSQL. Supports: a database can refuse values that break a rule, whatever program sends them. Checked by an AI assistant."}
  - {type: source-check, ref: "OWASP, Input Validation Cheat Sheet", date: 2026-12-30, note: "Grade B. Supports: checks in the browser can be bypassed, so repeat them on the server. Checked by an AI assistant."}
  - {type: source-check, ref: "W3C, Personal names around the world", date: 2026-12-30, note: "Grade B. Supports: names are built in many ways, and forms often assume too much. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/221", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Check data at the moment that somebody enters it, when the person who knows the answer is still there.
realizes:
- '[[Quality Is Managed at the Source]]'
mitigates:
- '[[Repair in Every Report]]'
aliases:
- Input Validation
- Validation at Entry
---

# Check at Entry

## Problem

Mistakes go in without anyone noticing, and are found weeks later by somebody who does not know the right answer.

## Context

Forms, apps and interfaces of systems that you can change.

## Forces

- Correct data vs. getting on with the work.

## Solution

Check each value while it is entered, and say what is wrong in plain words. Put the hardest rules in the database too, so that no program can go around them. Always repeat a check of the browser on the server, because the one in the browser can be bypassed. Be careful with obligatory fields: people who do not know the answer make something up. Offer "unknown" as an answer.

## Architecture

```text
Person or system → form or interface: "this date is in the future" → database refuses what breaks a hard rule
```

## Advantages

- The mistake is repaired once, by the person who knows.
- Everyone who uses the data later profits.

## Disadvantages

- Only works in systems that you can change.
- Rules that need data from other systems are hard to check here.

## Risks

- Too many obligatory fields lead to invented answers that look right.
- A value can have the right form and still be wrong.
- Rules for names are too strict. Not everybody has a first and a last name.

## When to Use

- Wherever the system can be changed. Start here.

## When Not to Use

- Data from suppliers or old systems that you cannot change → [[Data Quality Gate]] or [[Check Before Publishing]].

## Alternatives

Choose from a list instead of typing. That prevents mistakes rather than finding them.

## Examples

- A form refuses a date of birth in the future, and asks again when an age above 110 comes out.

## Related Decisions

- [[Select Where Data Quality Is Checked]]
