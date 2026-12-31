#!/usr/bin/env python3
"""Build the static website from the knowledge graph.

    python website/build.py            # build into website/dist/
    python website/build.py --serve    # build, then serve on http://localhost:8000

The repository is the source of truth. This script reads it through the same
module the validator uses (00-system/validation/dakb.py), refuses to build a
graph with blocking errors, and generates:

- hand-written pages (website/src/pages/*.html) with generated fragments
  inserted at {{ placeholder }} markers;
- one page per published knowledge object (knowledge/<id>.html);
- one page per domain (explore/<slug>.html);
- one interactive page per decision with a decision tree (decide/<id>.html);
- one page per decision on which a person can review it (review/<id>.html);
- sitemap.xml, robots.txt, 404.html;
- a link check over everything it wrote.

Only objects whose lifecycle status is in `publish_statuses` (site.config.yaml)
are rendered; other objects appear at most as a title with their status.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import http.server
import json
import math
import random
import re
import shutil
import sys
from collections import Counter, defaultdict
from functools import partial
from pathlib import Path
from urllib.parse import quote

import markdown
import yaml

SITE = Path(__file__).resolve().parent
REPO = SITE.parent
SRC = SITE / "src"
DIST = SITE / "dist"
sys.path.insert(0, str(REPO / "00-system" / "validation"))
import advisor  # noqa: E402
import catalogue  # noqa: E402
import coverage  # noqa: E402
import reviews  # noqa: E402
import dakb  # noqa: E402
import decision_engine  # noqa: E402
import governance_engine  # noqa: E402
import review_sheet  # noqa: E402
import search  # noqa: E402

E = html.escape

TYPE_LABEL = {
    "concept": "Concept", "principle": "Principle", "pattern": "Pattern", "anti-pattern": "Anti-pattern",
    "decision": "Decision", "decision-tree": "Decision tree", "standard": "Standard", "technology": "Technology",
    "reference-architecture": "Reference architecture", "template": "Template", "assessment": "Assessment",
    "assessment-criterion": "Assessment criterion", "role": "Role", "control": "Control",
    "governance": "Governance model", "governance-decision": "Governance decision", "process": "Process",
    "requirement": "Requirement", "example": "Example", "governance-rule": "Governance rule", "method": "Method",
    "framework": "Framework", "capability": "Capability", "scoring-model": "Scoring model",
    "recommendation-rule": "Recommendation rule", "architecture-rule": "Architecture rule",
}
TYPE_GROUP = {  # colour group used by CSS (.t-<group>) and the graph legend
    "concept": "concept", "principle": "principle", "pattern": "pattern", "anti-pattern": "anti",
    "decision": "decision", "decision-tree": "decision", "standard": "standard", "technology": "tech",
    "reference-architecture": "refarch", "template": "tool", "assessment": "tool",
    "assessment-criterion": "tool", "role": "gov", "control": "gov", "governance": "gov",
    "governance-decision": "gov", "process": "gov", "requirement": "concept", "example": "concept",
    "governance-rule": "gov", "method": "tool", "framework": "decision", "capability": "concept",
    "scoring-model": "decision", "recommendation-rule": "decision", "architecture-rule": "gov",
}
LEGEND = [("concept", "Concept"), ("principle", "Principle"), ("pattern", "Pattern"), ("anti", "Anti-pattern"),
          ("decision", "Decision / tree"), ("gov", "Governance"), ("standard", "Standard"),
          ("tech", "Technology"), ("refarch", "Reference architecture"), ("tool", "Assessment / template")]
NAV = [("why.html", "Why"), ("knowledge-graph.html", "Knowledge Graph"), ("explore.html", "Explore"),
       ("decide.html", "Decide"),
       ("governance.html", "Governance"), ("roadmap.html", "Roadmap"),
       ("search.html", "Search")]


def plural(label: str, n: int) -> str:
    if n == 1:
        return label
    if label.endswith("criterion"):
        return label[:-9] + "criteria"
    if label.endswith("y") and not label.endswith(("ay", "ey", "oy")):
        return label[:-1] + "ies"
    return label + "s"


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


# --------------------------------------------------------------------------- model
class Site:
    def __init__(self) -> None:
        self.cfg = yaml.safe_load((SITE / "site.config.yaml").read_text(encoding="utf-8"))
        self.phases = yaml.safe_load((REPO / "00-system" / "roadmap.yaml").read_text(encoding="utf-8"))["phases"]
        self.phase = next(ph for ph in self.phases if ph["status"] == "in-progress")
        self.kcfg = dakb.Config()
        self.graph = dakb.load_docs()
        findings = dakb.Validator(self.kcfg, self.graph, None, dt.date.today()).run()
        errors = [f for f in findings if f.level == "ERROR"]
        if errors:
            for f in errors:
                print(f"ERROR {f.code} {f.path}: {f.message}", file=sys.stderr)
            raise SystemExit("knowledge graph has blocking errors; site not built")
        self.objects = [d for d in self.graph.docs if d.is_object]
        self.by_title = {d.meta["title"]: d for d in self.objects}
        self.published = {d.meta["title"] for d in self.objects
                          if d.meta.get("status") in self.cfg["publish_statuses"]}
        # normalised, de-duplicated edges in canonical direction
        seen = set()
        self.edges = []
        for s, r, t in self.graph.edges:
            if r not in self.kcfg.canonical:
                s, r, t = t, self.kcfg.relationships[r]["inverse"], s
            key = (s.meta["id"], r, t.meta["id"])
            if key not in seen:
                seen.add(key)
                self.edges.append((s, r, t))
        self.domains = self.kcfg.domains
        self.folder_of = {d["name"]: d["folder"] for d in self.domains}
        self.decisions = []  # (decision, its tree), both published
        for d in advisor.advisable(self.graph):
            trees = advisor.linked_logic(self.graph, d)["decision-tree"]
            if len(trees) > 1:
                raise SystemExit(f"{d.stem} has {len(trees)} decision trees; decide.js runs one per page")
            if len(advisor.linked_logic(self.graph, d)["scoring-model"]) > 1:
                raise SystemExit(f"{d.stem} has more than one scoring model; decide.js compares with one per page")
            if trees and self.is_pub(d) and self.is_pub(trees[0]):
                self.decisions.append((d, trees[0]))
        self.questions = catalogue.common_questions()
        self.question_of = {q["answer"]: q for group in self.questions["groups"] for q in group["questions"]}
        self.work = coverage.work_list(self.graph, self.decisions, self.published)  # what needs a review or a check
        self.n_reviewed = sum(map(reviews.is_reviewed, self.objects))
        self.n_decisions_reviewed = sum(d["state"] in ("due", "done") for d in self.work["decisions"])
        self.n_approved = sum(d.meta["status"] in advisor.APPROVED for d in self.objects)

    # -- helpers
    def is_pub(self, d) -> bool:
        return d.meta["title"] in self.published

    def obj_href(self, d, prefix: str) -> str:
        return f"{prefix}knowledge/{d.meta['id'].lower()}.html"

    def domain_members(self, name: str):
        folder = self.folder_of.get(name, "\0")
        return [d for d in self.objects if d.meta.get("domain") == name or d.rel.startswith(folder + "/")]

    def repo_link(self, path: str = "", label: str | None = None) -> str:
        """Link into the repository. Deep links only when the repository is public."""
        base = self.cfg["repository_url"]
        if self.cfg.get("repository_public"):
            url = f"{base}/blob/HEAD/{quote(path)}" if path else base
            return f'<a href="{E(url)}">{E(label or path or "GitHub")}</a>'
        if path:
            return f"<code>{E(path)}</code>"
        return f'<a href="{E(base)}">{E(label or "GitHub")}</a> <span class="muted">(private)</span>'

    def feedback_link(self, subject: str = "", page_ref: str = "") -> str:
        """Feedback URL; GitHub issue-form URLs and {page} placeholders get the page prefilled, mailto: gets a subject."""
        from urllib.parse import quote as q
        url = self.cfg.get("feedback_url") or ""
        if not url:
            return ""
        if "github.com" in url and "/issues/new" in url:
            sep = "&" if "?" in url else "?"
            parts = [f"title={q('[Feedback] ' + subject)}" if subject else "", f"page={q(page_ref)}" if page_ref else ""]
            extra = "&".join(p for p in parts if p)
            return url + (sep + extra if extra else "")
        if url.startswith("mailto:"):
            body = (f"Page or knowledge object: {page_ref or '(page title, ID or URL)'}\n"
                    "Kind of feedback (factual error / unclear / missing / terminology / suggestion / other): \n"
                    "What should change, and why:\n\n\nSource (optional):\n")
            subj = "Feedback: " + (subject or "Architecture Knowledge Graph")
            return url + ("&" if "?" in url else "?") + f"subject={q(subj)}&body={q(body)}"
        if "{page}" in url:  # form services (Tally, Google Forms): prefill the page field
            return url.replace("{page}", q(page_ref))
        return url

    def ref(self, title: str, prefix: str, label: str | None = None) -> str:
        """Render a reference to an object: a link if published, otherwise a labelled title."""
        d = self.by_title.get(title)
        text = E(label or title)
        if d is None:
            return text
        if self.is_pub(d):
            return f'<a class="ref t-{TYPE_GROUP[d.otype]}" href="{self.obj_href(d, prefix)}">{text}</a>'
        status = E(d.meta.get("status"))
        return f'<span class="ref-locked" title="Not published on this site (status: {status})">{text} <span class="status-tag">{status}</span></span>'


# --------------------------------------------------------------------------- layout
def layout(site: Site, *, title: str, description: str, body: str, path: str, prefix: str,
           active: str = "", extra_head: str = "") -> str:
    base = site.cfg["site_url"].rstrip("/")
    canonical = f"{base}/{path}" if path != "index.html" else f"{base}/"
    full_title = title if title == site.cfg["site_name"] else f"{title} · {site.cfg['site_name']}"
    current = ' aria-current="page"'
    nav = "\n".join(
        f'<li><a href="{prefix}{href}"{current if href == active else ""}>{E(label)}</a></li>'
        for href, label in NAV)
    gh_note = "" if site.cfg.get("repository_public") else ' <span class="nav-note">private</span>'
    tpl = (SRC / "layout.html").read_text(encoding="utf-8")
    values = {
        "title": E(full_title), "description": E(description), "canonical": E(canonical),
        "og_title": E(title), "preview_image": E(f"{base}/assets/link-preview.png"), "prefix": prefix, "nav": nav, "body": body, "extra_head": extra_head,
        "repo_url": E(site.cfg["repository_url"]), "gh_note": gh_note, "phase_n": str(site.phase["n"]), "year": str(dt.date.today().year),
        "footer_repo": site.repo_link(label="Source repository"),
        "n_objects": str(len(site.objects)), "n_edges": str(len(site.edges)),
        "n_reviewed": str(site.n_reviewed), "n_approved": str(site.n_approved),
        "build_date": dt.date.today().isoformat(),
        "feedback": (f'<a href="{E(site.feedback_link())}">Send feedback</a> · ' if site.feedback_link() else ""),
    }
    return re.sub(r"\{\{\s*(\w+)\s*\}\}", lambda m: values[m.group(1)], tpl)


# --------------------------------------------------------------------------- graph drawing
def force_layout(nodes, edges, width, height, seed=7, iterations=400):
    """Deterministic Fruchterman-Reingold layout. Small graphs only (build time)."""
    rnd = random.Random(seed)
    pos = {n: [rnd.uniform(0.2, 0.8) * width, rnd.uniform(0.2, 0.8) * height] for n in nodes}
    k = math.sqrt(width * height / max(len(nodes), 1)) * 0.78
    temp = width / 8
    for _ in range(iterations):
        disp = {n: [0.0, 0.0] for n in nodes}
        for i, a in enumerate(nodes):
            for b in nodes[i + 1:]:
                dx, dy = pos[a][0] - pos[b][0], pos[a][1] - pos[b][1]
                dist = math.hypot(dx, dy) or 0.01
                f = k * k / dist
                disp[a][0] += dx / dist * f; disp[a][1] += dy / dist * f
                disp[b][0] -= dx / dist * f; disp[b][1] -= dy / dist * f
        for a, b in edges:
            dx, dy = pos[a][0] - pos[b][0], pos[a][1] - pos[b][1]
            dist = math.hypot(dx, dy) or 0.01
            f = dist * dist / k
            disp[a][0] -= dx / dist * f; disp[a][1] -= dy / dist * f
            disp[b][0] += dx / dist * f; disp[b][1] += dy / dist * f
        for n in nodes:  # gravity keeps components together
            disp[n][0] += (width / 2 - pos[n][0]) * 0.02 * k / 10
            disp[n][1] += (height / 2 - pos[n][1]) * 0.02 * k / 10
            dx, dy = disp[n]
            dist = math.hypot(dx, dy) or 0.01
            pos[n][0] += dx / dist * min(dist, temp)
            pos[n][1] += dy / dist * min(dist, temp)
        temp *= 0.985
    # fit into the box with a margin
    xs, ys = [p[0] for p in pos.values()], [p[1] for p in pos.values()]
    mx, my = 60, 34
    sx = (width - 2 * mx) / ((max(xs) - min(xs)) or 1)
    sy = (height - 2 * my) / ((max(ys) - min(ys)) or 1)
    return {n: (mx + (p[0] - min(xs)) * sx, my + (p[1] - min(ys)) * sy) for n, p in pos.items()}


def home_graph(site: Site, prefix: str) -> str:
    pub = [d for d in site.objects if site.is_pub(d)]
    deg = Counter()
    for s, _, t in site.edges:
        if site.is_pub(s) and site.is_pub(t):
            deg[s.meta["id"]] += 1
            deg[t.meta["id"]] += 1
    top = sorted(pub, key=lambda d: (-deg[d.meta["id"]], d.meta["id"]))[: site.cfg["home_graph_max_nodes"]]
    ids = [d.meta["id"] for d in top]
    idset = set(ids)
    byid = {d.meta["id"]: d for d in top}
    edges = sorted({(s.meta["id"], t.meta["id"]) for s, _, t in site.edges
                    if s.meta["id"] in idset and t.meta["id"] in idset})
    W, H = 600, 470
    pos = force_layout(ids, edges, W, H)
    radius = {i: 4 + min(deg[i], 14) * 0.55 for i in ids}
    placed, labelled = [(x - radius[i], y - radius[i], x + radius[i], y + radius[i]) for i, (x, y) in pos.items()], {}  # a label covers no dot or label
    for i in sorted(ids, key=lambda i: (-deg[i], i)):  # most connected first
        x, y = pos[i]
        r, w = radius[i], len(byid[i].meta["title"]) * 7.4
        for anchor, tx, ty, x0 in (("start", x + r + 5, y + 4, x + r + 5), ("end", x - r - 5, y + 4, x - r - 5 - w),
                                   ("middle", x, y - r - 7, x - w / 2), ("middle", x, y + r + 15, x - w / 2)):
            box = (x0, ty - 13, x0 + w, ty + 4)
            if x0 >= 2 and box[2] <= W - 2 and box[1] >= 2 and box[3] <= H - 2 \
                    and all(box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3] for b in placed):
                placed.append(box)
                labelled[i] = (anchor, tx, ty)
                break
        if len(labelled) >= 12:
            break
    out = [f'<svg class="kg" viewBox="0 0 {W} {H}" role="group" aria-labelledby="kg-title kg-desc">',
           '<title id="kg-title">Knowledge graph overview</title>',
           f'<desc id="kg-desc">The {len(ids)} most connected knowledge objects and the {len(edges)} typed '
           'relationships between them, generated from the repository. Each node links to its page.</desc>',
           '<g class="kg-edges">']
    for a, b in edges:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
    out.append("</g><g class=\"kg-nodes\">")
    for i in ids:
        d, (x, y) = byid[i], pos[i]
        r = radius[i]
        g = TYPE_GROUP[d.otype]
        label = ""
        if i in labelled:
            anchor, tx, ty = labelled[i]
            label = f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}">{E(d.meta["title"])}</text>'
        out.append(f'<a href="{site.obj_href(d, prefix)}" class="t-{g}"><title>{E(d.meta["title"])} '
                   f'({E(TYPE_LABEL[d.otype])})</title><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"/>{label}</a>')
    out.append("</g></svg>")
    return "\n".join(out)


def ego_graph(site: Site, title: str, prefix: str) -> str:
    center = site.by_title[title]
    cid = center.meta["id"]
    rels = []
    for s, r, t in site.edges:
        if s is center:
            rels.append((r, t))
        elif t is center:
            rels.append((site.kcfg.relationships[r]["inverse"], s))
    rels.sort(key=lambda x: (x[0], x[1].meta["title"]))
    W, H = 1000, 540
    cx, cy = W / 2, H / 2
    n = len(rels)
    rx, ry = 250, 200
    out = [f'<svg class="kg ego" viewBox="0 0 {W} {H}" role="group" aria-labelledby="ego-title ego-desc">',
           f'<title id="ego-title">Relationships of {E(title)}</title>',
           f'<desc id="ego-desc">{E(title)} and its {n} typed relationships, generated from the repository.</desc>']
    nodes = []
    for i, (r, d) in enumerate(rels):
        a = -math.pi / 2 + 2 * math.pi * i / n
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        mx, my = cx + (x - cx) * 0.52, cy + (y - cy) * 0.52
        out.append(f'<line class="ego-edge" x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}"/>')
        out.append(f'<text class="edge-label" x="{mx:.1f}" y="{my:.1f}" text-anchor="middle">{E(r)}</text>')
        anchor = "middle" if abs(x - cx) < 40 else ("start" if x > cx else "end")
        dx = 0 if anchor == "middle" else (12 if anchor == "start" else -12)
        dy = -14 if (anchor == "middle" and y < cy) else (22 if anchor == "middle" else 4)
        inner = (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8"/><text x="{x + dx:.1f}" y="{y + dy:.1f}" '
                 f'text-anchor="{anchor}">{E(d.meta["title"])}</text>')
        g = TYPE_GROUP[d.otype]
        if site.is_pub(d):
            nodes.append(f'<a href="{site.obj_href(d, prefix)}" class="t-{g}"><title>{E(d.meta["title"])} '
                         f'({E(TYPE_LABEL[d.otype])})</title>{inner}</a>')
        else:
            nodes.append(f'<g class="t-{g} locked">{inner}</g>')
    out += nodes
    out.append(f'<a href="{site.obj_href(center, prefix)}" class="t-concept center"><circle cx="{cx}" cy="{cy}" r="15"/>'
               f'<text x="{cx}" y="{cy + 34}" text-anchor="middle">{E(title)}</text></a>')
    out.append("</svg>")
    return "\n".join(out)


def legend_html() -> str:
    items = "".join(f'<li><span class="dot t-{g}"></span>{E(l)}</li>' for g, l in LEGEND)
    return f'<ul class="legend" aria-label="Legend: node colour by object type">{items}</ul>'


def reachable(content: str) -> str:
    """Tables and preformatted text scroll sideways on a small screen: let the keyboard reach them, with a name from the heading above."""
    heading = ["this page"]

    def rep(m):
        if m[1]:
            heading[0] = html.unescape(re.sub(r"<[^>]+>", "", m[2])).strip()
            return m[0]
        if m[0] == "</table>":
            return "</table></div>"
        name = f'tabindex="0" role="group" aria-label="{E(("Table: " if m[0] == "<table>" else "Text block: ") + heading[0])}"'
        return f'<div class="table-scroll" {name}><table>' if m[0] == "<table>" else f"<pre {name}>"
    return re.sub(r"<(h[1-6])\b[^>]*>(.*?)</\1>|<table>|</table>|<pre>", rep, content, flags=re.S)


# --------------------------------------------------------------------------- fragments
def privacy_html(site: Site) -> str:
    """PRIVACY.md is the source of the website's privacy page; its links to repository files become repository links."""
    text = (REPO / "PRIVACY.md").read_text(encoding="utf-8").split("\n", 1)[1]   # the page has its own h1
    text = re.sub(r"\]\((?!https?://|#)([^)]+)\)", lambda m: f"]({site.cfg['repository_url']}/blob/HEAD/{m[1]})", text)
    return reachable(markdown.markdown(text, extensions=["tables", "sane_lists"]))


