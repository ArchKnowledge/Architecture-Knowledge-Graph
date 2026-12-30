---
id: DA-PAT-0087
type: pattern
title: Shared Exchange Model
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
version: 0.3.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "Hohpe & Woolf, Canonical Data Model, Enterprise Integration Patterns, https://www.enterpriseintegrationpatterns.com/patterns/messaging/CanonicalDataModel.html"
  - "Fowler, Multiple Canonical Models, 2003, https://martinfowler.com/bliki/MultipleCanonicalModels.html"
  - "Tilkov, Why You Should Avoid a Canonical Data Model, INNOQ, 2015, https://www.innoq.com/en/blog/2015/03/thoughts-on-a-canonical-data-model/"
evidence:
  - {type: source-check, ref: "Enterprise Integration Patterns, Canonical Data Model", date: 2026-12-24, note: "Grade C, a much used book by recognised authors. Supports: a model that belongs to no single application; each application translates to and from it; it pays off when the number of applications grows. Checked by an AI assistant."}
  - {type: source-check, ref: "Fowler, Multiple Canonical Models", date: 2026-12-24, note: "Grade C, a recognised author. Supports: have several shared models instead of one, cover only what is exchanged, and let them grow from real connections. Checked by an AI assistant."}
  - {type: source-check, ref: "Tilkov, Why You Should Avoid a Canonical Data Model", date: 2026-12-24, note: "Grade C, a consultant with a strong opinion. Supports: let teams choose a shared model because it helps them, and keep the shared parts small. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/207", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Agree on one format per subject for data that many systems exchange, and let each system translate to and from it.
realizes:
- '[[Data Integration]]'
mitigates:
- '[[Point-to-Point Integration Sprawl]]'
aliases:
- Canonical Data Model
- Canonical Model
- Common Data Format
no_example_product: It is an agreement between systems or teams, and works with any product.
---

# Shared Exchange Model

## Problem

Many systems send each other the same kind of data. With a translation for each pair, the work grows much faster than the number of systems.

## Context

A group of systems within one subject, such as orders, and people who can agree on its meaning.

## Forces

- Fewer translations vs. the time it takes to agree.

## Solution

Agree on a format that belongs to no single system. Cover one subject, and only what is really exchanged. Start from two or three connections that exist, not from an empty sheet. Give the model an owner, a version and a rule for changes; see [[Select Schema Change Policy]]. Let teams use it because it helps them, and not because they have to. Make a second model for another subject, and describe how the two connect.

## Architecture

```text
System A ⇄ translation ⇄ ┌─────────────────────┐ ⇄ translation ⇄ system C
System B ⇄ translation ⇄ │ shared model: order │ ⇄ translation ⇄ system D
                         └─────────────────────┘
```

## Advantages

- A new system needs only its own translation. When all systems both send and receive, it saves work from four systems on: eight translations instead of twelve. Six systems need twelve instead of thirty.
- One place says what the exchanged data means.

## Disadvantages

- Each message is translated twice.
- A change needs agreement from everybody who uses the model.

## Risks

- It keeps growing until it is [[One Model for the Whole Enterprise]].
- Everybody adds their own optional fields, and nobody knows which ones are filled. Write down for each optional field when it is filled in.
- The owner leaves, and the model stands still.
- Too many teams choose not to use it, and the translations that it should save come back.

## When to Use

- More than a few systems both send and receive the same data, and the parties agree on what it means.

## When Not to Use

- Two or three systems. With two, the model costs more translations than it saves, and with three it makes no difference.
- A standard of the industry fits → [[Adopted Industry Exchange Model]].

## Alternatives

[[Published Source Format]]; [[Adopted Industry Exchange Model]].

## Examples

- Seven systems of a retailer exchange orders in one format of twenty fields.

## Related Decisions

- [[Select Canonical Model or Direct Mappings]]
