---
id: DA-CTL-0006
type: control
title: Traceability Control
domain: Architecture Governance
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/262", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Important knowledge and decisions are linked along Source → Knowledge → Decision → Architecture → Implementation.
validates:
- '[[Architecture Decision]]'
supported-by:
- '[[Data Lineage]]'
part-of:
- '[[Architecture Governance Model]]'
---

# Traceability Control

## Control

Important knowledge and decisions are linked along Source → Knowledge → Decision → Architecture → Implementation.

## Purpose

Enable impact analysis and defensibility.

## Scope

Knowledge objects, decisions, architectures, implementations.

## Owner

Maintainer (repository); [[Data Architect]] (architecture).

## Trigger

Pull request; decision approval.

## Evidence

Resolved relationships; sources; decision links in architecture objects.

## Validation

Automated: broken links (E041/E046), orphans (W041), untraced standards (W070). Manual: completeness of chain.

## Exception Process

Gaps recorded as open questions.

## Consequences

Blocking for broken links; warning for gaps.
