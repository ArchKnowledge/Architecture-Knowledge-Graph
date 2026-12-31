#!/usr/bin/env python3
"""dakb - tooling for the Architecture Knowledge Graph.

Knowledge engine (this module): load, validate, export and index the graph.
Engines (sibling modules): governance_engine, decision_engine, rules_engine,
generators, report.

Usage (run `dakb.py -h` for all commands):
    dakb.py validate [--base REF] [--stage S ...] [--json FILE] [--strict]
    dakb.py check    [--base REF]        # regenerate, then everything CI checks
    dakb.py report   [--base REF] [--objects ID ...] [--format text|markdown|json]
    dakb.py governance-check [--base REF] [--event FILE]
    dakb.py advise <decision> [--fact KEY=VALUE ...] [--weight CRITERION=W ...] [--json]
    dakb.py decide <decision tree> [--answer NODE=ANSWER ...] [--json]
    dakb.py score <scoring model> [--weight CRITERION=W ...] [--json]
    dakb.py recommend --fact KEY=VALUE ... [--json]
    dakb.py rules
    dakb.py generate [--check]          # ontology, JSON-LD context, JSON Schemas, templates
    dakb.py export [--out build] | index | stats

Validation pipeline:
    Markdown -> structure -> metadata -> taxonomy -> relationships -> terminology
             -> governance -> quality -> decision logic -> result
             (VALID | WARNING | BLOCKING ERROR)

Blocking rules and warnings are documented in 00-system/validation/rules.yaml.
Only dependency: PyYAML.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import os

import yaml

ROOT = Path(os.environ.get("DAKB_ROOT") or Path(__file__).resolve().parents[2]).resolve()
SYSTEM = ROOT / "00-system"
SKIP_DIRS = {".git", ".obsidian", ".github", "build", "node_modules", ".venv", "venv"}
SKIP_PATHS = {SYSTEM / "templates"}

WIKILINK = re.compile(r"\[\[([^\]\|#]+)(?:#[^\]\|]*)?(?:\|[^\]]*)?\]\]")
FENCE = re.compile(r"```.*?```", re.S)
INLINE_CODE = re.compile(r"`[^`\n]*`")
HTML = re.compile(r"<!--(?! (?:BEGIN|END) GENERATED -->)|<[?!](?!--)|</?[A-Za-z](?!\w*:)[^>]*>|^ {0,3}\[[^\]^][^\]]*\]:", re.M)  # the last one: [//]: # (a comment)
INVISIBLE = re.compile("[\u00ad\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff\U000e0000-\U000e007f]")
HEADING = re.compile(r"^#{2,4}\s+(.+?)\s*$", re.M)
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
GENERATED_BEGIN = "<!-- BEGIN GENERATED -->"
GENERATED_END = "<!-- END GENERATED -->"


# --------------------------------------------------------------------------- config
def load_yaml(path: Path):
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


class Config:
    def __init__(self) -> None:
        tax = SYSTEM / "taxonomy"
        self.domains = load_yaml(tax / "domains.yaml")["domains"]
        self.domain_names = {d["name"] for d in self.domains}
        ot = load_yaml(tax / "object-types.yaml")
        self.id_pattern = re.compile(ot["id_pattern"])
        self.types = ot["types"]
        self.layers = {l["id"] for l in load_yaml(tax / "layers.yaml")["layers"]}
        ep = load_yaml(tax / "epistemic-status.yaml")
        self.epistemic = set(ep["epistemic_status"])
        self.confidence = set(ep["confidence"])
        self.terminology = load_yaml(SYSTEM / "terminology" / "terminology.yaml")["terms"]
        rels = load_yaml(SYSTEM / "relationships" / "relationship-types.yaml")["relationships"]
        self.relationships = {r["name"]: r for r in rels}
        # first-listed name of each inverse pair is the canonical direction
        self.canonical = set()
        for r in rels:
            if r["name"] not in self.canonical and r["inverse"] not in self.canonical:
                self.canonical.add(r["name"])
        self.lifecycle = load_yaml(SYSTEM / "governance" / "lifecycle.yaml")
        self.statuses = set(self.lifecycle["states"])
        self.transitions = {tuple(t) for t in self.lifecycle["allowed_transitions"]}
        self.quality = load_yaml(SYSTEM / "governance" / "quality-model.yaml")["quality_states"]
        sd = SYSTEM / "schemas"
        self.metadata = load_yaml(SYSTEM / "metadata" / "metadata-schema.yaml")
        mf = self.metadata["fields"]
        self.common = {
            "required_fields": [k for k, v in mf.items() if v["requirement"] == "mandatory"],
            "optional_fields": [k for k, v in mf.items() if v["requirement"] != "mandatory"],
        }
        self.enum_fields = {k: set(v["allowed_values"]) for k, v in mf.items()
                            if isinstance(v.get("allowed_values"), list)}
        self.evidence_types = set(mf["evidence"]["item"]["type"]["allowed_values"])
        self.schemas = {t: load_yaml(sd / spec["schema"]) for t, spec in self.types.items()}
        gov = SYSTEM / "governance"
        self.decision_rights = load_yaml(gov / "decision-rights.yaml")
        self.approval_rules = load_yaml(gov / "approval-rules.yaml")
        self.roles = load_yaml(gov / "roles.yaml")
        rules = load_yaml(SYSTEM / "validation" / "rules.yaml")["rules"]
        self.rule_stage = {r["code"]: r["stage"] for r in rules}
        self.rule_ids = {r["code"] for r in rules}

    def known_fields(self, otype: str) -> set[str]:
        s = self.schemas[otype]
        return (set(self.common["required_fields"]) | set(self.common["optional_fields"])
                | set(s.get("required_fields") or []) | set(s.get("optional_fields") or []))

    def required_fields(self, otype: str) -> list[str]:
        s = self.schemas[otype]
        base = [] if otype == "index" else list(self.common["required_fields"])
        return base + [f for f in (s.get("required_fields") or []) if f not in base]


# --------------------------------------------------------------------------- model
@dataclass
class Doc:
    path: Path
    meta: dict | None
    body: str
    parse_error: str | None = None

    @property
    def rel(self) -> str:
        return self.path.relative_to(ROOT).as_posix()

    @property
    def stem(self) -> str:
        return self.path.stem

    @property
    def otype(self) -> str | None:
        return (self.meta or {}).get("type")

    @property
    def is_object(self) -> bool:
        return bool(self.meta) and self.otype is not None and self.otype != "index"


@dataclass
class Finding:
    level: str  # ERROR | WARNING
    code: str
    path: str
    message: str


@dataclass
class Graph:
    docs: list[Doc]
    by_stem: dict[str, list[Doc]] = field(default_factory=dict)
    edges: list[tuple[Doc, str, Doc]] = field(default_factory=list)


def split_front_matter(text: str) -> tuple[dict | None, str, str | None]:
    if not text.startswith("---\n"):
        return None, text, None
    end = text.find("\n---", 4)
    if end == -1:
        return None, text, "unterminated front matter"
    raw = text[4:end]
    body = text[end + 4:].lstrip("\n")
    try:
        meta = yaml.safe_load(raw) or {}
        if not isinstance(meta, dict):
            return None, body, "front matter is not a mapping"
        return meta, body, None
    except yaml.YAMLError as exc:
        return None, body, f"invalid YAML: {exc}"


def iter_markdown() -> list[Path]:
    out = []
    for p in sorted(ROOT.rglob("*.md")):
        parts = set(p.relative_to(ROOT).parts)
        if parts & SKIP_DIRS:
            continue
        if any(sp in p.parents for sp in SKIP_PATHS):
            continue
        out.append(p)
    return out


def load_docs() -> Graph:
    docs = []
    for p in iter_markdown():
        meta, body, err = split_front_matter(p.read_text(encoding="utf-8"))
        docs.append(Doc(p, meta, body, err))
    g = Graph(docs)
    for d in docs:
        g.by_stem.setdefault(d.stem.lower(), []).append(d)
    return g


def link_targets(value) -> list[str]:
    items = value if isinstance(value, list) else [value]
    out = []
    for it in items:
        if isinstance(it, str):
            out.extend(m.strip() for m in WIKILINK.findall(it))
    return out


def body_links(body: str) -> list[str]:
    clean = INLINE_CODE.sub("", FENCE.sub("", body))
    return [m.strip() for m in WIKILINK.findall(clean)]


SUPPORT_NOTICE_DAYS = 365  # replacing a technology takes about a budget year


def as_date(v):
    if isinstance(v, dt.date):
        return v
    try:
        return dt.date.fromisoformat(str(v))
    except ValueError:
        return None


# --------------------------------------------------------------------------- validation
class Validator:
    def __init__(self, cfg: Config, graph: Graph, base: str | None, today: dt.date) -> None:
        self.cfg, self.g, self.base, self.today = cfg, graph, base, today
        self.findings: list[Finding] = []

    def err(self, code, doc, msg):
        self.findings.append(Finding("ERROR", code, doc.rel if isinstance(doc, Doc) else doc, msg))

    def warn(self, code, doc, msg):
        self.findings.append(Finding("WARNING", code, doc.rel if isinstance(doc, Doc) else doc, msg))

    def resolve(self, name: str) -> Doc | None:
        hits = self.g.by_stem.get(name.lower())
        return hits[0] if hits and len(hits) == 1 else None

    def run(self) -> list[Finding]:
        objs = []
        for d in self.g.docs:
            if d.parse_error:
                self.err("E001-parse", d, d.parse_error)
                continue
            if d.meta is None:
                continue  # plain documentation page (README etc.)
            if "type" not in d.meta:
                self.err("E002-no-type", d, "front matter without `type`")
                continue
            objs.append(d)
        self.check_uniqueness(objs)
        for d in objs:
            self.check_metadata(d)
        for d in objs:
            self.check_relationships(d)
        for d in self.g.docs:
            self.check_body_links(d)
        self.check_relationship_constraints()
        self.check_orphans(objs)
        self.check_duplicates(objs)
        self.check_terminology(objs)
        self.check_governance(objs)
        self.check_quality(objs)
        self.check_templates()
        if self.base:
            self.check_transitions(objs)
        # engines (imported lazily: they import this module)
        import decision_engine, governance_engine, reviews, rules_engine
        knowledge = [d for d in objs if d.is_object]
        governance_engine.check(self, knowledge)
        reviews.check(self, knowledge)
        decision_engine.check(self, knowledge)
        rules_engine.check(self)
        return self.findings

    def check_relationship_constraints(self):
        canon = []
        for s, r, t in self.g.edges:
            if r not in self.cfg.canonical:
                s, r, t = t, self.cfg.relationships[r]["inverse"], s
            canon.append((s, r, t))
        for s, r, t in canon:
            spec = self.cfg.relationships[r]
            if spec.get("source_types") and s.otype not in spec["source_types"]:
                self.err("E048-relationship-direction", s, f"{r} -> [[{t.stem}]]: source type '{s.otype}' not allowed (allowed: {spec['source_types']})")
            if spec.get("target_types") and t.otype not in spec["target_types"]:
                self.err("E048-relationship-direction", s, f"{r} -> [[{t.stem}]]: target type '{t.otype}' not allowed (allowed: {spec['target_types']})")
        for r, spec in self.cfg.relationships.items():
            if not spec.get("acyclic"):
                continue
            adj, docs = defaultdict(list), {}
            for s, rr, t in canon:
                if rr == r:
                    adj[s.rel].append(t)
                    docs[s.rel], docs[t.rel] = s, t
            state = {}
            def visit(node, path):
                state[node] = 1
                for nxt in adj.get(node, []):
                    if state.get(nxt.rel) == 1:
                        names = [docs[n].stem for n in path]
                        cyc = names[path.index(nxt.rel):] + [nxt.stem]
                        self.err("E049-relationship-cycle", docs[node], f"cycle through '{r}': {' -> '.join(cyc)}")
                    elif not state.get(nxt.rel):
                        visit(nxt.rel, path + [nxt.rel])
                state[node] = 2
            for node in list(adj):
                if not state.get(node):
                    visit(node, [node])

    def check_duplicates(self, objs):
        import difflib
        labels = []
        for d in objs:
            if d.is_object:
                for a in [d.meta.get("title")] + list(d.meta.get("aliases") or []):
                    if a:
                        labels.append((re.sub(r"[^a-z0-9 ]", "", str(a).lower()), d))
        seen = set()
        for i, (a, da) in enumerate(labels):
            for b, db in labels[i + 1:]:
                if da is db or da.otype != db.otype or (da.rel, db.rel) in seen or a == b:
                    continue
                ta, tb = {w.rstrip("s") for w in a.split()}, {w.rstrip("s") for w in b.split()}
                jacc = len(ta & tb) / (len(ta | tb) or 1)
                if jacc >= 0.75 and difflib.SequenceMatcher(None, a, b).ratio() >= 0.9:
                    seen.add((da.rel, db.rel))
                    self.warn("W012-likely-duplicate", da, f"'{a}' is very similar to '{b}' in {db.rel}; check for a duplicate concept")

    # -- metadata
    def check_uniqueness(self, objs):
        ids, titles = defaultdict(list), defaultdict(list)
        for d in objs:
            if d.meta.get("id"):
                ids[str(d.meta["id"])].append(d)
            if d.meta.get("title"):
                titles[str(d.meta["title"]).lower()].append(d)
        for k, ds in ids.items():
            if len(ds) > 1:
                for d in ds:
                    self.err("E011-duplicate-id", d, f"duplicate id {k} (also in {', '.join(x.rel for x in ds if x is not d)})")
        for k, ds in titles.items():
            if len(ds) > 1:
                for d in ds:
                    self.err("E012-duplicate-title", d, f"duplicate title '{k}'")
        for stem, ds in self.g.by_stem.items():
            typed = [d for d in ds if d.meta and d.meta.get("type")]
            if len(ds) > 1 and typed:
                for d in typed:
                    self.err("E013-ambiguous-filename", d, f"file name '{d.stem}' is not unique; wikilinks become ambiguous")
        # alias collisions (duplicate-concept risk)
        labels = defaultdict(list)
        for d in objs:
            for a in [d.meta.get("title")] + list(d.meta.get("aliases") or []):
                if a:
                    labels[str(a).lower()].append(d)
        for label, ds in labels.items():
            uniq = {x.rel for x in ds}
            if len(uniq) > 1:
                self.warn("W011-label-collision", ds[0], f"label '{label}' used by: {', '.join(sorted(uniq))} (possible duplicate concept)")

    def check_metadata(self, d: Doc):
        m, cfg, t = d.meta, self.cfg, d.otype
        if t not in cfg.types:
            self.err("E020-invalid-type", d, f"unknown type '{t}'")
            return
        oid = m.get("id")
        if not oid:
            self.err("E021-no-id", d, "knowledge object has no ID")
        elif not cfg.id_pattern.match(str(oid)):
            self.err("E022-id-format", d, f"id '{oid}' does not match DA-XXX-0000")
        elif str(oid).split("-")[1] != cfg.types[t]["prefix"]:
            self.err("E023-id-prefix", d, f"id '{oid}' prefix does not match type '{t}' ({cfg.types[t]['prefix']})")
        for f in cfg.required_fields(t):
            if f not in m:
                self.err("E024-missing-field", d, f"required metadata '{f}' missing")
            elif not (cfg.metadata["fields"].get(f) or {}).get("empty_allowed") and (m[f] is None or m[f] == "" or m[f] == []):
                self.err("E025-empty-field", d, f"required metadata '{f}' is empty")
        if m.get("title") and str(m["title"]) != d.stem:
            self.err("E026-title-filename", d, f"title '{m['title']}' must equal file name '{d.stem}'")
        if "domain" in m and m["domain"] not in cfg.domain_names:
            self.err("E027-invalid-domain", d, f"domain '{m['domain']}' not in taxonomy")
        if t == "index":
            return
        enum_checks = [("status", cfg.statuses), ("quality", set(cfg.quality)),
                       ("confidence", cfg.confidence), ("epistemic_status", cfg.epistemic)]
        for f, allowed in enum_checks:
            if f in m and m[f] not in allowed:
                self.err("E028-invalid-value", d, f"{f} '{m[f]}' not in {sorted(allowed)}")
        for f, allowed in (cfg.schemas[t].get("enums") or {}).items():
            if f in m and m[f] not in allowed:
                self.err("E028-invalid-value", d, f"{f} '{m[f]}' not in {allowed}")
        layers = m.get("layer")
        if layers is not None:
            for l in layers if isinstance(layers, list) else [layers]:
                if l not in cfg.layers:
                    self.err("E029-invalid-layer", d, f"layer '{l}' not in taxonomy")
        for f, allowed in cfg.enum_fields.items():
            if f in m and m[f] not in allowed and f != "confidence":
                self.err("E028-invalid-value", d, f"{f} '{m[f]}' not in {sorted(allowed)}")
        ev = m.get("evidence")
        if "evidence" in m:
            if not isinstance(ev, list):
                self.err("E031-sources-format", d, "evidence must be a list ([] when none)")
            else:
                for item in ev:
                    if not isinstance(item, dict) or item.get("type") not in cfg.evidence_types or not item.get("ref"):
                        self.err("E031-sources-format", d, f"evidence item {item!r} needs type in {sorted(cfg.evidence_types)} and ref")
        if "maturity" in m and m["maturity"] not in (1, 2, 3, 4, 5):
            self.err("E028-invalid-value", d, "maturity must be 1-5")
        if "version" in m and not SEMVER.match(str(m["version"])):
            self.err("E028-invalid-value", d, f"version '{m['version']}' is not MAJOR.MINOR.PATCH")
        c, u = (as_date(m.get(k)) for k in ("created", "updated"))
        for k, v in (("created", c), ("updated", u)):
            if k in m and v is None:
                self.err("E030-invalid-date", d, f"{k} '{m.get(k)}' is not an ISO date")
        if c and u and u < c:
            self.err("E030-invalid-date", d, "updated precedes created")
        if "support_ends" in m:
            rows = m["support_ends"] if isinstance(m["support_ends"], list) else [None]
            ends = [as_date(x.get("date")) if isinstance(x, dict) and set(x) == {"version", "date"} and x["version"] else None for x in rows]
            if not ends or None in ends:
                self.err("E107-support-dates", d, "support_ends must be a list of {version, date} with ISO dates; leave it out when the supplier gives none")
            elif not m.get("sources"):
                self.err("E107-support-dates", d, "support_ends needs the supplier's page in `sources`")
            elif m.get("lifecycle_status") != "end-of-support" and (max(ends) - self.today).days <= SUPPORT_NOTICE_DAYS:
                self.warn("W032-support-ending", d, f"support of the last listed version ends on {max(ends)}: "
                          "look for a newer version, or set lifecycle_status to end-of-support")
        if "sources" in m and not isinstance(m["sources"], list):
            self.err("E031-sources-format", d, "sources must be a list ([] when unknown)")
        if t == "template":
            ref = str(m.get("schema_ref", ""))
            if ref and ref != "none" and not (SYSTEM / "schemas" / ref).exists():
                self.err("E033-schema-ref", d, f"schema_ref '{ref}' is not a canonical schema")
        known = cfg.known_fields(t)
        for k in m:
            if k not in known and k not in cfg.relationships:
                self.err("E032-unknown-key", d, f"'{k}' is neither a schema field nor a relationship type")
        present = {h.strip().lower() for h in HEADING.findall(d.body)}
        for s in cfg.schemas[t].get("required_sections") or []:
            if s.lower() not in present:
                self.warn("W020-missing-section", d, f"required section '## {s}' missing")

    # -- relationships
    def check_relationships(self, d: Doc):
        typed = generic = 0
        for key, val in d.meta.items():
            if key not in self.cfg.relationships:
                continue
            if not isinstance(val, list):
                self.err("E040-relationship-format", d, f"relationship '{key}' must be a list of wikilinks")
                continue
            for item in val:
                names = link_targets(item)
                if not names:
                    self.err("E040-relationship-format", d, f"'{key}' entry '{item}' is not a wikilink")
                    continue
                for n in names:
                    tgt = self.resolve(n)
                    if tgt is None:
                        self.err("E041-broken-relationship", d, f"{key} -> [[{n}]] does not resolve to an object")
                    elif not tgt.is_object:
                        self.err("E042-relationship-target", d, f"{key} -> [[{n}]] targets a non-object page")
                    elif tgt is d:
                        self.err("E043-self-relationship", d, f"{key} points to itself")
                    else:
                        self.g.edges.append((d, key, tgt))
                        if key == "related-to":
                            generic += 1
                        else:
                            typed += 1
        for s in d.meta.get("sources") or []:
            for n in link_targets(s):
                if self.resolve(n) is None:
                    self.err("E044-broken-source", d, f"source [[{n}]] does not resolve")
        if generic > 2 and generic > typed:
            self.warn("W040-generic-relationships", d, f"{generic} related-to vs {typed} typed relationships; use precise types")
        if d.otype == "decision-tree":
            refs = {n for n in body_links(d.body) if (x := self.resolve(n)) is not None and x.is_object}
            if len(refs) < 2:
                self.err("E045-decision-tree-refs", d, "decision tree must reference actual knowledge objects in its decision logic")

    def check_body_links(self, d: Doc):
        for n in body_links(d.body):
            hits = self.g.by_stem.get(n.lower())
            if not hits:
                self.err("E046-broken-link", d, f"broken link [[{n}]]")
            elif len(hits) > 1:
                self.err("E047-ambiguous-link", d, f"ambiguous link [[{n}]]")

    def check_orphans(self, objs):
        seen = {(s.rel, r, t.rel) for s, r, t in self.g.edges}
        for s, r, t in self.g.edges:
            inv = self.cfg.relationships[r]["inverse"]
            if (t.rel, inv, s.rel) in seen and (inv != r or s.rel < t.rel):
                if inv == r or r < inv:
                    self.warn("W042-redundant-inverse", s, f"{r} -> [[{t.stem}]] is also stored as its inverse on the target; store each edge once")
        between = defaultdict(list)
        for s, r, t in self.g.edges:
            between[frozenset((s.rel, t.rel))].append((s, r, t))
        for es in between.values():
            types = {r for _, r, _ in es}
            inv_only = len(es) == 2 and es[0][1] == self.cfg.relationships[es[1][1]]["inverse"]
            if len(es) > 1 and not inv_only:  # inverse duplicates are reported as W042
                s0, _, t0 = es[0]
                self.warn("W043-parallel-edges", s0, f"linked to [[{t0.stem}]] by {len(es)} relationships ({', '.join(sorted(types))}); keep the most specific one")
        degree = Counter()
        for s, _, t in self.g.edges:
            degree[s.rel] += 1
            degree[t.rel] += 1
        for d in objs:
            if d.is_object and degree[d.rel] == 0:
                self.warn("W041-orphan", d, "object has no relationships (orphan)")

    # -- terminology
    def check_terminology(self, objs):
        for term in self.cfg.terminology:
            c = term.get("concept")
            if c:
                for n in link_targets(c):
                    if self.resolve(n) is None:
                        self.err("E050-term-concept", "00-system/terminology/terminology.yaml", f"term '{term['preferred']}' concept [[{n}]] does not resolve")
        pats = []
        for term in self.cfg.terminology:
            for f in term.get("forbidden") or []:
                pats.append((re.compile(r"(?<![\w-])" + re.escape(f) + r"(?![\w-])", re.I), f, term["preferred"]))
        for d in objs:
            text = INLINE_CODE.sub("", FENCE.sub("", d.body))
            # an AI assistant reads the source text, a reviewer reads the page: nothing may show in only one of them
            if found := HTML.search(text) or INVISIBLE.search(d.body + json.dumps(d.meta, default=str, ensure_ascii=False)):
                self.err("E109-hidden-text", d, f"{ascii(found.group()[:40])} does not show on the page; put examples of HTML in code marks")
            labels = " ".join(str(a) for a in [d.meta.get("title")] + list(d.meta.get("aliases") or []))
            for rx, f, pref in pats:
                if rx.search(text) or rx.search(labels):
                    self.warn("W050-forbidden-term", d, f"forbidden term '{f}' used; preferred term is '{pref}'")

    # -- governance
    def check_governance(self, objs):
        lc = self.cfg.lifecycle
        need_owner = set(lc["owner_required_from"])
        for d in objs:
            st, m = d.meta.get("status"), d.meta
            if st in need_owner:
                for f in ("owner", "reviewer"):
                    if str(m.get(f, "")).strip().lower() in ("", "unassigned", "none", "tbd"):
                        self.err("E060-no-owner", d, f"object in status '{st}' has no {f}")
            if st == "implemented" and d.otype not in lc["implemented_allowed_types"]:
                self.err("E061-invalid-state", d, f"status 'implemented' not allowed for type '{d.otype}'")
            if st in ("approved", "published", "implemented") and d.otype == "decision" \
                    and m.get("decision_status") == "proposed":
                self.warn("W060-decision-status", d, "approved object still has decision_status 'proposed'")

    def check_quality(self, objs):
        implemented = {t.stem for s, rel, t in self.g.edges if rel == "implements" and s.otype == "technology"}
        for d in objs:
            why = d.meta.get("no_example_product")
            if why is not None and (not isinstance(why, str) or len(why.split()) < 3):
                self.err("E110-no-example-product", d, "no_example_product must say in words why no product is named")
            elif why and d.stem in implemented:
                self.err("E110-no-example-product", d, "a technology implements this pattern: remove no_example_product")
        for d in objs:
            q, st = d.meta.get("quality"), d.meta.get("status")
            spec = self.cfg.quality.get(q)
            if not spec:
                continue
            req = spec.get("requires_status")
            if req and st not in req:
                self.err("E070-quality-status", d, f"quality '{q}' requires status in {req}, found '{st}'")
            rr = spec.get("requires_relationship")
            if rr and not d.meta.get(rr):
                self.err("E071-quality-relationship", d, f"quality '{q}' requires relationship '{rr}'")
            if d.meta.get("epistemic_status") == "external-standard" and not d.meta.get("sources") \
                    and d.otype != "standard":
                self.warn("W070-untraced-standard", d, "epistemic_status external-standard without sources")

    def check_templates(self):
        tdir = SYSTEM / "templates"
        for p in sorted(tdir.glob("*.md")):
            meta, _, err = split_front_matter(p.read_text(encoding="utf-8"))
            rel = p.relative_to(ROOT).as_posix()
            if err or not meta:
                self.err("E080-template", rel, f"template front matter invalid: {err}")
                continue
            ref = meta.get("template_schema")
            if not ref or not (SYSTEM / "schemas" / ref).exists():
                self.err("E081-template-schema", rel, f"template must reference an existing canonical schema (template_schema: {ref})")
            elif meta.get("type") and self.cfg.types.get(meta["type"], {}).get("schema") != ref:
                self.err("E082-template-type", rel, "template type and template_schema disagree")

    def check_transitions(self, objs):
        for d in objs:
            try:
                old = subprocess.run(["git", "show", f"{self.base}:{d.rel}"], cwd=ROOT,
                                     capture_output=True, text=True, check=True).stdout
            except subprocess.CalledProcessError:
                continue  # new file
            om, obody, _ = split_front_matter(old)
            if not om:
                continue
            if om.get("id") and om.get("id") != d.meta.get("id"):
                self.err("E090-id-changed", d, f"id changed {om.get('id')} -> {d.meta.get('id')}; IDs are immutable")
            a, b = om.get("status"), d.meta.get("status")
            if a != b and (a, b) not in self.cfg.transitions:
                self.err("E091-invalid-transition", d, f"lifecycle transition {a} -> {b} is not allowed")
            if om.get("quality") == "authoritative" and (obody != d.body or om != d.meta):
                self.warn("W090-authoritative-change", d, "authoritative knowledge changed; explicit approval must be recorded in the pull request")


# --------------------------------------------------------------------------- commands
def cmd_validate(args) -> int:
    cfg, g = Config(), load_docs()
    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    findings = Validator(cfg, g, args.base, today).run()
    if args.stage:
        findings = [f for f in findings if cfg.rule_stage.get(f.code, "unknown") in args.stage]
    if args.json:
        Path(args.json).write_text(json.dumps([f.__dict__ for f in findings], indent=2), encoding="utf-8")
    errors = [f for f in findings if f.level == "ERROR"]
    warnings = [f for f in findings if f.level == "WARNING"]
    for f in sorted(findings, key=lambda x: (x.level, x.path, x.code)):
        print(f"{f.level:<7} {f.code:<28} {f.path}: {f.message}")
    n_obj = sum(1 for d in g.docs if d.is_object)
    print(f"\nobjects={n_obj} relationships={len(g.edges)} errors={len(errors)} warnings={len(warnings)}")
    if errors:
        print("RESULT: BLOCKING ERROR")
        return 1
    if warnings:
        print("RESULT: WARNING")
        return 1 if args.strict else 0
    print("RESULT: VALID")
    return 0


def build_graph() -> tuple[Config, Graph]:
    cfg, g = Config(), load_docs()
    Validator(cfg, g, None, dt.date.today()).run()
    return cfg, g


def graph_version(g: Graph) -> str:
    """The date of the newest object and a fingerprint of all objects: equal when the content is equal."""
    objs = sorted((d for d in g.docs if d.is_object), key=lambda d: d.rel)
    text = "\0".join(f"{d.rel}\0{json.dumps(d.meta, default=str, sort_keys=True)}\0{d.body}" for d in objs)
    return f"{max(str(d.meta.get('updated')) for d in objs)}-{hashlib.sha256(text.encode()).hexdigest()[:10]}"


def node_record(d: Doc) -> dict:
    m = d.meta
    keep = ["id", "type", "title", "domain", "layer", "status", "authority", "quality", "confidence",
            "epistemic_status", "owner", "version", "created", "updated", "summary", "definition", "aliases", "tags"]
    rec = {k: m.get(k) for k in keep if m.get(k) is not None}
    import reviews
    if last := reviews.last_review(d):
        rec["last_review"] = {k: last[k] for k in ("by", "date", "version")} | {"next": reviews.next_review(d), "covers_this_version": reviews.is_reviewed(d)}
    rec["path"] = d.rel
    return json.loads(json.dumps(rec, default=str))


def object_record(cfg: Config, g: Graph, d: Doc) -> dict:
    """One object as a self-contained document: metadata, relationships both ways, sources and text."""
    rec = node_record(d)
    rec["relationships"] = [{"type": r, "target": t.meta["id"], "title": t.meta["title"]} for s_, r, t in g.edges if s_ is d] + \
        [{"type": cfg.relationships[r]["inverse"], "target": s_.meta["id"], "title": s_.meta["title"]} for s_, r, t in g.edges if t is d]
    rec["sources"], rec["evidence"], rec["body_markdown"] = d.meta.get("sources") or [], d.meta.get("evidence") or [], d.body
    return json.loads(json.dumps(rec, default=str))


def cmd_export(args) -> int:
    cfg, g = build_graph()
    out = ROOT / args.out
    out.mkdir(parents=True, exist_ok=True)
    nodes = [node_record(d) for d in g.docs if d.is_object]
    norm = set()
    for s, r, t in g.edges:  # normalise to canonical direction, drop duplicates
        if r not in cfg.canonical:
            s, r, t = t, cfg.relationships[r]["inverse"], s
        elif cfg.relationships[r]["inverse"] == r and s.meta["id"] > t.meta["id"]:
            s, t = t, s  # symmetric: order endpoints
        norm.add((s.meta["id"], r, t.meta["id"]))
    edges = [{"source": a, "type": r, "target": b, "inverse": cfg.relationships[r]["inverse"],
              "category": cfg.relationships[r]["category"]} for a, r, b in sorted(norm)]
    (out / "graph.json").write_text(json.dumps({"nodes": nodes, "edges": edges}, indent=2), encoding="utf-8")
    with open(out / "nodes.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "type", "title", "domain", "status", "quality", "path"])
        for n in nodes:
            w.writerow([n.get(k, "") for k in ("id", "type", "title", "domain", "status", "quality", "path")])
    with open(out / "edges.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["source", "type", "target"])
        for e in edges:
            w.writerow([e["source"], e["type"], e["target"]])
    # RDF/Turtle export in the vocabulary of 00-system/ontology/akg-ontology.ttl
    from generators import KB, NS, camel, lit, mappings, pascal
    maps = mappings(cfg)
    lines = [f"@prefix akg: <{NS}> .", f"@prefix kb: <{KB}> .",
             "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .",
             "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .",
             *(f"@prefix {p}: <{iri}> ." for p, iri in maps["prefixes"].items()), ""]
    for n in nodes:
        lines.append(f"kb:{n['id']} a akg:{pascal(n['type'])} ;")
        lines.append(f"    rdfs:label {lit(n['title'])} ;")
        for field, term in maps["fields"].items():
            value = n.get(field)
            for v in value if isinstance(value, list) else [value] if value else []:
                is_date = cfg.metadata["fields"][field]["datatype"] == "date"
                lines.append(f"    {term} " + (f"akg:LifecycleState-{pascal(v)}" if field == "status" else lit(v) + ("^^xsd:date" if is_date else "")) + " ;")
        lines.append(f"    akg:status akg:LifecycleState-{pascal(n['status'])} ;")
        lines.append(f"    akg:domain akg:Domain-{pascal(n['domain'])} .")
    for e in edges:
        also = maps["relationships"].get(e["type"])
        lines.append(f"kb:{e['source']} akg:{camel(e['type'])} kb:{e['target']} ." + (f" kb:{e['source']} {also} kb:{e['target']} ." if also else ""))
    (out / "graph.ttl").write_text("\n".join(lines) + "\n", encoding="utf-8")
    # one JSON document per object: metadata, relationships both ways, body - for APIs and LLM retrieval
    objdir = out / "objects"
    objdir.mkdir(exist_ok=True)
    for d in (x for x in g.docs if x.is_object):
        (objdir / f"{d.meta['id']}.json").write_text(json.dumps(object_record(cfg, g, d), indent=2), encoding="utf-8")
    print(f"exported {len(nodes)} nodes, {len(edges)} edges to {out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}/ (+ objects/*.json)")
    return 0


TYPE_ORDER = ["concept", "principle", "pattern", "anti-pattern", "decision", "decision-tree",
              "reference-architecture", "technology", "standard", "governance", "role", "control",
              "process", "assessment", "assessment-criterion", "template", "requirement", "example",
              "governance-decision"]
TYPE_LABEL = {t: t.replace("-", " ").title() + ("es" if t.endswith("process") else "s") for t in TYPE_ORDER}
TYPE_LABEL.update({"anti-pattern": "Anti-Patterns", "decision-tree": "Decision Trees",
                   "reference-architecture": "Reference Architectures", "assessment-criterion": "Assessment Criteria", "technology": "Technologies",
                   "governance": "Governance Models & Processes", "governance-decision": "Governance Decisions"})


def render_listing(objs: list[Doc]) -> str:
    groups = defaultdict(list)
    for d in objs:
        groups[d.otype].append(d)
    out = []
    for t in TYPE_ORDER:
        if not groups.get(t):
            continue
        out.append(f"### {TYPE_LABEL[t]}\n")
        for d in sorted(groups[t], key=lambda x: x.meta["title"]):
            desc = d.meta.get("summary") or d.meta.get("definition") or ""
            desc = " ".join(str(desc).split())
            if len(desc) > 140:
                desc = desc[:137].rstrip() + "..."
            out.append(f"- [[{d.meta['title']}]] `{d.meta['id']}` · {d.meta['status']} — {desc}")
        out.append("")
    return "\n".join(out).rstrip() + "\n" if out else "_No objects yet._\n"


def replace_generated(path: Path, content: str) -> bool:
    text = path.read_text(encoding="utf-8")
    if GENERATED_BEGIN not in text:
        return False
    head, rest = text.split(GENERATED_BEGIN, 1)
    tail = rest.split(GENERATED_END, 1)[1] if GENERATED_END in rest else "\n"
    new = f"{head}{GENERATED_BEGIN}\n{content}{GENERATED_END}{tail}"
    if new != text:
        path.write_text(new, encoding="utf-8")
    return True


def cmd_index(args) -> int:
    cfg, g = Config(), load_docs()
    objs = [d for d in g.docs if d.is_object and not d.parse_error]
    indexes = [d for d in g.docs if d.meta and d.otype == "index"]
    folder_of = {d["name"]: d["folder"] for d in cfg.domains}
    updated = 0
    for idx in indexes:
        dom = idx.meta.get("domain")
        if idx.meta.get("scope") == "all":
            continue
        folder = folder_of.get(dom)
        members = [d for d in objs if d.meta.get("domain") == dom
                   or (folder and d.rel.startswith(folder + "/"))]
        if replace_generated(idx.path, render_listing(members)):
            updated += 1
    # objects whose body renders machine-readable logic (decision trees, scoring models, rules, frameworks)
    import decision_engine
    by_title = {d.stem: d for d in objs}
    for d in objs:
        md = decision_engine.render_markdown(d, by_title)
        if md and replace_generated(d.path, md):
            updated += 1
    # home page: domain table + counts
    home = [d for d in indexes if d.meta.get("scope") == "all"]
    if home:
        counts = Counter(d.otype for d in objs)
        dom_idx = {d.meta.get("domain"): d for d in indexes if d.meta.get("scope") != "all"}
        rows = ["| # | Domain | Objects | Map |", "|---|---|---|---|"]
        for dm in cfg.domains:
            folder = dm["folder"]
            n = sum(1 for d in objs if d.meta.get("domain") == dm["name"] or d.rel.startswith(folder + "/"))
            link = f"[[{dom_idx[dm['name']].meta['title']}]]" if dm["name"] in dom_idx else ""
            rows.append(f"| {dm['code']} | {dm['name']}{' ★' if dm['release_priority'] else ''} | {n} | {link} |")
        stats = ["", "| Type | Count |", "|---|---|"] + [f"| {TYPE_LABEL.get(t, t)} | {counts[t]} |" for t in TYPE_ORDER if counts[t]]
        stats.append(f"| **Total knowledge objects** | **{sum(counts.values())}** |")
        for h in home:
            replace_generated(h.path, "\n".join(rows + stats) + "\n")
            updated += 1
    # README statistics (kept true by the CI index check)
    readme = ROOT / "README.md"
    if readme.exists() and GENERATED_BEGIN in readme.read_text(encoding="utf-8"):
        counts = Counter(d.otype for d in objs)
        statuses = Counter(d.meta.get("status") for d in objs)
        g2 = load_docs()
        Validator(cfg, g2, None, dt.date.today()).run()
        n_rules = len(load_yaml(SYSTEM / "validation" / "rules.yaml")["rules"])
        rows = ["| Type | Objects |", "|---|---|"] + [f"| {t} | {n} |" for t, n in sorted(counts.items(), key=lambda x: (-x[1], x[0]))]
        text = "\n".join(rows) + (
            f"\n\n**{len(objs)} knowledge objects · {len(g2.edges)} typed relationships · {len(cfg.relationships)} relationship types · "
            f"{len(cfg.domains)} domains · {n_rules} validation rules.** "
            f"Lifecycle: {', '.join(f'{n} {s}' for s, n in statuses.most_common())}.\n")
        if replace_generated(readme, text):
            updated += 1
    print(f"updated {updated} index pages")
    return 0


def cmd_check(args) -> int:
    """Regenerate derived files, then run every check CI runs. Tests also build and check the website."""
    me = [sys.executable, str(Path(__file__).resolve())]
    steps = [("generate", me + ["generate"]), ("index", me + ["index"]),
             ("validate", me + ["validate", "--base", args.base]), ("architecture rules", me + ["rules"]),
             ("tests and website", [sys.executable, str(Path(__file__).resolve().parent / "test_dakb.py")])]
    failed = []

    def run(cmd):
        return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    done = [run(cmd) for _, cmd in steps[:2]]  # these write files that the checks read
    with ThreadPoolExecutor() as pool:
        done += pool.map(run, [cmd for _, cmd in steps[2:]])
    for (name, _), r in zip(steps, done):
        last = (r.stdout.strip().splitlines() or [""])[-1]
        print(f"{'✓' if r.returncode == 0 else '✗'} {name}: {last}")
        if r.returncode:
            failed.append(name)
            print(r.stdout[-4000:] + r.stderr[-2000:])
    print("RESULT:", f"FAILED ({', '.join(failed)})" if failed else "READY FOR A PULL REQUEST")
    return 1 if failed else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("validate")
    v.add_argument("--base", help="git ref to compare lifecycle transitions against (e.g. origin/main)")
    v.add_argument("--strict", action="store_true", help="treat warnings as failures")
    v.add_argument("--today", help="override today's date (ISO) for review-date checks")
    v.add_argument("--stage", action="append", choices=["structure", "metadata", "taxonomy", "relationships",
                   "terminology", "governance", "quality", "decision-logic"],
                   help="only report findings of these stages (repeatable)")
    v.add_argument("--json", help="also write findings as JSON to this file")
    e = sub.add_parser("export", help="JSON, CSV, RDF and per-object JSON (LLM/API ready)")
    e.add_argument("--out", default="build")
    sub.add_parser("index", help="regenerate domain maps and rendered decision logic")
    st = sub.add_parser("stats", help="where trust is missing: sources and reviews per domain and type")
    r = sub.add_parser("report", help="validation report per changed object")
    r.add_argument("--base")
    r.add_argument("--objects", nargs="*")
    r.add_argument("--format", choices=["text", "markdown", "json"], default="text")
    r.add_argument("--out")
    gc = sub.add_parser("governance-check", help="pull-request governance gateway")
    gc.add_argument("--base")
    gc.add_argument("--event", help="GitHub event JSON (default: $GITHUB_EVENT_PATH)")
    gc.add_argument("--branch")
    av = sub.add_parser("advise", help="one explained answer for an architecture decision: tree, rules and scores combined")
    av.add_argument("decision")
    av.add_argument("--fact", action="append", help="FACT=VALUE, or FACT=unknown (decision-facts.yaml)")
    av.add_argument("--weight", action="append", help="CRITERION=WEIGHT for the scoring model")
    av.add_argument("--adr", metavar="FILE", help="also write a draft decision record to this new .md file; the file name becomes the title")
    scn = sub.add_parser("scenarios", help="test the advice with example situations; with --base, show which advice changed")
    scn.add_argument("--base", help="git ref to compare the advice with (e.g. origin/main)")
    qs = sub.add_parser("questions", help="measure how well the graph finds the knowledge a question needs")
    qs.add_argument("--answers", metavar="FILE", help="score the written answers in this JSON file instead of search")
    qs.add_argument("--by-meaning", action="store_true", help="also use the optional model of embeddings.py")
    ast = sub.add_parser("assistant-test", help="test whether an AI assistant turns a situation into the right facts, without guessing")
    ast.add_argument("--answers", metavar="FILE", help="score the answers in this JSON file")
    ast.add_argument("--all", action="store_true", help="every situation, instead of two per decision")
    ast.add_argument("--out", metavar="FILE", help="write the sheet to this new file")
    sus = sub.add_parser("suspects", help="what may be outdated or contradictory, for a person to look at")
    ln = sub.add_parser("links", help="visit every source on the web and report the addresses that no longer work")
    ln.add_argument("--markdown", metavar="FILE", help="also write the broken ones to this file; empty when all is well")
    rv = sub.add_parser("revisit", help="what changed since a topic was last checked: newer editions of its sources, and topics that it rests on")
    rv.add_argument("--markdown", metavar="FILE", help="also write the findings to this file; empty when there are none")
    rv.add_argument("--since", metavar="DATE", help="topics that changed after this day (default: after the first review of everything)")
    rs = sub.add_parser("review-sheet", help="one page with which an expert can judge an object")
    rs.add_argument("object", help="title or ID")
    rs.add_argument("--out", metavar="FILE", help="write it to this new file")
    cat = sub.add_parser("catalogue", help="which architecture decisions the graph covers, and which come next")
    dcd = sub.add_parser("decide", help="run a decision tree")
    dcd.add_argument("tree")
    dcd.add_argument("--answer", action="append", help="NODE=yes|no")
    dcd.add_argument("--fact", action="append", help="FACT=VALUE (decision-facts.yaml)")
    sc = sub.add_parser("score", help="rank options with a scoring model")
    sc.add_argument("model")
    sc.add_argument("--weight", action="append", help="CRITERION=WEIGHT")
    rc = sub.add_parser("recommend", help="evaluate recommendation rules against facts")
    rc.add_argument("--fact", action="append", required=True)
    for p in (st, av, scn, qs, ast, sus, ln, rv, cat, dcd, sc, rc):
        p.add_argument("--json", action="store_true", help="structured result (for the site, an API or an MCP server)")
    ck = sub.add_parser("check", help="everything a pull request needs: regenerate, validate, rules, tests, website")
    ck.add_argument("--base", default="origin/main", help="git ref to compare lifecycle transitions against")
    sub.add_parser("rules", help="evaluate architecture rules against the graph")
    cf = sub.add_parser("conformance", help="check a described architecture against the architecture rules")
    cf.add_argument("file", help="YAML file with systems, data and flows; stays on this computer")
    how = cf.add_mutually_exclusive_group()
    how.add_argument("--json", action="store_true")
    how.add_argument("--annotate", action="store_true", help="for GitHub Actions: show the findings on the pull request")
    cf.add_argument("--since", metavar="REVISION", help="show what is new compared with the file in this git revision, such as main")
    cf.add_argument("--fail-on", choices=["any", "new", "none"], default="any", help="which broken rules give exit code 1 (default: any)")
    im = sub.add_parser("impact", help="what a change to shared data means for the systems that use it")
    im.add_argument("changes", help="JSON result of `datacontract breaking`, or - to read it from standard input")
    im.add_argument("--architecture", required=True, help="YAML file with systems, data and flows; stays on this computer")
    im.add_argument("--data", required=True, help="name of the data in that file")
    im.add_argument("--system", help="the system that changes the data; needed when the file does not name exactly one source")
    im.add_argument("--json", action="store_true")
    gn = sub.add_parser("generate", help="ontology, JSON-LD context, JSON Schemas, templates")
    gn.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)
    import advisor, assistant_test, catalogue, change_impact, conformance, coverage, decision_engine, generators, governance_engine, links, questions, report, review_sheet, revisit, rules_engine, scenarios, suspects
    cmds = {"validate": cmd_validate, "export": cmd_export, "index": cmd_index, "stats": coverage.cmd_stats,
            "report": report.cmd_report, "governance-check": governance_engine.cmd_governance_check,
            "advise": advisor.cmd_advise, "scenarios": scenarios.cmd_scenarios, "questions": questions.cmd_questions, "assistant-test": assistant_test.cmd_assistant_test, "suspects": suspects.cmd_suspects, "links": links.cmd_links, "revisit": revisit.cmd_revisit,
            "review-sheet": review_sheet.cmd_review_sheet, "catalogue": catalogue.cmd_catalogue, "decide": decision_engine.cmd_decide, "score": decision_engine.cmd_score,
            "recommend": decision_engine.cmd_recommend, "rules": rules_engine.cmd_rules, "conformance": conformance.cmd_conformance, "impact": change_impact.cmd_impact, "check": cmd_check,
            "generate": generators.cmd_generate}
    return cmds[args.cmd](args)


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    sys.exit(main())
