---
id: DA-APT-0020
type: anti-pattern
title: Data Sent Without an Agreement
domain: Data Governance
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
version: 0.1.0
created: 2026-12-24
updated: 2026-12-24
sources:
  - "UK Central Digital and Data Office, Data Sharing Governance Framework, https://www.gov.uk/government/publications/data-sharing-governance-framework/data-sharing-governance-framework"
  - "European Data Protection Board, Data controller or data processor, Data protection guide for small business, https://www.edpb.europa.eu/sme-data-protection-guide/data-controller-data-processor_en"
evidence:
  - {type: source-check, ref: "GOV.UK, Data Sharing Governance Framework", date: 2026-12-24, note: "Grade B. Supports: agreements and an assessment of the risks belong to every sharing of data, and are made before it. Checked by an AI assistant."}
  - {type: source-check, ref: "EDPB, Data controller or data processor", date: 2026-12-24, note: "Grade B. Supports: a contract is required with whoever works with personal data for you, and you stay responsible for the choice. Checked by an AI assistant."}
summary: Somebody sends data to another organisation because it was asked for, without agreeing what it may be used for.
aliases:
- Uncontrolled Data Sharing
- Spreadsheet by E-Mail
mitigated-by:
- '[[Data Sharing Agreement]]'
---

# Data Sent Without an Agreement

## Problem

A partner asks for "just a list", and a helpful colleague mails it.

## Symptoms

- Nobody can say which organisations have your data.
- Files contain more columns than the receiver asked for.
- A partner that you stopped working with still gets the monthly file.

## Root Causes

- Asking permission takes weeks, and sending takes a minute.
- It is not clear who may decide.

## Consequences

- You cannot answer a customer who asks who has their data.
- A leak at the partner is also your problem.
- The data is used for something that nobody wanted.

## Detection

- Search the outgoing mail and the shared folders for files with many records.
- Ask each department which partners get data, and compare that with the agreements.

## Remediation

- Make a list of everything that leaves, and stop what nobody needs.
- Make a [[Data Sharing Agreement]] for the rest, with an end date.
- Appoint a [[Data Owner]] who decides within a few days.
- Offer an easy way that is also safe: [[File Exchange]], [[Partner Interface]] or [[Live Data Share]].

## Alternative Patterns

[[File Exchange]], [[Partner Interface]], [[Live Data Share]].

## When It May Be Acceptable

Data that is already public. A licence then says what others may do with it.
