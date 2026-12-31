"""Search over the knowledge objects, used by the MCP server and measured by `dakb.py questions`. The website searches
with the same weights (website/src/assets/search.js).

Search uses keywords. A decision is also found by the words of its options and of its example situations, and
everyday words also find what the graph calls it (everyday-words.yaml). Topics are also found by the common questions that
they answer (common-questions.yaml). With the optional model of
embeddings.py it also finds objects that say the same in other words. Why that is optional: see the
decision "Search by Keyword Before Adding Embeddings" (DA-ADR-0011).
"""
from __future__ import annotations

import collections
import functools
import math
import re
import unicodedata

import dakb
import embeddings
from advisor import advisable, linked_logic
from catalogue import common_questions
from decision_engine import targets

SUFFIXES = ("ations", "ation", "ating", "ities", "ated", "ates", "ings", "ions", "ate", "ing", "ion", "ies", "ity", "ed", "es", "s", "e", "y")
GENERATED = re.compile(r"<!-- BEGIN GENERATED -->.*?<!-- END GENERATED -->", re.S)  # repeats what other fields and objects say
LENGTH_EFFECT = 0.75  # how much a word counts less in a long text; the usual value in BM25
REPEAT_LIMIT = 1.2  # how soon it stops counting that a word is repeated in a text; the usual value in BM25
EVERYDAY = 0.5  # how much a word counts that was found through everyday-words.yaml
BORROWED = 0.7  # how much the words of its options and situations count for a decision when nobody asked for a decision: more leaves less room for other topics
REPEATS = ("decision-tree", "scoring-model")  # repeat the words of their decision and options: shown only when asked for
MOST_DECISIONS = 2  # how many decisions may stand among the first results when nobody asked for a decision
FIRST = 5  # how many results count as the first ones
LEAST_SIMILAR = 0.2  # below this, an object is about something else: questions about bread or football stay under it
RANK_OFFSET = 60  # how little the exact place in a ranking counts when two are combined; the usual value
BEST_OF_EACH = 60  # how many objects of each ranking take part
FIELD_WEIGHTS = {"title": 10, "aliases": 8, "summary": 3, "asked": 4, "logic": 3, "situations": 1.5, "body": 1}
STOPWORDS = set("a an and are as at be between by can could do does for from has have how i if in is it its me my need of on or our "
                "should tell than that the their there this to us use vs was we what when where which who why will with would you your".split())


