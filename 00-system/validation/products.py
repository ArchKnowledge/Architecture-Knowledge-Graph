"""Products engine: validate product manifests and compute product views over the one graph.

A product view = objects whose content tier is in the product's cumulative
content tiers, filtered by included domains and types, plus the relationships
among them. Nothing is copied: the view is computed from the same files.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import dakb

ORDER = ["community", "professional", "architect", "team", "enterprise", "platform"]
AVAIL_RANK = {"available": 0, "planned": 1, "future": 2}
REQUIRED = ["product", "name", "purpose", "audience", "availability", "inherits", "content_tiers",
            "included_domains", "included_types", "capabilities", "price"]


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def products_dir() -> Path:
    return dakb.ROOT / "products"


def load_capabilities() -> dict:
    p = products_dir() / "capabilities.yaml"
    return dakb.load_yaml(p)["capabilities"] if p.exists() else {}


def load_manifests() -> dict:
    out = {}
    d = products_dir()
    if d.exists():
        for p in sorted(d.glob("*/manifest.yaml")):
            out[p.parent.name] = dakb.load_yaml(p)
    return out


def chain(manifests: dict, name: str) -> list[dict]:
    """The product and all products it inherits from (lowest first)."""
    seq, seen = [], set()
    while name and name not in seen:
        seen.add(name)
        m = manifests.get(name)
        if m is None:
            break
        seq.insert(0, m)
        name = m.get("inherits")
    return seq


def resolved(manifests: dict, name: str) -> dict:
    seq = chain(manifests, name)
    m = dict(seq[-1])
    m["all_content_tiers"] = [t for x in seq for t in x.get("content_tiers") or []]
    m["all_capabilities"] = [c for x in seq for c in x.get("capabilities") or []]
    return m


def check(v) -> None:
    if not products_dir().exists():
        return
    cfg = v.cfg
    caps = load_capabilities()
    manifests = load_manifests()
    domain_slugs = {slug(d["name"]) for d in cfg.domains}
    rel = lambda n: f"products/{n}/manifest.yaml"  # noqa: E731
    for name in ORDER:
        if name not in manifests:
            v.err("E110-product-manifest", f"products/{name}/", "manifest.yaml missing")
    for name, m in manifests.items():
        def bad(msg):
            v.err("E110-product-manifest", rel(name), msg)
        missing = [k for k in REQUIRED if k not in m]
        if missing:
            bad(f"missing fields {missing}")
            continue
        if m["product"] != name:
            bad(f"product '{m['product']}' must equal folder name '{name}'")
        if m["inherits"] is not None and m["inherits"] not in manifests:
            bad(f"inherits unknown product '{m['inherits']}'")
        if len(chain(manifests, name)) > len(manifests):
            bad("inheritance cycle")
        for t in m["content_tiers"] or []:
            if t not in cfg.tiers:
                bad(f"content tier '{t}' not in publication-tiers.yaml")
        if m["included_domains"] != "all":
            for dmn in m["included_domains"]:
                if dmn not in domain_slugs:
                    bad(f"domain '{dmn}' unknown (use slugs of taxonomy names, e.g. data-modeling)")
        if m["included_types"] != "all":
            for t in m["included_types"]:
                if t not in cfg.types:
                    bad(f"object type '{t}' unknown")
        if m["availability"] not in AVAIL_RANK:
            bad(f"availability must be one of {list(AVAIL_RANK)}")
        for c in m["capabilities"] or []:
            if c not in caps:
                bad(f"capability '{c}' not in products/capabilities.yaml")
        if m["availability"] in AVAIL_RANK:
            r = resolved(manifests, name)
            worst = max((AVAIL_RANK.get(caps.get(c, {}).get("availability"), 2) for c in r["all_capabilities"]), default=0)
            if AVAIL_RANK[m["availability"]] < worst:
                v.err("E111-product-availability", rel(name),
                      f"declared '{m['availability']}' but includes capabilities that are only {list(AVAIL_RANK)[worst]}")


def view(name: str) -> dict:
    cfg, g = dakb.Config(), dakb.load_docs()
    v = dakb.Validator(cfg, g, None, dakb.dt.date.today())
    v.run()
    manifests = load_manifests()
    if name not in manifests:
        raise SystemExit(f"unknown product '{name}' (have {sorted(manifests)})")
    m = resolved(manifests, name)
    tiers = set(m["all_content_tiers"])
    doms = m["included_domains"]
    types = m["included_types"]
    objs = [d for d in g.docs if d.is_object and d.meta.get("publication_tier") in tiers
            and (doms == "all" or slug(d.meta["domain"]) in doms) and (types == "all" or d.otype in types)]
    ids = {d.meta["id"] for d in objs}
    edges, boundary = [], 0
    for s, r, t in g.edges:
        if s.meta["id"] in ids and t.meta["id"] in ids:
            edges.append({"source": s.meta["id"], "type": r, "target": t.meta["id"]})
        elif s.meta["id"] in ids or t.meta["id"] in ids:
            boundary += 1
    caps = load_capabilities()
    return {
        "product": name, "name": m["name"], "purpose": m["purpose"], "availability": m["availability"],
        "content_tiers": sorted(tiers), "capabilities": [{"id": c, **caps.get(c, {})} for c in m["all_capabilities"]],
        "objects": [dakb.node_record(d) for d in objs], "relationships": edges,
        "relationships_to_other_tiers": boundary,
    }


def cmd_product(args) -> int:
    res = view(args.name)
    print(f"PRODUCT VIEW  {res['name']} ({res['purpose']}) — {res['availability']}")
    print(f"  content tiers: {', '.join(res['content_tiers']) or '—'}")
    print(f"  objects: {len(res['objects'])}   relationships: {len(res['relationships'])}   links into other tiers: {res['relationships_to_other_tiers']}")
    print("  capabilities:")
    for c in res["capabilities"]:
        print(f"    - {c['id']:<28} {c.get('availability', '?')}")
    if args.out:
        out = Path(args.out) / args.name
        out.mkdir(parents=True, exist_ok=True)
        (out / "view.json").write_text(json.dumps(res, indent=2, default=str), encoding="utf-8")
        print(f"  written {out / 'view.json'}")
    return 0
