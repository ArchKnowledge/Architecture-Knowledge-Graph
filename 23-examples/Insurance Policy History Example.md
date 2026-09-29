---
id: DA-EXA-0001
type: example
title: Insurance Policy History Example
domain: Examples & Case Studies
status: proposed
quality: draft
confidence: medium
epistemic_status: hypothesis
publication_tier: community
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_cycle: semiannual
review_date: 2027-03-29
sources: []
evidence: []
summary: 'Fictitious worked example: taking a history-strategy decision for policy data from requirement to recommendation, using the decision tree, a recommendation rule and a scoring model.'
depends-on:
- '[[Policy State Is Reproducible As Known At Any Past Date]]'
consumes:
- '[[Database History Pattern Decision Tree]]'
- '[[Retroactive Corrections Call for Bitemporal History]]'
- '[[History Strategy Scoring Model]]'
---

# Insurance Policy History Example

## Context

**Fictitious.** An insurer replaces its policy administration. Requirement: [[Policy State Is Reproducible As Known At Any Past Date]]. No real organisation, data or outcome is described.

## Illustration

1. **Facts** (decision-facts.yaml): history required, not analytical-only, operationally queried, retroactive corrections, reproducibility required.
2. **Decision tree:**
   ```text
   dakb.py decide "Database History Pattern Decision Tree" --fact history.required=true \
     --fact history.analytical_attributes_only=false --fact history.operational_queries=true \
     --fact history.retroactive_corrections=true
   → Bitemporal history: evaluate Bitemporal Data Model, System-Versioned History Table
   ```
3. **Recommendation rule:** `dakb.py recommend --fact history.retroactive_corrections=true --fact history.reproducibility_required=true` fires [[Retroactive Corrections Call for Bitemporal History]].
4. **Scoring:** [[History Strategy Scoring Model]] compares the options. With its default weights the bitemporal model ranks third (system versioning and SCD2 score better on effort and query simplicity). Raising the weight of retroactive corrections to reflect this requirement (`--weight retroactive=5`) ranks it first. System versioning and SCD2 do not satisfy the requirement at all, which the tree already established; the scores only make the trade-off visible.
5. **Decision:** recorded as an ADR based on [[Select Historical Data Strategy]], approved at the information-model and data-architecture levels ([[Separate Decision per Governance Level]]).

## Lessons

The tree narrows options, rules explain why, scores make trade-offs explicit, and the decision remains a human, recorded act.
