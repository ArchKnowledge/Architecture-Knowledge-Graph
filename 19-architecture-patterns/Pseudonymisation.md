---
id: DA-PAT-0022
type: pattern
title: Pseudonymisation
domain: Data Security & Privacy
layer:
- logical
- technical
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-12-23
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-22
sources:
  - "Regulation (EU) 2016/679 (GDPR), Official Journal of the European Union, https://eur-lex.europa.eu/eli/reg/2016/679/oj"
  - "EDPB, Guidelines 01/2025 on Pseudonymisation, version for public consultation, 2025, https://www.edpb.europa.eu/system/files/2025-01/edpb_guidelines_202501_pseudonymisation_en.pdf"
  - "Article 29 Working Party, Opinion 05/2014 on Anonymisation Techniques (WP216), 2014, https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp216_en.pdf"
evidence:
  - {type: source-check, ref: "GDPR, article 4(5) and recital 26", date: 2026-12-23, note: "Grade A for the legal definition: data that cannot be linked to a person without additional information, which is kept separately and protected; such data stays personal data. Read in the text of the EU Publications Office. Checked by an AI assistant."}
  - {type: source-check, ref: "EDPB Guidelines 01/2025, executive summary and paragraphs 22 and 93", date: 2026-12-23, note: "Grade B. Supports: replacing identifiers by cryptography or lookup tables, records of one person can still be combined, and lookup tables are personal data. A consultation version, so it can still change. Checked by an AI assistant."}
  - {type: source-check, ref: "WP216, executive summary and the section on pseudonymisation", date: 2026-12-23, note: "Grade B. Supports: a useful security measure, but not a form of anonymisation. Checked by an AI assistant."}
summary: Replace names and other identifiers by codes, and keep the key that leads back to the person apart and protected.
aliases:
- Pseudonymization
- Tokenisation
constrained-by:
- '[[GDPR]]'
realizes:
- '[[Data Protection by Design]]'
---

# Pseudonymisation

## Problem

Analysts need records per person, but not who the person is. With names in the data, every leak or curious colleague is a risk.

## Context

Analysis, testing and data science on personal data.

## Forces

- Useful data, with records per person over time vs. little risk if it leaks.
- A way back to the person for the few who need it vs. a secret that must be guarded.

## Solution

Replace identifiers by codes, with a secret key or with a table that links code and person. Keep the key or table apart, with its own access. Also look at other fields: a postcode with a birth date can point to one person.

## Architecture

```text
Source → replace identifiers → data with codes → analysts
              └→ key or link table (separate, few people) → way back when it is allowed
```

## Advantages

- Records of the same person can still be combined.
- A leak of the coded data alone does less harm.
- The way back stays possible, for example to warn a patient.

## Disadvantages

- The result is still personal data under the [[GDPR]], so all duties continue.
- The key or link table needs its own protection and management.

## Risks

- People treat the data as anonymous and share it.
- Someone recognises a person by combining the remaining fields.
- A plain hash of a phone number or customer number can be guessed by trying all values.

## When to Use

- The purpose needs records per person, but not the identity.

## When Not to Use

- Totals or statistics are enough → [[Anonymisation]].
- The user has to contact the person → [[Data Masking]] for the fields they do not need.

## Alternatives

[[Anonymisation]], [[Data Masking]]. [[Crypto-Shredding]] when data must become unreadable in places where it cannot be deleted.

## Examples

- Researchers follow the treatments of patient `P-81723`; only the hospital can find out who that is.

## Related Decisions

- [[Select Personal Data Protection Technique]]