def words(text: str) -> list[str]:
    plain = "".join(c for c in unicodedata.normalize("NFD", text.lower()) if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", plain)


def stem(word: str) -> str:
    """'models' and 'modeling' become 'model', 'integrate' and 'integration' become 'integr', 'historical' and 'history' become 'histor'."""
    if word.endswith("ical") and len(word) >= 9:
        return word[:-4]
    return next((word[:-len(s)] for s in SUFFIXES if word.endswith(s) and len(word) - len(s) >= 3), word)


def logic_text(g, d) -> str:
    """What a decision is about in other words: the names of its trees, and the options that they and its rules name."""
    logic = linked_logic(g, d)
    trees = [t.meta["decision_logic"] for t in logic["decision-tree"]]
    names = [n for t in trees for out in t["outcomes"].values() for n in targets(out.get("recommends"))]
    names += [n for r in logic["recommendation-rule"] for n in targets(r.meta["rule"]["recommend"])]
    options = [o for n in dict.fromkeys(names) for o in g.by_stem.get(n.lower(), [])[:1]]
    return " ".join([t.stem for t in logic["decision-tree"]] + [f"{o.stem} {' '.join(o.meta.get('aliases') or [])} {o.meta.get('summary') or ''}" for o in options])


@functools.lru_cache(maxsize=1)
def everyday() -> dict[str, list[str]]:
    """The stem of an everyday word, and the stems of what the graph calls it."""
    found = {}
    for word, terms in dakb.load_yaml(dakb.SYSTEM / "validation" / "everyday-words.yaml")["words"].items():
        found.setdefault(stem(word), []).extend(s for s in map(stem, terms) if s != stem(word))
    return found


@functools.lru_cache(maxsize=1)
def graph():
    """The configuration, the graph and the word stems of every object; read once."""
    cfg, g = dakb.build_graph()
    index, decisions, situations = [], {d.meta["id"] for d in advisable(g)}, collections.defaultdict(list)
    for s in dakb.load_yaml(dakb.SYSTEM / "validation" / "decision-scenarios.yaml")["scenarios"]:
        situations[s["decision"]].append(s["situation"])
    asked = collections.defaultdict(list)
    for q in (q for group in common_questions()["groups"] for q in group["questions"]):
        asked[q["answer"]] += [q["question"], *q.get("also", [])]
    for d in g.docs:
        if d.is_object:
            m = d.meta
            text = {"title": d.stem, "aliases": " ".join(m.get("aliases") or []),
                    "summary": f"{m.get('summary') or ''} {m.get('definition') or ''}", "body": GENERATED.sub("", d.body),
                    "logic": logic_text(g, d) if m["id"] in decisions else "", "situations": " ".join(situations[m["id"]]),
                    "asked": " ".join(asked[d.stem])}
            index.append((d, {field: collections.Counter(stem(w) for w in words(t)) for field, t in text.items()}))
    return cfg, g, index


@functools.lru_cache(maxsize=2)
def weights(borrowed: float = 1) -> dict[str, dict[int, float]]:
    """Per word stem, the objects that have it and how much it says about each: in a title more than in a text, in a short
    text more than in a long one, and more when few objects have the word. `borrowed` is for the words of a decision that
    come from its options and example situations."""
    index, found = graph()[2], collections.defaultdict(dict)
    for field, weight in FIELD_WEIGHTS.items():
        weight *= borrowed if field in ("logic", "situations") else 1
        lengths = [fields[field].total() for _, fields in index]
        usual = sum(lengths) / max(1, sum(1 for n in lengths if n))
        for i, (_, fields) in enumerate(index):
            limit = REPEAT_LIMIT * (1 - LENGTH_EFFECT + LENGTH_EFFECT * lengths[i] / usual)
            for s, times in fields[field].items():
                found[s][i] = max(found[s].get(i, 0), weight * times * (REPEAT_LIMIT + 1) / (times + limit))
    return {s: {i: w * math.log(1 + len(index) / len(hits)) for i, w in hits.items()} for s, hits in found.items()}


def combined(first: list[int], *rankings: list[int]) -> list[int]:
    """What stands high in several rankings goes before what stands high in one (reciprocal rank fusion)."""
    total = {}
    for ranking in rankings:
        for place, i in enumerate(ranking[:BEST_OF_EACH]):
            total[i] = total.get(i, 0) + 1 / (RANK_OFFSET + place)
    rest = [i for ranking in rankings for i in ranking[BEST_OF_EACH:]]
    return list(dict.fromkeys([*first, *sorted(total, key=lambda i: -total[i]), *rest]))


def roomy(shown: list[int], index: list, points: dict) -> list[int]:
    """Not more than MOST_DECISIONS decisions among the first FIRST results, so that other topics are seen too."""
    late = [i for i in shown if index[i][0].otype == "decision" and points[i] != math.inf][MOST_DECISIONS:]
    rest = [i for i in shown if i not in set(late)]
    return [*rest[:FIRST], *sorted([*rest[FIRST:], *late], key=shown.index)]


def search(query: str, type: str | None = None, by_meaning: bool = False) -> tuple[list, list[str]]:
    """Objects by relevance, and the words that occur nowhere in the graph. Rare words count for more.

    `by_meaning` combines this with the ranking of the model; it needs embeddings.ready().
    """
    _, _, index = graph()
    per_word = weights(1 if type == "decision" else BORROWED)
    plain = list(dict.fromkeys(words(query)))
    asked = [w for w in plain if w not in STOPWORDS] or plain
    points, matched, unknown = {}, {}, []
    for w in asked:
        hits = {}
        for hit, counts in [(per_word.get(stem(w), {}), 1)] + [(per_word.get(s, {}), EVERYDAY) for s in everyday().get(stem(w), [])]:
            for i, value in hit.items():
                hits[i] = max(hits.get(i, (0, 0)), (value * counts, counts))
        if not hits:
            unknown.append(w)
        for i, (value, counts) in hits.items():
            points[i] = points.get(i, 0) + value
            matched[i] = matched.get(i, 0) + counts
    for i in points:  # an object that has more of the words goes before one that has a single word in its title
        points[i] *= matched[i] / len(asked)
    for i, (d, fields) in enumerate(index):
        if query.strip().lower() in (d.meta["id"].lower(), d.stem.lower()):
            points[i] = math.inf
        elif i in points and fields["title"].keys() <= {stem(w) for w in asked}:  # the whole title was asked for
            points[i] *= 1.5
    ranked = sorted(points, key=lambda i: (-points[i], index[i][0].stem))
    def wanted(i) -> bool:
        return type == index[i][0].otype or (type is None and (index[i][0].otype not in REPEATS or points.get(i) == math.inf))

    shown = roomy([i for i in ranked if wanted(i)], index, points) if type is None else [i for i in ranked if wanted(i)]
    if by_meaning:
        close = embeddings.similarities(query)
        similar = [i for i in sorted(range(len(index)), key=lambda i: -close[i]) if close[i] >= LEAST_SIMILAR and wanted(i)]
        shown = combined([i for i in shown if points[i] == math.inf], shown, similar)
    return [index[i][0] for i in shown], unknown
