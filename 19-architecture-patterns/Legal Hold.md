---
id: DA-PAT-0076
type: pattern
title: Legal Hold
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
  - "AWS, Locking objects with Object Lock, Amazon S3 User Guide, https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html"
  - "United States, Federal Rules of Civil Procedure, Rule 37(e) with committee notes of 2006, https://www.law.cornell.edu/rules/frcp/rule_37"
  - "Regulation (EU) 2016/679 (GDPR), Official Journal of the European Union, https://eur-lex.europa.eu/eli/reg/2016/679/oj"
evidence:
  - {type: source-check, ref: "AWS, Object Lock", date: 2026-12-24, note: "Grade A for Amazon S3, grade C in general. Supports: a hold has no end date, stays until somebody lifts it, and is separate from the retention period. Checked by an AI assistant."}
  - {type: source-check, ref: "Rule 37(e), and the committee note of 2006 on litigation holds", date: 2026-12-24, note: "Grade A for federal courts in the United States only. Supports: whoever expects a court case has to take reasonable steps to keep the information, and may have to stop systems from deleting it. Checked by an AI assistant."}
  - {type: source-check, ref: "GDPR, article 5(1)(e) and article 17", date: 2026-12-24, note: "Grade A for personal data in the European Union. Supports: the right to deletion does not apply where the data is needed for legal claims. Article 17(3)(e), read in the text of the EU Publications Office. Checked by an AI assistant."}
  - {type: source-check, ref: "Federal Rules of Civil Procedure, Rule 37, committee notes of 2006", date: 2026-12-30, note: "Grade A for federal courts in the United States only. Supports: whoever has to keep information may have to change or stop functions of a system that delete it by themselves. Applying it to e-mail and chat is our own wording. Checked by an AI assistant."}
  - {type: source-check, ref: "Regulation (EU) 2016/679 (GDPR), Article 18", date: 2026-12-30, note: "Grade A for personal data in the European Union. Supports: a person can ask to restrict the use of data that they need for a legal claim, and it may then be stored but hardly used otherwise. Read in the text of the EU Publications Office. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/213", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Stop the deletion of data that is needed for a dispute or an investigation, until somebody lifts the stop.
realizes:
- '[[Retention Period]]'
constrained-by:
- '[[GDPR]]'
aliases:
- Litigation Hold
- Preservation Hold
- Deletion Stop
no_example_product: It is a way to plan the work. The tools are the ones that you already have.
---

# Legal Hold

## Problem

A court case starts, while a job deletes the e-mails that are about it.

## Context

Disputes, investigations by an authority, and audits.

## Forces

- Keeping evidence vs. deleting on time.

## Solution

Give each record, file or case a mark "on hold", with the reason, the person who set it and the date. Every job that deletes or changes data looks at this mark first. Stop automatic deletion in e-mail and chat as well. Hold only what the case is about. Ask every few months whether the hold is still needed. When it is lifted, the normal period applies again, and data that is past its end goes at once.

## Architecture

```text
Lawyer → hold on case 17 (reason, date) → deletion job skips case 17
Case closed → hold lifted → normal period applies again
```

## Advantages

- Evidence stays, while all other data is deleted as usual.
- You can show who decided it and why.

## Disadvantages

- Every system with a copy has to know about the hold.

## Risks

- A hold is set on everything "to be safe", and is never lifted.
- A copy in another system is deleted after all.
- Data on hold is used for other things. Limit who can see it. When a person asks you to keep their data for their own legal claim, the [[GDPR]] lets you do little more than store it.

## When to Use

- A dispute, investigation or audit is running, or is clearly expected.

## When Not to Use

- As a way to keep data that you would like to have for longer.

## Alternatives

Copy the data to a safe place for the case. That adds a copy that has to be deleted later.

## Examples

- After an accident, the insurer holds the photos and calls of this claim. Other claims are deleted on time.

## Related Decisions

- [[Select Retention and Archiving Approach]]
