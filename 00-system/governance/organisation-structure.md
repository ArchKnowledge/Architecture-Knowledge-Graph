# Organisation structure

How the ArchKnowledge GitHub organisation is laid out: repositories, teams, and how the product tiers map to repositories. Each part is marked with when it is created, so the structure can grow without being redesigned.

**Status: proposed (2026-09-30).** The repository owner decides what is created and when (`roles.yaml`: repository-owner may `assign-roles`, `configure-branch-protection`). AI assistants may propose changes to this document, never create repositories or teams on their own initiative.

Principles this follows: `commercial/commercial-principles.md` (proprietary content in a separate private repository with the same schemas and ID space, merged at build time), `commercial/licensing/licensing-model.md` (only community content in a public repository), validator rule E034 (organization-tier content never in this repository), and `CLAUDE.md` (product tiers are manifests, never branches).

## 1. Repositories

| Repository | Visibility | When | Holds |
|---|---|---|---|
| `Architecture-Knowledge-Graph` | private, public later | exists | Knowledge, `00-system/` schemas, `dakb.py` tooling. When the repository goes public it holds community content only. |
| `archknowledge.github.io` | public | exists | The generated website only, written by the `publish-site` workflow. Never edited by hand. |
| `.github` | public | now (not yet created) | Organisation profile (`profile/README.md`) and default community files for all repositories. |
| `akg-professional` | private | before `Architecture-Knowledge-Graph` goes public | Professional and architect content, same `00-system/` and ID space, merged in at build time. `dakb.py validate --public` shows what must move. |
| `akg-org-template` | private | first organisation-tier customer | GitHub template repository for customer repositories. |
| `akg-org-<customer>` | private | per customer | Organisation-tier extensions of one customer. Access for that customer only. |
| `akg-schema` | private | three or more content repositories | `00-system/` and `dakb.py` as one versioned package, so the content repositories cannot drift apart. Until then the schemas stay in `Architecture-Knowledge-Graph`. |
| `akg-platform` | private | when a platform application exists | Applications behind planned capabilities (`products/capabilities.yaml`): interactive decision trees, advanced search, self-assessments. |

- New repositories use the prefix `akg-`. `Architecture-Knowledge-Graph` keeps its name.
- Planned capabilities that are content (template packs, checklists, implementation guides) are knowledge objects and product manifests, not repositories.
- Every repository with content gets the same protection as `main` here: the `protect-main` ruleset (see `CONTRIBUTING.md`, *Repository setup decisions*).

## 2. Teams

GitHub teams grant repository access and are named after the repository roles in `roles.yaml`.

| Team | Parent | Role (`roles.yaml`) | Access |
|---|---|---|---|
| `owners` | | repository-owner | Organisation owners, admin on all repositories |
| `maintainers` | | maintainer | Write; code owner of `00-system/`, `.github/`, workflows |
| `publishers` | | publisher | May run `publish-site` and tag releases |
| `reviewers` | | reviewer | Write; reviews pull requests |
| `domain-owners` | `reviewers` | domain-owner | Inherits reviewer access |
| `modeling-semantics` | `domain-owners` | domain-owner | Domains 03, 04, 05 |
| `governance-quality` | `domain-owners` | domain-owner | Domains 06, 07, 12, 13, 15, 16, 24 |
| `platforms-integration` | `domain-owners` | domain-owner | Domains 08, 09, 10, 11, 14, 17 |
| `architecture-practice` | `domain-owners` | domain-owner | Domains 02, 18, 19, 20, 21, 22, 23, 25 |
| `architecture-board` | | governance role architecture-board | Decision rights only, no extra repository access |
| `customer-<name>` | | none | External collaborators on `akg-org-<name>` only |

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

- Exist: `Architecture-Knowledge-Graph` (private, `protect-main` ruleset active), `archknowledge.github.io` (public, GitHub Pages).
- Not yet created: `.github` (the Claude GitHub App may not create organisation repositories; the owner creates it) and all teams.

## Open questions

- **Two lists of people.** GitHub team membership and the `members` of repository roles in `roles.yaml` both list people and can drift apart. Proposal: GitHub teams are the source of truth for repository access; `roles.yaml` stays the source of truth for governance decision rights and for the validator. The repository owner decides.
- **Security contact.** A `SECURITY.md` in `.github` needs a reporting channel that does not publish a personal e-mail address: a dedicated security address, or GitHub private vulnerability reporting once a public repository has code.
