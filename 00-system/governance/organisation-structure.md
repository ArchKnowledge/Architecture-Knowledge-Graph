# Organisation structure

How the ArchKnowledge GitHub organisation is laid out: repositories, teams, and how the product tiers map to repositories. Each part is marked with when it is created, so the structure can grow without being redesigned.

**Status: proposed (2026-09-30).** The repository owner decides what is created and when (`roles.yaml`: repository-owner may `assign-roles`, `configure-branch-protection`). AI assistants may propose changes to this document, never create repositories or teams on their own initiative.

Principles this follows: `commercial/commercial-principles.md` (proprietary content in a separate private repository with the same schemas and ID space, merged at build time), `commercial/licensing/licensing-model.md` (only community content in a public repository), validator rule E034 (organization-tier content never in this repository), and `CLAUDE.md` (product tiers are manifests, never branches).

## 1. Repositories

| Repository | Visibility | When | Holds |
|---|---|---|---|
| `Architecture-Knowledge-Graph` | private, public later | exists | Knowledge, `00-system/` schemas, `dakb.py` tooling. When the repository goes public it holds community content only. |
| `archknowledge.github.io` | public | exists | The generated website only, written by the `publish-site` workflow. Never edited by hand. |
| `.github` | public | exists | Organisation profile (`profile/README.md`) and default community files for all repositories. |
| `akg-professional` | private | before `Architecture-Knowledge-Graph` goes public | Professional and architect content, same `00-system/` and ID space, merged in at build time. `dakb.py validate --public` shows what must move. |
| `akg-org-template` | private | first organisation-tier customer | GitHub template repository for customer repositories. |
| `akg-org-<customer>` | private | per customer | Organisation-tier extensions of one customer. Access for that customer only. |
| `akg-schema` | private | three or more content repositories | `00-system/` and `dakb.py` as one versioned package, so the content repositories cannot drift apart. Until then the schemas stay in `Architecture-Knowledge-Graph`. |
| `akg-platform` | private | when a platform application exists | Applications behind planned capabilities (`products/capabilities.yaml`): interactive decision trees, advanced search, self-assessments. |

### GitHub descriptions

The text for each repository's *About* field on GitHub (repository page → ⚙️ next to *About*).

| Repository | Description |
|---|---|
| `Architecture-Knowledge-Graph` | A governed, interconnected knowledge graph for data and enterprise architecture: concepts, patterns, decisions, standards, governance, reference architectures and assessments, with schemas and validation tooling. |
| `archknowledge.github.io` | Generated website of the Architecture Knowledge Graph (Community edition). Published automatically; do not edit by hand. *Website:* `https://archknowledge.github.io` |
| `.github` | Organisation profile and default community files for ArchKnowledge. |
| `akg-professional` | Professional and Architect edition content of the Architecture Knowledge Graph. Same schemas and ID space; merged at build time. |
| `akg-org-template` | Template for customer extension repositories of the Architecture Knowledge Graph (organisation tier). |
| `akg-org-<customer>` | Organisation-specific architecture knowledge of <customer>, extending the Architecture Knowledge Graph with shared schemas. |
| `akg-schema` | Metamodel, schemas, vocabularies and validation tooling (dakb.py) shared by all Architecture Knowledge Graph repositories. |
| `akg-platform` | Applications on the Architecture Knowledge Graph: interactive decision trees, advanced search and self-assessments. |

- New repositories use the prefix `akg-`. `Architecture-Knowledge-Graph` keeps its name.
- Planned capabilities that are content (template packs, checklists, implementation guides) are knowledge objects and product manifests, not repositories.
- Every repository with content gets the same protection as `main` here: the `protect-main` ruleset (see `CONTRIBUTING.md`, *Repository setup decisions*).

## 2. Teams

GitHub teams grant repository access and are named after the repository roles in `roles.yaml`.

