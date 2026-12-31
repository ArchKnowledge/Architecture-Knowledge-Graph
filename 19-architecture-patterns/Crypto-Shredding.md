---
id: DA-PAT-0025
type: pattern
title: Crypto-Shredding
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
version: 0.2.1
created: 2026-12-23
updated: 2026-12-31
sources:
  - "EDPB, Guidelines 02/2025 on processing of personal data through blockchain technologies, version 2.0, adopted on 7 July 2026, https://www.edpb.europa.eu/system/files/2026-07/edpb_guidelines_202502_blockchain_v2_en.pdf"
  - "NIST, Computer Security Resource Center Glossary, Cryptographic Erase (from SP 800-88 Rev. 2), https://csrc.nist.gov/glossary/term/cryptographic_erase"
  - "NIST, SP 800-88 Rev. 2 Guidelines for Media Sanitization, 2025, https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf"
evidence:
  - {type: source-check, ref: "EDPB Guidelines 02/2025, version 2.0, the paragraphs on encryption and hashing of personal data", date: 2026-12-23, note: "Grade B. Supports: when the key is deleted, encrypted data becomes unintelligible, unless the key leaked or the encryption is broken later; encrypted personal data is still personal data. Written about blockchains. The final text says the same on this as the draft. Checked by an AI assistant."}
  - {type: source-check, ref: "NIST glossary, Cryptographic Erase", date: 2026-12-23, note: "Grade B. Supports: destroying the keys as a technique to make encrypted data unrecoverable. Defined for cleaning storage media, not for single persons in an event store. Checked by an AI assistant."}
  - {type: source-check, ref: "NIST SP 800-88 Rev. 2, on keys", date: 2026-12-30, note: "Grade B. Supports: it must be possible to remove all copies of the key, as an ISO standard also asks. Written for storage media, not for single persons in an event store. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/209", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/273", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Encrypt the data of each person with their own key, so that the data becomes unreadable everywhere once every copy of the key is destroyed.
aliases:
- Cryptographic Erasure
constrained-by:
- '[[GDPR]]'
supports:
- '[[Event Sourcing]]'
realizes:
- '[[Data Protection by Design]]'
no_example_product: It is a way to design your data or software, and works with any product.
---

# Crypto-Shredding

## Problem

A person asks for deletion, but their data is in a store where single records cannot be removed, such as an event store or a backup.

## Context

[[Event Sourcing]], append-only logs and backups with personal data.

## Forces

- A history that never changes vs. the duty to delete.
- One key per person vs. the work of managing many keys.

## Solution

Encrypt personal fields with a key per person before storing them. Keep the keys in a separate store where they can be deleted. To delete a person's data, destroy the key, also in every backup of the key store. Until the last copy is gone, the data can still be read. Leave personal data out of the store altogether where possible.

## Architecture

```text
Event → personal fields encrypted with the key of this person → append-only store
Key store (keys can be deleted) → delete the key and its backups → fields unreadable, also in copies of the data
```

## Advantages

- The history stays complete and in order.
- One action covers all copies and backups of the encrypted data.

## Disadvantages

- Every reader needs access to the key store, which becomes critical.
- Searching in encrypted fields is hard.
- It must be built in from the start. Data stored earlier without encryption stays readable.

## Risks

- A key that was copied or leaked makes the deletion worthless.
- Encryption can be broken in the future, while the data is still there.
- Read models and exports can hold readable copies that are forgotten.

## When to Use

- Personal data has to go into a store where single records cannot be deleted.

## When Not to Use

- Records can simply be deleted. That is safer and easier to prove.

## Alternatives

Keep personal data in a normal table and store only a reference in the event. [[Pseudonymisation]] works in a similar way.

## Examples

- An event store keeps `AddressChanged` with an encrypted address. After a valid request, the key of this person is destroyed.

## Related Decisions

- [[Select Retention and Archiving Approach]]
- [[Select Personal Data Protection Technique]]
- [[Select Encryption Key Management]]
- [[Select Historical Data Strategy]]

## Open Questions

- Does destroying the key count as erasure under article 17 of the [[GDPR]]? The EDPB calls encrypted personal data still personal data, and describes data as unintelligible once the key is gone, with conditions. Whether this is enough in a given case is a legal question for the [[Privacy Specialist]] and legal counsel.
