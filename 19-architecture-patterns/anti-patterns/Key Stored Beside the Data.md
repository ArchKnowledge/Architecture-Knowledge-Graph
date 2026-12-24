---
id: DA-APT-0023
type: anti-pattern
title: Key Stored Beside the Data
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
version: 0.1.0
created: 2026-12-24
updated: 2026-12-24
sources:
  - "OWASP, Cryptographic Storage Cheat Sheet, https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html"
evidence:
  - {type: source-check, ref: "OWASP, Cryptographic Storage Cheat Sheet", date: 2026-12-24, note: "Grade B. Supports: a key that locks another key has to be stored apart from it. When both are in the same place, an attacker probably gets both. Checked by an AI assistant."}
summary: The data is encrypted, but the key is in the same database, the same backup or the code.
aliases:
- Key in the Code
- Hard-Coded Key
mitigated-by:
- '[[Own Keys in the Key Service]]'
---

# Key Stored Beside the Data

## Problem

The lock is good, and the key hangs next to the door.

## Symptoms

- A key or password is in the source code, in a settings file or in a column.
- One backup contains both the data and the key.
- Nobody knows when the key was last replaced.

## Root Causes

- Encryption was a tick on a list.
- It was the quickest way to get the test working.

## Consequences

- Who steals the data has the key as well.
- The organisation thinks that a leak is harmless, and reacts too late.

## Detection

- Search the code and its history for keys.
- Restore a backup in an empty place. Can you read the data without anything else?

## Remediation

- Make a new key in a key service, and encrypt the data again.
- Treat the old key as leaked, also when you removed it from the code. The history still has it.
- Let a check stop code that contains a key.

## Alternative Patterns

[[Own Keys in the Key Service]]; [[Keys Managed by the Platform]].

## When It May Be Acceptable

With invented data on your own computer.
