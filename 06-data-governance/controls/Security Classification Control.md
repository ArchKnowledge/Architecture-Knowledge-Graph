---
id: DA-CTL-0008
type: control
title: Security Classification Control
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
version: 0.2.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "NIST, FIPS 199 Standards for Security Categorization, 2004, https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.199.pdf"
  - "NIST, SP 800-60 Vol. 1 Rev. 1, 2008, section 4.4.2.1, https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-60v1r1.pdf"
evidence:
  - {type: source-check, ref: "NIST FIPS 199", date: 2026-12-30, note: "Grade A for the federal government of the United States, grade C elsewhere. Supports: three levels, by the harm when something goes wrong. Checked by an AI assistant."}
  - {type: source-check, ref: "NIST SP 800-60 Vol. 1 Rev. 1, section 4.4.2.1", date: 2026-12-30, note: "Grade B. Supports: information that is hardly sensitive alone can be very sensitive when it is combined. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/209", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Every governed data set carries a security classification that drives access, storage and sharing controls.
governs:
- '[[Metadata]]'
constrained-by:
- '[[GDPR]]'
part-of:
- '[[Architecture Governance Model]]'
---

# Security Classification Control

## Control

Every governed data set carries a security classification that drives access, storage and sharing controls. Use few levels, for example three, and write down for each one what it requires.

## Purpose

Protect data proportional to its sensitivity.

## Scope

Governed data sets and data elements.

## Owner

[[Security Architect]] (scheme); [[Data Owner]] (classification).

## Trigger

Registration of a data set; design review; combining data sets, because together they can be more sensitive than each one alone.

## Evidence

Classification metadata in catalog; access policy mapping.

## Validation

Catalog completeness check; design review.

## Exception Process

Temporary default to the most restrictive class.

## Consequences

Blocking for production use.
