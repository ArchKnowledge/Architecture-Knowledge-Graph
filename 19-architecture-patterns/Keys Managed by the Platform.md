---
id: DA-PAT-0104
type: pattern
title: Keys Managed by the Platform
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
created: 2026-12-24
updated: 2026-12-30
sources:
  - "Microsoft, Data encryption models in Microsoft Azure, https://learn.microsoft.com/en-us/azure/security/fundamentals/encryption-models"
  - "UK National Cyber Security Centre, Choosing and configuring a KMS for secure key management in the cloud, https://www.ncsc.gov.uk/collection/cloud/understanding-cloud-services/choosing-and-configuring-a-kms-for-secure-key-management-in-the-cloud"
evidence:
  - {type: source-check, ref: "Microsoft, Data encryption models", date: 2026-12-24, note: "Grade A for this platform. Supports: encryption of stored data is on by default, with keys that the platform makes, replaces and backs up. The page says that this meets the essential need of most organisations. Checked by an AI assistant."}
  - {type: source-check, ref: "NCSC, Choosing and configuring a KMS", date: 2026-12-24, note: "Grade B, a government agency. Supports: use the key service of the platform when it meets your needs, and do not build your own. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Data encryption models, on connections", date: 2026-12-30, note: "Grade A for this platform. Supports: encryption of the connection is separate from the choice of a model for stored data, and is always advised. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/211", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Let the platform encrypt all stored data, and look after the keys by itself.
realizes:
- '[[Data Protection by Design]]'
aliases:
- Platform-Managed Keys
- Provider-Managed Keys
no_example_product: It uses a function of software that you already have.
---

# Keys Managed by the Platform

## Problem

Stored data must be encrypted, and nobody in the team is a specialist in keys.

## Context

A cloud platform, or a database product with encryption built in.

## Forces

- No work and no lost keys vs. no say over the keys.

## Solution

Check that encryption of stored data is on for every store, also for backups. Encrypt the connections too, because this option only protects stored data. Leave making, replacing and backing up keys to the platform. Control who may read the data with rights; see [[Data Access Control]].

## Architecture

```text
application → platform (encrypts, keeps the key) → disk and backup
```

## Advantages

- Nothing to set up, and no key that you can lose.
- All functions of the platform keep working.

## Disadvantages

- You cannot block a key yourself, or see each use of it.

## Risks

- False safety. It protects against a stolen disk. It does not protect against somebody who logs in with too many rights.

## When to Use

- Always, as the minimum.

## When Not to Use

- You must be able to block the key yourself → [[Own Keys in the Key Service]].

## Alternatives

[[Own Keys in the Key Service]].

## Examples

- A webshop stores its orders in a managed database, with the standard encryption.

## Related Decisions

- [[Select Encryption Key Management]]
