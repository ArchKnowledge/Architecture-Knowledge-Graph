"""Decision catalogue: which decisions architects face, and which of them the graph can advise on.

    dakb.py catalogue    # 25-decision-intelligence/decision-catalogue.yaml next to what the graph has

A decision is covered when it has a decision tree, so coverage is read from the graph and never written down.
"""
from __future__ import annotations

import json

import dakb
from advisor import advisable

FILE = dakb.ROOT / "25-decision-intelligence" / "decision-catalogue.yaml"
LEVELS = {"often": ["rarely", "sometimes", "often"], "hard_to_reverse": ["easy", "medium", "hard"], "general_advice": ["no", "partly", "yes"]}


def load(g) -> dict:
    """The catalogue, with `covered` per decision and `waits_for`: the decisions before it that are not covered yet."""
    data = dakb.load_yaml(FILE)
    done = {d.stem for d in advisable(g)}
    for e in data["decisions"]:
        e["covered"] = e["decision"] in done
        e["waits_for"] = [a for a in e.get("after") or [] if a not in done]
    return data


def problems(g, data: dict) -> list[str]:
    names = [e["decision"] for e in data["decisions"]]
    found = [f"{n}: listed twice" for n in sorted(set(names)) if names.count(n) > 1]
    found += [f"{d.stem}: has a decision tree but is not in the catalogue" for d in advisable(g) if d.stem not in names]
    for e in data["decisions"]:
        found += [f"{e['decision']}: {k} must be one of {', '.join(v)}" for k, v in LEVELS.items() if e.get(k) not in v]
        found += [f"{e['decision']}: comes after {a}, which is not in the catalogue" for a in e.get("after") or [] if a not in names]
    return found + [f"next_five: {n} is not in the catalogue" for n in data["next_five"] if n not in names]


def cmd_catalogue(args) -> int:
    g = dakb.load_docs()
    data = load(g)
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False, default=str))
        return 0
    rows = sorted(data["decisions"], key=lambda e: (e["covered"], e["decision"] not in data["next_five"],
                                                    -sum(LEVELS[k].index(e[k]) for k in LEVELS), e["decision"]))
    print(f"{'':10} {'decision':44} {'met':10} {'to reverse':11} {'advice helps':13} guides")
    for e in rows:
        state = "covered" if e["covered"] else "next" if e["decision"] in data["next_five"] else ""
        print(f"{state:10} {e['decision']:44} {e['often']:10} {e['hard_to_reverse']:11} {e['general_advice']:13} {', '.join(e.get('guides') or [])}")
    print(f"\n{sum(e['covered'] for e in rows)} of {len(rows)} covered. The levels are estimates that no architect has reviewed; see the top of {FILE.name}.")
    for p in problems(g, data):
        print("PROBLEM ", p)
    return 0