def fragments(site: Site, prefix: str) -> dict:
    cfg, objs = site.cfg, site.objects
    counts = Counter(d.otype for d in objs)
    statuses = Counter(d.meta.get("status") for d in objs)
    f = {}
    f["n_objects"] = str(len(objs))
    f["n_edges"] = str(len(site.edges))
    f["n_published"] = str(len(site.published))
    f["n_rel_types"] = str(len(site.kcfg.relationships))
    f["n_domains"] = str(len(site.domains))
    f["n_rules"] = str(len(yaml.safe_load((REPO / "00-system/validation/rules.yaml").read_text())["rules"]))
    f["n_reviewed"], f["n_approved"] = str(site.n_reviewed), str(site.n_approved)
    f["n_decisions"], f["n_decisions_reviewed"] = str(len(site.decisions)), str(site.n_decisions_reviewed)
    f["home_graph"] = home_graph(site, prefix)
    f["legend"] = legend_html()
    f["repo_link"] = site.repo_link(label="the source repository")
    f["privacy"] = privacy_html(site)
    fb = site.feedback_link()
    f["feedback_link"] = E(fb) if fb else "roadmap.html#get-involved"
    order = ["concept", "principle", "pattern", "anti-pattern", "decision", "decision-tree",
             "framework", "scoring-model", "recommendation-rule", "architecture-rule",
             "reference-architecture", "standard", "technology", "capability", "method", "governance",
             "governance-rule", "process", "role", "control", "assessment", "assessment-criterion",
             "template", "requirement", "example"]
    f["type_stats"] = "".join(
        f'<li><span class="stat-n">{counts[t]}</span><span class="stat-l">{E(plural(TYPE_LABEL[t], counts[t]))}</span></li>'
        for t in order if counts[t])

    # knowledge graph page
    ex = cfg["example_object"]
    f["example_title"] = E(ex)
    f["example_ref"] = site.ref(ex, prefix)
    f["ego_graph"] = ego_graph(site, ex, prefix)
    lines = [E(ex)]
    center = site.by_title[ex]
    rels = sorted([(r, t) for s, r, t in site.edges if s is center] +
                  [(site.kcfg.relationships[r]["inverse"], s) for s, r, t in site.edges if t is center],
                  key=lambda x: (x[0], x[1].meta["title"]))
    for i, (r, d) in enumerate(rels):
        branch = "└──" if i == len(rels) - 1 else "├──"
        lines.append(f"   {branch} {E(r)} → {site.ref(d.meta['title'], prefix)} <span class=\"muted\">({E(TYPE_LABEL[d.otype])})</span>")
    f["example_tree"] = "\n".join(lines)
    used = Counter(r for _, r, _ in site.edges)
    cats = defaultdict(list)
    for name, r in site.kcfg.relationships.items():
        cats[r["category"]].append((name, r))
    rows = []
    for cat in ["semantic", "structural", "realization", "dependency", "governance", "flow", "causal",
                "decision", "assessment", "scope", "provenance", "lifecycle", "generic"]:
        if cat not in cats:
            continue
        names = ", ".join(f"<code>{E(n)}</code>" for n, r in cats[cat] if n in site.kcfg.canonical)
        n_used = sum(used[n] for n, _ in cats[cat])
        rows.append(f"<tr><th scope=\"row\">{E(cat.title())}</th><td>{names}</td><td class=\"num\">{n_used}</td></tr>")
    f["relationship_table"] = "\n".join(rows)
    f["type_table"] = "\n".join(
        f'<tr><th scope="row"><span class="dot t-{TYPE_GROUP[t]}"></span>{E(TYPE_LABEL[t])}</th>'
        f'<td>{E(site.kcfg.types[t]["description"])}</td><td class="num">{counts[t]}</td></tr>'
        for t in order if t in site.kcfg.types)

    # explore
    cards = []
    for fd in cfg["featured_domains"]:
        members = site.domain_members(fd["domain"])
        pub = sorted([d for d in members if site.is_pub(d)], key=lambda d: (d.otype != "concept", d.meta["title"]))
        dom = next(d for d in site.domains if d["name"] == fd["domain"])
        samples = "".join(f"<li>{site.ref(d.meta['title'], prefix)}</li>" for d in pub[:4])
        cards.append(
            f'<article class="card domain-card"><h3><a href="{prefix}explore/{slug(fd["domain"])}.html">{E(fd["label"])}</a></h3>'
            f'<p>{E(dom["description"])}</p><ul class="samples">{samples}</ul>'
            f'<p class="card-meta">{len(members)} objects · {len(pub)} published here</p></article>')
    f["domain_cards"] = "\n".join(cards)
    f["all_domains"] = "\n".join(
        f'<tr><td class="num">{E(d["code"])}</td><td><a href="{prefix}explore/{slug(d["name"])}.html">{E(d["name"])}</a></td>'
        f'<td class="num">{len(site.domain_members(d["name"]))}</td><td><code>{E(d["folder"])}/</code></td></tr>'
        for d in site.domains)

    # decide
    f["repo_url"] = E(cfg["repository_url"])
    f["common_questions"] = "\n".join(
        f'<section class="card asked"><h2>{E(group["name"])}</h2><ul>{items}</ul></section>'
        for group in site.questions["groups"] if (items := "".join(question_item(site, q, prefix) for q in group["questions"])))
    f["home_questions"] = "".join(question_item(site, q, prefix) for a in site.questions["home"] for q in [site.question_of[a]])
    f["n_questions"] = str(sum(len(group["questions"]) for group in site.questions["groups"]))

    # roadmap
    st_label = {"done": "Done", "in-progress": "In progress", "planned": "Planned", "future": "Future"}
    f["phases"] = "\n".join(
        f'<li class="phase phase-{E(ph["status"])}"><span class="phase-n">Phase {ph["n"]}</span>'
        f'<h3>{E(ph["name"])}</h3><span class="badge badge-{E(ph["status"])}">{E(st_label[ph["status"]])}</span>'
        f'<p>{E(ph["outcome"])}</p></li>' for ph in site.phases)
    f["phase_now"] = E(f'phase {site.phase["n"]}, {site.phase["name"].lower()}')

    # governance
    cov = coverage.coverage(site.kcfg, site.graph)

    def trust_rows(rows, name):
        return "\n".join(f'<tr><th scope="row">{name(r["name"])}</th>' + "".join(f'<td class="num">{r[k]}</td>' for k, _ in coverage.COLUMNS) + "</tr>"
                         for r in [*rows, {"name": "Total", **cov["total"]}])
    f["trust_head"] = "".join(f'<th class="num">{E(label)}</th>' for _, label in coverage.COLUMNS)
    f["trust_domains"] = trust_rows(cov["domains"], lambda n: E(n) if n == "Total" else f'<a href="{prefix}explore/{slug(n)}.html">{E(n)}</a>')
    f["trust_types"] = trust_rows(cov["types"], lambda n: E(TYPE_LABEL.get(n, n)))
    f["review_first"] = "".join(f'<li>{site.ref(o["title"], prefix)}{", no source yet" if o["lacks_source"] else ""}</li>' for o in cov["review_first"])
    f["reviews_todo"], f["reviews_done"], f["reviewers"] = review_lists(site, prefix)
    f["options"], f["checks"] = option_list(site, prefix), check_list(site, prefix)
    total = cov["total"]
    f["n_need_source"], f["n_have_source"] = str(total["need_source"]), str(total["have_source"])
    f["trust_lead"] = (f'{total["have_source"]} of the {total["need_source"]} objects that need a source have one. '
                       f'A person has reviewed {total["reviewed"]} of all {total["objects"]} objects, and the advice of {site.n_decisions_reviewed} of the {len(site.decisions)} decisions. {total["due"]} are due for a new review.')
    lc = site.kcfg.lifecycle
    main = ["draft", "proposed", "under-review", "validated", "approved", "published", "deprecated", "retired"]
    f["lifecycle_flow"] = "".join(
        f'<li class="{"state-approved" if lc["states"][s]["approved"] else ""}"><span class="state">{E(s)}</span>'
        f'<span class="state-desc">{E(lc["states"][s]["description"])}</span>'
        f'<span class="state-count">{statuses[s]} object{"s" if statuses[s] != 1 else ""}</span></li>' for s in main)
    f["transitions"] = ", ".join(f"<code>{E(a)} → {E(b)}</code>" for a, b in lc["allowed_transitions"])
    f["invalid_transitions"] = "\n".join(
        f'<tr><td><code>{E(str(x["from"]))} → {E(str(x["to"]))}</code></td><td>{E(x["reason"])}</td></tr>'
        for x in lc["invalid_transition_examples"])
    roles = yaml.safe_load((REPO / "00-system/governance/roles.yaml").read_text())["repository_roles"]
    ai_row = ' class="ai-row"'
    f["repo_roles"] = "\n".join(
        f'<tr{ai_row if k == "ai-assistant" else ""}><th scope="row">{E(k.replace("-", " ").title().replace("Ai ", "AI "))}</th>'
        f'<td>{E(v["accountable_for"])}</td><td>{E(", ".join(v.get("may", [])))}</td>'
        f'<td>{E(", ".join(v.get("may_not", [])) or "—")}</td></tr>' for k, v in roles.items())
    return f


