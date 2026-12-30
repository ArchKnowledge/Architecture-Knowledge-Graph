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
version: 0.3.0
created: 2026-12-23
updated: 2026-12-30
sources:
  - "Regulation (EU) 2016/679 (GDPR), Official Journal of the European Union, https://eur-lex.europa.eu/eli/reg/2016/679/oj"
  - "EDPB, Guidelines 01/2025 on Pseudonymisation, version for public consultation, 2025, https://www.edpb.europa.eu/system/files/2025-01/edpb_guidelines_202501_pseudonymisation_en.pdf"
  - "Article 29 Working Party, Opinion 05/2014 on Anonymisation Techniques (WP216), 2014, https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp216_en.pdf"
  - "Court of Justice of the EU, EDPS v SRB, case C-413/23 P, 4 September 2025, https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62023CJ0413"
evidence:
  - {type: source-check, ref: "GDPR, article 4(5) and recital 26", date: 2026-12-23, note: "Grade A for the legal definition: data that cannot be linked to a person without additional information, which is kept separately and protected; such data is still considered information on a person who can be identified. Read in the text of the EU Publications Office. Checked by an AI assistant."}
  - {type: source-check, ref: "EDPB Guidelines 01/2025, executive summary and paragraphs 22 and 93", date: 2026-12-23, note: "Grade B. Supports: replacing identifiers by cryptography or lookup tables, records of one person can still be combined, and lookup tables are personal data. A consultation version, so it can still change. Checked by an AI assistant."}
  - {type: source-check, ref: "WP216, executive summary and the section on pseudonymisation", date: 2026-12-23, note: "Grade B. Supports: a useful security measure, but not a form of anonymisation. Checked by an AI assistant."}
  - {type: source-check, ref: "EDPS v SRB, paragraphs 52, 76, 77, 86, 111 and 112", date: 2026-12-30, note: "Grade A for the rules for EU institutions; the Court calls their definition of personal data essentially identical to that of the GDPR. Supports: pseudonymised data stays personal data for whoever can link it to a person, need not be so for a recipient who cannot, and the duty to inform is judged from the side of the sender when the data is collected. Checked by an AI assistant."}
  - {type: source-check, ref: "EDPB, Guidelines 01/2025, section 3.3.1", date: 2026-12-30, note: "Grade B. Supports: with one fixed code per person the risk that somebody is recognised is comparatively high, and codes can be limited to one relationship or transaction. A consultation version, so it can still change. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/209", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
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

Replace identifiers by codes, with a secret key or with a table that links code and person. Keep the key or table apart, with its own access. Use different codes for each purpose or recipient, unless records really have to be combined. Also look at other fields: a postcode with a birth date can point to one person.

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

- For you, and for everybody else who can link the codes to a person, the result is still personal data under the [[GDPR]], so all duties continue.
- It may not be personal data for a recipient who cannot undo the codes and cannot recognise anybody in another way either. That has to be judged per case. You still have to tell people beforehand who receives the data.
- The key or link table needs its own protection and management.

## Risks

- People treat the data as anonymous and share it.
- A recipient passes the data on to somebody who can recognise a person.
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
