#!/usr/bin/env python3
"""Fetch Arab-region science news for the Science Arabia Newsroom section.

No paid services, no API keys: pulls public RSS feeds with the Python
standard library only, so it can run for free on a GitHub Actions schedule
with zero setup. Writes _data/science_news.json, which _pages/science-magazine.md
renders via Liquid (site.data.science_news).

Sources (both general, both keyword-filtered -- see Design notes on why a
dedicated Arab News Science & Technology feed was tried and dropped):
  - Arab News, main feed
  - Al Jazeera, main feed
Items are kept only if the title/description/category matches a
science/technology keyword list.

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
"""

import json
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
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


def fetch(url):
    result = subprocess.run(
        ["curl", "-sS", "-L", "--max-time", str(TIMEOUT), "-A", USER_AGENT, url],
        capture_output=True, check=True,
    )
    return result.stdout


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


def collect():
    collected = []
    for src in SOURCES:
        try:
            raw = fetch(src["feed_url"])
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


def main():
    collected = collect()

    seen_links = set()
    deduped = []
    for it in collected:
        if it["link"] in seen_links:
            continue
        seen_links.add(it["link"])
        deduped.append(it)

    deduped.sort(key=lambda it: it["pub_dt"] or datetime.min.replace(tzinfo=timezone.utc), reverse=True)
    deduped = deduped[:MAX_ITEMS_TOTAL]

    out_items = []
    for it in deduped:
        out_items.append({
            "title": it["title"],
            "link": it["link"],
            "summary": it["summary"],
            "source": it["source"],
            "pub_date": it["pub_dt"].strftime("%Y-%m-%d") if it["pub_dt"] else None,
        })

    out = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "items": out_items,
    }

    out_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_data", "science_news.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"[info] wrote {len(out_items)} item(s) to {out_path}")


if __name__ == "__main__":
    main()
