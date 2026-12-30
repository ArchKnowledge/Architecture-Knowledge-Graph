---
id: DA-ADR-0042
type: decision
title: Select Backup and Recovery Approach
domain: Data Lifecycle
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
version: 0.2.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "Regulation (EU) 2022/2554 (DORA), article 11 Response and recovery, https://www.digital-operational-resilience-act.com/Article_11.html"
  - "CISA, StopRansomware Guide, https://www.cisa.gov/stopransomware/ransomware-guide"
evidence:
  - {type: source-check, ref: "DORA, article 11(6)", date: 2026-12-30, note: "Grade A for financial organisations in the EU, read on a site that copies the law. Supports: test the plans at least once a year, and when systems for critical functions change a lot. Using it as a minimum for others is our own advice. Checked by an AI assistant."}
  - {type: source-check, ref: "CISA, StopRansomware Guide, recovery", date: 2026-12-30, note: "Grade B, a government agency. Supports: do not infect clean systems again during recovery. That the backup has to be older than the attack is our own addition. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/193", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
summary: Reusable decision record for choosing how to get data back after a mistake, a failure or an attack.
aliases:
- Backup Strategy
- Disaster Recovery Decision
decision_status: proposed
decided-by:
- '[[Solution Architect]]'
supported-by:
- '[[Backup and Recovery Decision Tree]]'
decides:
- '[[Recovery Objectives]]'
---

# Select Backup and Recovery Approach

## Context

Sooner or later, data is lost. Somebody makes a mistake, equipment fails, or an attacker gets in. What do you have on that day? Decision archetype, for one set of data or one system at a time.

## Problem

How do we get the data back, how much of it, and how fast?

## Options

1. [[Backup Kept Apart]]
2. [[Recovery to Any Moment]]
3. [[Standby Copy That Takes Over]], beside 1 or 2
4. [[Rebuild From the Source]]

Not an option: [[A Second Copy Instead of a Backup]].

## Evaluation Criteria

Helps against mistakes and attackers; loses little; works again quickly; low costs; easy to practise.

## Trade-offs

A backup and a standby copy solve different problems. The backup brings back what was lost by mistake. The standby copy keeps people working when equipment fails. Many systems need the first, and few need both.

## Decision

Pending — per system. First let the [[Data Owner]] set the [[Recovery Objectives]]. Then the [[Solution Architect]] chooses, together with the people who will do the recovery.

## Consequences

- Practise the recovery at least once a year and after every big change, and write down how long it took. The EU requires this of the financial sector, and it is a sensible minimum for others. Practise more often when much depends on it.
- After an attack, do not restore straight away. First make sure that the attacker is out, that the system you restore to is clean, and that the backup was made before the attack.
- Write down who decides to switch over or restore, also at night.

## Assumptions

- The data is worth recovering. Data that nobody needs can be deleted; see [[Select Retention and Archiving Approach]].

## Constraints

- Contracts and laws can require a certain recovery time, for example for banks and hospitals. This record does not list them.
- Backups contain personal data too, and need the same protection as the system.

## Related Architecture

- [[Select Encryption Key Management]]: without the key, a backup is worthless.
- [[Select Cloud or Own Data Centre]]

## Open Questions

None at the moment.
