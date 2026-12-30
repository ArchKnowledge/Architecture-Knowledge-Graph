---
id: DA-PAT-0105
type: pattern
title: Own Keys in the Key Service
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
  - "Amazon Web Services, AWS KMS concepts, https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html"
  - "UK National Cyber Security Centre, Choosing and configuring a KMS for secure key management in the cloud, https://www.ncsc.gov.uk/collection/cloud/understanding-cloud-services/choosing-and-configuring-a-kms-for-secure-key-management-in-the-cloud"
  - "Microsoft, Azure Key Vault soft-delete overview, https://learn.microsoft.com/en-us/azure/key-vault/general/soft-delete-overview"
  - "Amazon Web Services, Rotate AWS KMS keys, https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html"
evidence:
  - {type: source-check, ref: "Microsoft, Data encryption models", date: 2026-12-24, note: "Grade A for this platform. Supports: you control the key in the key service, while the platform still encrypts. Losing the key means losing the data. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS KMS, customer managed and AWS managed keys", date: 2026-12-24, note: "Grade A for this platform. Supports: own keys give full control over the life and use of a key, for a cost per month and per use. Checked by an AI assistant."}
  - {type: source-check, ref: "NCSC, Choosing and configuring a KMS", date: 2026-12-24, note: "Grade B, a government agency. Supports: rights per key, role and action; a log of each use; a waiting time before a key is really deleted. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Azure Key Vault soft-delete overview", date: 2026-12-30, note: "Grade A for this platform. Supports: the protection against permanently deleting a key during the waiting time is off by default, and is advised for keys that encrypt data. Checked by an AI assistant."}
  - {type: source-check, ref: "Amazon Web Services, Rotate AWS KMS keys", date: 2026-12-30, note: "Grade A for this platform. Supports: replacing a key does not encrypt existing data again, and does not help when a data key has leaked. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/211", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Make your own keys in the key service of the platform, and decide yourself who may use them and when they stop.
no_example_product: It uses a function of software that you already have.
realizes:
- '[[Data Protection by Design]]'
aliases:
- Customer-Managed Keys
- Bring Your Own Key
---

# Own Keys in the Key Service

## Problem

An auditor asks who used the key and who can block it. With the keys of the platform, you have no answer.

## Context

A cloud platform with a key service, and data that needs more care.

## Forces

- Control and evidence vs. the chance to lock yourself out.

## Solution

Make a key per system or kind of data in the key service. Give each application only the right to use its own key. Let other people manage keys than those who read the data. Log each use. Set a waiting time before a key is deleted, and check that nobody can skip it. On some platforms you have to turn that protection on. Practise what happens when a key is blocked.

## Architecture

```text
application → database → key service (your key, your rights, your log)
                              └─ block the key = data cannot be read
```

## Advantages

- You can block access to all data at once, also in copies that use the key.
- Shows who used which key and when.

## Disadvantages

- Costs money and work for every key.
- The platform still does the encryption, so it handles the data in readable form.

## Risks

- A deleted key means that the data is lost, also in the backups.
- A mistake in the rights stops the application.
- People think that a new key protects the old data. Replacing the main key does not always encrypt existing data again. If the key that encrypts the data itself has leaked, the data has to be encrypted again.

## When to Use

- A rule or customer asks for control over the keys, or for a log of their use.

## When Not to Use

- Nobody can look after keys → [[Keys Managed by the Platform]].
- The platform may never see the data → [[Encryption Before Storing]].

## Alternatives

[[Keys Managed by the Platform]]; [[Keys Kept Outside the Platform]].

## Examples

- An insurer has one key for each application with health data, and tests every year what happens when it is blocked.

## Related Decisions

- [[Select Encryption Key Management]]
