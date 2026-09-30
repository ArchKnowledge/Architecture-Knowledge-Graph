"""Products engine: validate product manifests and compute product views over the one graph.

A product view = objects whose content tier is in the product's cumulative
content tiers, filtered by included domains and types, plus the relationships
among them. Nothing is copied: the view is computed from the same files.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import yaml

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
    check_offers(v, manifests)


# --- offers (commercial/offers/*.yaml): how products are sold
OFFER_MODELS = {"free", "recurring", "one_time", "contract"}
DURATION = re.compile(r"^[1-9][0-9]*_(day|month|year)s?$")


def offers_dir() -> Path:
    return dakb.ROOT / "commercial" / "offers"


def load_offers() -> dict:
    return {p.stem: (yaml.safe_load(p.read_text(encoding="utf-8")) or {}) for p in sorted(offers_dir().glob("*.yaml"))}


def check_offers(v, manifests: dict) -> None:
    """E112: offers are complete, consistent with their product, and every product has one."""
    if not offers_dir().exists():
        return
    offers = load_offers()
    for stem, o in offers.items():
        rel = f"commercial/offers/{stem}.yaml"

        def bad(msg):
            v.err("E112-offer", rel, msg)
        if o.get("id") != f"offer-{stem}":
            bad(f"id must be 'offer-{stem}'")
        product = manifests.get(o.get("product"))
        if product is None:
            bad(f"unknown product '{o.get('product')}'")
            continue
        b, access, renewal = o.get("billing") or {}, o.get("access") or {}, o.get("renewal") or {}
        model = b.get("model")
        if model not in OFFER_MODELS:
            bad(f"billing.model must be one of {sorted(OFFER_MODELS)}")
            continue
        if o.get("status") not in AVAIL_RANK:
            bad(f"status must be one of {list(AVAIL_RANK)}")
        elif product["availability"] in AVAIL_RANK and AVAIL_RANK[o["status"]] < AVAIL_RANK[product["availability"]]:
            bad(f"status '{o['status']}' is more available than product '{product['product']}' ({product['availability']})")
        if o.get("owner") not in ("user", "organization"):
            bad("owner must be user or organization")
        if not isinstance(b.get("amount"), (int, float)) or isinstance(b.get("amount"), bool) or b["amount"] < 0:
            bad("billing.amount must be a number >= 0 (major units, e.g. 29 for EUR 29)")
        if not re.fullmatch(r"[A-Z]{3}", str(b.get("currency", ""))):
            bad("billing.currency must be an ISO 4217 code such as EUR")
        if (model == "free") != (product.get("price") == "free"):
            bad("billing.model 'free' is for the free product only, and the free product is only offered free")
        if model == "free" and b.get("amount") != 0:
            bad("a free offer has amount 0")
        if model == "recurring":
            if b.get("interval") not in ("month", "year"):
                bad("recurring offers need billing.interval month or year")
            if access.get("duration") != "billing_period" or renewal.get("automatic") is not True:
                bad("recurring offers give access for the billing period and renew automatically")
            if not isinstance((o.get("payment_failure") or {}).get("grace_days"), int):
                bad("recurring offers need payment_failure.grace_days")
            if (o.get("cancellation") or {}).get("effective") != "end_of_period":
                bad("recurring offers are cancelled at the end of the paid period")
        else:
            if "interval" in b:
                bad("only recurring offers have billing.interval")
            if renewal.get("automatic") is not False:
                bad("only recurring offers renew automatically")
        if model == "one_time" and not DURATION.match(str(access.get("duration", ""))):
            bad("one-time offers need access.duration such as 3_months")
        if model == "contract" and (o.get("refund") or {}).get("terms") != "contract":
            bad("contract offers take refund terms from the contract (refund.terms: contract)")
        if model in ("recurring", "one_time"):
            r = o.get("refund") or {}
            if not isinstance(r.get("eligible_days"), int) or r.get("on_full_refund") not in ("end_access", "keep_access"):
                bad("paid offers need refund.eligible_days and refund.on_full_refund (end_access | keep_access)")
    offered = {o.get("product") for o in offers.values()}
    for name in manifests:
        if name not in offered:
            v.err("E112-offer", "commercial/offers/", f"product '{name}' has no offer")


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
