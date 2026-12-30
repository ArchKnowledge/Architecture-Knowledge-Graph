---
id: DA-PAT-0125
type: pattern
title: Synthetic Data
domain: Data Security & Privacy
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
created: 2026-12-30
updated: 2026-12-30
sources:
  - "European Data Protection Supervisor, TechSonar: Synthetic Data, https://www.edps.europa.eu/press-publications/publications/techsonar/synthetic-data_en"
  - "Stadler et al., Synthetic Data - Anonymisation Groundhog Day, arXiv:2011.07018v6, 2022, https://arxiv.org/abs/2011.07018"
  - "Eastlake & Panitz, RFC 2606 Reserved Top Level DNS Names, 1999, https://www.rfc-editor.org/rfc/rfc2606.html"
evidence:
  - {type: source-check, ref: "EDPS, TechSonar: Synthetic Data", date: 2026-12-30, note: "Grade B. Supports: synthetic data can be made from real data, from the knowledge of analysts, or from both; it can be used for software testing; it has to be assessed whether people can still be recognised in it; rare cases may be missing. Checked by an AI assistant."}
  - {type: source-check, ref: "Stadler et al., abstract", date: 2026-12-30, note: "Grade B. Supports: synthetic data that a model makes from real data does not give predictable protection, and what is lost cannot be predicted either. Only the abstract was read. Checked by an AI assistant."}
  - {type: source-check, ref: "RFC 2606", date: 2026-12-30, note: "Grade A for internet names. Supports: example.com, example.net and example.org are reserved as examples, and names that end in .test are reserved for testing. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/209", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Made-up records that look like real ones, so that software can be tested without data about real people.
aliases:
- Made-Up Test Data
- Artificial Data
realizes:
- '[[Data Protection by Design]]'
no_example_product: A small script that follows your own rules is enough to start. Tools exist, but none has been checked for this knowledge base yet.
---

# Synthetic Data

## Problem

Testers copy real customer data to a test system, where more people can see it and the protection is weaker.

## Context

Building, testing and showing software that works with personal data.

## Forces

- Test data that looks real vs. no real person in it.

## Solution

Make records from rules: which fields there are, which values are allowed, and how often they occur. Add the difficult cases on purpose, such as a missing birth date, a very long name or two addresses. Do not use real records as a starting point.

A model that learns from real data can make more lifelike records. Such records can still say something about real people, so test them as strictly as in [[Anonymisation]].

## Architecture

```text
Rules for fields and values + difficult cases → generator → test system
```

## Advantages

- Made from rules only, it contains no data about real people.
- You can make as much as you need, also cases that are rare in reality.

## Disadvantages

- It only contains the cases that somebody thought of.
- The rules have to change along with the software.

## Risks

- Data made from real data is called synthetic and therefore treated as safe, without a test.
- A made-up e-mail address or phone number belongs to somebody. Use values that are reserved for testing, such as addresses at `example.com`, and block sending from the test system.

## When to Use

- Building, testing and showing software.

## When Not to Use

- Conclusions about real people are needed → [[Anonymisation]] for totals, [[Pseudonymisation]] for records per person.

## Alternatives

[[Pseudonymisation]] of a small part of the real data, when a fault only shows up with real data. It stays personal data.

## Examples

- A municipality tests its new counter software with 5,000 made-up residents, among them people with two addresses and people without a surname.

## Related Decisions

- [[Select Personal Data Protection Technique]]
