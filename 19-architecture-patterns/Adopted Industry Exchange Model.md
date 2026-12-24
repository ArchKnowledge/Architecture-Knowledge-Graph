---
id: DA-PAT-0088
type: pattern
title: Adopted Industry Exchange Model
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
  - "HL7, FHIR R4, Overview, https://hl7.org/fhir/R4/overview.html"
  - "Hohpe & Woolf, Message Translator, Enterprise Integration Patterns, https://www.enterpriseintegrationpatterns.com/patterns/messaging/MessageTranslator.html"
evidence:
  - {type: source-check, ref: "FHIR R4, Overview", date: 2026-12-24, note: "Grade A for FHIR, grade C in general. Supports: a standard covers what most parties share, and has a fixed way to add the rest. Checked by an AI assistant."}
  - {type: source-check, ref: "Enterprise Integration Patterns, Message Translator", date: 2026-12-24, note: "Grade C, a much used book by recognised authors. Supports: groups of companies define standard formats per industry, and a system often has to speak them with outside parties while it uses its own format inside. Checked by an AI assistant."}
summary: Exchange data in the format that the industry has already agreed on, and add only what is missing.
realizes:
- '[[Data Integration]]'
aliases:
- Industry Data Standard
- Standard Message Format
no_example_product: You adopt a standard here, and not a product.
---

# Adopted Industry Exchange Model

## Problem

You have to agree on a format with parties that you cannot tell what to do.

## Context

An industry with a standard for this data, such as care, payments or trade.

## Forces

- Everybody understands it vs. it is larger and slower to change than you would like.

## Solution

Use the standard at the border, not as the design of your own tables. Choose the part that you need, and write down which version, which fields and which codes you use. Add something of your own only in the way that the standard allows, and only when nothing in it fits. Test with a real partner early, because two parties can both follow a standard and still not understand each other.

## Architecture

```text
Own system (own format) → translation → standard format + agreed choices → partner
```

## Advantages

- New partners often know the format already.
- The meaning of the fields has been thought through.

## Disadvantages

- It covers more than you need, and takes time to learn.
- You follow the pace of the body that manages it.

## Risks

- Partners use another version or other optional fields.
- Own additions pile up until only you can read the messages.

## When to Use

- Most of the parties already use the standard, or a law asks for it.

## When Not to Use

- Data that only your own organisation uses, in its own way.

## Alternatives

[[Shared Exchange Model]]; [[Published Source Format]].

## Examples

- A hospital sends test results to general practitioners as FHIR messages.

## Related Decisions

- [[Select Canonical Model or Direct Mappings]]
