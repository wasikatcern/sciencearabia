#!/usr/bin/env python3
"""Fetch Arab-region science news for the Science Arabia Newsroom section.

No paid services, no API keys: pulls public RSS feeds and scrapes a few
university news pages with the Python standard library only, so it can run
for free on a GitHub Actions schedule with zero setup. Writes
_data/science_news.json, which index.md renders via Liquid
(site.data.science_news).

Two groups of sources, kept separate in the output:

1. Saudi university research news (the primary feed for this site).
   Scraped straight from each university's own news pages, using each
   site's *Research* category filter -- so "is this actually research
   news?" is answered by the university's own editorial categorisation,
   not by keyword guessing or an LLM. Only items published within
   UNIVERSITY_WINDOW_DAYS are kept.
     - KAUST   (research category)
     - KFUPM   (research category)
   Each university needs its own small parser, because none of them
   publish RSS and no two use the same markup. Adding a university means
   adding one entry to UNIVERSITY_SOURCES with a parser function.

2. Regional media, general feeds filtered by science/technology keywords:
     - Arab News, main feed
     - Al Jazeera, main feed

Design notes:
  - Each source is fetched independently and failures are caught per-source,
    so one dead feed does not take down the whole run (sources do go dark --
    see the git history of this file for examples already hit once).
  - Arab News does not currently expose a live, dedicated Science &
    Technology RSS feed: its taxonomy-term feed 302-redirects to
    backup.arabnews.com, a legacy mirror that turned out to be frozen
    (items dated 2022-2024, not updating) and to serve its feed with a
    truncated closing tag. So this uses Arab News' live main feed
    (rss.xml, all sections) instead, with the same keyword filter as the
    other general feed, rather than the stale section-specific one.
  - No LLM/AI summarization step is included. Adding one (e.g. to translate
    Arabic-language sources, or write tighter one-line summaries) is a
    reasonable next step, but needs a provider decision and an API key
    stored as a repo secret -- deliberately left out of this first version.
  - University scraping depends on each site's current HTML, so a redesign
    on their end breaks that one parser. Failures are per-source and the
    run continues, so a broken parser means that university silently drops
    out rather than the whole Newsroom going empty. Check the run log if a
    university stops appearing.
"""

import json
import os
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser

# A plain browser UA, not a self-identifying bot string: at least one source
# (Arab News' backup.arabnews.com, which serves its RSS feeds) 403s Python's
# urllib even with a browser User-Agent set -- almost certainly TLS
# fingerprinting (curl passed with the identical header set) rather than
# anything header-based, so feeds are fetched by shelling out to curl
# (preinstalled on GitHub's ubuntu-latest runners -- no extra dependency)
# instead of urllib.
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
TIMEOUT = 20
MAX_ITEMS_TOTAL = 12
MAX_ITEMS_PER_SOURCE = 8
SUMMARY_MAX_CHARS = 220

# How far back university research news stays on the page. The run happens
# several times a day, so this is the display window, not a polling gap:
# an item published today keeps showing for a week, then drops off.
UNIVERSITY_WINDOW_DAYS = 7
MAX_UNIVERSITY_ITEMS_PER_SOURCE = 6
MAX_UNIVERSITY_ITEMS_TOTAL = 12

SCIENCE_KEYWORDS = [
    "scien", "research", "researcher", "university", "universit", "study finds",
    "physic", "space", "nasa", "satellite", "astronom", "telescope",
    "artificial intelligence", " ai ", "machine learning", "technology",
    "climate", "renewable", "solar", "environment", "biodiversity",
    "coral", "marine", "red sea", "ocean", "health", "medical", "medicine",
    "vaccine", "genome", "biotech", "archaeolog", "discover", "innovation",
    "robot", "quantum",
]

# Category names (from each item's <category> tag, if present) that count
# as science/tech on their own, no keyword match needed.
SCIENCE_CATEGORIES = {"science", "technology", "science & technology", "sci-tech", "sci/tech"}

SOURCES = [
    {
        "name": "Arab News",
        "feed_url": "https://www.arabnews.com/rss.xml",
        "mode": "keyword",
    },
    {
        "name": "Al Jazeera",
        "feed_url": "https://www.aljazeera.com/xml/rss/all.xml",
        "mode": "keyword",
    },
]

# Saudi university research news. Each entry points at that university's own
# *Research*-category news listing, so the filtering is theirs, not ours.
# `parser` is filled in below, once the parser functions are defined.
UNIVERSITY_SOURCES = [
    {
        "name": "KAUST",
        "url": "https://www.kaust.edu.sa/en/news?categories=research",
        "parser": "parse_kaust",
    },
    {
        "name": "KFUPM",
        "url": "https://news.kfupm.edu.sa/news?category=Research",
        "parser": "parse_kfupm",
    },
]


class _TextStripper(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)

    def text(self):
        return "".join(self.parts)


def strip_html(raw):
    if not raw:
        return ""
    s = _TextStripper()
    try:
        s.feed(raw)
        return re.sub(r"\s+", " ", s.text()).strip()
    except Exception:
        return re.sub(r"<[^>]+>", " ", raw)


