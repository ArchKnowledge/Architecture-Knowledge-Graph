---
id: DA-PAT-0023
type: pattern
title: Anonymisation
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
updated: 2026-12-24
review_cycle: annual
review_date: 2027-07-12
sources:
  - "Article 29 Working Party, Opinion 05/2014 on Anonymisation Techniques (WP216), 2014, https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp216_en.pdf"
  - "Regulation (EU) 2016/679 (GDPR), Official Journal of the European Union, https://eur-lex.europa.eu/eli/reg/2016/679/oj"
evidence:
  - {type: source-check, ref: "WP216, executive summary and the section on pseudonymisation", date: 2026-12-23, note: "Grade B. Supports: the change must be irreversible, and must prevent singling out a person, linking records and drawing conclusions about a person. Written under the directive that the GDPR replaced. Checked by an AI assistant."}
  - {type: source-check, ref: "GDPR, article 4(5) and recital 26", date: 2026-12-23, note: "Grade A for the legal effect: data protection rules do not apply to information that no longer relates to an identifiable person, taking into account all means reasonably likely to be used. Read in the text of the EU Publications Office. Checked by an AI assistant."}
summary: Change or combine data so that nobody can be identified any more, not even with other data.
aliases:
- Anonymization
constrained-by:
- '[[GDPR]]'
realizes:
- '[[Data Protection by Design]]'
---

# Anonymisation

## Problem

Data is useful for statistics or publication, but the people in it must stay unknown for good.

## Context

Open data, statistics, and data kept after the period in which personal data may be kept.

## Forces

- Detail in the data vs. certainty that nobody can be recognised.

## Solution

Combine records into totals, make values less precise (age group instead of birth date), or add noise. Then test three things: can someone single out one person, link records of one person, or draw conclusions about a person? Delete the original data if it is no longer needed.

## Architecture

```text
Personal data → combine, generalise or add noise → test for recognisable persons → share
```

## Advantages

- The [[GDPR]] does not apply to data that is really anonymous.
- It can be kept and shared without limits on time.

## Disadvantages

- Detail is lost, and cannot come back.
- Records of one person cannot be followed over time.

## Risks

- Removing names is taken for anonymisation, while the rest still points to a person.
- Data that is anonymous today can become recognisable through data that is published later.

## When to Use

- Totals and patterns are enough for the purpose.

## When Not to Use

- The purpose needs records per person → [[Pseudonymisation]].

## Alternatives

[[Pseudonymisation]], or deleting the data.

## Examples

- A city publishes the number of care users per district and age group, and leaves out groups with fewer than ten people.

## Related Decisions

- [[Select Retention and Archiving Approach]]
- [[Select Personal Data Protection Technique]]