def question_item(site: Site, q: dict, prefix: str) -> str:
    """A common question that leads to the advice on a decision, or to the page of another topic."""
    d = site.by_title[q["answer"]]
    if not site.is_pub(d):
        return ""
    tree = next((t for x, t in site.decisions if x is d), None)
    href = decide_path(d) if tree else site.obj_href(d, "")
    kind = f'advice in at most {decision_engine.longest_path(tree.meta["decision_logic"])} questions' if tree else "explanation"
    return f'<li><a href="{prefix}{href}">{E(q["question"])}</a><span class="muted">{E(d.stem)} · {kind}</span></li>'


def fill(text: str, frags: dict) -> str:
    def rep(m):
        key = m.group(1)
        if key not in frags:
            raise SystemExit(f"unknown placeholder {{{{ {key} }}}}")
        return frags[key]
    return re.sub(r"\{\{\s*(\w+)\s*\}\}", rep, text)


# --------------------------------------------------------------------------- object pages
FENCE_SPLIT = re.compile(r"(```.*?```)", re.S)


def render_body(site: Site, body: str, prefix: str) -> str:
    body = re.sub(r"\A#\s+.*\n", "", body.lstrip())  # title is rendered by the template
    parts = FENCE_SPLIT.split(body)
    for i, part in enumerate(parts):
        if part.startswith("```"):
            continue
        parts[i] = re.sub(r"\[\[([^\]\|#]+)(?:#[^\]\|]*)?(?:\|([^\]]*))?\]\]",
                          lambda m: site.ref(m.group(1).strip(), prefix, m.group(2)), part)
    return reachable(markdown.markdown("".join(parts), extensions=["tables", "fenced_code", "sane_lists"]))


