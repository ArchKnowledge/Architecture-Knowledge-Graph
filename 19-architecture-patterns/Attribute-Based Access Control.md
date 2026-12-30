---
id: DA-PAT-0021
type: pattern
title: Attribute-Based Access Control
domain: Data Security & Privacy
layer:
- logical
- technical
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-23
updated: 2026-12-30
sources:
  - "NIST SP 800-162, Guide to Attribute Based Access Control (ABAC) Definition and Considerations, https://csrc.nist.gov/pubs/sp/800/162/upd2/final"
  - "NIST, Computer Security Resource Center Glossary, policy-based access control, https://csrc.nist.gov/glossary/term/policy_based_access_control"
evidence:
  - {type: source-check, ref: "NIST SP 800-162, abstract, and its definition in the NIST glossary", date: 2026-12-23, note: "Grade B. Supports: access is decided by comparing attributes of the user, the data and the circumstances with rules. Only the abstract and the glossary were read, not the whole guide. Checked by an AI assistant."}
  - {type: source-check, ref: "NIST glossary, policy-based access control", date: 2026-12-30, note: "Grade B. Supports only that several definitions exist. The choice for this knowledge base is our own. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/209", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked. The reviewer settled how this knowledge base uses the name policy-based."}
summary: Decide on access with rules that compare properties of the user, the data and the situation.
aliases:
- ABAC
depends-on:
- '[[Security Classification Control]]'
realizes:
- '[[Data Access Control]]'
---

# Attribute-Based Access Control

## Problem

Who may see a record depends on the record itself, such as its region or classification. A role for every combination cannot be managed.

## Context

Data sets shared by many departments, regions or companies, with rules per record.

## Forces

- Precise access vs. rules that people still understand.
- Rules in one place vs. speed of every query.

## Solution

Record properties of users (department, region) and of data (region, classification). Write rules that compare them, for example "a handler sees claims from their own region". A central component evaluates the rules for each request. When a property is missing, it refuses access. Where that can harm somebody, such as in care, offer [[Emergency Access]].

This pattern is about what decides: properties. "Policy-based access control" means something else here: managing the rules in one place, as a policy, whichever pattern the rules follow. Others use that name in other ways.

## Architecture

```text
Request → rule check (user properties + data properties + situation) → allow or deny → data
```

## Advantages

- One rule replaces many roles.
- Access changes by itself when a property changes, for example when someone moves to another region.
- Rules can use the situation, such as the purpose or the time.

## Disadvantages

- It is harder to answer "who can see this record?", because the answer has to be calculated.
- Rules need testing and version control, like software.

## Risks

- Wrong or missing properties give wrong access. The quality of these properties becomes a security matter.
- Rules spread over several tools and start to differ.

## When to Use

- Access depends on properties of records, and there are many combinations.
- The properties are recorded reliably for both users and data.

## When Not to Use

- Access follows from the job alone → [[Role-Based Access Control]] is simpler.
- Data has no classification yet. Start with the [[Security Classification Control]].

## Alternatives

[[Role-Based Access Control]], with a few filters on records.

## Examples

- A group of hospitals shares one data set; staff see only the patients of their own hospital.

## Related Decisions

- [[Select Data Access Model]]
