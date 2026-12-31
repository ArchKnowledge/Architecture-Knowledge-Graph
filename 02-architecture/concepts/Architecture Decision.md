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
version: 0.3.1
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Harrison, Avgeriou & Zdun, Using Patterns to Capture Architectural Decisions, IEEE Software 24(4), 2007, https://doi.org/10.1109/MS.2007.124"
  - "Nygard, Documenting Architecture Decisions, 2011, https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions"
evidence:
  - {type: source-check, ref: "Harrison, Avgeriou & Zdun 2007, section Decisions and table 1, read in the publisher's version at pure.rug.nl", date: 2026-12-23, note: "Grade B. Supports: a decision that affects the architecture, documented with the issue, alternatives, assumptions, constraints and reasons. Not covered: recording it separately from the architecture documentation. Checked by an AI assistant."}
  - {type: source-check, ref: "Nygard 2011, Documenting Architecture Decisions", date: 2026-12-31, note: "Grade C, a recognised author on his own format. Supports: a short document with a title, context, decision, status and consequences, of one or two pages. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/254", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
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

When you take a decision, write down: context, problem, options, evaluation criteria, trade-offs, the choice itself, consequences, assumptions and constraints. Recording decisions separately supports [[Architecture Decisions Are Traceable|traceability]] from knowledge to implementation.

Decisions belong to a [[Architecture Layer|layer]]: semantic decisions (meaning) are taken by different roles than physical design decisions (see [[Decision Rights Model]]).

In this knowledge base, reusable decisions are captured as decision records (e.g. [[Select Historical Data Strategy]]) and their logic as decision trees (e.g. [[Database History Pattern Decision Tree]]).

A small decision does not need all of these. One page with the context, the decision and its consequences is enough, as long as a reader understands why.

## Distinctions

- A **decision** is not a **principle**: a principle guides many decisions; a decision applies in a context.
- A **decision tree** encodes reusable decision logic; a **decision record** documents one decision (or one reusable decision archetype).
- A **governance decision** (approval/rejection of an artifact by a governance body) is a different object type (`governance-decision`).

## Examples

- "Use a bitemporal model for policy data because retroactive corrections must be reconstructable."
- [[Use Markdown and Git as the Initial Knowledge Store]].
