# Roadmap

**Status:** proposed. Machine-readable phases: `roadmap.yaml`. No dates are given: none have been decided. Phases describe order and dependencies, not a schedule.

| Phase | Name | Outcome | Status |
|---|---|---|---|
| 1 | Open Knowledge Graph | Governed open knowledge base, validator, exports, first website | **in progress** |
| 2 | Curated Professional Knowledge | Human-reviewed, approved content; professional tier content; public release | planned |
| 3 | Decision & Assessment Tools | Interactive decision trees and assessments generated from the graph | planned |
| 4 | Team & Enterprise Governance | Workspaces, customer extensions, governance workflows, audit | long-term |
| 5 | Architecture Intelligence Platform | Search, API, graph store, AI-assisted navigation with human approval | long-term |
| 6 | Architecture Automation | Architecture-as-code, validation of real architectures, artifact generation | long-term |

## Phase 1 — Open Knowledge Graph (in progress)

Done:
- Repository structure, taxonomy, schemas, relationship vocabulary, lifecycle.
- Knowledge objects (all `proposed`) with typed, de-duplicated relationships (current counts: README).
- Metamodel: metadata schema, 27 object types, relationship vocabulary with direction and cycle rules, generated ontology, JSON-LD context and JSON Schemas.
- Governance as data: roles, decision rights, approval rules, review process, append-only governance records; PR gateway with CODEOWNERS and template.
- Validation: four GitHub workflows, change reports, test suite.
- Decision intelligence: executable decision trees, scoring model, recommendation and architecture rules.
- Product manifests; commercial principles; licensing boundaries; first static website with a static JSON API.

Remaining exit criteria:
- Owner settings: create `main`, branch protection with required checks and code-owner review; assign people to roles.
- Owner decisions: licences, public release, tier confirmation (see commercial-principles.md).
- Human review of the core objects (governance model and principles at least to `approved`).
- Split private tiers out of the repository before making it public.
- Website deployed on static hosting.

## Phase 2 — Curated Professional Knowledge

- Review and approval workflow exercised with real reviewers.
- Professional content expanded: implementation guides, checklists, advanced examples.
- Public repository for community content; private repository for professional/architect content using the same schemas.
- Object pages on the website for all approved community content.

## Phase 3 — Decision & Assessment Tools

- Decision trees rendered as interactive tools from the same objects.
- Self-assessments generated from assessment criteria.
- First paid offering only once these tools exist.

## Phase 4 — Team & Enterprise Governance

- Customer extension repositories (organization tier) with the shared schemas.
- Shared workspaces, governance workflows, audit trails, identity and access management.

## Phase 5 — Architecture Intelligence Platform

- Graph store and API loaded from Git exports; search.
- AI assistance for discovery, classification and linking — always proposing, never approving.

## Phase 6 — Architecture Automation

- Architecture-as-code; validation of customer models against principles, controls and standards; artifact generation; change management.