def object_page(site: Site, d) -> str:
    prefix = "../"
    m = d.meta
    out_rel = sorted([(r, t) for s, r, t in site.edges if s is d], key=lambda x: (x[0], x[1].meta["title"]))
    in_rel = sorted([(site.kcfg.relationships[r]["inverse"], s) for s, r, t in site.edges if t is d],
                    key=lambda x: (x[0], x[1].meta["title"]))
    rel_rows = "".join(
        f"<tr><td><code>{E(r)}</code></td><td>{site.ref(o.meta['title'], prefix)}"
        f"<span class=\"muted\">{E(TYPE_LABEL[o.otype])}</span></td></tr>" for r, o in out_rel + in_rel)
    layers = ", ".join(m.get("layer") or []) if isinstance(m.get("layer"), list) else (m.get("layer") or "—")
    lead = m.get("definition") or m.get("summary") or ""
    draft = ""
    if m.get("status") not in ("approved", "published", "implemented"):
        last = reviews.last_review(d)
        moved = [TYPE_LABEL[c["type"]].lower() for w in site.work["decisions"] if w["id"] == m["id"] for c in w["changed"] if c["id"] != m["id"]]
        since = f' Its {" and ".join(moved)} changed after that.' if moved else ""
        seen = f'{E(last["by"])} reviewed it on {last["date"]}.{since} Nobody has approved it yet.' if reviews.is_reviewed(d) else "Not yet reviewed or approved by a human architect."
        draft = (f'<p class="notice" role="note"><strong>Draft knowledge.</strong> Status <code>{E(m["status"])}</code>, '
                 f'quality <code>{E(m["quality"])}</code>. {seen}</p>')
    decide = "".join(f'<p><a class="btn btn-primary" href="{prefix}{decide_path(x)}">Answer the questions</a></p>' for x, t in site.decisions if d in (x, t))
    sources = m.get("sources") or []
    src_html = ("<ul>" + "".join(f"<li>{source_html(s)}</li>" for s in sources) + "</ul>") if sources else \
        '<p class="muted">No verified source attached yet.</p>'
    dl = [("ID", f"<code>{E(m['id'])}</code>"), ("Type", E(TYPE_LABEL[d.otype])), ("Domain",
          f'<a href="{prefix}explore/{slug(m["domain"])}.html">{E(m["domain"])}</a>'),
          ("Layer", E(layers)), ("Status", E(m["status"])), ("Quality", E(m["quality"])),
          ("Confidence", E(m["confidence"])), ("Epistemic status", E(m["epistemic_status"])),
          ("Version", E(str(m["version"]))),
          ("Updated", E(str(m["updated"]))), ("Source file", site.repo_link(d.rel))]
    if m.get("support_ends"):
        dl.insert(-1, ("Support ends", "<br>".join(E(f"{x['version']}: {x['date']}") for x in m["support_ends"])))
    if m.get("no_example_product"):
        dl.insert(-1, ("Example product", "None. " + E(m["no_example_product"])))
    meta_html = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in dl)
    fb = site.feedback_link(f"{m['id']} {m['title']}", f"{m['id']} - {m['title']}")
    feedback_html = (f'<h2>Feedback</h2><p><a href="{E(fb)}">Give feedback on this page</a> — report an error, '
                     'something unclear or missing, or a source.</p>') if fb else ""
    body = f"""
<article class="object page-narrow">
  <p class="eyebrow"><span class="dot t-{TYPE_GROUP[d.otype]}"></span>{E(TYPE_LABEL[d.otype])} · <a href="{prefix}explore/{slug(m['domain'])}.html">{E(m['domain'])}</a></p>
  <h1>{E(m['title'])}</h1>
  <p class="lead">{E(str(lead))}</p>
  {decide}
  {draft}
  <div class="object-grid">
    <div class="object-body">{render_body(site, d.body, prefix)}</div>
    <aside class="object-meta" aria-label="Metadata and relationships">
      <h2>Metadata</h2><dl>{meta_html}</dl>
      <h2>Relationships</h2>
      {"<table class='rels'><tbody>" + rel_rows + "</tbody></table>" if rel_rows else "<p class='muted'>None.</p>"}
      <h2>Sources</h2>{src_html}
      {feedback_html}
    </aside>
  </div>
</article>"""
    return layout(site, title=m["title"], description=str(lead)[:300], body=body,
                  path=f"knowledge/{m['id'].lower()}.html", prefix=prefix, active="explore.html")


