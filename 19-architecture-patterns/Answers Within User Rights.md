---
id: DA-PAT-0044
type: pattern
title: Answers Within User Rights
domain: Data Platforms
layer:
- information
- logical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-23
updated: 2026-12-30
sources:
  - "Microsoft, Design a secure multitenant RAG inferencing solution, https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag"
  - "OWASP, LLM01 Prompt Injection, https://genai.owasp.org/llmrisk/llm01-prompt-injection/"
evidence:
  - {type: source-check, ref: "Microsoft, secure multitenant RAG", date: 2026-12-23, note: "Grade C, a supplier. Supports: use only data that the user may see, and filter on the user's rights in every search. Written for systems with several customers. Checked by an AI assistant."}
  - {type: source-check, ref: "OWASP LLM01", date: 2026-12-23, note: "Grade C, an industry group. Supports: outside text can contain instructions to the model, and no foolproof prevention is known. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/215", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Give the model only what the person who asks may see, by filtering before the model gets the sources.
realizes:
- '[[Grounding]]'
depends-on:
- '[[Data Access Control]]'
aliases:
- Permission-Aware Retrieval
- Security Trimming
no_example_product: It is a way to design your data or software, and works with any product.
---

# Answers Within User Rights

## Problem

An assistant can read everything, so it can tell a user something that this user may not know.

## Context

Any assistant whose sources are not open to all of its users.

## Forces

- One assistant for all vs. different rights.

## Solution

Search with the identity of the user, not with an account that may see all. Filter before the model gets anything. What the model has seen, it can repeat, also when it was told not to. Keep the rights with each passage, and update them when they change. Apply them to saved answers and earlier conversations too, or one user gets the answer of another. Record who asked what and which sources were used. Limit who can read that log and how long you keep it, because questions can contain personal data.

## Architecture

```text
User → identity and rights → filtered search → only allowed sources → model → answer
```

## Advantages

- The rules that already exist also hold for the assistant.

## Disadvantages

- Rights have to be copied into the index and kept up to date.

## Risks

- Text from outside contains instructions to the model. Let it only read, and do not let it send data elsewhere on its own.
- Summaries made beforehand mix sources with different rights.

## When to Use

- Always, unless every user may see every source.

## When Not to Use

- All sources are public, or open to every user.

## Alternatives

A separate assistant per group, each with its own sources.

## Examples

- A manager and an employee ask the same question about salaries, and get different answers.

## Related Decisions

- [[Select How AI Answers Are Grounded]]
