---
id: DA-PAT-0093
type: pattern
title: Data Clean Room
domain: Data Integration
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
  - "AWS, What is AWS Clean Rooms?, https://docs.aws.amazon.com/clean-rooms/latest/userguide/what-is.html"
  - "Google Cloud, Share sensitive data with data clean rooms, https://cloud.google.com/bigquery/docs/data-clean-rooms"
  - "NIST, SP 800-226 Guidelines for Evaluating Differential Privacy Guarantees, 2025, https://csrc.nist.gov/pubs/sp/800/226/final"
evidence:
  - {type: source-check, ref: "AWS, What is AWS Clean Rooms?", date: 2026-12-24, note: "Grade C, a supplier. Supports: organisations analyse their joint data without showing each other the records; rules limit the questions and the results, and every query is recorded. Checked by an AI assistant."}
  - {type: source-check, ref: "Google Cloud, Share sensitive data with data clean rooms", date: 2026-12-24, note: "Grade C, a supplier. Supports: only results come out, for example totals; the rules do not stop every clever query, so it is safer to allow only approved queries. Checked by an AI assistant."}
  - {type: source-check, ref: "NIST SP 800-226, abstract", date: 2026-12-30, note: "Grade A, a public standards body; only the abstract was read. Supports: differential privacy measures the loss of privacy, and there are common mistakes when it is put into practice. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/207", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Bring data of two organisations together in a closed environment, from which only agreed results come out.
realizes:
- '[[Data Integration]]'
governed-by:
- '[[Data Sharing Agreement]]'
aliases:
- Clean Room
---

# Data Clean Room

## Problem

Two organisations want to know something that needs data of both, but neither may or wants to show its records to the other.

## Context

A few clear questions, such as how many customers they share.

## Forces

- A useful answer vs. nobody recognisable in it.

## Solution

Use a closed environment that both sides trust. Agree beforehand which questions are allowed, and allow only those. Let only totals come out, and only when they cover enough people. Record each question. Test it by trying to find one person in the results yourself.

## Architecture

```text
Records of A ─┐
              ├→ closed environment → only approved questions → totals
Records of B ─┘
```

## Advantages

- Neither side sees the records of the other.
- What is possible is limited by technology, and not only by promises.

## Disadvantages

- It takes a lot of preparation for a few answers.
- Both sides often need the same supplier.

## Risks

- People call it anonymous, while clever combinations of questions still show one person. The suppliers say this themselves. Differential privacy is a method that puts a number on how much privacy is lost, but it is easily applied wrongly. Get help from somebody who knows it.
- Joining personal data is a use of personal data, also when only totals come out. The [[GDPR]] still applies.

## When to Use

- The answer needs data of both, and separate records may not be seen.

## When Not to Use

- Your own totals are enough. Then simply send those.

## Alternatives

A trusted third party that does the calculation; [[Pseudonymisation]] with an agreement.

## Examples

- A supermarket and a manufacturer learn how many buyers saw an advertisement, without exchanging customer lists.

## Related Decisions

- [[Select Data Sharing Between Organisations]]