def source_html(source) -> str:
    """A source as text, with its address as a link."""
    return re.sub(r"https?://[^ <]+[^ <.,;)]", lambda u: f'<a href="{u[0]}">{u[0]}</a>', E(str(source)))


def decide_path(d) -> str:
    return f"decide/{d.meta['id'].lower()}.html"


def decision_data(site: Site, d, tree) -> dict:
    """The tree of a decision with its options, for decide.js and api/decisions/. Links are relative to the site root."""
    g = site.graph

    def record(name: str) -> dict:
        o = site.by_title[name]
        rec = {"id": o.meta["id"], "title": name, "status": o.meta["status"]}
        if site.is_pub(o):
            more = decision_engine.option_record(g, name)
            rec |= {"href": site.obj_href(o, ""), "summary": " ".join(str(o.meta.get("summary") or o.meta.get("definition") or "").split()),
                    "trust": f"{TYPE_LABEL[o.otype]}, " + advisor.trust_text({"trust": advisor.trust([o, tree]), "sources": len(o.meta.get("sources") or [])}),
                    **{k: more[k] for k in ("disadvantages", "risks", "consequences", "remediation") if more.get(k)}}
            products = [site.by_title[p["title"]] for p in more["example_products"]]
            if products := [{"title": p.stem, "href": site.obj_href(p, "")} for p in products if site.is_pub(p)]:
                rec["example_products"] = products
        return rec
    logic = tree.meta["decision_logic"]
    data = decision_engine.portable_logic(logic)
    for oid, out in logic["outcomes"].items():
        data["outcomes"][oid] |= {"options": [record(n) for n in decision_engine.targets(out.get("recommends"))],
                                  "avoid": [record(n) for n in decision_engine.targets(out.get("avoid"))]}
    roles = " or ".join(f"the {n}" for n in decision_engine.targets(d.meta.get("decided-by"))) or "a person"
    return {"decision": {"id": d.meta["id"], "title": d.stem}, "tree": {"id": tree.meta["id"], "title": tree.stem, "version": str(tree.meta["version"])},
            "draft": not all(x.meta["status"] in advisor.APPROVED for x in (d, tree)), "decided_by": roles[0].upper() + roles[1:], **data, "comparison": comparison_data(site, d)}


def comparison_data(site: Site, d) -> dict | None:
    """The scores of the options in general, for decide.js: the browser adds the visitor's own weights."""
    models = advisor.linked_logic(site.graph, d)["scoring-model"]
    if not models:
        return None
    m, model = models[0], models[0].meta["scoring_model"]

    def entry(o: dict) -> dict:
        title = decision_engine.targets([o["option"]])[0]
        me = site.by_title[title]
        return {"title": title, "label": decision_engine.option_label(o), "scores": o["scores"], "because": {c: review_sheet.plain(t) for c, t in o["because"].items()},
                **({"href": site.obj_href(me, "")} if site.is_pub(me) else {}), **({"outcome": o["outcome"]} if "outcome" in o else {}),
                **({"only_when": o["only_when"], "only_when_text": decision_engine.only_when_text(o)} if o.get("only_when") else {})}
    return {"model": {"id": m.meta["id"], "title": m.stem, "version": str(m.meta["version"]), "href": site.obj_href(m, "")}, "scale": model["scale"],
            "criteria": [{k: c[k] for k in ("id", "name", "weight")} for c in model["criteria"]], "options": [entry(o) for o in model["options"]]}


def decide_page(site: Site, d, tree) -> str:
    prefix = "../"
    data = json.dumps(decision_data(site, d, tree), ensure_ascii=False).replace("<", "\\u003c")
    draft = "" if all(x.meta["status"] in advisor.APPROVED for x in (d, tree)) else "<strong>Draft knowledge.</strong> No architect has approved this advice yet. "
    text = render_body(site, decision_engine.render_markdown(tree), prefix)
    body = f"""
<div class="page-narrow">
  <p class="eyebrow"><a href="{prefix}decide.html">Decide</a></p>
  <h1>{E(d.stem)}</h1>
  <p class="asked-as">{E(site.question_of[d.stem]["question"])}</p>
  <p class="lead">{E(d.meta["summary"])}</p>
  <noscript><p>Answering questions needs JavaScript. The whole decision tree is below as text.</p></noscript>
  <div id="machine" hidden></div>
  <p class="notice" role="note">{draft}Your answers stay in your browser.</p>
  <details id="whole-tree" class="whole-tree" open><summary>The whole decision tree as text</summary>
  {text}
  </details>
  <p>Do you know this subject well? <a href="{prefix}{review_path(d)}">Review this advice</a>.</p>
  <p class="muted">Based on {site.ref(tree.stem, prefix)}, version {E(str(tree.meta["version"]))}, and {site.ref(d.stem, prefix)}.</p>
</div>
<script type="application/json" id="decision-data">{data}</script>"""
    return layout(site, title=f"{d.stem} — advice", description=f"Answer a few questions and get advice: {d.meta['summary']}"[:300], body=body, path=decide_path(d),
                  prefix=prefix, active="decide.html", extra_head=f'<script src="{prefix}assets/decide.js" defer></script>')


def review_path(d) -> str:
    return f"review/{d.meta['id'].lower()}.html"


def subject(d) -> str:
    return review_sheet.plain(d.meta["summary"]).removeprefix("Reusable decision record for ")


def changes(site: Site, item: dict) -> str:
    """What has other content since its last review, with the versions and where to see the difference."""
    base, public = site.cfg["repository_url"], site.cfg.get("repository_public")
    rows = []
    for c in item["changed"]:
        text = f'{TYPE_LABEL[c["type"]]}: version {c["reviewed_version"]} was reviewed, and it is now {c["version"]}'
        link = f' (<a href="{E(base)}/commits/HEAD/{quote(site.by_title[c["title"]].rel)}">all changes</a>)' if public else ""
        rows.append(f"<li>{E(text)}{link}.</li>")
    return f'<p>Changed since the last review:</p><ul>{"".join(rows)}</ul>' if rows else ""


