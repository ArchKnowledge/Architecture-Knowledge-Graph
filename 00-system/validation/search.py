"""Keyword search over the knowledge objects, used by the MCP server and measured by `dakb.py questions`."""
from __future__ import annotations

import functools
import math
import re
import unicodedata

import dakb

SUFFIXES = ("ations", "ation", "ating", "ated", "ates", "ate", "ings", "ing", "ions", "ion", "ies", "ed", "es", "s", "e", "y")
FIELD_WEIGHTS = {"title": 10, "aliases": 8, "summary": 3, "body": 1}
STOPWORDS = set("a an and are as at be between by can could do does for from has have how i if in is it its me my need of on or our "
                "should tell than that the their there this to us use vs was we what when where which who why will with would you your".split())


def words(text: str) -> list[str]:
    plain = "".join(c for c in unicodedata.normalize("NFD", text.lower()) if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", plain)


def stem(word: str) -> str:
    """'models' and 'modeling' become 'model', 'integrate' and 'integration' become 'integr'."""
    return next((word[:-len(s)] for s in SUFFIXES if word.endswith(s) and len(word) - len(s) >= 3), word)


@functools.lru_cache(maxsize=1)
def graph():
    """The configuration, the graph and the word stems of every object; read once."""
    cfg, g = dakb.build_graph()
    index = []
    for d in g.docs:
        if d.is_object:
            m = d.meta
            text = {"title": d.stem, "aliases": " ".join(m.get("aliases") or []),
                    "summary": f"{m.get('summary') or ''} {m.get('definition') or ''}", "body": d.body}
            index.append((d, {field: {stem(w) for w in words(t)} for field, t in text.items()}))
    return cfg, g, index


def search(query: str, type: str | None = None) -> tuple[list, list[str]]:
    """Objects by relevance, and the words that occur nowhere in the graph. Rare words count for more."""
    _, _, index = graph()
    asked = list(dict.fromkeys(words(query)))
    asked = [w for w in asked if w not in STOPWORDS] or asked
    points, unknown = {}, []
    for w in asked:
        hits = {}
        for i, (_, fields) in enumerate(index):
            best = max((FIELD_WEIGHTS[f] for f, found in fields.items() if stem(w) in found), default=0)
            if best:
                hits[i] = best
        if not hits:
            unknown.append(w)
        for i, best in hits.items():
            points[i] = points.get(i, 0) + best * math.log(1 + len(index) / len(hits))
    for i, (d, fields) in enumerate(index):
        if query.strip().lower() in (d.meta["id"].lower(), d.stem.lower()):
            points[i] = math.inf
        elif i in points and fields["title"] <= {stem(w) for w in asked}:  # the whole title was asked for
            points[i] *= 1.5
    ranked = sorted(points, key=lambda i: (-points[i], index[i][0].stem))
    return [index[i][0] for i in ranked if type in (None, index[i][0].otype)], unknown
