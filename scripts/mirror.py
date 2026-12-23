#!/usr/bin/env python3
"""Mirror arXiv's daily announcements (titles + abstracts) as Markdown.

Writes mirror/<announcement date>/<category>.md and mirror/INDEX.md, and keeps
the newest KEEP_DAYS announcement days. Standard library only.

arXiv serves empty feeds on weekends and after its holidays. In that case the
script changes nothing, so no holiday calendar has to be maintained.
"""

import re
import shutil
import sys
import time
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

# Order matters: a paper whose primary category is not mirrored is stored in
# the first category of this list that announces it.
CATEGORIES = [
    "astro-ph.GA",
    "astro-ph.CO",
    "astro-ph.HE",
    "astro-ph.IM",
    "astro-ph.SR",
    "physics.flu-dyn",
    "physics.plasm-ph",
    "physics.comp-ph",
    "math.NA",
]
# Also available: "replace", "replace-cross" (revisions of older papers).
ANNOUNCE_TYPES = {"new", "cross"}
KEEP_DAYS = 5
MAX_AUTHORS = 10

ROOT = Path(__file__).resolve().parent.parent / "mirror"
REQUEST_GAP = 5  # seconds; arXiv allows at most one request every three
ATTEMPTS = 3
ARXIV = "{http://arxiv.org/schemas/atom}"
DC = "{http://purl.org/dc/elements/1.1/}"


def fetch(category):
    request = urllib.request.Request(
        f"https://rss.arxiv.org/rss/{category}",
        headers={"User-Agent": "arxiv-rss-mirror/1.0"},
    )
    for attempt in range(1, ATTEMPTS + 1):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return response.read()
        except OSError as error:
            if attempt == ATTEMPTS:
                raise
            print(f"{category}: {error}; retrying", file=sys.stderr)
            time.sleep(30 * attempt)


def clean(text):
    """Collapse to one line and drop control and invisible characters."""
    text = " ".join((text or "").split())
    return "".join(c for c in text if unicodedata.category(c) not in ("Cc", "Cf"))


def format_authors(text):
    # Split on commas that are not inside an "(affiliation, city)".
    authors = re.split(r",\s*(?![^()]*\))", clean(text))
    if len(authors) > MAX_AUTHORS:
        return ", ".join(authors[:MAX_AUTHORS]) + f", et al. ({len(authors)} authors)"
    return ", ".join(authors)


def parse(xml):
    """Return (announcement date, papers) of one feed."""
    channel = ET.fromstring(xml).find("channel")
    if channel is None:
        raise ValueError("not an arXiv RSS feed")
    papers = []
    for item in channel.iter("item"):
        kind = item.findtext(ARXIV + "announce_type")
        if kind not in ANNOUNCE_TYPES:
            continue
        head, marker, abstract = item.findtext("description", "").partition("Abstract:")
        link = clean(item.findtext("link"))
        if not marker or "/abs/" not in link:
            raise ValueError(f"unexpected feed item: {link or head!r}")
        papers.append(
            {
                "id": link.split("/abs/")[1],
                "link": link,
                "kind": kind,
                "title": clean(item.findtext("title")),
                "authors": format_authors(item.findtext(DC + "creator")),
                "categories": [clean(c.text) for c in item.findall("category")],
                "abstract": clean(abstract),
            }
        )
    date = parsedate_to_datetime(channel.findtext("pubDate")).date().isoformat()
    return date, papers


def assign_homes(feeds):
    """Map paper id -> the one category file that holds its full entry."""
    homes = {}
    for category, papers in feeds.items():
        for paper in papers:
            if paper["categories"][:1] == [category]:
                homes[paper["id"]] = category
    for category, papers in feeds.items():
        for paper in papers:
            homes.setdefault(paper["id"], category)
    return homes


def render(date, category, papers, homes):
    full = [p for p in papers if homes[p["id"]] == category]
    elsewhere = [p for p in papers if homes[p["id"]] != category]
    lines = [
        f"# {category}, announced {date}",
        "",
        f"{len(full)} papers in full, {len(elsewhere)} cross-lists stored in other files.",
        "",
    ]
    for p in full:
        lines += [
            f"## {p['title']}",
            "",
            f"{p['link']} | {p['kind']} | {', '.join(p['categories'])}",
            "",
            f"Authors: {p['authors']}",
            "",
            f"Abstract: {p['abstract']}",
            "",
        ]
    if elsewhere:
        lines += ["# Cross-lists stored in other files of this day", ""]
        lines += [f"- {p['id']} in {homes[p['id']]}.md: {p['title']}" for p in elsewhere]
        lines.append("")
    return "\n".join(lines)


def day_folders():
    return sorted(
        (d for d in ROOT.glob("????-??-??") if d.is_dir()),
        key=lambda d: d.name,
        reverse=True,
    )


def summarize(path):
    """Counts of one category file, comparable to arXiv's listing page."""
    text = path.read_text(encoding="utf-8")
    full, elsewhere = map(int, re.findall(r"\d+", text.splitlines()[2]))
    # A paper is "new" only in its primary category, which stores it in full,
    # so everything listed as stored elsewhere is a cross-list.
    new = len(re.findall(r"^https://\S+ \| new \|", text, re.MULTILINE))
    total = full + elsewhere
    return f"{new} new + {total - new} cross-listed = {total} ({full} in full here)"


def write_index():
    lines = [
        "# Mirrored arXiv announcement days",
        "",
        "Newest first. Counts match arXiv's listing pages without replacements. Papers",
        "not in full here are listed by title, with the file that has the abstract.",
        "",
    ]
    for day in day_folders():
        lines += [f"## {day.name}", ""]
        for category in CATEGORIES:
            path = day / f"{category}.md"
            if path.exists():
                link = f"[{category}]({day.name}/{category}.md)"
                lines.append(f"- {link}: {summarize(path)}")
        lines.append("")
    (ROOT / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    feeds, dates = {}, set()
    for i, category in enumerate(CATEGORIES):
        if i:
            time.sleep(REQUEST_GAP)
        date, feeds[category] = parse(fetch(category))
        if feeds[category]:
            dates.add(date)

    if not dates:
        print("All feeds are empty: weekend or arXiv holiday. Nothing to do.")
        return
    if len(dates) > 1:
        sys.exit(f"Feeds are from different days {sorted(dates)}: arXiv is still updating.")

    date = dates.pop()
    folder = ROOT / date
    folder.mkdir(parents=True, exist_ok=True)
    homes = assign_homes(feeds)
    for category, papers in feeds.items():
        (folder / f"{category}.md").write_text(
            render(date, category, papers, homes), encoding="utf-8"
        )
    for old in day_folders()[KEEP_DAYS:]:
        shutil.rmtree(old)
        print(f"Removed {old.name}")
    write_index()
    print(f"Mirrored {len(homes)} papers for {date}")


if __name__ == "__main__":
    main()
