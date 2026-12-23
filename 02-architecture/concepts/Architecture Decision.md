---
id: DA-CON-0004
type: concept
title: Architecture Decision
domain: Architecture
layer:
- cross-layer
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
maturity: 3
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-29
sources:
  - "Harrison, Avgeriou & Zdun, Using Patterns to Capture Architectural Decisions, IEEE Software 24(4), 2007, https://doi.org/10.1109/MS.2007.124"
evidence:
  - {type: source-check, ref: "Harrison, Avgeriou & Zdun 2007, section Decisions and table 1, read in the publisher's version at pure.rug.nl", date: 2026-12-23, note: "Grade B. Supports: a decision that affects the architecture, documented with the issue, alternatives, assumptions, constraints and reasons. Not covered: recording it separately from the architecture documentation. Checked by an AI assistant."}
definition: A justified choice between alternatives that affects the structure, qualities or constraints of an architecture, recorded independently of the architecture documentation it shapes.
aliases:
- Architecture Decision Record
- ADR
governed-by:
- '[[Decision Approval Control]]'
- '[[Decision Rights Model]]'
constrained-by:
- '[[Architecture Decisions Are Traceable]]'
---

# Architecture Decision

## Definition

An Architecture Decision is a justified choice between alternatives that affects the structure, qualities or constraints of an architecture. It is recorded as a separate object (an Architecture Decision Record, ADR) so it can be traced, reviewed and superseded independently of the documentation it shapes.

## Explanation

A decision record captures: context, problem, options, evaluation criteria, trade-offs, decision, consequences, assumptions and constraints. Recording decisions separately supports [[Architecture Decisions Are Traceable|traceability]] from knowledge to implementation.

Decisions belong to a [[Architecture Layer|layer]]: semantic decisions (meaning) are taken by different roles than physical design decisions (see [[Decision Rights Model]]).

In this knowledge base, reusable decisions are captured as decision records (e.g. [[Select Historical Data Strategy]]) and their logic as decision trees (e.g. [[Database History Pattern Decision Tree]]).

## Distinctions

- A **decision** is not a **principle**: a principle guides many decisions; a decision applies in a context.
- A **decision tree** encodes reusable decision logic; a **decision record** documents one decision (or one reusable decision archetype).
- A **governance decision** (approval/rejection of an artifact by a governance body) is a different object type (`governance-decision`).

## Examples

- "Use a bitemporal model for policy data because retroactive corrections must be reconstructable."
- [[Use Markdown and Git as the Initial Knowledge Store]].