def review_lists(site: Site, prefix: str) -> tuple[str, str, str]:
    """The decisions that need a person's review, the most important first; those that had one, the oldest first; and who may review."""
    todo, done = [], []
    for item in site.work["decisions"]:
        d, state, when = site.by_title[item["title"]], item["state"], item["next_review"]
        last, name = item["last_review"], f'<a href="{prefix}{review_path(d)}">{E(d.stem)}</a>'
        if state in ("first", "changed"):
            what = " and ".join(TYPE_LABEL[c["type"]].lower() for c in item["changed"])
            note = f"Changed since the review of {last['date']}: the {what}. " if state == "changed" else ""
            text = subject(d)
            todo.append(f'<li><h3>{name}</h3><p>{E(note + text[0].upper() + text[1:])}</p></li>')
        else:
            done.append((when, f'<li><h3>{name}</h3><p>Reviewed by {E(last["by"])} on {last["date"]}. {"Due again since" if state == "due" else "Due again on"} {when}.</p></li>'))
    n = len(governance_engine.role_members(site.kcfg, "reviewer"))
    options = " The options that they recommend come next." if any(o["state"] != "done" for o in site.work.get("options", [])) else ""
    return ("".join(todo) or f"<li><p>Every decision has been reviewed.{options}</p></li>",
            "".join(x for _, x in sorted(done)) or "<li><p>Nothing yet. The first review of every decision is still to come.</p></li>",
            f'{n} {"person is" if n == 1 else "people are"} listed today.' if n else "Nobody is listed yet.")


def option_list(site: Site, prefix: str) -> str:
    """The options that the decisions recommend: how many had a review, and the others in a closed list per decision."""
    options, groups = site.work["options"], defaultdict(list)
    for o in options:
        if o["state"] != "done":
            note = {"first": "", "changed": "Changed since its last review. ", "due": "Due for a new review. "}[o["state"]]
            url = f'{site.cfg["review_url"]}&object={quote(o["id"] + " " + o["title"])}'
            groups[o["recommended_by"][0]].append(f'<li><h3>{site.ref(o["title"], prefix)}</h3><p>{note}<a href="{E(url)}" target="_blank" rel="noopener">Review {E(o["title"])} on GitHub</a></p></li>')
    names = {d["id"]: d["title"].removeprefix("Select ") for d in site.work["decisions"]}
    done = len(options) - sum(map(len, groups.values()))
    return f"<p>A person has reviewed {done} of these {len(options)} options.</p>" + "".join(
        f'<details><summary>{E(names[d])} ({len(items)})</summary>\n<ul class="review-list">{"".join(items)}</ul></details>' for d, items in groups.items())


def check_list(site: Site, prefix: str) -> str:
    """The topics that say themselves that something is not final or not checked, in a closed list."""
    items = []
    for c in site.work["check"]:
        words = re.sub(r"\*\*|`", "", review_sheet.plain(c["quote"]))
        text = {"source": f"<p>One of its sources was not final: {source_html(words)}</p><p>Is there a final version now?</p>",
                "edition": "<p>The edition or date has not been checked. Which one is current?</p>",
                "text": f"<p>The text says: “{E(words)}” Can you check this?</p>"}[c["reason"]]
        fb = site.feedback_link(c["title"], f"Check of {c['id']} - {c['title']}")
        link = f'<p><a href="{E(fb)}" target="_blank" rel="noopener">Tell us what you found about {E(c["title"])}</a></p>' if fb else ""
        items.append(f'<li><h3>{site.ref(c["title"], prefix)}</h3>{text}{link}</li>')
    if not items:
        return "<p>Nothing to check right now.</p>"
    return (f'<details><summary>{"Show the topic" if len(items) == 1 else f"Show the {len(items)} topics"}</summary>\n'
            f'<ul class="review-list">{"".join(items)}</ul></details>')


def review_page(site: Site, d, tree) -> str:
    """The decision as an expert judges it: situations first, what an AI assistant found last. assets/review.js turns the answers into text."""
    prefix, g = "../", site.graph

    def pick(name: str, options: list[str]) -> str:
        return f'<div class="pick">{"".join(f"""<label><input type="radio" name="{name}" value="{E(o)}"> {E(o)}</label>""" for o in options)}</div>'
    cases = "".join(
        f'<fieldset data-advice="{E(s["advice"])}"><legend>{E(review_sheet.plain(s["situation"]))}</legend>'
        f'<p><strong>Advice: {E(s["advice"])}.</strong> {E(review_sheet.plain(s["because"]))}</p>{pick(f"s{i}", ["Yes", "It depends", "No", "I cannot judge this"])}'
        f'<label class="more">What would you advise, or what does it depend on? <input type="text" name="r{i}"></label></fieldset>'
        for i, s in enumerate(review_sheet.situations(g, d)))
    parts = [d, tree]
    scores = ""
    for m in advisor.linked_logic(g, d)["scoring-model"]:
        model = m.meta["scoring_model"]
        parts.append(m)
        scores += "".join(
            f'<details><summary>{E(decision_engine.option_label(o))}</summary><ul>'
            + "".join(f'<li>{E(c["name"])}: <strong>{o["scores"][c["id"]]}</strong>. {E(review_sheet.plain(o["because"][c["id"]]))}</li>' for c in model["criteria"])
            + "</ul></details>" for o in model["options"])
    scale = model["scale"]
    found = ""
    for name in dict.fromkeys(n for o in tree.meta["decision_logic"]["outcomes"].values() for n in decision_engine.targets(o.get("recommends"))):
        x = site.by_title[name]
        notes = [f'<li><strong>{E(e["ref"])}.</strong> {E(review_sheet.plain(e.get("note", "")))}</li>' for e in x.meta["evidence"] if e["type"] == "source-check"]
        links = [f"<li>{source_html(s)}</li>" for s in x.meta["sources"]]
        found += f'<details><summary>{E(name)}</summary>' + (f'<ul>{"".join(notes)}</ul>' if notes else "<p>No source has been checked.</p>") \
            + (f'<p>Where to find them:</p><ul>{"".join(links)}</ul>' if links else "") + "</details>"
    last = reviews.last_review(d)
    seen = (f'{E(last["by"])} reviewed version {E(str(last["version"]))} on {last["date"]}.' if last else "Nobody has reviewed it yet.")
    changed = changes(site, next(x for x in site.work["decisions"] if x["id"] == d.meta["id"]))
    covers = ", ".join(f"{x.meta['id']} version {x.meta['version']}" for x in parts)
    fb = site.feedback_link(d.stem, f"Review of {d.meta['id']} - {d.stem}")
    body = f"""
<div class="page-narrow review">
  <p class="eyebrow"><a href="{prefix}review.html">Review</a></p>
  <h1>{E(d.stem)}</h1>
  <p class="lead">Is this good advice for {E(subject(d).rstrip("."))}?</p>
  <p class="notice" role="note">Written with AI assistance. {seen} Your answers stay in your browser until you send them yourself.</p>
  {changed}
  <noscript><p>This page needs JavaScript to put your answers together. You can also read it and write your review in <a href="{E(site.cfg["review_url"])}">the form on GitHub</a>.</p></noscript>
  <form id="review" data-covers="{E(covers)}" data-object="{E(d.meta["id"])} {E(d.stem)}" data-url="{E(site.cfg["review_url"])}">
    <section><h2>1. Would you give this advice?</h2>
      <p class="muted">Choose “I cannot judge this” where you don’t know. That is a useful answer.</p>{cases}</section>
    <section><h2>2. Are these the right questions?</h2>
      <p>The advice follows from these questions, in this order. Not every situation needs all of them.</p>
      <ol>{"".join(f"<li>{E(q)}</li>" for q in review_sheet.tree_questions(tree))}</ol>
      <label class="more">What is missing, unclear or in the wrong place? <textarea name="questions" rows="2"></textarea></label></section>
    <section><h2>3. Do you agree with the scores?</h2>
      <p>From {scale["min"]} (worst) to {scale["max"]} (best). They compare the options in general, not for one situation.</p>{scores}
      {pick("scores", ["Yes", "Not with all of them", "I did not look at them"])}
      <label class="more">Which score would you change, and why? <textarea name="score_remarks" rows="2"></textarea></label></section>
    <section id="findings"><h2>4. What an AI assistant found</h2>
      <p id="findings-wait" class="muted" hidden>You see this once you have answered every situation in step 1, so that it does not steer your own judgement.</p>
      <div id="findings-text"><p>These are the sources behind the options. An AI assistant opened them and wrote the notes. Nobody has checked its reading.</p>{found}
      <label class="more">Is a source wrong, outdated or missing? <textarea name="sources" rows="2"></textarea></label></div></section>
    <section><h2>5. Your verdict</h2>
      {pick("verdict", ["Good as it is", "Good after the changes I describe", "Has to be rewritten"])}
      <label class="more">What else should change? <textarea name="remarks" rows="3"></textarea></label>
      <label class="more">Your experience with this subject <select name="experience"><option value="">Rather not say</option><option>I do this work regularly</option><option>I have done it once or twice</option><option>I know it from books or courses</option></select></label>
      <p><button class="btn btn-primary" id="make" disabled>Show my review</button> <span id="make-wait" class="muted">Choose a verdict first.</span></p></section>
  </form>
  <section id="result" class="advice" tabindex="-1" hidden>
    <h2>Your review</h2>
    <label class="more">Read it once more. You can still change it here. <textarea id="text" rows="16"></textarea></label>
    <p>On GitHub, your review is <strong>public under your GitHub name</strong>. If the owner accepts it, that name and the date appear with this topic. The button also copies the text, in case GitHub opens without it.</p>
    <div class="answers"><a class="btn btn-primary" id="send" target="_blank" rel="noopener">Continue to GitHub</a> <button type="button" class="btn" id="copy">Copy the text</button> <span id="copied" class="muted" role="status"></span></div>
    <p id="missing" class="notice" role="note" hidden><strong>Check that GitHub shows your text before you send it.</strong> The GitHub app on a phone may open an empty issue. Then paste the text there. Your answers stay here as long as this page is open.</p>
    <p id="too-long" class="muted" hidden>Your review is too long to fill in for you. Copy the text first and paste it into the form.</p>
    <p class="muted">No GitHub account, or rather not in public? Copy the text and send it through <a href="{E(fb)}" target="_blank" rel="noopener">the feedback form</a>. That helps too, but it does not count as the first review.</p>
  </section>
</div>"""
    return layout(site, title=f"Review: {d.stem}", description=f"Judge the advice of the Architecture Knowledge Graph for {subject(d)}"[:300], body=body, path=review_path(d),
                  prefix=prefix, active="decide.html", extra_head=f'<script src="{prefix}assets/review.js" defer></script>')


