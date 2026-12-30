---
id: DA-PAT-0130
type: pattern
title: Check Digit
domain: Data Modeling
layer:
- logical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-30
updated: 2026-12-30
sources:
  - "Wikipedia, Luhn algorithm, https://en.wikipedia.org/wiki/Luhn_algorithm"
  - "United States, 45 CFR 162.406 Standard unique health identifier for health care providers, https://www.law.cornell.edu/cfr/text/45/162.406"
  - "Centers for Medicare & Medicaid Services, Requirements for NPI Check Digit, https://www.cms.gov/Regulations-and-Guidance/Administrative-Simplification/NationalProvIdentStand/Downloads/NPIcheckdigit.pdf"
  - "Wikipedia, International Bank Account Number, https://en.wikipedia.org/wiki/International_Bank_Account_Number"
evidence:
  - {type: source-check, ref: "Wikipedia, Luhn algorithm, strengths and weaknesses", date: 2026-12-30, note: "Grade D, for the calculation. Supports: it finds every mistake in one digit and almost every swap of two digits next to each other, but not 09 and 90. Checked by an AI assistant."}
  - {type: source-check, ref: "45 CFR 162.406(a)", date: 2026-12-30, note: "Grade A, as an example of its use. Supports: the national number for care providers in the United States has a check digit in the tenth position. Checked by an AI assistant."}
  - {type: source-check, ref: "CMS, Requirements for NPI Check Digit", date: 2026-12-30, note: "Grade A for this number. Supports: the calculation of Luhn, step by step. Checked by an AI assistant."}
  - {type: source-check, ref: "Wikipedia, International Bank Account Number", date: 2026-12-30, note: "Grade D. Supports: an IBAN has two check digits, calculated with MOD 97-10. The numbers of the test are our own; the issue of the review describes it. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/221", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Add a calculated digit to a number, so that most typing mistakes are noticed at once.
aliases:
- Control Digit
- Checksum Digit
realizes:
- '[[Identifier]]'
no_example_product: It is a way to design your data or software, and works with any product.
---

# Check Digit

## Problem

Somebody types one wrong digit, and gets the record of another person.

## Context

Numbers that people copy from paper, read out on the phone or type into a form.

## Forces

- One digit more to type vs. mistakes that nobody notices.

## Solution

Calculate one extra digit from the others, and put it at the end. Every form does the same calculation and refuses a number that is not right. Use a known method, such as Luhn, and not one of your own.

## Architecture

```text
Number 7992739871 → calculate → 3 → people see 79927398713
Typed: 79927398731 → calculation is not right → "check the number"
```

## Advantages

- The mistake shows while the person is still there.
- It works without asking the database.

## Disadvantages

- It does not find every mistake. Two check digits find more, as in bank account numbers (IBAN). In a test with 3,000 made-up numbers for each method, Luhn missed about 2% of the swapped neighbours and the two digits missed none.
- Existing numbers have no check digit. Adding one changes all of them.

## Risks

- It is taken for security. Anyone can calculate it.

## When to Use

- People type the number or read it out.

## When Not to Use

- Only computers pass the number on.

## Alternatives

Show the name that belongs to the number, and ask whether it is right.

## Examples

- A library puts a check digit in the numbers of its members, because they are often read out on the phone.

## Related Decisions

- [[Select Identifier Strategy]]
