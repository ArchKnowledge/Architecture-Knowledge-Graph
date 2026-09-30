# Website

The public website of the Architecture Knowledge Graph: a static site **generated from the knowledge graph** in this repository. No backend, no database, no JavaScript framework.

## Run locally

Requirements: Python 3.9+.

```bash
pip install -r website/requirements.txt     # PyYAML, Markdown
python website/build.py                      # build into website/dist/ and check links
python website/build.py --serve              # build, then serve at http://localhost:8000
```

The build fails if the knowledge graph has blocking validation errors or if any internal link or anchor is broken.

## How it works

```text
repository (Markdown + YAML)          website/src/
        │                              ├── layout.html        page shell (header, nav, footer, SEO meta)
        │ read via 00-system/          ├── pages/*.html       hand-written pages with {{ placeholders }}
        │ validation/dakb.py           └── assets/            CSS, favicon, 20 lines of JS (mobile menu)
        ▼                                      │
   website/build.py ───────────────────────────┘
        │
        ▼
   website/dist/   index, why, knowledge-graph, explore, products, governance, roadmap, 404
                   knowledge/<id>.html   one page per published object (permanent ID URLs)
                   explore/<domain>.html one page per domain
                   sitemap.xml, robots.txt, .nojekyll
```

- **The repository is the source of truth.** Pages about knowledge are generated from the object files; numbers, lists, graphs, the lifecycle and the product tiers are read at build time (`products/*/manifest.yaml` and `products/capabilities.yaml` for products, `commercial/release-management/roadmap.yaml` for the roadmap). Nothing is copied by hand.
- **Commercial boundary.** Only objects whose `publication_tier` is in `publish_tiers` (default: `community`) get pages. Other objects appear at most as a title with a tier tag.
- **Honest status.** Every object page shows its lifecycle status; unapproved objects carry a "Draft knowledge" notice. For the official launch, restrict `publish_statuses` in `site.config.yaml` to approved states.
- **Graph drawings** are SVG computed at build time (deterministic force layout for the home page, radial layout for the example). They work without JavaScript and every node is a link.
- **Private repository.** While `repository_public: false`, the site does not deep-link into repository files (visitors would get 404s); it shows file paths instead and labels the GitHub link "private".
- **Accessible and fast:** semantic HTML, skip link, visible focus, labelled SVGs, light/dark via `prefers-color-scheme`, system fonts (no third-party requests), a small static footprint.

## Search and feedback

- **Search:** `search.html` searches a `search-index.json` generated at build time (published objects, domains, site pages) with ~100 lines of dependency-free JavaScript: every term must match; title, ID and phrase matches rank highest; results show type, domain, ID and a highlighted snippet. Without JavaScript the page points to Explore. Only published (community) content is indexed.
- **Feedback:** a "Send feedback" link in the footer, "Give feedback on this page" on every knowledge page (prefilled with the object's ID and title) and a "tell us" link when a search finds nothing. The destination is `feedback_url` in `site.config.yaml` — currently an e-mail address. A `mailto:` gets a subject and a structured body (page, kind of feedback, what should change, source); a GitHub issue-form URL is prefilled instead (`.github/ISSUE_TEMPLATE/feedback.yml`, kept for people with repository access); any other URL is used as-is. The build warns while the feedback URL points to issues of a private repository, which public visitors cannot open.

## Configuration — `site.config.yaml`

| Key | Purpose |
|---|---|
| `site_url` | Absolute URL of the deployed site (canonical links, Open Graph, sitemap). **Placeholder** — set it when hosting is decided. |
| `repository_url`, `repository_public` | Repository link and whether deep links are safe. |
| `publish_tiers` | Content tiers rendered as pages. |
| `publish_statuses` | Lifecycle states rendered as pages. |
| `feedback_url` | Destination of all feedback links (GitHub issue form, `mailto:` or any URL). |
| `featured_domains` | The domain cards on the Explore page. |
| `example_object` | The object used for the relationship example. |

## Deploy

Any static host works: upload `website/dist/`. A GitHub Pages workflow is included (`.github/workflows/website.yml`): it builds and link-checks on every push and pull request, and deploys **only when run manually** (`workflow_dispatch`). GitHub Pages must be enabled with "GitHub Actions" as source; for a private repository this requires a paid GitHub plan. Other options: Netlify, Cloudflare Pages or any object storage with static hosting (build command `pip install -r website/requirements.txt && python website/build.py`, output `website/dist`).

## Evolving toward a platform

The site is deliberately a pure function of the repository. Later phases can add, without redesign:

1. **Search** — a JSON index generated next to the pages (from `dakb.py export`).
2. **API** — serve `graph.json` / per-object JSON from the same build; later from a graph store loaded from the export.
3. **Interactive decision trees and assessments** — generated from decision-tree and assessment objects.
4. **Authenticated tiers** — the same generator with a different `publish_tiers`, served behind authentication; the knowledge model does not change.
5. **Incremental builds** — when the graph grows large, build only changed objects; object URLs are permanent IDs, so links remain stable.

## Editing pages

Edit `src/pages/*.html` (front matter: `title`, `description`). Available placeholders are defined in `fragments()` in `build.py`; an unknown placeholder fails the build.
