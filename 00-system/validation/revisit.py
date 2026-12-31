"""Look again: what changed outside or inside the graph since a topic was last checked?

    dakb.py revisit                      # needs the internet and the Git history, under a minute
    dakb.py revisit --markdown FILE      # also write the report for the weekly issue (weekly-check.yml)
    dakb.py revisit --since 2026-12-01   # neighbours that changed after this day; default: after the first review

Two questions, each about the day of the last check in `evidence`:

- Editions: did the publisher bring out a newer edition of a source, replace it or withdraw it? Only publishers that
  answer this to a program are asked: W3C, the RFC Editor, arXiv and Crossref (articles with a DOI). A new edition of a
  law, an ISO standard, a guideline or a product page is not noticed.
- Neighbours: did the content change (MAJOR or MINOR) of another topic that this one rests on?

A finding is a reason to look, not a mistake. It goes away when somebody looked and wrote that in `evidence`, with the
date. This changes nothing in the graph.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import subprocess
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import dakb

# The first review of all topics ended on this day. The reviewer accepted every change until then.
FIRST_REVIEW_ENDED = dt.date(2026, 12, 31)
# A topic rests on the target of these relationships, whichever side they are written on. Not on what it is part of or
# only related to, and not on the role that decides about it.
RESTS_ON = ("realizes", "implements", "specializes", "depends-on", "requires", "constrained-by", "governed-by", "supported-by", "decided-by", "recommends", "assesses", "derived-from")
W3C = re.compile(r"https?://www\.w3\.org/TR/([a-z][\w.-]*)/?(?=$|[\s,;)#>])", re.I)  # an address with a year in it names one edition on purpose
RFC = re.compile(r"rfc-editor\.org/(?:rfc|info)/rfc(\d+)", re.I)
ARXIV = re.compile(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", re.I)
DOI = re.compile(r"doi\.org/(10\.\d{4,9}/[^\s\"'<>,;]+)", re.I)
NEWS = {"correction": "was corrected", "corrigendum": "was corrected", "erratum": "was corrected", "retraction": "was withdrawn", "withdrawal": "was withdrawn",
        "removal": "was withdrawn", "expression_of_concern": "got a warning from the publisher", "new_version": "has a new version", "new_edition": "has a new edition"}
WITHDRAWN = NEWS["retraction"]


def doi(text: str) -> str:
    """Without the punctuation of the sentence, and with only the brackets that belong to it."""
    text = text.rstrip(".:")
    while text.endswith(")") and text.count(")") > text.count("("):
        text = text[:-1].rstrip(".:")
    return text


def cited(g) -> dict[tuple[str, str], list]:
    """Every source that a publisher can be asked about, with the topics that use it."""
    found = defaultdict(list)
    for d in g.docs:
        if d.is_object:
            text = "\n".join(map(str, d.meta.get("sources") or []))
            for kind, pattern in (("w3c", W3C), ("rfc", RFC), ("arxiv", ARXIV), ("doi", DOI)):
                for key in sorted({doi(x) if kind == "doi" else x.lower() for x in pattern.findall(text)}):
                    found[kind, key].append(d)
    return dict(sorted(found.items()))


def day(text) -> dt.date | None:
    m = re.match(r"(\d{4})-(\d\d)-(\d\d)", str(text))
    return dt.date(*map(int, m.groups())) if m else None


def get(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; edition-check/1.0)", "Accept": "application/json, application/atom+xml;q=0.9"})
    with urllib.request.urlopen(request, timeout=20) as answer:
        return answer.read()


# Each function gives the news about a source as (date, what happened). A publisher writes nothing into the report but dates and numbers.
def ask_w3c(name: str, get=get) -> list:
    return [(day(json.loads(get(f"https://api.w3.org/specifications/{name}/versions/latest"))["date"]), "has a newer edition")]


def ask_rfc(number: str, get=get) -> list:
    new = [m[0] for x in json.loads(get(f"https://www.rfc-editor.org/rfc/rfc{number}.json")).get("obsoleted_by") or [] if (m := re.fullmatch(r"RFC\d+", x.strip()))]
    return [(None, "was replaced by " + " and ".join(new))] if new else []


def ask_doi(name: str, get=get) -> list:
    work = json.loads(get(f"https://api.crossref.org/works/{urllib.request.quote(name, safe='')}"))["message"]
    return [(day(x["updated"]["date-time"]), NEWS[x["type"]]) for x in work.get("updated-by") or [] if x.get("type") in NEWS]


def ask_arxiv(numbers: list[str], get=get) -> dict[str, list]:
    """All articles in one question, as arXiv asks."""
    atom = "{http://www.w3.org/2005/Atom}"
    root, out = ET.fromstring(get(f"https://export.arxiv.org/api/query?id_list={','.join(numbers)}&max_results={len(numbers)}")), {}
    for entry in root.iter(f"{atom}entry"):
        if (m := ARXIV.search(entry.findtext(f"{atom}id") or "")) and (when := day(entry.findtext(f"{atom}updated"))):
            out[m[1]] = [(when, "has a new version")]
    return out


def ask(keys, get=get, pause: float = 1.0) -> tuple[dict, list]:
    """The news per source, and the sources that nobody could answer for. Publishers at the same time, one question at a time each."""
    def one_publisher(kind: str) -> tuple[dict, list]:
        names, news, silent = [k for t, k in keys if t == kind], {}, []
        if kind == "arxiv":
            jobs = [(names, lambda: ask_arxiv(names, get))] if names else []
        else:
            jobs = [([n], lambda n=n: {n: {"w3c": ask_w3c, "rfc": ask_rfc, "doi": ask_doi}[kind](n, get)}) for n in names]
        for i, (asked, job) in enumerate(jobs):
            got = {}
            for attempt in range(2):
                if i or attempt:
                    time.sleep(pause * (1 + 2 * attempt))
                try:
                    got = job()
                    break
                except (OSError, ValueError, KeyError, TypeError, AttributeError, ET.ParseError):  # no answer, or not the answer that we know
                    continue
            news |= {(kind, n): got[n] for n in asked if n in got}
            silent += [(kind, n) for n in asked if n not in got]
        return news, silent
    with ThreadPoolExecutor(4) as pool:
        parts = list(pool.map(one_publisher, ("w3c", "rfc", "arxiv", "doi")))
    return {k: v for news, _ in parts for k, v in news.items()}, [x for _, silent in parts for x in silent]


def last_check(d, *types: str) -> dt.date:
    """The last day on which somebody checked this topic, or the day it was made."""
    days = [dakb.as_date(e.get("date")) for e in d.meta.get("evidence") or [] if isinstance(e, dict) and (not types or e.get("type") in types)]
    return max((x for x in days if x), default=dakb.as_date(d.meta.get("created")) or dt.date.min)


def newer_editions(where: dict, news: dict) -> list[dict]:
    """News after the last check of the sources. That an article was withdrawn or a standard replaced counts whenever it happened."""
    names = {"w3c": "https://www.w3.org/TR/{}/", "rfc": "https://www.rfc-editor.org/rfc/rfc{}", "arxiv": "https://arxiv.org/abs/{}", "doi": "https://doi.org/{}"}
    out = []
    for (kind, key), docs in where.items():
        for when, what in news.get((kind, key), []):
            old = [d for d in docs if when is None or what == WITHDRAWN or when > last_check(d, "source-check")]
            if old:
                out.append({"source": names[kind].format(key), "what": what, "date": when and when.isoformat(), "objects": [{"id": d.meta["id"], "title": d.stem} for d in old]})
    return out


def content_changes(log: str) -> dict[str, tuple[dt.date, str, str]]:
    """From the Git history, the oldest first: the last day on which MAJOR.MINOR of each file changed, with the versions before and after."""
    now, changed, file, when = {}, {}, "", None
    for line in log.split("\n"):
        if line.startswith("@@@"):
            when = day(line[3:])
        elif line.startswith("+++ b/"):
            file = line[6:].rstrip("\t")  # Git ends a name with spaces with a tab
        elif m := re.match(r"\+version: *['\"]?(\d+)\.(\d+)\.\d+", line):
            new = f"{m[1]}.{m[2]}"
            if now.get(file, new) != new:
                changed[file] = (when, now[file], new)
            now[file] = new
    return changed


def history(root: Path = dakb.ROOT) -> str:
    def git(*args):
        return subprocess.run(["git", "-c", "core.quotePath=false", *args], cwd=root, capture_output=True, text=True, encoding="utf-8", check=True).stdout
    if git("rev-parse", "--is-shallow-repository").strip() == "true":
        raise SystemExit("this copy has only part of the Git history; get all of it with: git fetch --unshallow")
    return git("log", "--reverse", "--first-parent", "-m", "--format=@@@%cs", "-p", "-U0", "--no-renames", "--no-ext-diff", "--no-color", "-G^version: ", "--", "*.md")


def rests_on(g, relationships: dict) -> list[tuple]:
    """Every (topic, topic that it rests on). A relationship is stored once, so half of them are written on the other side."""
    by_title, other_side = {d.stem: d for d in g.docs if d.is_object}, {relationships[r]["inverse"]: r for r in RESTS_ON}
    pairs = []
    for d in by_title.values():
        for name in [*RESTS_ON, *other_side]:
            for target in d.meta.get(name) or []:
                if other := by_title.get(str(target).strip("[]").split("|")[0]):
                    pairs.append((d, other) if name in RESTS_ON else (other, d))
    return [(a, b) for a, b in pairs if b.otype != "role"]


def changed_neighbours(g, relationships: dict, changes: dict, since: dt.date) -> list[dict]:
    """Topics whose content changed after `since`, each with the topics that rest on it and were not checked on that day or later."""
    by_title, waiting = {d.stem: d for d in g.docs if d.is_object}, defaultdict(set)
    for d, other in rests_on(g, relationships):
        if other.rel in changes and changes[other.rel][0] > max(since, last_check(d)):
            waiting[other.stem].add(d.stem)
    out = []
    for title in sorted(waiting, key=lambda t: by_title[t].meta["id"]):
        when, before, after = changes[by_title[title].rel]
        out.append({"id": by_title[title].meta["id"], "title": title, "date": when.isoformat(), "from": before, "to": after,
                    "objects": sorted(({"id": by_title[t].meta["id"], "title": t} for t in waiting[title]), key=lambda x: x["id"])})
    return out


def used_by(item: dict) -> str:
    return ", ".join(f"{o['id']} {o['title']}" for o in item["objects"])


def lines(found: dict) -> dict[str, list[str]]:
    return {"editions": [f"{x['source']} {x['what']}{' (' + x['date'] + ')' if x['date'] else ''}. Used by {used_by(x)}" for x in found["editions"]],
            "neighbours": [f"{x['id']} {x['title']} changed on {x['date']}, from version {x['from']} to {x['to']}. Read again: {used_by(x)}" for x in found["neighbours"]]}


def markdown(found: dict) -> str:
    text = lines(found)
    if not any(text.values()):
        return ""
    out = ["A weekly check looked for changes since each topic was last checked. A finding is a reason to look, not a mistake.", ""]
    if text["editions"]:
        out += ["## Sources with news", "", "Read what changed. Does the topic still say what the source says?", "", *(f"- [ ] {x}" for x in text["editions"]), ""]
    if text["neighbours"]:
        out += ["## Topics that rest on something that changed", "", "Read both. Do they still agree?", "", *(f"- [ ] {x}" for x in text["neighbours"]), ""]
    out += ["A finding goes away when the check is written in the `evidence` of the topic, with its date. This list is made again every week, so a tick here is only a note for yourself.", ""]
    if found["silent"]:
        out += [f"{len(found['silent'])} sources could not be judged, because the publisher did not answer.", ""]
    return "\n".join([*out, "Not noticed: new editions of laws, ISO standards, guidelines and product pages.", ""])


def cmd_revisit(args) -> int:
    g = dakb.load_docs()
    where = cited(g)
    neighbours = changed_neighbours(g, dakb.Config().relationships, content_changes(history()), dakb.as_date(args.since) if args.since else FIRST_REVIEW_ENDED)
    news, silent = ask(where)
    if where and not news:
        print("Not one publisher answered. Is there an internet connection?")
        return 1
    found = {"asked": len(where), "editions": newer_editions(where, news), "neighbours": neighbours, "silent": [" ".join(x) for x in silent]}
    if args.markdown:
        Path(args.markdown).write_text(markdown(found), encoding="utf-8")
    if args.json:
        print(json.dumps(found, indent=2, ensure_ascii=False))
        return 0
    text = lines(found)
    print(f"{len(where)} sources asked about, {len(silent)} without an answer, {len(text['editions'])} with news; {len(text['neighbours'])} changed topics that others rest on")
    for key, title in (("editions", "SOURCES WITH NEWS"), ("neighbours", "CHANGED, AND OTHERS REST ON IT")):
        if text[key]:
            print("\n".join(["", title, *(f"  {x}" for x in text[key])]))
    if silent:
        print("\nNO ANSWER: " + ", ".join(found["silent"]))
    return 0
