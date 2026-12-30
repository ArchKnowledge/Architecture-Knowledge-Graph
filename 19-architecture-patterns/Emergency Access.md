---
id: DA-PAT-0128
type: pattern
title: Emergency Access
domain: Data Security & Privacy
layer:
- business
- logical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-30
updated: 2026-12-30
sources:
  - "United States, 45 CFR 164.312 Technical safeguards (HIPAA Security Rule), https://www.law.cornell.edu/cfr/text/45/164.312"
  - "Regulation (EU) 2025/327 on the European Health Data Space, Articles 9, 10 and 105, https://eur-lex.europa.eu/eli/reg/2025/327/oj"
evidence:
  - {type: source-check, ref: "45 CFR 164.312(a)(2)(ii)", date: 2026-12-30, note: "Grade A for health data in the United States, grade C elsewhere. Supports: a procedure for getting necessary health information during an emergency is required. The check afterwards is our own addition. Read on the site of the Legal Information Institute. Checked by an AI assistant."}
  - {type: source-check, ref: "Regulation (EU) 2025/327, Articles 9, 10 and 105", date: 2026-12-30, note: "Grade A for health data in the EU. Supports: people can see who accessed their record and when; and countries may allow access to protect vital interests, also when a patient has opted out. Applies in steps from 26 March 2029. Read in the text of the EU Publications Office. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/209", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Let people open data in an emergency that they normally may not see, record it, and check it afterwards.
aliases:
- Break Glass
- Break-Glass Access
realizes:
- '[[Data Access Control]]'
no_example_product: It is a way of working with rules, a record and a check. Many systems have a function for it.
---

# Emergency Access

## Problem

Access rules are never complete. When a patient is unconscious, a doctor who does not treat this patient still needs the file now.

## Context

Places where refusing access at a bad moment harms people: hospitals, emergency services, control rooms.

## Forces

- Help at once vs. nobody looking around without a reason.

## Solution

Give certain roles a way to open a record outside the normal rules. Ask for a reason, warn that it is recorded, and end the access after a short time. Report each use to the owner of the data, and check every one afterwards. Let people see who opened their own record, where the law asks for it or where it helps trust. If it happens often, the normal rules are wrong.

## Architecture

```text
Access refused → "emergency" + reason → access for a short time → record → check afterwards
```

## Advantages

- The normal rules can be strict, because there is a way out.

## Disadvantages

- Somebody has to check every use.

## Risks

- It becomes a habit, because it is quicker than asking for access.
- Nobody checks, so everyone can see everything. Without a check afterwards, do not start with it.

## When to Use

- People can be harmed when access is refused at the wrong moment.

## When Not to Use

- Waiting for permission only costs time. Make a quick way to ask for access instead.

## Alternatives

Somebody who can give access day and night.

## Examples

- An ambulance nurse opens the file of an unknown patient and gives a reason. The privacy team looks at all such cases each week.

## Related Decisions

- [[Select Data Access Model]]
