---
id: DA-PAT-0107
type: pattern
title: Encryption Before Storing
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
  - "OWASP, Cryptographic Storage Cheat Sheet, https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html"
  - "Microsoft, Always Encrypted, https://learn.microsoft.com/en-us/sql/relational-databases/security/encryption/always-encrypted-database-engine"
  - "MongoDB, Queryable Encryption, https://www.mongodb.com/docs/manual/core/queryable-encryption/"
evidence:
  - {type: source-check, ref: "Microsoft, Data encryption models", date: 2026-12-24, note: "Grade A for this platform. Supports: with encryption by the application, the platform receives data that it cannot read, you look after the keys, and fewer functions of the cloud work. Checked by an AI assistant."}
  - {type: source-check, ref: "OWASP, Cryptographic Storage Cheat Sheet", date: 2026-12-24, note: "Grade B. Supports: the layer at which you encrypt decides what you are protected against. Encryption by hardware does not help against an attacker who enters the server from a distance. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Always Encrypted", date: 2026-12-30, note: "Grade A for SQL Server. Supports: fixed encrypted values allow searching for one exact value, but others may guess values from patterns. Checked by an AI assistant."}
  - {type: source-check, ref: "MongoDB, Queryable Encryption", date: 2026-12-30, note: "Grade A for MongoDB. Supports: a database can search encrypted fields for equal values and for ranges. Checked by an AI assistant."}
  - {type: source-check, ref: "OWASP, Cryptographic Storage Cheat Sheet, on replacing keys", date: 2026-12-30, note: "Grade B. Supports: the code and the steps to replace a key must be there before they are needed. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/211", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Let the application encrypt sensitive fields before it sends them to the store, so that the store never sees them.
realizes:
- '[[Data Protection by Design]]'
supports:
- '[[Crypto-Shredding]]'
aliases:
- Client-Side Encryption
- Application-Level Encryption
- Field-Level Encryption
---

# Encryption Before Storing

## Problem

The supplier of the store, or an administrator of the database, may not be able to read the data.

## Context

A few very sensitive fields, and an application that you can change.

## Forces

- Nobody else can read it vs. the store can do nothing with it.

## Solution

Choose only the fields that really need it. Encrypt them in the application with a tested library, and never with your own method. Use a separate key for the data, and lock that key with a main key that is kept elsewhere. Write down beforehand which searches and reports still have to work. Test replacing a key before you go live.

## Architecture

```text
application (encrypts, has the right to use the key) → unreadable field → store and backup
        └─ key in another system
```

## Advantages

- A stolen copy, a curious administrator and the supplier all see nothing.
- Works the same with every store.

## Disadvantages

- The store can do little with the field. Most stores cannot search, sort or add it up. Some databases can search encrypted fields, with limits. If equal values look equal after encryption, somebody can guess them from patterns.
- Every application that reads the field needs the key.

## Risks

- A lost key means lost data.
- Replacing a key or the method later is hard when nobody thought of it at the start. Save with each field which key and which method were used.

## When to Use

- The party that stores the data must not be able to read it.
- Deletion by destroying a key; see [[Crypto-Shredding]].

## When Not to Use

- People search or count on the field every day → [[Own Keys in the Key Service]] with strict rights.

## Alternatives

Do not store the field at all; [[Pseudonymisation]].

## Examples

- A care app encrypts the notes of the doctor on the phone, before they go to the server.

## Related Decisions

- [[Select Encryption Key Management]]
