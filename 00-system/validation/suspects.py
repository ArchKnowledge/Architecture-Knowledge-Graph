"""Suspects: places where the graph may be outdated or may contradict itself. A person decides whether they are wrong.

    dakb.py suspects

Two checks that found real mistakes when they were tried on 23 December 2026 (issue #47):

- A source or text that calls itself provisional, such as a consultation version or "to verify".
- Pattern A names B as an alternative, but B never mentions A. Often that is fine; sometimes the two disagree.

They are not validation warnings, because most findings are no mistake. The end of support of a product is certain, so
validation warns about that (W032). `stats` and the website show which reviews are due again.

The website shows the first check only. The second is often fine, and gives a visitor nothing to do.
"""
from __future__ import annotations

import json
import re

import dakb

# Not "to be verified per version" (lasting advice), nor "used to verify access" (a purpose)
PROVISIONAL = re.compile(r"to be verified(?! per\b)|to verify(?=\s*(?:[.,;:)\]]|$))|consultation version|version for public consultation|candidate recommendation|working draft|preview version", re.I)
EDITION = ("standard_version", "standard_date", "technology_version")


def section(d, name: str) -> str:
    found = re.search(rf"^## {name}\n(.*?)(?=^## |\Z)", d.body, re.M | re.S)
    return found[1] if found else ""


def names(text: str) -> set[str]:
    return {x.split("|")[0].strip() for x in re.findall(r"\[\[([^\]]+)\]\]", text)}


def provisional(g) -> list[dict]:
    """Objects that say themselves that something is not final or not checked, each with the first place that says so.

    Not in `evidence`: those notes are what an AI assistant found, and a reviewer should judge before reading them.
    """
    out = []
    for d in g.docs:
        if d.is_object:
            places = [*(("source", s) for s in d.meta.get("sources") or []), *(("edition", d.meta.get(f) or "") for f in EDITION),
                      *(("text", s) for s in re.split(r"(?<=[.!?])\s+|\n", d.body))]
            if found := next(((reason, str(s)) for reason, s in places if PROVISIONAL.search(str(s))), None):
                out.append({"id": d.meta["id"], "title": d.stem, "type": d.otype, "version": str(d.meta["version"]),
                            "reason": found[0], "quote": found[1].strip().removeprefix("- ").strip()})
    return sorted(out, key=lambda x: x["id"])


def one_way_alternatives(g) -> list[dict]:
    """Pattern A names B under Alternatives, and B does not mention A anywhere in its text."""
    patterns = {d.stem: d for d in g.docs if d.is_object and d.otype == "pattern"}
    return [{"id": d.meta["id"], "title": d.stem, "names": other} for d in sorted(patterns.values(), key=lambda d: d.meta["id"])
            for other in sorted(names(section(d, "Alternatives")) & set(patterns)) if d.stem not in names(patterns[other].body)]


def cmd_suspects(args) -> int:
    g = dakb.load_docs()
    found = {"provisional": provisional(g), "one_way_alternatives": one_way_alternatives(g)}
    if args.json:
        print(json.dumps(found, indent=2, ensure_ascii=False))
        return 0
    print("NOT FINAL OR NOT CHECKED: look for a newer version")
    for x in found["provisional"]:
        print(f"  {x['id']}  {x['title']}, {x['reason']}: {x['quote']}")
    print("\nNAMED AS AN ALTERNATIVE, BUT NOT THE OTHER WAY ROUND: read both, do they agree?")
    for x in found["one_way_alternatives"]:
        print(f"  {x['id']}  {x['title']} -> {x['names']}")
    print("\nThese are suspects, not mistakes. A person has to look.")
    return 0