def truncate(text, n):
    text = text.strip()
    if len(text) <= n:
        return text
    cut = text[:n].rsplit(" ", 1)[0]
    return cut.rstrip(",.;:- ") + "…"


def fetch(url, attempts=2):
    """Fetch a URL with curl, retrying once on failure.

    One retry because these are scheduled unattended runs and a single
    blip shouldn't blank out a source until the next run hours later.
    """
    last_exc = None
    for attempt in range(1, attempts + 1):
        try:
            result = subprocess.run(
                ["curl", "-sS", "-L", "--max-time", str(TIMEOUT), "-A", USER_AGENT, url],
                capture_output=True, check=True,
            )
            return result.stdout
        except subprocess.CalledProcessError as exc:
            last_exc = exc
            if attempt < attempts:
                time.sleep(3)
    raise last_exc


def looks_like_html_page(raw):
    """True if a response is an HTML document rather than the XML feed we asked for.

    Worth detecting separately: when a publisher blocks or rate-limits the
    runner (these news sites do block datacenter IPs -- see Design notes),
    the body comes back as an HTML error/challenge page, and feeding that to
    the XML parser produces a baffling 'invalid token' error that looks like
    a code bug rather than a blocked request.
    """
    head = raw[:600].lstrip().lower()
    return head.startswith(b"<!doctype html") or head.startswith(b"<html")


def repair_truncated_xml(xml_bytes):
    """Best-effort repair for feeds observed to be served cut off mid-closing-tag
    (seen consistently, byte-for-byte reproducible, on Arab News' backup-domain
    feed -- a bug on their end, not a transient network truncation). Only
    touches the tail, and only in these specific, narrowly-matched cases, so
    a feed that's malformed in some other way still fails parsing and gets
    skipped rather than silently mangled."""
    text = xml_bytes.decode("utf-8", errors="replace").rstrip()
    if text.endswith("</rss>"):
        return text.encode("utf-8")
    if re.search(r"</rss\s*$", text):
        text += ">"
    elif text.endswith("</channel>"):
        text += "</rss>"
    return text.encode("utf-8")


def parse_feed(xml_bytes):
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError:
        root = ET.fromstring(repair_truncated_xml(xml_bytes))
    items = []
    for item in root.findall(".//item"):
        title = strip_html(item.findtext("title") or "")
        link = (item.findtext("link") or "").strip()
        desc = strip_html(item.findtext("description") or "")
        category = strip_html(item.findtext("category") or "")
        pub_raw = item.findtext("pubDate") or ""
        try:
            pub_dt = parsedate_to_datetime(pub_raw)
            if pub_dt.tzinfo is None:
                pub_dt = pub_dt.replace(tzinfo=timezone.utc)
        except Exception:
            pub_dt = None
        if not title or not link:
            continue
        items.append({"title": title, "link": link, "summary": desc, "category": category, "pub_dt": pub_dt})
    return items


def is_science_relevant(item):
    if item.get("category", "").strip().lower() in SCIENCE_CATEGORIES:
        return True
    hay = (item["title"] + " " + item["summary"] + " " + item.get("category", "")).lower()
    return any(kw in hay for kw in SCIENCE_KEYWORDS)


# ---------------------------------------------------------------------------
# University news parsers
#
# One per university, because none of them offer RSS and no two share markup.
# Each takes the page HTML and returns a list of
# {title, link, summary, pub_dt} dicts; date parsing failures yield pub_dt
# None, and those items get dropped by the freshness filter rather than
# silently shown with no date.
# ---------------------------------------------------------------------------

def _absolute(base, href):
    if href.startswith("http://") or href.startswith("https://"):
        return href
    return base.rstrip("/") + "/" + href.lstrip("/")


def parse_kaust(html):
    """KAUST: <article class="pp-search__item"> blocks, date like '10 December, 2026'."""
    items = []
    for block in re.findall(r'<article class="pp-search__item".*?</article>', html, re.S):
        link_m = re.search(r'<a[^>]+href="([^"]+)"', block)
        title_m = re.search(r'<h3 class="pp-search__item_title">(.*?)</h3>', block, re.S)
        date_m = re.search(r'<time class="pp-search__item_date">([^<]+)</time>', block)
        summary_m = re.search(r'<div class="pp-search__item_copy">(.*?)</div>', block, re.S)
        if not (link_m and title_m):
            continue
        pub_dt = None
        if date_m:
            try:
                pub_dt = datetime.strptime(date_m.group(1).strip(), "%d %B, %Y").replace(tzinfo=timezone.utc)
            except ValueError:
                pub_dt = None
        items.append({
            "title": strip_html(title_m.group(1)),
            "link": _absolute("https://www.kaust.edu.sa", link_m.group(1)),
            "summary": strip_html(summary_m.group(1)) if summary_m else "",
            "pub_dt": pub_dt,
        })
    return items


