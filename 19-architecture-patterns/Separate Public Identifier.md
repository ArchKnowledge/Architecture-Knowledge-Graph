---
id: DA-PAT-0048
type: pattern
title: Separate Public Identifier
domain: Data Modeling
layer:
- logical
- physical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-23
updated: 2026-12-30
sources:
  - "OWASP, Insecure Direct Object Reference Prevention Cheat Sheet, https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html"
evidence:
  - {type: source-check, ref: "OWASP, identifier complexity", date: 2026-12-23, note: "Grade B. Supports: a value that is hard to guess makes it harder to find records of others, and checking access stays necessary. Checked by an AI assistant."}
  - {type: source-check, ref: "OWASP, Insecure Direct Object Reference Prevention, on the check after fetching", date: 2026-12-30, note: "Grade B. Supports: the same answer for a record that is missing and one that is not allowed, when its existence is sensitive. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/221", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Keep a short number inside, and show outsiders a second, random identifier.
realizes:
- '[[Identifier]]'
aliases:
- Public ID
- External Identifier
no_example_product: It is a way to design your data or software, and works with any product.
---

# Separate Public Identifier

## Problem

The internal number is practical, but outsiders can read something from it or try the next one.

## Context

Identifiers in web addresses, letters or interfaces for others.

## Forces

- Hide internal numbers vs. one more field to maintain.

## Solution

Give each record a second identifier that is random and has no meaning. Use it everywhere outside, and translate it at the edge of the system. Check for every request whether this person may see the record. Give the same answer for "does not exist" and "not allowed" when nobody may know that the record exists.

## Architecture

```text
Outside: random identifier → [access check and translation] → inside: number
```

## Advantages

- Outsiders cannot estimate volumes or try the next number.
- The internal number can change without anyone outside noticing.

## Disadvantages

- One more field, one more index and a translation.

## Risks

- It takes the place of the access check. It must not.

## When to Use

- Customers or partners see the identifier.

## When Not to Use

- Only internal systems use the records.

## Alternatives

[[Time-Ordered UUID]] for everything, if it is no problem that the time of creation is visible.

## Examples

- A web address of an invoice contains a random value, and the invoice table uses a number.

## Related Decisions

- [[Select Identifier Strategy]]
