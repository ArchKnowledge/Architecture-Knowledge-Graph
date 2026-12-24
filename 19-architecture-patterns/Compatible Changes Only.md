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
version: 0.1.1
created: 2026-12-24
updated: 2026-12-24
sources:
  - "Google, AIP-180 Backwards compatibility, https://google.aip.dev/180"
  - "Confluent, Schema evolution and compatibility, https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html"
  - "Google, Protocol Buffers language guide (proto3), https://protobuf.dev/programming-guides/proto3/"
evidence:
  - {type: source-check, ref: "Google, AIP-180", date: 2026-12-24, note: "Grade C, a company about its own rules. Supports: within a version, fields may be added but not removed, renamed or given another type. Checked by an AI assistant."}
  - {type: source-check, ref: "Confluent, Schema evolution and compatibility", date: 2026-12-24, note: "Grade A for Confluent Schema Registry, grade C in general. Supports: a tool can check each new structure against earlier ones, and refuse it before anyone uses it. Checked by an AI assistant."}
  - {type: source-check, ref: "Google, Protocol Buffers language guide", date: 2026-12-24, note: "Grade A for Protocol Buffers. Supports: never use the number of a removed field again. Checked by an AI assistant."}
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
no_example_product: It is an agreement between systems or teams, and works with any product.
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

Agree that a change may only add things that users can ignore. A new field is optional or has a default value. A field is never removed, renamed or given another meaning. Let a tool compare each new structure with the earlier ones, and stop the change if it breaks a rule. A person checks whether the meaning stays the same, because a tool cannot see that.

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

- The tool checks only the structure, and a changed meaning slips through.
- Optional fields are never filled in, because nothing asks for them.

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