def parse_kfupm(html):
    """KFUPM: <div class="card news-card"> blocks, date like 'Dec 06, 2026'."""
    items = []
    for block in re.findall(r'<div class="card news-card.*?(?=<div class="card news-card|<footer|\Z)', html, re.S):
        title_m = re.search(r'<h3 class="card-title"><a href="([^"]+)"[^>]*>(.*?)</a>', block, re.S)
        date_m = re.search(r'<small class="text-muted">([^<]+)</small>', block)
        summary_m = re.search(r'<p class="card-text">(.*?)</p>', block, re.S)
        if not title_m:
            continue
        pub_dt = None
        if date_m:
            try:
                pub_dt = datetime.strptime(date_m.group(1).strip(), "%b %d, %Y").replace(tzinfo=timezone.utc)
            except ValueError:
                pub_dt = None
        items.append({
            "title": strip_html(title_m.group(2)),
            "link": _absolute("https://news.kfupm.edu.sa", title_m.group(1)),
            "summary": strip_html(summary_m.group(1)) if summary_m else "",
            "pub_dt": pub_dt,
        })
    return items


PARSERS = {"parse_kaust": parse_kaust, "parse_kfupm": parse_kfupm}


def collect_universities():
    """Research news from Saudi university sites, published within the window.

    The cutoff is midnight of (today - window), not "this time of day, N days
    ago": these pages give a date with no clock time, so every item parses as
    00:00. Comparing those against a mid-afternoon cutoff would quietly clip
    the window short and always drop an item published exactly N days ago.
    """
    today = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    cutoff = today - timedelta(days=UNIVERSITY_WINDOW_DAYS)
    collected = []
    for src in UNIVERSITY_SOURCES:
        try:
            raw = fetch(src["url"])
            parser = PARSERS[src["parser"]]
            items = parser(raw.decode("utf-8", errors="replace"))
        except Exception as exc:
            print(f"[warn] {src['name']}: could not fetch/parse news page ({exc})", file=sys.stderr)
            continue
        if not items:
            print(f"[warn] {src['name']}: parser found no items -- markup may have changed "
                  f"({src['url']})", file=sys.stderr)
            continue
        fresh = [it for it in items if it["pub_dt"] and it["pub_dt"] >= cutoff]
        fresh = fresh[:MAX_UNIVERSITY_ITEMS_PER_SOURCE]
        for it in fresh:
            collected.append({
                "title": it["title"],
                "link": it["link"],
                "summary": truncate(it["summary"], SUMMARY_MAX_CHARS),
                "source": src["name"],
                "pub_dt": it["pub_dt"],
            })
        print(f"[info] {src['name']}: {len(items)} research item(s) on page, "
              f"{len(fresh)} within {UNIVERSITY_WINDOW_DAYS} days")
    return collected


def collect():
    collected = []
    for src in SOURCES:
        try:
            raw = fetch(src["feed_url"])
            if looks_like_html_page(raw):
                print(f"[warn] {src['name']}: got an HTML page instead of a feed -- "
                      f"likely blocked or rate-limited this run ({src['feed_url']})", file=sys.stderr)
                continue
            items = parse_feed(raw)
        except Exception as exc:
            print(f"[warn] {src['name']}: could not fetch/parse feed ({exc})", file=sys.stderr)
            continue
        if src["mode"] == "keyword":
            items = [it for it in items if is_science_relevant(it)]
        items = items[:MAX_ITEMS_PER_SOURCE]
        for it in items:
            collected.append({
                "title": it["title"],
                "link": it["link"],
                "summary": truncate(it["summary"], SUMMARY_MAX_CHARS),
                "source": src["name"],
                "pub_dt": it["pub_dt"],
            })
        print(f"[info] {src['name']}: kept {len(items)} item(s) from {src['feed_url']}")
    return collected


def _dedupe_sort_trim(collected, cap):
    seen_links = set()
    deduped = []
    for it in collected:
        if it["link"] in seen_links:
            continue
        seen_links.add(it["link"])
        deduped.append(it)
    deduped.sort(key=lambda it: it["pub_dt"] or datetime.min.replace(tzinfo=timezone.utc), reverse=True)
    return deduped[:cap]


def _serialize(items):
    return [{
        "title": it["title"],
        "link": it["link"],
        "summary": it["summary"],
        "source": it["source"],
        "pub_date": it["pub_dt"].strftime("%Y-%m-%d") if it["pub_dt"] else None,
    } for it in items]


def main():
    university_items = _dedupe_sort_trim(collect_universities(), MAX_UNIVERSITY_ITEMS_TOTAL)
    media_items = _dedupe_sort_trim(collect(), MAX_ITEMS_TOTAL)

    # A story can legitimately appear in both groups (a university press
    # release picked up by Arab News). The university copy wins, since it is
    # the primary source; drop the duplicate from the media list.
    university_links = {it["link"] for it in university_items}
    media_items = [it for it in media_items if it["link"] not in university_links]

    out = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "university_window_days": UNIVERSITY_WINDOW_DAYS,
        "university_items": _serialize(university_items),
        "items": _serialize(media_items),
    }

    out_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_data", "science_news.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"[info] wrote {len(out['university_items'])} university item(s) and "
          f"{len(out['items'])} media item(s) to {out_path}")


if __name__ == "__main__":
    main()
