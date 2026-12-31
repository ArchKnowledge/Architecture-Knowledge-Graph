# From knowledge graph to decision machine

How this repository grows into a system that answers architecture questions, without replacing the knowledge model.

> Folders organize the knowledge. Metadata describes the knowledge. Relationships connect the knowledge. Governance controls the knowledge. Git controls changes to the knowledge. Automation validates the knowledge.

## Target

```text
question or situation                                                          answer
  "Do we need bitemporal history?"                                             options, reasons, trade-offs,
        │                                                                      object IDs, trust level
        ▼                                                                             ▲
  AI assistant / website / CLI                                                        │
        │                                                                             │
        ▼                                                                             │
  MCP server ──► search and read objects ─────────────► knowledge graph ──────────────┤
        │                                                                             │
        └──────► decision machine: facts → trees + rules + scoring → ranked options ──┘
                       ▲        │
                       └────────┘  asks for the facts it still needs
```

The language model turns a question into facts and an answer into prose. The decision logic itself stays data in this repository: reviewable, versioned and testable. A model never invents a recommendation that the graph does not hold.

## What exists today

| Component | Implemented by | Gap to the target |
|---|---|---|
| Knowledge engine | `validation/dakb.py`: load, validate, index, export (JSON, CSV, RDF, per-object JSON) | search by meaning is optional and runs on your own computer; the command line parses the files on every call |
| Decision engine | `advisor.py`: `advise` combines trees, rules and scores into one explained answer; `decision_engine.py`: `decide`, `score`, `recommend` | almost all facts are yes/no questions, although numbers and choices are supported; 36 decisions are covered; one person has given each a first review, and none is approved |
| Rules engine | `rules_engine.py`: architecture rules as data | evaluates this graph; `conformance.py` checks a described architecture against four rules, and `change_impact.py` says which systems a change to shared data affects; neither has been tried on a real architecture yet |
| Governance engine | `governance_engine.py`: records, decision rights, pull request gateway | not yet exercised by real reviewers |
| Read-only API | website: `api/graph.json`, `api/objects/<id>.json`, `api/decisions/<id>.json`, `llms.txt` | static; the decision pages run the trees and compare the scores in the browser, without the recommendation rules |
| MCP server | `mcp_server.py`: search, objects, advice and an architecture check over stdio, read-only | runs locally from a clone, see the decision "Run the MCP Server Locally" and `MCP-THREAT-MODEL.md`; no numbered releases yet |

## MCP server

A thin server over the existing engines, in this repository. Read-only: it proposes, it never writes or approves (AR-010). It reads the graph once, when it starts. The tools:

| Tool | Answers | Uses |
|---|---|---|
| `search_knowledge` | "What do you know about …?" | words in title, aliases, summary and text; later embeddings |
| `get_object` | "What is …, and how is it related?" | the same record as the per-object JSON of `export` |
| `list_decisions` | "Which decisions can you help with?" For one decision also the facts it uses | decision trees and their facts |
| `decide` | "Which option fits our situation?" Returns the next question when a fact is missing | `advise` |
| `compare_options` | "How do these options compare for us?" | the scoring model of the decision, with the user's weights |
| `check_architecture` | "Which of our systems and data flows break a rule?" What the user did not say comes back as unknown | `conformance`, with the same rules as the command line |

Every answer carries object IDs, `status`, `authority` and `confidence`, so a client can say that an answer rests on unreviewed knowledge. It also carries the `graph_version`: the date of the newest object and a fingerprint of all objects. `api/graph.json` on the website has the same field, so you can see whether your copy is equal to the published one.

Why these, after a look at nine comparable servers in December 2026 ([#53](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/53)):

- **Few tools.** Servers that offer documentation mostly have two to six: search, read, and sometimes a direct answer. `decide`, `compare_options` and `check_architecture` are what this graph adds.
- **Short answers.** A list says what there is; the details come with a second call. `list_decisions` therefore gives the questions of one decision at a time.
- **Tools only.** In the protocol the assistant itself chooses a tool, while resources are chosen by the application and prompts by the user. Add those when a user asks for them.
- **No tool that writes an answer in prose.** The assistant does that, from objects with an ID and a status that the user can check.

## Invariants

1. **Stable identity.** IDs never change (E090); exports and API documents key on IDs, so storage can change underneath.
2. **One metamodel.** Types, fields, relationships, lifecycle and governance are defined once in YAML; ontology, JSON Schemas and templates are derived from it (`dakb.py generate --check`).
3. **Decision logic as data.** Trees, rules and scoring models are data executed by an engine, not prompts.
4. **Governance as data.** Approvals are governance records, not a field and not UI state.
5. **Portable formats.** Markdown, YAML, JSON, JSON-LD, RDF and Git. Git stays the system of record; any index, graph store or embedding is a derived read model that can be rebuilt.
6. **AI proposes, people approve** (AR-010).

## Scaling (100 → 100,000 objects)

- **Holds:** IDs, schemas, typed relationships, governance records and build-time exports are linear in the number of objects.
- **Must change:** titles as file names will collide, so move to ID-based file names; incremental website builds; delegated domain ownership, so human review does not become the bottleneck; validation in a graph store instead of whole-repository passes.
