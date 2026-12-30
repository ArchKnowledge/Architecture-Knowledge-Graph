---
id: DA-PAT-0127
type: pattern
title: Relationship-Based Access Control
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
created: 2026-12-30
updated: 2026-12-30
sources:
  - "OpenFGA, Authorization Concepts, https://openfga.dev/docs/authorization-concepts"
  - "Pang et al., Zanzibar: Google's Consistent, Global Authorization System, USENIX ATC 2019, https://www.usenix.org/system/files/atc19-pang.pdf"
evidence:
  - {type: source-check, ref: "OpenFGA, Authorization Concepts, relationship-based access control", date: 2026-12-30, note: "Grade C, because it is the documentation of a product that works this way. Supports: rules depend on relationships between users and objects, and between objects themselves; roles can be expressed in this way too. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "Pang et al. 2019, on the new enemy problem", date: 2026-12-30, note: "Grade B, a company about its own system in a reviewed paper. Supports: when changes in access are handled late or in the wrong order, somebody whose access has ended can see new content. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/209", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Decide on access by the link between a person and a record, such as a doctor and their own patients.
aliases:
- ReBAC
- Access by Relationship
realizes:
- '[[Data Access Control]]'
---

# Relationship-Based Access Control

## Problem

A doctor may only see the patients whom they treat. A role says that somebody is a doctor, but not whose doctor.

## Context

Care, case work, account management and shared documents: each record has its own people around it.

## Forces

- Exact access per record vs. links that must always be right.

## Solution

Record who has which link to which record: treats, handles, manages, is a member of. A rule says which link gives which access. Take the links from the process itself, such as an appointment or an assigned case, so that they start and end by themselves. Combine it with roles: the role says what somebody may do, the link says for which records.

## Architecture

```text
Person —treats→ patient —has→ file
Rule: who treats the patient may read the file
```

## Advantages

- Follows the work: a new case gives access, and a closed case takes it away.
- Links can be followed further, for example from a team to all its cases.

## Disadvantages

- Every check needs the current links.
- It is harder to list everyone who has access to a record.

## Risks

- Links that nobody ends give access for ever. Give them an end date.
- A link has ended, but the check still works with an old copy of the links. Somebody then sees information that was added afterwards. Make sure that ending a link works at once.
- Somebody has to help outside their own cases → [[Emergency Access]].

## When to Use

- The link with a person decides, and that link is recorded reliably.

## When Not to Use

- Shared properties decide, such as region or classification → [[Attribute-Based Access Control]].
- The job alone decides → [[Role-Based Access Control]].

## Alternatives

[[Attribute-Based Access Control]], [[Role-Based Access Control]].

## Examples

- A social worker sees the files of the families assigned to them, and loses access when a colleague takes over.

## Related Decisions

- [[Select Data Access Model]]
