# 00-system — the metamodel and engines

The knowledge base's own architecture. Governed by the **maintainer** role (CODEOWNERS); changes here affect every object.

> Folders organize the knowledge. Metadata describes the knowledge. Relationships connect the knowledge. Governance controls the knowledge. Git controls changes to the knowledge. Automation validates the knowledge.

| Folder | Contents | Source or generated |
|---|---|---|
| `metadata/` | `metadata-schema.yaml`: canonical common fields — mandatory / optional / conditional, datatypes, allowed values, enforcing rule, mapping to alternative field names | source |
| `schemas/` | one YAML schema per object type (type-specific fields and required sections); `json/` JSON Schemas | YAML source; JSON generated |
| `ontology/` | `akg-ontology.ttl` (OWL/RDFS classes and properties, SKOS schemes for lifecycle, layers, domains, governance levels, quality), `context.jsonld` | generated |
| `taxonomy/` | domains, object types and ID prefixes, architecture layers, epistemic status, decision facts | source |
| `relationships/` | relationship vocabulary: inverses, categories, allowed source/target types, acyclic types | source |
| `terminology/` | preferred, synonym and forbidden terms | source |
| `governance/` | `lifecycle.yaml`, `roles.yaml`, `decision-rights.yaml`, `approval-rules.yaml`, `review-process.yaml`, `quality-model.yaml`, `source-policy.md`, `repository-setup.md`, `records/` (append-only governance records), `branching-strategy.md`, `release-process.md`, `organisation-structure.md` | source |
| `validation/` | engines and tests (below), `rules.yaml` (every rule code, level and stage) | source |
| `templates/` | authoring template per type + governance record template | generated |
| `roadmap.yaml` | phases, rendered on the website | source |
| `PLATFORM-EVOLUTION.md` | from knowledge graph to decision machine and MCP server | — |
| `ADVICE-RESULT.md` | what the result of `advise` says, how it shows uncertainty, and the meaning of every field | source |
| `MCP-THREAT-MODEL.md` | what can go wrong with the MCP server, and what is done about it | — |

## Engines (`validation/`)

| Module | Component | Commands |
|---|---|---|
| `dakb.py` | Knowledge engine | `check`, `validate`, `index`, `export` |
| `coverage.py` | Trust overview: sources, checks and reviews per domain and type. `work_list`: what a person can review or check, for the website | `stats` (with `--json`) |
| `reviews.py` | Reviews by a person: who counts, which version, and when the next one is due, also for a decision and its tree together | used by `validate`, `stats`, `advise`, the export and the website |
| `links.py` | Visits every source on the web and reports the addresses that no longer work; every Monday in one issue (`weekly-check.yml`). Needs the internet, so it is not part of `check` | `links` (with `--json`) |
| `revisit.py` | What changed since a topic was last checked: a newer edition of a source, or a topic that it rests on. Every Monday in one issue (`weekly-check.yml`). Needs the internet and the Git history, so it is not part of `check` | `revisit` (with `--json`) |
| `suspects.py` | What may be outdated or contradictory: provisional sources and texts, alternatives named one way only. A person has to look | `suspects` (with `--json`) |
| `governance_engine.py` | Governance engine | `governance-check`; record checks in `validate` |
| `advisor.py` | Advisor: one explained answer per decision, from its trees, rules and scoring models | `advise` (with `--json`) |
| `decision_engine.py` | Decision engine | `decide`, `score`, `recommend` (each with `--json`) |
| `decision_record.py` | Draft decision record (Markdown) from advice; the decision itself stays open | `advise … --adr FILE` |
| `scenarios.py` | Decision scenarios (`decision-scenarios.yaml`): tests the advice itself and shows which advice a change makes different | `scenarios [--base REF]`; also in `check` and the change report |
| `questions.py`, `search.py` | Question set (`question-set.yaml`): measures whether search finds the knowledge a question needs, or scores an assistant's written answers. `hard-questions.yaml` holds questions on recent changes and common mistakes, with the source that settles each, to test what an assistant knows without the graph. Search also uses a list of everyday words (`everyday-words.yaml`) | `questions [--answers FILE]` |
| `assistant_test.py` | Tests an AI assistant: does it turn a situation in plain words into the right facts, and does it leave out what the text does not tell? Makes a sheet for the assistant and scores its answers |
| `mcp_server.py` | MCP server: search, objects, advice and an architecture check for AI assistants, read-only; needs `requirements-mcp.txt` | started by an MCP client (see the main README) |
| `rules_engine.py` | Validation engine (architecture rules) | `rules` |
| `conformance.py` | Checks a described architecture against the architecture rules | `conformance FILE`; in the pipeline of any repository with `.github/actions/check-architecture` |
| `change_impact.py` | Says what a change to shared data breaks, what a person must judge and which systems get the data; reads the result of the Data Contract CLI | `impact CHANGES --architecture FILE --data NAME` |
| `generators.py` | Metamodel artifacts | `generate [--check]` |
| `report.py` | Change reports | `report` |
| `test_dakb.py` | Test suite | — |

## Changing the metamodel

- Edit the YAML source, then run `dakb.py check`. CI fails if generated artifacts are stale.
- Every new rule code must be documented in `validation/rules.yaml` (enforced by the test suite).
- IDs are immutable; titles may change only by renaming file and links together.
