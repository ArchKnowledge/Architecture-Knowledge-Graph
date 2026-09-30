# Platform evolution

How this repository evolves from a Git-based knowledge graph into a Knowledge Graph Platform, Governance Platform, Decision Intelligence Platform and Architecture Automation Platform — without replacing the knowledge model.

> Folders organize the knowledge. Metadata describes the knowledge. Relationships connect the knowledge. Governance controls the knowledge. Git controls changes to the knowledge. Automation validates the knowledge.

## Today → target component map

| Target component | Implemented today by | Status |
|---|---|---|
| Architecture Portal | `website/` — static site generated from the graph | available (first version, not deployed) |
| Knowledge Graph API | static JSON API in the site (`api/graph.json`, `api/objects/<id>.json`, `llms.txt`); `dakb.py export` (JSON, CSV, RDF, per-object JSON); `dakb.py product` (product views) | read-only precursor |
| Knowledge Engine | `00-system/validation/dakb.py` — load, validate, index, export | available (CLI) |
| Governance Engine | `governance_engine.py` — governance records, decision rights, approval rules, PR gateway | available (CLI + CI) |
| Decision Engine | `decision_engine.py` — decision trees, scoring models, recommendation rules | available (CLI) |
| Validation Engine | `dakb.py validate` (rules in `validation/rules.yaml`), `rules_engine.py` (architecture rules as data) | available for the knowledge graph itself; not yet for customer architectures |
| Architecture Graph | Markdown + YAML in Git; ontology `00-system/ontology/akg-ontology.ttl`; JSON-LD context; JSON Schemas | available; RDF export loads into any triple store |
| Automation / CI/CD | GitHub Actions: validate-schema, validate-knowledge, validate-links, governance-check, website | available |
| Metadata Engine | metadata schema, harvesting pattern (knowledge only) | future |
| Architecture-as-code | architecture rules shaped for customer graphs (`scope`) | future |

## Invariants that make evolution possible

1. **Stable identity.** IDs never change (E090); all exports and API documents key on IDs, so storage can change underneath.
2. **One metamodel.** Types, fields, relationships, lifecycle and governance are defined once in YAML; ontology, JSON Schemas, templates and validation are derived or checked against it (`dakb.py generate --check`).
3. **Governance as data.** Approvals are governance records, not UI state. A future governance engine reads and writes the same records.
4. **Decision logic as data.** Trees, rules and scoring models are front-matter data executed by an engine, not prompts. A future service executes the same data.
5. **Products as manifests.** Tiers are views computed from manifests; a SaaS applies the same manifests as authorization filters.
6. **Portable formats.** Markdown, YAML, JSON, JSON-LD, RDF/OWL/SKOS, Git. No vendor-specific source of truth.

## Evolution path

| Stage | Change | What stays |
|---|---|---|
| 1. Knowledge graph (now) | Git is the system of record; CLI engines; static site | — |
| 2. Graph store | Load `graph.ttl` + ontology into a triple store (or JSON into a property-graph database) on each merge; query with SPARQL/Cypher | Git remains the system of record; store is a derived read model |
| 3. API | Serve the read model over HTTP (REST/GraphQL, JSON-LD); apply product manifests as authorization filters | same IDs, same documents as `api/objects/*.json` |
| 4. Governance platform | Web workflow creates branches, pull requests and governance records on behalf of users; IAM maps people to roles in `roles.yaml` | records format, approval rules, lifecycle |
| 5. Decision intelligence platform | Decision engine as a service; interactive trees and assessments; LLM assistance grounded in object documents and constrained to proposing | decision-logic data, facts vocabulary |
| 6. Architecture automation | Customer architectures represented as graphs; architecture rules, controls and model validation run against them; artifact generation | rule format, ontology, validation codes |

At every stage an AI component may discover, extract, propose, classify, link and validate. It never approves (AR-010).

## Scaling (100 → 100,000 objects)

- **Holds:** IDs, schemas, typed relationships, manifests, governance records, generated artifacts and build-time exports are linear in the number of objects.
- **Must change:** unique titles as file names will collide at scale — move to ID-based file names with titles in metadata (IDs already make this non-breaking for consumers); split into an open repository, private tier repositories and customer extension repositories sharing `00-system/`; incremental website builds; delegated domain ownership to keep human review from becoming the bottleneck; validation in the graph store instead of whole-repository passes.
