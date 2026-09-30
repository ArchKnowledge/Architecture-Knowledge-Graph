# Commercial Principles

**Status:** proposed — requires approval by the owner. Commercial IP decisions are reserved to humans (principle 5).
**Scope:** all products, content and software built on the Architecture Knowledge Graph.

## Core principle

> Make architecture knowledge broadly accessible while creating commercial value through curation, depth, tooling, decision support, governance, collaboration and automation.

The business is **not** built on hiding basic knowledge. It follows the value chain:

```text
Open Knowledge → Structured Knowledge → Curated Knowledge → Professional Tools
→ Decision Intelligence → Team Governance → Enterprise Platform → Architecture Automation
```

The open repository creates awareness, credibility, community and adoption. Commercial products add increasing depth, curation, convenience, tooling, personalisation, collaboration, governance, automation and integration.

## The principles

Each principle has a statement, what it means in practice, and how it is enforced today (if at all).

### Principle 1 — One Knowledge Graph

**Statement.** The organisation maintains one authoritative knowledge graph. Products expose different capabilities and views; they do not create separate copies of the knowledge.

**Implications.**
- Every knowledge object exists exactly once, with one immutable ID and one content tier (`publication_tier`).
- Products are *views* (filters by tier, plus capabilities) over the same graph.
- Proprietary content that cannot live in the public repository lives in a separate private repository **with the same schemas and ID space**, merged at build time — never forked and edited in parallel.

**Enforced today.** Unique IDs and titles (validator E011/E012); tier as mandatory metadata (E024); products are manifests over the graph (`products/*/manifest.yaml`, validated by E110/E111, computed by `dakb.py product`); the website renders only the community tier from the same files.

### Principle 2 — Open Knowledge Creates Reach

**Statement.** Foundational knowledge is publicly accessible wherever practical. The open repository is part of the distribution and credibility strategy.

**Implications.** Concepts, principles, generic patterns, terminology, selected decision trees, basic reference architectures and basic templates default to tier `community`.

**Enforced today.** Most objects are proposed as `community` (current split: README statistics). The repository itself is still private and under an all-rights-reserved placeholder licence; opening it is a pending owner decision (see licensing/licensing-model.md).

### Principle 3 — Commercial Value Comes From Operationalisation

**Statement.** Commercial value comes increasingly from curation, decision support, assessments, governance, collaboration, automation and integration — not from restricting access to basic definitions.

**Implications.** A definition, a generic pattern or a principle should not be paywalled. Decision archetypes, assessments, controls, advanced governance frameworks and tools may be.

**Test.** "Would a practitioner consider it unreasonable to pay for this?" If yes, it belongs in `community`.

### Principle 4 — Separate Knowledge From Product

**Statement.** Knowledge objects are independent of any user interface. A pattern is usable by GitHub, Obsidian, the website, an API, an AI agent and a future SaaS application without rewriting it.

**Implications.**
- Knowledge lives in Markdown + YAML with typed relationships; presentation lives in `website/` (and later apps).
- The website **reads** the repository at build time; it contains no copied knowledge.
- Exports (JSON, CSV, RDF Turtle) are the contract for other consumers.

**Enforced today.** `website/build.py` generates pages from the graph; `dakb.py export` produces machine-readable forms.

### Principle 5 — Human Governance

**Statement.** AI may help generate, classify, connect and validate knowledge. Humans retain authority over architectural decisions, governance decisions, approval, authoritative status and commercial IP decisions.

**Implications.** LLM contributions enter as `proposed`; tier assignments are proposals until the owner confirms them; the product model and pricing are human decisions.

**Enforced today.** Lifecycle rules and CI (`--base` transition checks), `CLAUDE.md`.

### Principle 6 — Product Tiers Add Capability

**Statement.** Higher tiers provide additional capabilities rather than hiding arbitrary knowledge.

```text
Learn → Apply → Design → Collaborate → Govern → Automate
Community  Professional  Architect  Team  Enterprise  Platform
```

**Implications.** Only three content tiers carry knowledge (community, professional, architect). Team, Enterprise and Platform differ by *capabilities* (collaboration, governance, integration, automation) and by the customer's own `organization` content — not by further splitting shared knowledge.

### Principle 7 — Avoid Vendor Lock-in

**Statement.** The underlying knowledge uses portable formats: Markdown, YAML, JSON, RDF where appropriate, Git and open schemas.

**Implications.** No product may require a proprietary storage format as the source of truth. Customers must always be able to export their knowledge and their extensions.

**Enforced today.** All sources are plain text; the RDF export parses as standard Turtle.

### Principle 8 — Architecture Knowledge Is Traceable

**Statement.** Important recommendations are traceable along `Principle → Pattern → Decision → Architecture → Implementation`.

**Implications.** Commercial content (e.g. an assessment recommendation) must link to the open principles and patterns it rests on; a paid recommendation that cannot be traced is not sellable.

**Enforced today.** Typed relationships, broken-link errors, traceability control.

### Principle 9 — Commercial IP Must Be Explicit

**Statement.** Open content, proprietary content, software, trademarks and third-party content are clearly identified. Proprietary IP must not accidentally be placed under an open licence.

**Implications.** Licence is derived from `publication_tier` (see `00-system/taxonomy/publication-tiers.yaml` and `licensing/licensing-boundaries.yaml`); software has its own licence; third-party standards are paraphrased and referenced, never copied; customer (`organization`) content never enters this repository.

**Enforced today.** Tier is mandatory metadata; validator error E034 blocks organization-tier content.

### Principle 10 — Build Toward Automation

**Statement.** Every important knowledge object is structured so that it can eventually be consumed by software.

**Test.** "Could this knowledge eventually be consumed by software?" If yes, represent it structurally (fields, relationships, decision logic, criteria) rather than only as prose.

**Enforced today.** Schemas, typed relationships, decision trees whose leaves reference real objects, assessment criteria with explicit scoring types.

## Additional principles

### Principle 11 — Credibility Before Growth

No invented customers, testimonials, adoption claims, certifications, prices or urgency. Every public statement must be true on the day it is published. Unavailable products are labelled "Coming later".

### Principle 12 — Customers Own Their Extensions

Organisation-specific knowledge (custom standards, controls, taxonomy) belongs to the customer, is stored separately, and remains exportable in open formats.

## Decisions required from the owner

| # | Decision | Default until decided |
|---|---|---|
| 1 | Open licence for community content (candidate: CC BY 4.0) | all rights reserved |
| 2 | Licence for software (`00-system/validation`, `website/`) (candidate: Apache-2.0) | all rights reserved |
| 3 | Make the repository public, and when | private |
| 4 | Confirm the proposed tier assignment per object | proposed tiers in front matter |
| 5 | Product and brand name; trademark registration | "Architecture Knowledge Graph" as working name |
| 6 | Pricing | placeholders only |
