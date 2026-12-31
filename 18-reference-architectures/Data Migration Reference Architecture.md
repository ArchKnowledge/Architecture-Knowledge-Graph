---
id: DA-RAR-0004
type: reference-architecture
title: Data Migration Reference Architecture
domain: Data Migration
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
version: 0.3.0
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Prudential Regulation Authority and Financial Conduct Authority, Final Notice to TSB Bank plc, 20 December 2022, https://www.fca.org.uk/publication/final-notices/tsb-bank-plc-2022.pdf"
  - "Microsoft, Cloud Adoption Framework, Migration execution, https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/migrate/execute-migration"
  - "Ian Cartwright, Rob Horn and James Lewis, Patterns of Legacy Displacement, https://martinfowler.com/articles/patterns-legacy-displacement/"
  - "PostgreSQL documentation, Logical Replication, Restrictions, https://www.postgresql.org/docs/current/logical-replication-restrictions.html"
evidence:
  - {type: source-check, ref: "Final Notice 2022, paragraphs 2.28, 4.46 to 4.50", date: 2026-12-24, note: "Grade B, a finding of a public authority. Supports the phases: understand the sources, map, cleanse, extract, transform and load, test these steps, rehearse, and go live. In a single move without a way back, the plans for several incidents at once were not good enough. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Migration execution", date: 2026-12-24, note: "Grade C, a vendor on a subject wider than its product. Supports: stop or synchronise the source, move, check before users return, and agree beforehand who decides to continue or go back. Checked by an AI assistant."}
  - {type: source-check, ref: "Patterns of Legacy Displacement", date: 2026-12-24, note: "Grade C, named authors. Supports: agree on the goal first, break the move into parts, and use temporary building blocks that are removed afterwards. Checked by an AI assistant."}
  - {type: source-check, ref: "PostgreSQL documentation, Logical Replication, Restrictions", date: 2026-12-30, note: "Grade A for this product. Supports: changes of number counters are not passed on, so they have to be set before the switch. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/229", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/273", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Reference architecture for moving data to a new system, with a repeatable run, checks between the steps, a comparison with the source and a way back.
aliases:
- Data Migration Factory
realizes:
- '[[Data Migration]]'
has-part:
- '[[Data Quality Gate]]'
- '[[Repeatable Load Step]]'
governed-by:
- '[[Data Owner]]'
constrained-by:
- '[[Migration Is Reconciled]]'
---

# Data Migration Reference Architecture

## Purpose

Move data to a new system in such a way that you can run the move again and again, prove that everything arrived, and go back if it did not.

## Scope

One move from one or more old systems to a new one, all at once or in parts. Links that stay after the move belong to [[Data Integration]].

## Context

An old system is replaced. Its data has grown over many years, and the documentation is incomplete. The move is done once for real, but practised many times before.

## Architecture

```text
old system
   │ 1 copy, change nothing
   ▼
landing area ──2 look──► profile: what is really in it?
   │ 3 check and translate (rules in version control)
   ▼
prepared data ──► set aside: records that break a rule ──► owner decides
   │ 4 load, can be repeated
   ▼
new system
   │ 5 compare with the old system: numbers, totals, samples
   ▼
6 go or stop ──► users switch      or      back to the old system
```

## Components

| Component | Task |
|---|---|
| Landing area | keeps an unchanged copy of each run, so that you can explain every difference |
| Profile | shows what is really in the data; without it, see [[Migration Without Data Profiling]] |
| Translation rules | say per field where it comes from and how it changes, as files in version control |
| [[Data Quality Gate]] | stops records that break a rule, before they reach the new system |
| [[Repeatable Load Step]] | gives the same result when it runs again |
| Comparison | proves completeness; see [[Migration Is Reconciled]] |
| Run list | the steps of the real move, with times, names, setting the counters that give out new numbers, and the moment after which there is no way back |

## Interfaces

- With the old system: read only.
- With the new system: preferably the way in that the supplier offers, and not directly into its tables.
- With other systems: a list of every link that has to switch as well.

## Data Flows

1. Copy the data out of the old system.
2. Profile it, and discuss surprises with the [[Data Owner]].
3. Check and translate.
4. Load.
5. Compare.
6. Decide to go or stop.

Repeat 1 to 5 in every rehearsal, with the real amount of data. When the move goes in parts, or when hardly any downtime is possible, keep both systems equal in the meantime with [[Change Data Capture]].

## Governance

- The [[Data Owner]] decides about records that do not fit, and signs the comparison.
- Agree beforehand which differences are acceptable, and who says "go".
- Write down for each rule who approved it.

## Security

- The landing area holds a full copy of the data, often with personal data. Give it the same protection as the old system, and delete it on an agreed date.
- Rehearsals use real data or data without persons; see [[Select Personal Data Protection Technique]].

## Operational Considerations

- Measure the time of each step in every rehearsal. The last rehearsal has to fit in the time that you have.
- Test also that the new system can carry the real number of users, and not only that the data is right.
- Have extra people ready after the switch, and plan for several problems at the same time.

## Variants

- All at once: [[Big Bang Data Migration]].
- In parts: [[Phased Data Migration]].
- All at once, after the new system has kept up with the old one for a while: [[Migration with a Running Copy]].
- For very little data, none of this is needed: a [[Small Job by Hand]] is enough.
- Old data not moved, but kept in a [[Separate Archive]].

The choice is made in [[Select Data Migration Approach]].

## Trade-offs

Building a repeatable run costs more at the start than a one-time script. It pays off at the second rehearsal, and when the real move has to be stopped halfway.

## Implementation Considerations

- Start with the profile, and practise with a difficult group of records. When the move goes in parts, go live first with a small and simple part.
- Change as little as possible in both systems shortly before the move. Otherwise the last rehearsal no longer matches the real move.
- Take a backup of the new system just before the real move; see [[Select Backup and Recovery Approach]].
- Set a date on which the old system and all temporary parts are switched off.

A warning from practice: in 2018 a British bank moved nearly everything in one weekend. After going live it could not return to the old platform, and it was not prepared for several incidents at once. The regulators later wrote that planning, testing, risk management and outsourcing had fallen short.
