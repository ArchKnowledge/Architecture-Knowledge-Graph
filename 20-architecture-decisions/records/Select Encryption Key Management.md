---
id: DA-ADR-0036
type: decision
title: Select Encryption Key Management
domain: Data Security & Privacy
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.1
created: 2026-12-24
updated: 2026-12-31
sources:
  - "NIST, NIST Releases First 3 Finalized Post-Quantum Encryption Standards, 2024, https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards"
  - "European Data Protection Board, Recommendations 01/2020 on supplementary measures, version 2.0, 2021, https://www.edpb.europa.eu/system/files/2021-06/edpb_recommendations_202001vo.2.0_supplementarymeasurestransferstools_en.pdf"
evidence:
  - {type: source-check, ref: "NIST, news of 13 August 2024", date: 2026-12-30, note: "Grade A for the standards. Supports: three methods that withstand quantum computers are final, and the change should start as soon as possible. To begin with data that stays secret longest is our own advice. Checked by an AI assistant."}
  - {type: source-check, ref: "EDPB, Recommendations 01/2020, paragraph 84 and paragraphs 93 to 97", date: 2026-12-30, note: "Grade A for the view of the regulators. Supports: encryption before sending with keys held by the sender is effective for storage. For a supplier that needs readable data they cannot think of an effective technical measure. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/189", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/273", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Reusable decision record for choosing who looks after the keys with which stored data is encrypted.
aliases:
- Encryption Key Strategy
- Customer-Managed or Platform Keys
decision_status: proposed
decided-by:
- '[[Security Architect]]'
supported-by:
- '[[Encryption Key Management Decision Tree]]'
decides:
- '[[Data Protection by Design]]'
---

# Select Encryption Key Management

## Context

Stored data is encrypted. Who has the key decides who can read the data, and who can lose it. Decision archetype, per kind of data.

## Problem

Who makes, keeps and blocks the keys?

## Options

1. [[Keys Managed by the Platform]]
2. [[Own Keys in the Key Service]]
3. [[Keys Kept Outside the Platform]]
4. [[Encryption Before Storing]]

Option 1 is the minimum for all data. Choose one of the others only for the data that needs it. Not an option: [[Key Stored Beside the Data]].

## Evaluation Criteria

The supplier cannot read the data; you can block access; small chance of losing the key; functions of the store keep working; little work.

## Trade-offs

More control means more ways to lock yourself out. In options 1 to 3 the platform handles readable data while it works. Only option 4 prevents that, and then most stores can no longer search the field.

## Decision

Pending — per kind of data. The [[Security Architect]] decides, with the [[Data Owner]] and, for personal data, the [[Privacy Specialist]].

## Consequences

- For options 2 to 4, somebody looks after the keys: rights, a log, replacing them, and practising a loss.
- Access rights stay necessary in every option; see [[Select Data Access Model]].
- The encryption method can be replaced later without rebuilding the application. Quantum computers may break some of today's methods, and NIST advises to start moving to new ones as soon as possible. Write down which method protects which data, and begin with data that must stay secret for many years.

## Assumptions

- Data on its way is also encrypted. That does not depend on this choice.

## Constraints

- Laws and contracts can prescribe where keys are, how strong they are, or which equipment is used.
- Personal data in a country outside the EEA where the government can demand too much access: the European privacy regulators see strong encryption before sending as an effective measure for storage, if only you hold the keys, or somebody you trust in the EEA or in a country with equal protection. If the supplier has to work with readable data, they know no technical measure that is enough.

## Related Architecture

- [[Select Personal Data Protection Technique]]: first see whether you need the data in readable form at all.
- [[Crypto-Shredding]]: deleting data by destroying its key.

## Open Questions

- May you send this personal data outside the EEA? The constraint above is a summary of advice by the regulators, and no legal advice. Ask the [[Privacy Specialist]] or a lawyer.
- Not covered: methods that calculate with encrypted data, and equipment that also shields data during the work.
