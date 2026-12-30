---
id: DA-PAT-0020
type: pattern
title: Role-Based Access Control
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
  - "Sandhu, Coyne, Feinstein & Youman, Role-Based Access Control Models, IEEE Computer 29(2), 1996, https://csrc.nist.gov/csrc/media/projects/role-based-access-control/documents/sandhu96.pdf"
evidence:
  - {type: source-check, ref: "Sandhu et al. 1996, section 1", date: 2026-12-23, note: "Grade B. Supports: permissions belong to roles and people get roles; this simplifies management, because roles change less often than people. Checked by an AI assistant."}
  - {type: source-check, ref: "Sandhu et al. 1996, on roles that exclude each other", date: 2026-12-30, note: "Grade B. Supports: two roles can be set to exclude each other, so that one person cannot have both. The link with the staff system and the yearly check are our own advice. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/209", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Give permissions to roles that follow from a job, and give people roles instead of separate permissions.
aliases:
- RBAC
supports:
- '[[Security Classification Control]]'
realizes:
- '[[Data Access Control]]'
---

# Role-Based Access Control

## Problem

Permissions given to each person separately cannot be kept up to date or explained.

## Context

Organisations with stable job functions, and data sets that a whole function may use.

## Forces

- Simple management vs. precise access.
- Few, understandable roles vs. exceptions for single cases.

## Solution

Define a role for each job function, for example claims handler. Give permissions to the role and roles to people. Remove a role automatically when someone changes jobs, for example from the staff system, and check the list each year. Make roles exclude each other where one person must not do both, such as entering and approving payments.

## Architecture

```text
Person → role → permission → data set
```

## Advantages

- Easy to explain and to review: a list of roles, and who has them.
- A new colleague gets the right access with one or two roles.
- Almost every database and platform supports it.

## Disadvantages

- A role does not know which records someone may see, such as only their own region.
- Exceptions lead to extra roles.

## Risks

- With a role for every combination of job, region and classification, nobody can oversee the roles any more.
- People collect roles when they change jobs and keep the old ones.

## When to Use

- Access follows from someone's job.

## When Not to Use

- Access depends on properties of each record or on the situation, in more combinations than you can oversee as roles → [[Attribute-Based Access Control]]. For a few combinations, roles with some rules on records are enough.

## Alternatives

[[Attribute-Based Access Control]]. Many organisations combine them: roles for the data set, and attributes for the records in it.

## Examples

- Claims handlers may read all claims; marketing may not.

## Related Decisions

- [[Select Data Access Model]]
