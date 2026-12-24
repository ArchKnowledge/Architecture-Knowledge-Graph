---
id: DA-PAT-0051
type: pattern
title: Key-Value Store
domain: Data Platforms
layer:
- physical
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
updated: 2026-12-24
review_cycle: annual
review_date: 2027-11-01
sources:
  - "Microsoft, Understand data models, Azure Architecture Center, page dated 2025-08-21, https://learn.microsoft.com/en-us/azure/architecture/data-guide/technology-choices/understand-data-store-models"
  - "AWS, Choosing an AWS database service, AWS decision guide, https://docs.aws.amazon.com/decision-guides/latest/decision-guides/databases-on-aws-how-to-choose.html"
  - "AWS, Amazon DynamoDB Developer Guide, NoSQL design, https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-general-nosql-design.html"
evidence:
  - {type: source-check, ref: "Microsoft, Understand data models", date: 2026-12-24, note: "Grade A for Azure services, grade C in general. Supports: simple, fast and easy to spread over servers; finding items by their content needs another design. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, Choosing an AWS database service", date: 2026-12-24, note: "Grade A for AWS services, grade C in general. Supports: for applications that find items by key and combine nothing, such as sessions and shopping carts. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, NoSQL design for DynamoDB", date: 2026-12-24, note: "Grade A for DynamoDB. Supports: know the questions before you design the data. Checked by an AI assistant."}
summary: Keep every value under one key, and get it back very fast with that key.
realizes:
- '[[Data Store]]'
aliases:
- Key-Value Database
- Cache Store
---

# Key-Value Store

## Problem

An application gets single items by their key, very often, and each answer must come within milliseconds.

## Context

Sessions, shopping carts, settings, and copies of answers that take long to compute.

## Forces

- Speed at any size vs. only one kind of question.

## Solution

Store each value under a key that the application always knows. The store does not look inside the value. Decide first whether this is a copy that may get lost, or the only place where the data is. That decides how it must be saved and backed up.

## Architecture

```text
key "cart:8841" → value { ... }     no other way to find it
```

## Advantages

- Very fast, also with many users.
- Easy to spread over many servers.

## Disadvantages

- "Which carts contain product X?" cannot be answered without an extra index.

## Risks

- New questions come later, and the design has to start again.
- A copy is out of date, and nobody decided how old it may be.

## When to Use

- The application always knows the key, and speed or numbers are too much for the existing database.

## When Not to Use

- People search on other fields → [[Relational Database]] or [[Document Database]].

## Alternatives

A table with one key in a [[Relational Database]].

## Examples

- A web shop keeps shopping carts under the number of the session.

## Related Decisions

- [[Select Data Store]]