| Team | Parent | Role (`roles.yaml`) | Visibility | Repository access | Description (GitHub team description) |
|---|---|---|---|---|---|
| `owners` | | repository-owner | Visible | Admin as organisation owners | Repository owners: governance model, role assignments, commercial IP decisions and branch protection. |
| `maintainers` | | maintainer | Visible | Write | Maintain 00-system schemas, validation tooling, CI workflows and .github; code owners of those paths. |
| `publishers` | | publisher | Visible | Write | Run publish-site and tag releases; responsible for what reaches the public website and product releases. |
| `reviewers` | | reviewer | Visible | Write | Review pull requests for content quality; may set objects to validated or reject them. |
| `domain-owners` | `reviewers` | domain-owner | Visible | Inherited | Keep a domain coherent: assign reviewers, resolve conflicts, approve domain objects. |
| `modeling-semantics` | `domain-owners` | domain-owner | Visible | Inherited | Domain owners for data modeling, semantic architecture and metadata (domains 03–05). |
| `governance-quality` | `domain-owners` | domain-owner | Visible | Inherited | Domain owners for data governance, quality, master and reference data, security and privacy, architecture governance, standards (06, 07, 12, 13, 15, 16, 24). |
| `platforms-integration` | `domain-owners` | domain-owner | Visible | Inherited | Domain owners for data platforms, integration, lifecycle, migration, analytics and technology (08–11, 14, 17). |
| `architecture-practice` | `domain-owners` | domain-owner | Visible | Inherited | Domain owners for architecture, reference architectures, patterns, decisions, assessments, templates, examples, decision intelligence (02, 18–23, 25). |
| `architecture-board` | | governance role architecture-board | Visible | Read | Holds governance decision rights at board level; decides through governance records, not repository access. |
| `customer-<name>` | | none | Secret | `akg-org-<name>` only | External collaborators of <customer>; access to akg-org-<customer> only. |

- Create parent teams first (`reviewers`, then `domain-owners`, then the domain teams); GitHub only offers existing teams as parent. Repository access above is for `Architecture-Knowledge-Graph`. Customer teams are secret so organisation members cannot see the customer list. Teams other than `owners` stay empty until people are assigned to roles.
- Domains are grouped into four teams, not one per folder. A group is split when it has enough people.
- Child teams inherit their parent's access, so a domain owner is automatically a reviewer.
- When teams have members, `.github/CODEOWNERS` names teams instead of people, for example `/03-data-modeling/ @ArchKnowledge/modeling-semantics`. Membership changes then need no pull request.
- Governance roles (data owner, semantic architect and others) are decision rights about knowledge, not repository access. They stay in `roles.yaml`, not in GitHub teams.

## 3. Product tiers and repositories

| Tier (`products/`) | Content lives in | Delivered by |
|---|---|---|
| Community | `Architecture-Knowledge-Graph` (public later) | `archknowledge.github.io` |
| Professional, Architect | `akg-professional` | Build-time merge, releases |
| Team (organization tier) | `akg-org-<customer>` | The customer's own build |
| Enterprise, Platform | No content of their own; capabilities | `akg-platform` |

## Current state (2026-09-30)

- Exist: `Architecture-Knowledge-Graph` (private, `protect-main` ruleset active), `archknowledge.github.io` (public, GitHub Pages), `.github` (public; created by the owner, because the Claude GitHub App may not create organisation repositories).
- Not yet created: all teams.
- AI sessions cannot attach `.github` (names starting with a dot are refused), so its files, such as `profile/README.md`, are edited by the owner on GitHub.

## Open questions

- **Two lists of people.** GitHub team membership and the `members` of repository roles in `roles.yaml` both list people and can drift apart. Proposal: GitHub teams are the source of truth for repository access; `roles.yaml` stays the source of truth for governance decision rights and for the validator. The repository owner decides.
- **Security contact.** A `SECURITY.md` in `.github` needs a reporting channel that does not publish a personal e-mail address: a dedicated security address, or GitHub private vulnerability reporting once a public repository has code.
