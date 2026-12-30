---
id: DA-PAT-0061
type: pattern
title: Compatible Changes Only
domain: Data Integration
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
  - "Google, AIP-180 Backwards compatibility, https://google.aip.dev/180"
  - "Confluent, Schema evolution and compatibility, https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html"
  - "Google, Protocol Buffers language guide (proto3), https://protobuf.dev/programming-guides/proto3/"
evidence:
  - {type: source-check, ref: "Google, AIP-180", date: 2026-12-24, note: "Grade C, a company about its own rules. Supports: within a version, fields may be added but not removed, renamed or given another type. Checked by an AI assistant."}
  - {type: source-check, ref: "Confluent, Schema evolution and compatibility", date: 2026-12-24, note: "Grade A for Confluent Schema Registry, grade C in general. Supports: a tool can check each new structure against earlier ones, and refuse it before anyone uses it. Checked by an AI assistant."}
  - {type: source-check, ref: "Google, Protocol Buffers language guide", date: 2026-12-24, note: "Grade A for Protocol Buffers. Supports: never use the number of a removed field again. Checked by an AI assistant."}
  - {type: source-check, ref: "Google, AIP-180, on new values in a list", date: 2026-12-30, note: "Grade C, a company about its own rules. Supports: user code may not handle new values well, so document that they can be added and be careful. Checked by an AI assistant."}
  - {type: source-check, ref: "Confluent, Schema evolution, on the order of upgrades", date: 2026-12-30, note: "Grade A for Confluent Schema Registry. Supports: the kind of compatibility decides whether consumers or producers have to be upgraded first. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/205", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Change shared data only in ways that existing users do not notice, and let a tool refuse the rest.
realizes:
- '[[Compatible Change]]'
supports:
- '[[Data Contract]]'
mitigates:
- '[[Unannounced Breaking Change]]'
aliases:
- Additive Change
- Backward-Compatible Change
- Schema Compatibility Check
---

# Compatible Changes Only

## Problem

Shared data has to change regularly, and nobody wants to ask all users for permission each time.

## Context

Tables, files, messages and interfaces that others use.

## Forces

- Changing fast vs. never disturbing the users.
- A clean structure vs. fields that have to stay.

## Solution

Agree that a change may only add things that users can ignore. A new field is optional or has a default value. A field is never removed, renamed or given another meaning. Let a tool compare each new structure with the earlier ones, and stop the change if it breaks a rule. A person checks whether the meaning stays the same, because a tool cannot see that. Also agree who changes first. That depends on what the tool guards: if new readers can read old data, the readers go first; if old readers can read new data, the sender goes first.

## Architecture

```text
New structure → compare with earlier ones → only additions → publish
                                          ↘ something else → stop, and choose another way
```

## Advantages

- Users do not have to do anything.
- No meeting is needed for small changes.

## Disadvantages

- Old fields stay, so the structure gets less clear over the years.

## Risks

- The tool checks only the structure, and a changed meaning slips through. [[Shared Data Change Example]] shows how to put it before a person.
- Optional fields are never filled in, because nothing asks for them.
- A new value in a list, such as a new status, also breaks programs that know only the old values. Tell users beforehand that values can be added; see [[Tolerant Reader]].

## When to Use

- For every change where this is possible. It is the cheapest way.

## When Not to Use

- The structure is wrong, and adding a field does not repair it → [[Parallel Change]].

## Alternatives

[[Parallel Change]], [[Versions Side by Side]].

## Examples

- A team adds "delivery window" to its order messages. Programs that do not know the field ignore it.

## Related Decisions

- [[Select Schema Change Policy]]