def domain_page(site: Site, dom: dict) -> str:
    prefix = "../"
    members = site.domain_members(dom["name"])
    groups = defaultdict(list)
    for d in members:
        groups[d.otype].append(d)
    sections = []
    for t, label in TYPE_LABEL.items():
        if not groups.get(t):
            continue
        def desc(d):  # summaries only for published objects
            if not site.is_pub(d):
                return ""
            text = " ".join(str(d.meta.get("definition") or d.meta.get("summary") or "").split())[:180]
            return f'<span class="item-desc">{E(text)}</span>'
        items = "".join(f'<li>{site.ref(d.meta["title"], prefix)}{desc(d)}</li>'
                        for d in sorted(groups[t], key=lambda x: x.meta["title"]))
        sections.append(f'<section><h2><span class="dot t-{TYPE_GROUP[t]}"></span>{E(plural(label, len(groups[t])))} <span class="count">{len(groups[t])}</span></h2>'
                        f'<ul class="object-list">{items}</ul></section>')
    content = "\n".join(sections) or '<p class="muted">No knowledge objects in this domain yet. It is part of the taxonomy and will be filled in later phases.</p>'
    body = f"""
<div class="page-narrow">
  <p class="eyebrow"><a href="{prefix}explore.html">Explore</a> · Domain {E(dom['code'])}</p>
  <h1>{E(dom['name'])}</h1>
  <p class="lead">{E(dom['description'])}</p>
  <p class="muted">{len(members)} objects. Repository folder: {site.repo_link(dom['folder'])}</p>
  {content}
</div>"""
    return layout(site, title=f"{dom['name']} — domain", description=dom["description"], body=body,
                  path=f"explore/{slug(dom['name'])}.html", prefix=prefix, active="explore.html")


