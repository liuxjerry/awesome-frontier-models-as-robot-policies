#!/usr/bin/env python3
"""Find new arXiv papers that might belong in the list. Never edits entries.json.

  python3 scripts/arxiv_watch.py --days 7 > candidates.md

Prints a Markdown checklist of candidates not already in data/entries.json,
for a human to triage (the daily GitHub Action posts it to an issue).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
REPO_TZ = ZoneInfo("Asia/Tokyo")  # every date in data/*.json is a Tokyo date


def today() -> dt.date:
    """Today's date in the repo's time zone, whatever the machine's clock zone is."""
    return dt.datetime.now(REPO_TZ).date()

UA = "awesome-list-arxiv-watch/1.0"
NS = {"a": "http://www.w3.org/2005/Atom"}

# Each query is an arXiv API search_query. Keep them narrow; precision beats recall here.
QUERIES = [
    'abs:"agent as policy" AND cat:cs.RO',
    'abs:"robot-use agent" OR abs:"robot-use agents"',
    'abs:"LLM as policy" AND cat:cs.RO',
    'abs:"agentic manipulation"',
    'abs:"code as policies" AND abs:"coding agent"',
    'abs:"frontier model" AND abs:manipulation AND cat:cs.RO',
    'abs:"frontier models" AND abs:robot AND abs:"zero-shot"',
    'abs:"general-purpose" AND abs:"robot policy" AND abs:"language model" AND cat:cs.RO',
    'abs:"System 1" AND abs:"System 2" AND abs:"vision-language-action"',
    'abs:harness AND abs:robot AND abs:agent AND cat:cs.RO',
]
# Score boost terms: more hits = higher in the list.
BOOST = ["frontier", "agent", "harness", "zero-shot", "system 1", "system 0", "gpt", "claude", "gemini",
         "astra", "opus", "coding agent", "without demonstrations", "no task-specific", "latency"]


def search(q: str, max_results: int = 50):
    url = ("https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": q, "sortBy": "submittedDate", "sortOrder": "descending", "max_results": max_results}))
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    root = ET.fromstring(urllib.request.urlopen(req, timeout=90).read())
    for e in root.findall("a:entry", NS):
        yield {
            "id": re.sub(r"v\d+$", "", e.find("a:id", NS).text.split("/abs/")[-1]),
            "title": " ".join(e.find("a:title", NS).text.split()),
            "date": e.find("a:published", NS).text[:10],
            "abstract": " ".join(e.find("a:summary", NS).text.split()),
        }


# Categories whose daily "new" listing is read directly. The listing page changes the moment arXiv announces;
# the API search index can lag it by hours, so a run shortly after 20:00 US Eastern would otherwise miss that
# evening's batch. QUERIES without a cat: filter can match any of these.
LISTING_CATS = ["cs.RO", "cs.AI", "cs.CL", "cs.LG", "cs.CV", "cs.MA"]

_TERM = re.compile(r'(?:(\w+):("[^"]+"|\S+))|(AND|OR)|(\S+)')
_WORD = re.compile(r"[a-z0-9]+")


def _stem(w: str) -> str:
    if len(w) > 4 and w.endswith("ies"):
        return w[:-3] + "y"
    if len(w) > 3 and w.endswith("s") and not w.endswith("ss"):
        return w[:-1]
    return w


# Like the arXiv search index: stopwords and the possessive "'s" are dropped, so "agent as policy" also
# matches "each agent's policy".
_STOP = set("a an and are as at be but by for if in into is it no not of on or s such that the their then there "
            "these they this to was will with".split())


def _tokens(text: str) -> list[str]:
    return [_stem(w) for w in _WORD.findall(text.lower()) if w not in _STOP]


def _has_phrase(hay: list[str], phrase: str) -> bool:
    needle = _tokens(phrase)
    n = len(needle)
    return n > 0 and any(hay[i:i + n] == needle for i in range(len(hay) - n + 1))


def matches(query: str, paper: dict) -> bool:
    """Evaluate one QUERIES string locally against {title, abstract, cats}, the way the arXiv API would.

    Supports field:term and field:"phrase" for abs / ti / all / cat, joined by AND / OR (AND binds tighter).
    Words are compared case-insensitively with a light plural stem, so "agents" matches "agent".
    Raises ValueError on anything else, so a new query the matcher can't read fails loudly.
    """
    abs_t, ti_t = _tokens(paper.get("abstract", "")), _tokens(paper.get("title", ""))
    cats = {c.lower() for c in paper.get("cats", [])}
    groups, group, expect_term = [], [], True
    for field, value, op, junk in _TERM.findall(query):
        if junk or (op and expect_term) or (field and not expect_term):
            raise ValueError(f"unsupported query syntax: {query!r}")
        if op:
            if op == "OR":
                groups.append(group)
                group = []
            expect_term = True
            continue
        v = value.strip('"')
        f = field.lower()
        if f == "cat":
            hit = v.lower() in cats
        elif f == "abs":
            hit = _has_phrase(abs_t, v)
        elif f == "ti":
            hit = _has_phrase(ti_t, v)
        elif f == "all":
            hit = _has_phrase(ti_t, v) or _has_phrase(abs_t, v)
        else:
            raise ValueError(f"unsupported field {field!r} in {query!r}")
        group.append(hit)
        expect_term = False
    if expect_term:
        raise ValueError(f"query ends with an operator: {query!r}")
    groups.append(group)
    return any(all(g) for g in groups)


