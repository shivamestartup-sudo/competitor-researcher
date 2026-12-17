"""
Competitor Researcher - comparison engine.
Adapted from the supplied Competitor Page Comparison code.
The comparison rules and report logic are retained; the desktop UI is separated.
"""
import re
import json
from collections import Counter
from urllib.parse import unquote, urljoin, urlparse

import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}

def clean(value):
    """Normalize extracted page text without changing its meaning."""
    return re.sub(r"\s+", " ", str(value or "")).strip()

STOP = set("""a an and are as at be but by for from has have how i if in into is it its of on or our that the their
them then there these they this to was we were what when where which who will with you your can do does not no so than
too very more most also just about over under up out all any each other such per via get""".split())

# Status colors used by the comparison summary.
COL = {
    "FAIL": ("#dc2626", "#fee2e2"),
    "WARN": ("#d97706", "#ffedd5"),
    "PASS": ("#16a34a", "#dcfce7"),
}

GENERIC = {"conclusion", "related", "comments", "share", "menu", "contents", "navigation", "subscribe",
           "newsletter", "search", "categories", "tags", "follow", "reply", "recent", "popular", "posts"}


def short_site(url):
    host = urlparse(url).netloc or url
    return host[4:] if host.startswith("www.") else host


def tokens(text):
    return [w for w in re.findall(r"[a-z0-9][a-z0-9'-]+", text.lower()) if len(w) > 2 and w not in STOP]
