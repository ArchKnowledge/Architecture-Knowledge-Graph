---
id: DA-PAT-0091
type: pattern
title: Partner Interface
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
version: 0.1.1
created: 2026-12-24
updated: 2026-12-26
sources:
  - "UK Government, API technical and data standards, https://www.gov.uk/guidance/gds-api-technical-and-data-standards"
evidence:
  - {type: source-check, ref: "GOV.UK, API technical and data standards", date: 2026-12-24, note: "Grade B. Supports: users prove who they are, get only the data they are allowed to see, and the use is limited and described; changes need care, because others build on it. Checked by an AI assistant."}
summary: Let the partner ask a question and get just the answer it is allowed to see.
no_example_product: It is an agreement between systems or teams, and works with any product.
realizes:
- '[[Data Integration]]'
governed-by:
- '[[Data Sharing Agreement]]'
aliases:
- Partner API
- Data Interface for Partners
---

# Partner Interface

## Problem

A partner needs one item at a time, such as the status of an order, and needs it now.

## Context

The partner has its own system and people who can connect it.

## Forces

- Little data per question vs. a service that always has to be available.

## Solution

Offer an interface that answers a few clear questions. Every partner signs in with its own identity, and sees only the records that are meant for it. Check that for each question, not only at the door. Limit the number of questions, and keep a record of who asked for what. Describe the interface, and announce changes; see [[Select Schema Change Policy]].

## Architecture

```text
Partner → question + own identity → interface: may this partner see this record? → answer
```

## Advantages

- No complete copy outside.
- You see who asks for what, and can stop it at once.

## Disadvantages

- It has to work day and night, and be maintained for every partner.
- Slow for large sets.

## Risks

- A partner changes a number in the question and sees the order of someone else.
- A partner asks for everything, one by one, and ends up with a copy after all.

## When to Use

- One item at a time, with a fresh answer.

## When Not to Use

- Whole sets for analysis → [[Live Data Share]] or [[File Exchange]].
- You want to tell the partner that something happened → [[Webhook]].

## Alternatives

[[Webhook]]; [[File Exchange]].

## Examples

- A shop asks a carrier where a parcel is.

## Related Decisions

- [[Select Data Sharing Between Organisations]]