# --------------------------------------------------------------------------- build
def parse_page(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    meta, body, err = dakb.split_front_matter(text)
    if err or meta is None:
        raise SystemExit(f"{path}: page needs YAML front matter ({err})")
    return meta, body


def build() -> list[str]:
    site = Site()
    if DIST.exists():
        shutil.rmtree(DIST)
    (DIST / "knowledge").mkdir(parents=True)
    (DIST / "explore").mkdir()
    (DIST / "decide").mkdir()
    (DIST / "review").mkdir()
    shutil.copytree(SRC / "assets", DIST / "assets")
    written = []
    frag_root = fragments(site, "")
    for page in sorted((SRC / "pages").glob("*.html")):
        meta, body = parse_page(page)
        out = layout(site, title=meta["title"], description=meta["description"], body=fill(body, frag_root),
                     path=page.name, prefix="", active=page.name)
        (DIST / page.name).write_text(out, encoding="utf-8")
        written.append(page.name)
    for d in site.objects:
        if site.is_pub(d):
            p = f"knowledge/{d.meta['id'].lower()}.html"
            (DIST / p).write_text(object_page(site, d), encoding="utf-8")
            written.append(p)
    for dom in site.domains:
        p = f"explore/{slug(dom['name'])}.html"
        (DIST / p).write_text(domain_page(site, dom), encoding="utf-8")
        written.append(p)
    for d, tree in site.decisions:
        (DIST / decide_path(d)).write_text(decide_page(site, d, tree), encoding="utf-8")
        (DIST / review_path(d)).write_text(review_page(site, d, tree), encoding="utf-8")
        written += [decide_path(d), review_path(d)]
    written += write_api(site)
    write_search_index(site)
    base = site.cfg["site_url"].rstrip("/")
    urls = [f"{base}/" if p == "index.html" else f"{base}/{p}" for p in written if p != "404.html"]
    (DIST / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{E(u)}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n", encoding="utf-8")
    (DIST / ".nojekyll").write_text("", encoding="utf-8")
    shutil.copy(REPO / "LICENSE", DIST / "LICENSE")
    fb = site.cfg.get("feedback_url") or ""
    if not site.cfg.get("repository_public") and site.cfg["repository_url"].split("//")[-1] in fb:
        print("WARNING: feedback_url points to the repository's issues, which public visitors cannot open while the repository is private")
    print(f"built {len(written)} pages ({len(site.published)} knowledge objects published of {len(site.objects)}) into {DIST.relative_to(REPO)}/")
    return written


# --------------------------------------------------------------------------- search index
def write_search_index(site: Site) -> None:
    """For assets/search.js: search-index.json lists the published objects, domains and main pages; search-words.json has the
    weight of every word per published object, from the same code that searches for the MCP server."""
    entries, place = [], {}
    by_id = {d.meta["id"]: n for n, (d, _) in enumerate(search.graph()[2])}
    for d in site.objects:
        if not site.is_pub(d):
            continue
        m = d.meta
        place[by_id[m["id"]]] = len(entries)
        entries.append({"u": f"knowledge/{m['id'].lower()}.html", "t": m["title"], "k": TYPE_LABEL[d.otype], "d": m["domain"], "id": m["id"],
                        "s": " ".join(str(m.get("definition") or m.get("summary") or "").split())} | ({"h": 1} if d.otype in search.REPEATS else {}))
    for dom in site.domains:
        entries.append({"u": f"explore/{slug(dom['name'])}.html", "t": dom["name"], "k": "Domain", "d": dom["name"], "id": "", "s": dom["description"]})
    for href, label in NAV:
        if href != "search.html":
            entries.append({"u": href, "t": label, "k": "Page", "d": "", "id": "", "s": ""})
    weights = {s: [x for n, w in hits.items() if n in place for x in (place[n], round(w * 100))] for s, hits in search.weights(search.BORROWED).items()}
    table = {"weights": {s: w for s, w in weights.items() if w}, "everyday": search.everyday(), "everyday_counts": search.EVERYDAY,
             "stopwords": sorted(search.STOPWORDS), "endings": search.SUFFIXES, "page_points": 100 * max(search.FIELD_WEIGHTS.values()),
             "decision": TYPE_LABEL["decision"], "most_decisions": search.MOST_DECISIONS, "first": search.FIRST}
    for name, data in (("search-index.json", entries), ("search-words.json", table)):
        (DIST / name).write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


# --------------------------------------------------------------------------- static API (phase-1 precursor of the Knowledge Graph API)
def write_api(site: Site) -> list[str]:
    """api/graph.json, api/objects/<id>.json, api/review.json and llms.txt - published objects only, same data as the pages.
    Also the ontology, the JSON-LD context and the JSON schemas, where the permanent addresses lead (ontology/w3id.htaccess)."""
    import governance_engine
    api = DIST / "api" / "objects"
    api.mkdir(parents=True)
    pub = [d for d in site.objects if site.is_pub(d)]
    pub_ids = {d.meta["id"] for d in pub}
    records = [r for _, r, e in governance_engine.load_records() if r]
    for d in pub:
        m = d.meta
        rels = [{"type": r, "direction": "out", "target": t.meta["id"], "title": t.meta["title"]}
                for s_, r, t in site.edges if s_ is d and t.meta["id"] in pub_ids]
        rels += [{"type": site.kcfg.relationships[r]["inverse"], "direction": "in", "target": s_.meta["id"], "title": s_.meta["title"]}
                 for s_, r, t in site.edges if t is d and s_.meta["id"] in pub_ids]
        rec = dict(dakb.node_record(d))
        rec.update({"relationships": rels, "sources": m.get("sources") or [], "evidence": m.get("evidence") or [],
                    "governance": {"status": m["status"], "authority": m.get("authority"),
                                   "required_levels": governance_engine.required_levels(site.kcfg, d),
                                   "records": [r["id"] for r in records if str(r.get("object")) == m["id"]]},
                    "body_markdown": d.body})
        for k in ("decision_logic", "scoring_model", "rule", "stages", "levels"):
            if m.get(k) is not None:
                rec[k] = m[k]
        (api / f"{m['id'].lower()}.json").write_text(json.dumps(rec, indent=2, default=str), encoding="utf-8")
    system = REPO / "00-system"
    shutil.copy(system / "ontology" / "akg-ontology.ttl", DIST / "api" / "ontology.ttl")
    shutil.copy(system / "ontology" / "context.jsonld", DIST / "api" / "context.jsonld")
    shutil.copytree(system / "schemas" / "json", DIST / "api" / "schema")
    graph = {"version": dakb.graph_version(site.graph), "nodes": [dakb.node_record(d) for d in pub],
             "edges": [{"source": s_.meta["id"], "type": r, "target": t.meta["id"]} for s_, r, t in site.edges
                       if s_.meta["id"] in pub_ids and t.meta["id"] in pub_ids],
             "context": "https://w3id.org/archknowledge/ontology#",
             "license": "https://creativecommons.org/licenses/by/4.0/"}
    (DIST / "api" / "graph.json").write_text(json.dumps(graph, indent=2, default=str), encoding="utf-8")
    (DIST / "api" / "decisions").mkdir()
    for d, tree in site.decisions:
        (DIST / "api" / "decisions" / f"{d.meta['id'].lower()}.json").write_text(
            json.dumps(decision_data(site, d, tree), indent=2, ensure_ascii=False), encoding="utf-8")
    review = {"note": "Nothing here is approved, and only a decision with state done or due has been reviewed by a person. A research agent may look things up and report what it finds. Only a person can review, "
                      "and an agent may not change a review date. Do not show findings to reviewers before they have judged for themselves.", **site.work,
              "decisions": [x | {"page": review_path(site.by_title[x["title"]])} for x in site.work["decisions"]],
              "options": [x | {"page": site.obj_href(site.by_title[x["title"]], "")} for x in site.work["options"]],
              "check": [x | {"page": site.obj_href(site.by_title[x["title"]], "")} for x in site.work["check"]]}
    (DIST / "api" / "review.json").write_text(json.dumps(review, indent=2, ensure_ascii=False), encoding="utf-8")
    lines = [f"# {site.cfg['site_name']}", "",
             "> A structured and governed knowledge graph for data, information and enterprise architecture. "
             "All content is draft (status proposed) unless stated otherwise; check `status` and `authority` before relying on it.", "",
             "Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Credit the Architecture Knowledge Graph and link to the source.", "",
             "## Machine-readable", "", "- [Graph (published objects and typed relationships)](api/graph.json)",
             "- [What needs a review or a check](api/review.json)",
             "- [Ontology: object types, relationships and fields, in Turtle](api/ontology.ttl)", "- [JSON-LD context](api/context.jsonld)", ""]
    lines += ["## Decisions", "", "Each file holds the questions, answers and options of one decision tree.", ""]
    lines += [f"- [{d.stem}](api/decisions/{d.meta['id'].lower()}.json): {d.meta['summary']}" for d, _ in site.decisions] + [""]
    lines += ["## Objects", ""] + [f"- [{d.meta['title']}](api/objects/{d.meta['id'].lower()}.json): {d.meta['type']}, {d.meta['status']}" for d in pub]
    (DIST / "llms.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return []


# --------------------------------------------------------------------------- publication check
def check_publication() -> int:
    """Fail if the output contains anything of an unpublished object (the output may be made public)."""
    site = Site()
    pub_ids = {d.meta["id"].lower() for d in site.objects if site.is_pub(d)}
    problems = []
    for p in (DIST / "knowledge").glob("*.html"):
        if p.stem not in pub_ids:
            problems.append(f"page for unpublished object: {p.relative_to(DIST)}")
    for p in (DIST / "api" / "objects").glob("*.json"):
        if p.stem not in pub_ids:
            problems.append(f"API document for unpublished object: {p.relative_to(DIST)}")
    for e in json.loads((DIST / "search-index.json").read_text(encoding="utf-8")):
        if e.get("id") and e["id"].lower() not in pub_ids:
            problems.append(f"search entry for unpublished object: {e['id']}")
    corpus = "\n".join(html.unescape(p.read_text(encoding="utf-8", errors="ignore"))
                       for p in DIST.rglob("*") if p.is_file() and p.suffix in (".html", ".json", ".txt", ".xml"))
    corpus = " ".join(corpus.split())
    public_src = " ".join(" ".join((str(d.meta.get("summary") or d.meta.get("definition") or "") + " " + d.body).split())
                          for d in site.objects if site.is_pub(d))
    for d in site.objects:
        if site.is_pub(d):
            continue
        probes = [" ".join(str(d.meta.get("summary") or d.meta.get("definition") or "").split())[:80]]
        probes += [" ".join(par.split())[:80] for par in d.body.split("\n\n") if len(par.strip()) > 100][:5]
        for probe in probes:
            if len(probe) >= 40 and probe in corpus and probe not in public_src:  # text shared with published objects is not a leak
                problems.append(f"content of unpublished {d.meta['id']} ({d.meta.get('status')}) found in output: '{probe[:50]}…'")
                break
    for p in problems:
        print("UNPUBLISHED", p)
    print(f"publication check: {len(problems)} problem(s); {len(pub_ids)} published objects, {len(site.objects) - len(pub_ids)} unpublished")
    return 1 if problems else 0


# --------------------------------------------------------------------------- link check
HREF = re.compile(r'(?:href|src)="([^"]+)"')
IDS = re.compile(r'\sid="([^"]+)"')


def check_links(site_url: str = "") -> int:
    problems, external = [], set()
    ids_cache = {}
    for page in DIST.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        for url in HREF.findall(text):
            url = html.unescape(url)
            if url.startswith(("http://", "https://", "mailto:")):
                if not (site_url and url.startswith(site_url)):  # canonical / og:url of our own pages
                    external.add(url)
                continue
            target, _, frag = url.partition("#")
            tpath = (page.parent / target).resolve() if target else page
            if target.endswith("/"):
                tpath = tpath / "index.html"
            if not tpath.exists():
                problems.append(f"{page.relative_to(DIST)} -> {url} (missing file)")
                continue
            if frag and tpath.suffix == ".html":
                if tpath not in ids_cache:
                    ids_cache[tpath] = set(IDS.findall(tpath.read_text(encoding="utf-8")))
                if frag not in ids_cache[tpath]:
                    problems.append(f"{page.relative_to(DIST)} -> {url} (missing anchor)")
    for p in problems:
        print("BROKEN", p)
    print(f"link check: {len(problems)} broken internal links; {len(external)} distinct external links:")
    for u in sorted(external):
        print("   ", u)
    return 1 if problems else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--serve", action="store_true", help="serve dist/ on localhost after building")
    ap.add_argument("--port", type=int, default=8000)
    args = ap.parse_args()
    build()
    cfg = yaml.safe_load((SITE / "site.config.yaml").read_text(encoding="utf-8"))
    rc = check_links(cfg["site_url"].rstrip("/"))
    rc |= check_publication()
    if args.serve:
        handler = partial(http.server.SimpleHTTPRequestHandler, directory=str(DIST))
        print(f"serving on http://localhost:{args.port}")
        http.server.ThreadingHTTPServer(("", args.port), handler).serve_forever()
    return rc


if __name__ == "__main__":
    sys.exit(main())