class _ListingParser(HTMLParser):
    """Pull id / title / abstract / subjects out of an arxiv.org/list/<cat>/new page."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.heading, self.section, self.papers = "", "", []
        self._cur, self._grab, self._depth = None, None, 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get("class") or ""
        if tag == "h3":
            self._grab, self._buf = "h3", []
        elif tag == "a" and a.get("title") == "Abstract" and a.get("id"):
            self._cur = {"id": a["id"], "title": "", "abstract": "", "subjects": "", "kind": self.section}
            self.papers.append(self._cur)
        elif self._cur is not None and tag == "div" and "list-title" in cls:
            self._grab, self._buf, self._depth = "title", [], 0
        elif self._cur is not None and tag == "div" and "list-subjects" in cls:
            self._grab, self._buf, self._depth = "subjects", [], 0
        elif self._cur is not None and tag == "p" and "mathjax" in cls:
            self._grab, self._buf, self._depth = "abstract", [], 0
        elif self._grab in ("title", "subjects") and tag == "div":
            self._depth += 1

    def handle_endtag(self, tag):
        if self._grab == "h3" and tag == "h3":
            text = " ".join("".join(self._buf).split())
            if text.startswith("Showing new listings for"):
                self.heading = text.replace("Showing new listings for", "").strip()
            elif text.startswith("New submissions"):
                self.section = "new"
            elif text.startswith("Cross submissions") or text.startswith("Cross-lists"):
                self.section = "cross"
            elif text.startswith("Replacement"):
                self.section = "replace"
            self._grab = None
        elif self._grab in ("title", "subjects") and tag == "div":
            if self._depth:
                self._depth -= 1
            else:
                text = " ".join("".join(self._buf).split())
                if self._grab == "title":
                    text = text.removeprefix("Title:").strip()
                self._cur[self._grab] = text.removeprefix("Subjects:").strip()
                self._grab = None
        elif self._grab == "abstract" and tag == "p":
            self._cur["abstract"] = " ".join("".join(self._buf).split())
            self._grab = None

    def handle_data(self, data):
        if self._grab:
            self._buf.append(data)


def listing(cat: str) -> tuple[str, list[dict]]:
    """Today's announced batch for one category: (listing date, papers). Replacements are left out."""
    url = f"https://arxiv.org/list/{cat}/new?show=2000"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    p = _ListingParser()
    p.feed(urllib.request.urlopen(req, timeout=90).read().decode("utf-8", "replace"))
    out = []
    for x in p.papers:
        if x["kind"] not in ("new", "cross"):
            continue
        x["cats"] = re.findall(r"\(([a-z\-]+(?:\.[A-Za-z\-]+)?)\)", x.pop("subjects"))
        x["id"] = re.sub(r"v\d+$", "", x["id"])
        out.append(x)
    return p.heading, out


def api_newest(cat: str) -> str:
    """Id of the most recently submitted paper the API search returns for a category."""
    url = ("https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": f"cat:{cat}", "sortBy": "submittedDate", "sortOrder": "descending", "max_results": 1}))
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    root = ET.fromstring(urllib.request.urlopen(req, timeout=90).read())
    e = root.find("a:entry", NS)
    return re.sub(r"v\d+$", "", e.find("a:id", NS).text.split("/abs/")[-1]) if e is not None else ""


def id_key(aid: str) -> tuple[int, int]:
    a, b = aid.split(".")
    return int(a), int(b)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7)
    args = ap.parse_args()
    known = {e.get("arxiv") for e in json.loads((ROOT / "data/entries.json").read_text(encoding="utf-8"))}
    cutoff = (today() - dt.timedelta(days=args.days)).isoformat()
    found: dict[str, dict] = {}
    for q in QUERIES:
        try:
            for p in search(q):
                if p["date"] >= cutoff and p["id"] not in known:
                    p.setdefault("queries", []).append(q)
                    found.setdefault(p["id"], p)
        except Exception as ex:  # noqa: BLE001
            print(f"<!-- query failed: {q}: {ex} -->")
        time.sleep(3)
    for p in found.values():
        text = (p["title"] + " " + p["abstract"]).lower()
        p["score"] = sum(text.count(b) for b in BOOST)
    ranked = sorted(found.values(), key=lambda p: (-p["score"], p["date"]))
    print(f"### arXiv candidates since {cutoff} ({len(ranked)})\n")
    if not ranked:
        print("_No new candidates._")
    for p in ranked:
        snippet = p["abstract"][:280] + ("…" if len(p["abstract"]) > 280 else "")
        print(f"- [ ] **[{p['title']}](https://arxiv.org/abs/{p['id']})** · {p['date']} · relevance {p['score']}\n"
              f"  <sub>{snippet}</sub>")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
