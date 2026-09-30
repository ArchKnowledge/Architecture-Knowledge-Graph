# Product Tiers

**Status:** proposed. **Prices:** placeholders only — no pricing has been decided. Machine-readable definitions: the product manifests in `products/*/manifest.yaml` and the capability vocabulary `products/capabilities.yaml` (used by the website and `dakb.py product`).

Availability legend: **Available now** · **Planned** (intended next, not built) · **Future** (direction, not a commitment).

## Overview

| Tier | Purpose | Audience | Availability | Price |
|---|---|---|---|---|
| Community | Learn | anyone | **Available now** as an early preview: knowledge files and a generated website (repository public release pending) | free |
| Professional | Apply | individual professionals | Planned | €29/month, €290/year, €79 3-month pass |
| Architect | Design | experienced architects | Planned | €79/month, €790/year, €199 3-month pass |
| Team | Collaborate | architecture and data teams | Future | from €750/month |
| Enterprise | Govern | organisations | Future | from €25,000/year (contract) |
| Platform | Automate | organisations with architecture-as-code ambitions | Future | from €75,000/year (contract) |

## Community — Learn

- **Content:** tier `community` — concepts, principles, generic patterns and anti-patterns, terminology, standards summaries, selected decision trees, a basic reference architecture, basic templates, the knowledge-base governance model.
- **Capabilities available now:** Markdown/Obsidian vault; validator; JSON/CSV/RDF export; generated website.
- **Differentiator:** free, open, portable foundation.

## Professional — Apply

- **Content:** + tier `professional` — reusable decision archetypes, additional decision trees, assessments and criteria, governance controls, professional templates; planned: implementation guides, checklists, advanced examples.
- **Capabilities (planned):** interactive decision trees, downloadable template packs, self-assessment.
- **Differentiator:** turns knowledge into applied work products.

## Architect — Design

- **Content:** + tier `architect` — decision rights model, architecture change process, advanced reference architectures; planned: semantic and metadata architecture frameworks, automation patterns.
- **Capabilities (planned):** advanced decision support, architecture assessments with gap analysis.
- **Differentiator:** depth and decision intelligence for senior practitioners.

## Team — Collaborate (future)

- **Content:** + the team's own `organization` extensions.
- **Capabilities:** shared workspace, team repository, team standards, governance workflows, shared assessments, custom taxonomy.
- **Differentiator:** collaboration and shared governance.

## Enterprise — Govern (future)

- **Capabilities:** enterprise knowledge graph, organisational decision rights, custom controls, auditability, integration with existing architecture repositories, API, enterprise identity and access management.
- **Differentiator:** governance at organisational scale.

## Platform — Automate (future)

- **Capabilities:** architecture-as-code, architecture and model validation, governance/decision/metadata engines, artifact generation, architecture change management, APIs and integrations.
- **Differentiator:** knowledge that executes. The current validator is a small precursor for the knowledge base itself; it does not validate customer architectures.

## Rules

1. A tier is sold only when its capabilities exist. Until then it is labelled "Coming later" and cannot be purchased.
2. No tier splits community knowledge; upgrading adds capabilities and deeper curated content.
3. Prices are defined per offer in `commercial/offers/` (decided by the owner on 2026-09-30) and checked by the validator (E112). A price that is not decided yet uses the placeholder `[PRICE-TBD: basis]`. Prices are published only when the offer is on sale.
