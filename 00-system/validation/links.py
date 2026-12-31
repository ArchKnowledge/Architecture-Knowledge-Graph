"""Source links: does every web address in the graph still lead somewhere?

    dakb.py links                 # needs the internet, about a minute
    dakb.py links --markdown FILE # also write the report for the weekly issue (weekly-check.yml)

An address is reported when the site answers that the page is gone, when it only leads to the home page, or when the
site cannot be found. A site that refuses scripts or is briefly down proves nothing, so those are only counted.
This changes nothing in the graph: a person looks for the new address or another source (source-policy.md).
"""
from __future__ import annotations

import json
import re
import socket
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit

import dakb

CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)  # an address in code is an example, not a place to visit
ADDRESS = re.compile(r"https?://(?:[^\s\"'<>\]()}]|\([^\s\"'<>\]()}]*\))+")  # with brackets that belong to it, as in some DOIs
GONE = {404: "the page does not exist", 410: "the page was removed"}


def addresses(g, questions=()) -> dict[str, list[dict]]:
    """Every web address in the sources and the text of the objects and in the hard questions, with what uses it."""
    found: dict[str, dict] = {}
    for d in g.docs:
        if d.is_object:
            for place in [*map(str, d.meta.get("sources") or []), CODE.sub(" ", d.body)]:
                for url in ADDRESS.findall(place):
                    found.setdefault(url.rstrip(".,;:"), {})[d.meta["id"]] = d.stem
    for q in questions:
        found.setdefault(q["source"]["url"], {})[q["id"]] = "(hard question)"
    return {u: [{"id": i, "title": t} for i, t in sorted(objects.items())] for u, objects in sorted(found.items())}


def judge(url: str, status: int | None = None, final: str = "", error: str = "") -> tuple[str, str]:
    """ok, broken or unsure, with the reason. `final` is the address after redirects."""
    if status in GONE:
        return "broken", GONE[status]
    if error == "no such site":
        return "broken", "the site cannot be found"
    if status is None or status >= 400:
        return "unsure", error or f"the site answered {status}"
    if len(urlsplit(url).path.strip("/")) > 0 and not urlsplit(final).path.strip("/") and not urlsplit(final).query:
        return "broken", "the address now leads to the home page"
    return "ok", ""


def visit(url: str, timeout: float = 15) -> tuple[str, str]:
    request = urllib.request.Request(url.split("#")[0], headers={"User-Agent": "Mozilla/5.0 (compatible; link-check/1.0)", "Accept": "*/*"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as answer:
            return judge(url, answer.status, answer.url)
    except urllib.error.HTTPError as e:
        return judge(url, e.code)
    except Exception as e:  # any other failure of the network or of the site proves nothing about the page
        reason = getattr(e, "reason", e)
        gone = isinstance(reason, socket.gaierror) and reason.errno == socket.EAI_NONAME
        return judge(url, error="no such site" if gone else type(reason).__name__)


def check(urls, visit=visit, pause: float = 1.0) -> dict[str, tuple[str, str]]:
    """Visit every address: sites at the same time, the pages of one site one by one. What is not ok gets a second try."""
    sites: dict[str, list[str]] = {}
    for u in urls:
        sites.setdefault(urlsplit(u).netloc, []).append(u)

    def one_site(pages: list[str]) -> dict:
        got = {}
        for u in pages:
            if got:
                time.sleep(pause)
            got[u] = visit(u)
        for u in [u for u in pages if got[u][0] != "ok"]:
            time.sleep(pause * 3)
            got[u] = visit(u)
        return got
    with ThreadPoolExecutor(16) as pool:
        return {u: r for part in pool.map(one_site, sites.values()) for u, r in part.items()}


def markdown(broken: list[dict], unsure: int, total: int) -> str:
    lines = [f"A weekly check visited the {total} web addresses in the sources. **{len(broken)} no longer work.**", "",
             "For each one: find the new address, use the archived copy named in `evidence`, or find another source "
             "([source policy](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/blob/main/00-system/governance/source-policy.md)). "
             "Until then the source is no longer verified.", ""]
    for b in broken:
        used = ", ".join(f"{o['id']} {o['title']}" for o in b["objects"])
        lines.append(f"- {b['url']}: {b['reason']}. Used by {used}")
    return "\n".join([*lines, "", f"{unsure} other addresses could not be judged, because the site refuses scripts or did not answer.", ""])


def cmd_links(args) -> int:
    where = addresses(dakb.load_docs(), dakb.load_yaml(dakb.SYSTEM / "validation" / "hard-questions.yaml")["questions"])
    result = check(where)
    if where and not any(state == "ok" for state, _ in result.values()):
        print("Not one address answered. Is there an internet connection?")
        return 1
    rows = {k: [{"url": u, "reason": why, "objects": where[u]} for u, (state, why) in sorted(result.items()) if state == k] for k in ("broken", "unsure")}
    if args.markdown:
        Path(args.markdown).write_text(markdown(rows["broken"], len(rows["unsure"]), len(where)) if rows["broken"] else "", encoding="utf-8")
    if args.json:
        print(json.dumps({"checked": len(where), **rows}, indent=2, ensure_ascii=False))
        return 0
    print(f"{len(where)} addresses, {len(rows['broken'])} broken, {len(rows['unsure'])} not judged")
    for k, title in (("broken", "BROKEN"), ("unsure", "NOT JUDGED: the site refuses scripts or did not answer")):
        if rows[k]:
            print(f"\n{title}")
            for r in rows[k]:
                print(f"  {r['url']}\n      {r['reason']}: {', '.join(o['id'] for o in r['objects'])}")
    return 0
