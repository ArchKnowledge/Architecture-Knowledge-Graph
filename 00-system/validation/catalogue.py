"""Decision catalogue: which decisions architects face, and which of them the graph can advise on.

    dakb.py catalogue    # 25-decision-intelligence/decision-catalogue.yaml next to what the graph has

A decision is covered when it has a decision tree, so coverage is read from the graph and never written down.
"""
from __future__ import annotations

import json
import re

import dakb
from advisor import advisable

FILE = dakb.ROOT / "25-decision-intelligence" / "decision-catalogue.yaml"
QUESTIONS = dakb.ROOT / "25-decision-intelligence" / "common-questions.yaml"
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


def common_questions() -> dict:
    """What people ask in their own words, per group, with the title that answers it: for the website and for search."""
    return dakb.load_yaml(QUESTIONS)


def question_problems(g, data: dict, measured: list[str]) -> list[str]:
    """`measured`: the questions that measure search. A copy of one would make that score worthless."""
    asked = [q for group in data["groups"] for q in group["questions"]]
    texts = [t for q in asked for t in [q["question"], *q.get("also", [])]]
    answers, titles = [q["answer"] for q in asked], {d.stem for d in g.docs if d.is_object}
    plain = lambda t: " ".join(re.findall(r"[a-z0-9]+", t.lower()))  # noqa: E731
    copies = {plain(t) for t in measured}
    return ([f"{a}: answers a common question but does not exist" for a in answers if a not in titles]
            + [f"{d.stem}: no common question leads to this decision" for d in advisable(g) if d.stem not in answers]
            + [f"{a}: answers two common questions; use `also` for the second" for a in sorted(set(answers)) if answers.count(a) > 1]
            + [f"{t}: listed twice" for t in sorted(set(texts)) if texts.count(t) > 1]
            + [f"{t}: copied from question-set.yaml" for t in texts if plain(t) in copies]
            + [f"home: {a} answers no common question" for a in data["home"] if a not in answers])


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
