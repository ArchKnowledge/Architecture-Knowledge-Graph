"""Where trust is missing: sources, checks, human review and overdue reviews per domain and type.

    dakb.py stats            # counts, trust per domain and type, and what to review first
    dakb.py stats --json

The website shows the same tables on its governance page.
"""
from __future__ import annotations

import datetime as dt
import json
from collections import Counter

import dakb
from advisor import advisable, linked_logic
from decision_engine import targets

# the kinds of object that need a source according to 00-system/governance/source-policy.md
NEED_SOURCE = {"standard", "technology", "concept", "pattern", "anti-pattern", "method", "reference-architecture"}
COLUMNS = [("objects", "Objects"), ("need_source", "Need a source"), ("have_source", "Have one"), ("checked", "Source checked"),
           ("reviewed", "Reviewed by a person"), ("overdue", "Review overdue")]


def in_decisions(g) -> set[str]:
    """Ids of the objects that decision advice rests on: the decisions, their logic and the options."""
    ids = set()
    for d in advisable(g):
        logic = linked_logic(g, d)
        parts = [d, *(o for objs in logic.values() for o in objs)]
        ids |= {o.meta["id"] for o in parts}
        names = [n for t in logic["decision-tree"] for out in t.meta["decision_logic"]["outcomes"].values() for n in targets(out.get("recommends")) + targets(out.get("avoid"))]
        names += [n for r in logic["recommendation-rule"] for n in targets(r.meta["rule"]["recommend"])]
        ids |= {g.by_stem[n.lower()][0].meta["id"] for n in names if g.by_stem.get(n.lower())}
    return ids


def by_importance(g) -> list:
    """All objects, the most important first: those that decision advice rests on, then by number of relationships."""
    links, decisive = Counter(), in_decisions(g)
    for s, _, t in g.edges:
        links[s.meta["id"]] += 1
        links[t.meta["id"]] += 1
    return sorted((d for d in g.docs if d.is_object), key=lambda d: (d.meta["id"] not in decisive, -links[d.meta["id"]], d.meta["id"]))


def row(objs: list, today: dt.date) -> dict:
    need = [d for d in objs if d.otype in NEED_SOURCE]
    return {"objects": len(objs), "need_source": len(need), "have_source": sum(bool(d.meta.get("sources")) for d in need),
            "checked": sum(any(e.get("type") == "source-check" for e in d.meta.get("evidence") or [] if isinstance(e, dict)) for d in objs),
            "reviewed": sum(d.meta.get("authority") != "unreviewed" for d in objs),
            "overdue": sum(bool((r := dakb.as_date(d.meta.get("review_date"))) and r < today) for d in objs)}


def coverage(cfg, g, today: dt.date | None = None, first: int = 10) -> dict:
    today = today or dt.date.today()
    objs = [d for d in g.docs if d.is_object]

    def grouped(field, order) -> list[dict]:
        groups = {name: [d for d in objs if d.meta.get(field) == name] for name in order}
        return [{"name": n, **row(ds, today)} for n, ds in groups.items() if ds]
    todo = [d for d in by_importance(g) if d.meta.get("authority") == "unreviewed"]
    decisive = in_decisions(g)
    return {"date": today.isoformat(), "total": row(objs, today), "domains": grouped("domain", [d["name"] for d in cfg.domains]),
            "types": grouped("type", list(cfg.types)),
            "review_first": [{"id": d.meta["id"], "title": d.stem, "type": d.otype, "in_decisions": d.meta["id"] in decisive,
                              "lacks_source": d.otype in NEED_SOURCE and not d.meta.get("sources")} for d in todo[:first]],
            "reviews_per_month": dict(sorted(Counter(str(d.meta["review_date"])[:7] for d in objs).items()))}


def table(title: str, rows: list[dict]) -> str:
    width = max(len(title), *(len(r["name"]) for r in rows))
    head = f"{title:<{width}}" + "".join(f"  {label:>{len(label)}}" for _, label in COLUMNS)
    return "\n".join([head, *(f"{r['name']:<{width}}" + "".join(f"  {r[k]:>{len(label)}}" for k, label in COLUMNS) for r in rows)])


def cmd_stats(args) -> int:
    cfg, g = dakb.Config(), dakb.load_docs()
    dakb.Validator(cfg, g, None, dt.date.today()).run()  # resolves the relationships
    c = coverage(cfg, g)
    if args.json:
        print(json.dumps({**c, "relationships": dict(Counter(r for _, r, _ in g.edges).most_common())}, indent=2, ensure_ascii=False))
        return 0
    print("RELATIONSHIPS\n" + "\n".join(f"  {r:<24}{n}" for r, n in Counter(r for _, r, _ in g.edges).most_common()))
    total = [{"name": "Total", **c["total"]}]
    print("\n" + table("DOMAIN", c["domains"] + total) + "\n\n" + table("TYPE", c["types"] + total))
    print("\nREVIEW FIRST  (decision advice rests on these, or many objects link to them)")
    print("\n".join(f"  {o['title']} [{o['id']}]" + (", no source yet" if o["lacks_source"] else "") for o in c["review_first"]))
    print("\nREVIEWS PLANNED\n" + "\n".join(f"  {m}  {n}" for m, n in c["reviews_per_month"].items()))
    print(f"\ntotal objects={c['total']['objects']} relationships={len(g.edges)}")
    return 0
