---
id: DA-PAT-0120
type: pattern
title: Backup Kept Apart
domain: Data Lifecycle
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
  - "CISA, StopRansomware Guide, https://www.cisa.gov/stopransomware/ransomware-guide"
  - "UK National Cyber Security Centre, Principles for ransomware-resistant cloud backups, https://www.ncsc.gov.uk/guidance/principles-for-ransomware-resistant-cloud-backups"
  - "Google, Site Reliability Engineering, chapter 26, Data integrity, https://sre.google/sre-book/data-integrity/"
  - "EDPB, Coordinated Enforcement Action, implementation of the right to erasure by controllers, 2026, section 4.2.6, https://www.edpb.europa.eu/system/files/2026-02/edpb_cef-report_2025_right-to-erasure_en.pdf"
evidence:
  - {type: source-check, ref: "CISA, StopRansomware Guide, preparation", date: 2026-12-24, note: "Grade B, a government agency. Supports: keep backups offline and encrypted, and test them regularly, because attackers look for backups that they can reach. Checked by an AI assistant."}
  - {type: source-check, ref: "NCSC, Principles for ransomware-resistant cloud backups", date: 2026-12-24, note: "Grade B, a government agency. Supports: nobody should be able to change or delete a backup before its end date, and older versions stay usable when later ones are damaged. Checked by an AI assistant."}
  - {type: source-check, ref: "Google, Site Reliability Engineering, chapter 26", date: 2026-12-24, note: "Grade C, one company about its own practice. Supports: the goal is to recover data, and not to make backups. Checked by an AI assistant."}
  - {type: source-check, ref: "EDPB, report on the right to erasure, section 4.2.6", date: 2026-12-30, note: "Grade B, the joint privacy authorities of the EU. Supports: who does not delete from backups should keep track of requests and carry them out on restored systems, as much as possible. Further guidance may follow. Checked by an AI assistant."}
  - {type: source-check, ref: "CISA, StopRansomware Guide, on the plan", date: 2026-12-30, note: "Grade B, a government agency. Supports: keep a paper copy and an offline version of the plan for incidents. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/213", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Copy the data at fixed times to a place that an accident or attacker in the first place cannot reach.
realizes:
- '[[Recovery Objectives]]'
aliases:
- Offline Backup
- Immutable Backup
---

# Backup Kept Apart

## Problem

A mistake, a failure or an attacker destroys data, and the copy was in the same place.

## Context

All data that you cannot build again.

## Forces

- Copy often vs. storage and time.
- Easy to reach for recovery vs. out of reach for an attacker.

## Solution

Make a copy at fixed times. Keep it in another place, under another account with its own rights. Make sure that nobody, administrators included, can change or delete it before its end date. Keep several versions, because damage is often found days later. Encrypt the copy, and keep the key somewhere else. Restore a copy as a test at least once a year, and measure how long that takes. Keep the recovery plan on paper or offline too.

Include cloud software, such as e-mail or customer management. Check what the supplier can restore and for how long, and make your own copy when that is not enough.

## Architecture

```text
system ──each night──► backup in another account: Mon, Tue, Wed ... (cannot be deleted)
                              │
                              └──each quarter──► test: restore, compare, measure the time
```

## Advantages

- Helps against mistakes, failures and attackers.
- Simple, and offered by nearly every platform.

## Disadvantages

- Changes since the last copy are lost.
- Restoring a large set can take hours or days.

## Risks

- The copy turns out to be incomplete on the day that you need it. Only a test shows that.
- Deleted personal data comes back with a restore. Keep a list of the requests for deletion outside the backup, with as little personal data as possible, and carry them out again after each restore.
- After an attack, a backup can contain the attacker's software too. Check it in a separate, clean place first.

## When to Use

- Always, for data that cannot be built again. The other patterns come beside it.

## When Not to Use

- As the only measure when losing a day of changes is too much → [[Recovery to Any Moment]].

## Alternatives

[[Rebuild From the Source]] for derived data.

## Examples

- A school copies its records each night to another supplier, and restores one class every quarter.

## Related Decisions

- [[Select Backup and Recovery Approach]]
