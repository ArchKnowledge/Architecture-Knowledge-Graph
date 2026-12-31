---
id: DA-MTH-0005
type: method
title: Event Storming
domain: Data Modeling
layer:
- business
- conceptual
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-31
updated: 2026-12-31
sources:
  - "EventStorming, https://www.eventstorming.com/"
evidence:
  - {type: source-check, ref: "EventStorming, home page", date: 2026-12-31, note: "Grade C, the site of the person who developed the method. Supports: a flexible workshop in which people from different disciplines explore complex work together. The steps are described from common practice, not from this page. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/278", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked. The steps were named as common practice, not from the source."}
summary: Explore with everybody in one room what happens in the work, event by event, before you model the data.
aliases:
- EventStorming
- Event Storming Workshop
- Domain Event Workshop
precedes:
- '[[Entity-Relationship Modeling]]'
---

# Event Storming

## Purpose

Find out together what really happens in the work. A data model made too early only shows what one person thinks.

## Steps

1. Invite the people who do the work and the people who build the software.
2. Let everybody write events on notes, in the past tense: "order placed", "invoice sent".
3. Put them in the order of time, and talk about every difference.
4. Mark what is unclear, and what goes wrong often.
5. Note for each event: who or what caused it, and which data is needed.
6. Group the notes. The things that return in many events are candidates for the data model. Groups with their own words can be a [[Bounded Context]].

## Inputs

The right people for half a day or a day, a long wall or an online board, and notes.

## Outputs

A shared picture of the work, open questions, and a first list of things and words. It is **not** a data model yet: continue with [[Entity-Relationship Modeling]] or another method.

## When to Use

- People describe the same work in different ways.
- A new system will change how several departments work.

Skip it when the work is simple and everybody agrees on it. It does not mean that you have to store events; that is a separate choice, see [[Event Sourcing]].

## Disadvantages

- It gives no data model yet; another method has to follow.
- It needs many people at the same time. When somebody important is missing, so is that part of the work.
