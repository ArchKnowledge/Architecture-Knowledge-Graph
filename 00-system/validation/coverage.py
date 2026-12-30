"""Where trust is missing: sources, checks and human review per domain and type, and what is due for review again.

    dakb.py stats            # counts, trust per domain and type, and what to review first
    dakb.py stats --json

The website shows the same tables on its governance page, and `work_list` on its review page and in api/review.json.
"""
from __future__ import annotations

import datetime as dt
import json
from collections import Counter

import dakb
import reviews
import suspects
from advisor import advisable, linked_logic
from decision_engine import targets

# the kinds of object that need a source according to 00-system/governance/source-policy.md
NEED_SOURCE = {"standard", "technology", "concept", "pattern", "anti-pattern", "method", "reference-architecture"}
COLUMNS = [("objects", "Objects"), ("need_source", "Need a source"), ("have_source", "Have one"), ("checked", "Source checked"),
           ("reviewed", "Reviewed by a person"), ("due", "Due again")]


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
            "reviewed": sum(map(reviews.is_reviewed, objs)),
            "due": sum(reviews.state(d, today) == "due" for d in objs)}


def coverage(cfg, g, today: dt.date | None = None, first: int = 10) -> dict:
    today = today or dt.date.today()
    objs = [d for d in g.docs if d.is_object]

    def grouped(field, order) -> list[dict]:
        groups = {name: [d for d in objs if d.meta.get(field) == name] for name in order}
        return [{"name": n, **row(ds, today)} for n, ds in groups.items() if ds]
    todo = [d for d in by_importance(g) if not reviews.is_reviewed(d)]
    decisive = in_decisions(g)
    return {"date": today.isoformat(), "total": row(objs, today), "domains": grouped("domain", [d["name"] for d in cfg.domains]),
            "types": grouped("type", list(cfg.types)),
            "review_first": [{"id": d.meta["id"], "title": d.stem, "type": d.otype, "in_decisions": d.meta["id"] in decisive,
                              "lacks_source": d.otype in NEED_SOURCE and not d.meta.get("sources")} for d in todo[:first]],
            "no_product": [d.stem for d in objs if d.otype == "pattern" and not d.meta.get("no_example_product")
                           and not any(rel == "implements" and s.otype == "technology" and t is d for s, rel, t in g.edges)],
            "due_again": [{"id": d.meta["id"], "title": d.stem, "since": reviews.next_review(d).isoformat()}
                          for d in sorted(objs, key=lambda d: str(reviews.next_review(d))) if reviews.state(d, today) == "due"]}


def work_list(g, decisions: list[tuple], published: set[str], today: dt.date | None = None) -> dict:
    """What a person can do: the decisions with the state of their review, the most important first; the options that they
    recommend, each once, in the same order; and what to check.

    `decisions` holds pairs of a decision and its tree, `published` the titles that may be shown. Only plain JSON values.
    """
    today = today or dt.date.today()
    order = {d.meta["id"]: i for i, d in enumerate(by_importance(g))}

    def entry(d, tree) -> dict:
        # a reviewer may skip the scores, so a scoring model counts only once somebody has reviewed it
        models = [m for m in linked_logic(g, d)["scoring-model"] if m.stem in published and reviews.last_review(m)]
        parts = [d, tree, *models]
        state = reviews.state_together(parts, today)
        # the oldest review decides when the next one is due
        last = min(map(reviews.last_review, parts), key=lambda e: dakb.as_date(e["date"])) if state != "first" else None
        return {"id": d.meta["id"], "title": d.stem, "version": str(d.meta["version"]), "state": state,
                "next_review": min(map(reviews.next_review, parts)).isoformat() if state in ("due", "done") else None,
                "last_review": last and {"by": str(last["by"]), "date": str(last["date"])},
                "changed": [{"id": x.meta["id"], "title": x.stem, "type": x.otype, "reviewed_version": str(reviews.last_review(x)["version"]),
                             "version": str(x.meta["version"])} for x in parts if reviews.state(x, today) == "changed"]}
    ordered, used_by = sorted(decisions, key=lambda x: order[x[0].meta["id"]]), {}
    for d, tree in ordered:
        for name in dict.fromkeys(n for out in tree.meta["decision_logic"]["outcomes"].values() for n in targets(out.get("recommends"))):
            used_by.setdefault(g.by_stem[name.lower()][0].stem, []).append(d.meta["id"])

    def option(d) -> dict:
        last, due = reviews.last_review(d), reviews.next_review(d)
        return {"id": d.meta["id"], "title": d.stem, "type": d.otype, "version": str(d.meta["version"]), "state": reviews.state(d, today),
                "next_review": due and due.isoformat(), "last_review": last and {"by": str(last["by"]), "date": str(last["date"])}, "recommended_by": used_by[d.stem]}
    return {"date": today.isoformat(), "decisions": [entry(*pair) for pair in ordered],
            "options": [option(g.by_stem[name.lower()][0]) for name in used_by if name in published],
            "check": [x for x in suspects.provisional(g) if x["title"] in published]}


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
    print(f"\nDUE AGAIN  ({reviews.AGAIN_AFTER_YEARS} years after the last review was accepted)")
    print("\n".join(f"  {o['title']} [{o['id']}], since {o['since']}" for o in c["due_again"]) or "  none")
    print("\nPATTERNS WITHOUT AN EXAMPLE PRODUCT, OR A REASON WHY NOT\n" + ("\n".join(f"  {name}" for name in c["no_product"]) or "  none"))
    print(f"\ntotal objects={c['total']['objects']} relationships={len(g.edges)}")
    return 0
