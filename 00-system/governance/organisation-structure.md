# Organisation structure

How the ArchKnowledge GitHub organisation is laid out: repositories, teams, and how the product tiers map to repositories. Each part is marked with when it is created, so the structure can grow without being redesigned.

**Status: proposed (2026-09-30); updated 2026-10-14.** The repository owner decides what is created and when (`roles.yaml`: repository-owner may `assign-roles`, `configure-branch-protection`). AI assistants may propose changes to this document, never create repositories or teams on their own initiative.

Principles this follows: `commercial/commercial-principles.md` (proprietary content in a separate private repository with the same schemas and ID space, merged at build time), `commercial/licensing/licensing-model.md` (only community content in a public repository), validator rule E034 (organization-tier content never in this repository), and `CLAUDE.md` (product tiers are manifests, never branches).

## 1. Repositories

**Decision of the owner (2026-10-14): the organisation keeps the knowledge repository, the site and the organisation profile.** The paid editions and the platform application are not being built for now. The repositories created for them on 2026-09-30 are retired (archived or deleted by the owner), and backups are kept by the owner (`git clone --mirror`).

| Repository | Visibility | Holds |
|---|---|---|
| `Architecture-Knowledge-Graph` | private, public later | Knowledge, `00-system/` schemas, `dakb.py` tooling, products and commercial definitions. When the repository goes public it holds community content only. |
| `archknowledge.github.io` | public | The generated website only, written by the `publish-site` workflow (secret `SITE_TOKEN`). Never edited by hand. |
| `.github` | public | Organisation profile (`profile/README.md`, shown on https://github.com/ArchKnowledge) and default community files (code of conduct, contributing). |

**Retired (2026-10-14).** None of these was needed by the repositories above:

| Repository | What it held |
|---|---|
| `akg-professional` | Scaffold for Professional and Architect content (no content yet). |
| `akg-org-template`, `akg-org--customer-` | Scaffold for customer repositories (no content). |
| `akg-schema` | Reserved; empty apart from a README. |
| `akg-platform` | Phase-1 platform: PostgreSQL migrations (users, organizations, entitlements, billing, knowledge snapshot), catalog sync, a Next.js web application, and its docs. Its Supabase staging database is retired with it. |

**If paid editions are built later**, the layout below is the plan. The retired repositories, restored from backup, are its starting point.

| Repository | Visibility | When | Holds |
|---|---|---|---|
| `akg-professional` | private | before `Architecture-Knowledge-Graph` goes public | Professional and architect content, same `00-system/` and ID space, merged in at build time. `dakb.py validate --public` shows what must move. |
| `akg-org-template` | private | first organisation-tier customer | GitHub template repository for customer repositories. |
| `akg-org-<customer>` | private | per customer | Organisation-tier extensions of one customer. Access for that customer only. |
| `akg-schema` | private | three or more content repositories | `00-system/` and `dakb.py` as one versioned package, so the content repositories cannot drift apart. Until then the schemas stay in `Architecture-Knowledge-Graph`. |
| `akg-platform` | private | when a platform application is built | Applications behind planned capabilities (`products/capabilities.yaml`), accounts, entitlements and payments. |

### GitHub descriptions

The text for each repository's *About* field on GitHub (repository page → ⚙️ next to *About*).

| Repository | Description |
|---|---|
| `Architecture-Knowledge-Graph` | A governed, interconnected knowledge graph for data and enterprise architecture: concepts, patterns, decisions, standards, governance, reference architectures and assessments, with schemas and validation tooling. |
| `archknowledge.github.io` | Generated website of the Architecture Knowledge Graph (Community edition). Published automatically; do not edit by hand. *Website:* `https://archknowledge.github.io` |
| `.github` | Organisation profile and default community files for ArchKnowledge. |

The descriptions of the retired repositories are kept in Git history (this file before 2026-10-14).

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
| `customer-<name>` | | none | Secret | `akg-org-<name>` only | Only if customer repositories are created (section 1, plan). |

- Create parent teams first (`reviewers`, then `domain-owners`, then the domain teams); GitHub only offers existing teams as parent. Repository access above is for `Architecture-Knowledge-Graph`. Customer teams are secret so organisation members cannot see the customer list. Teams other than `owners` stay empty until people are assigned to roles.
- Domains are grouped into four teams, not one per folder. A group is split when it has enough people.
- Child teams inherit their parent's access, so a domain owner is automatically a reviewer.
- When teams have members, `.github/CODEOWNERS` names teams instead of people, for example `/03-data-modeling/ @ArchKnowledge/modeling-semantics`. Membership changes then need no pull request.
- Governance roles (data owner, semantic architect and others) are decision rights about knowledge, not repository access. They stay in `roles.yaml`, not in GitHub teams.

## 3. Product tiers and repositories

| Tier (`products/`) | Content lives in | Delivered by |
|---|---|---|
| Community | `Architecture-Knowledge-Graph` (public later) | `archknowledge.github.io` |
| Professional, Architect | `Architecture-Knowledge-Graph` (tiers `professional`, `architect`), not published | Not delivered; the website publishes the community tier only |
| Team, Enterprise, Platform | None | Not built |

## Current state (2026-10-14)

- Exist: `Architecture-Knowledge-Graph` (private, `protect-main` ruleset active), `archknowledge.github.io` (public, GitHub Pages) and `.github` (public, organisation profile).
- Retired by the owner: `akg-professional`, `akg-org-template`, `akg-org--customer-`, `akg-schema`, `akg-platform`, with their secrets (`AKG_READ_TOKEN`, `DATABASE_URL`) and the Supabase projects. The offers and billing policy in `commercial/` stay: they are the owner's commercial decisions, independent of any implementation.
- Not created: all teams.
- The Claude GitHub App cannot create organisation repositories; the owner creates them.

## Open questions

- **Two lists of people.** GitHub team membership and the `members` of repository roles in `roles.yaml` both list people and can drift apart. Proposal: GitHub teams are the source of truth for repository access; `roles.yaml` stays the source of truth for governance decision rights and for the validator. The repository owner decides.
- **Security contact.** `SECURITY.md` needs a reporting channel that does not publish a personal e-mail address: a dedicated security address, or GitHub private vulnerability reporting once a public repository has code.
- Questions that only matter when paid editions are built again (validating customer repositories against E034, where governance records and IDs of non-community content live) are recorded in issue #12 and this file's Git history.
