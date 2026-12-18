#!/usr/bin/env python3
"""Refresh only four Google Scholar counts using SerpApi's Author API."""
import argparse
import datetime
import json
import os
import re
import sys
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

AUTHOR = "mMaIn0QAAAAJ"
TARGETS = {
    "acl2023": [
        "Facilitating Fine-grained Detection of Chinese Toxic Language: Hierarchical Taxonomy, Resources, and Benchmarks",
        "Facilitating Fine-grained Detection of Chinese Toxic Language: Hierarchical Taxonomy, Resources, and Benchmark",
    ],
    "neurips2024": ["Towards Comprehensive Detection of Chinese Harmful Memes"],
    "taslp2023": ["Hate Speech Detection via Dual Contrastive Learning"],
    "acl2025-findings": ["Is LLM an Overconfident Judge? Unveiling the Capabilities of LLMs in Detecting Offensive Language with Annotation Disagreement"],
}

def normalize(text):
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKC", str(text)).lower())

def match_results(articles):
    found = {}
    for key, titles in TARGETS.items():
        accepted = {normalize(t) for t in titles}
        matches = {}
        for a in articles:
            if normalize(a.get("title", "")) not in accepted:
                continue
            # Deduplicate repeated API pages, not separate Scholar records.
            cid = a.get("citation_id") or a.get("link")
            if cid:
                matches[cid] = a
        if len(matches) == 1:
            found[key] = next(iter(matches.values()))
        elif len(matches) > 1:
            print(f"Warning: {key}: multiple distinct Scholar records; merge them or refine titles. Previous count retained.", file=sys.stderr)
    return found

def safe_url(candidate):
    parsed = urllib.parse.urlparse(str(candidate or ""))
    return str(candidate) if parsed.scheme == "https" and parsed.netloc == "scholar.google.com" else None

def extract_record(article, now):
    cited = article.get("cited_by") or {}
    value = cited.get("value")
    if isinstance(value, str) and re.fullmatch(r"\d[\d,]*", value):
        value = int(value.replace(",", ""))
    if type(value) is not int or value < 0:
        return None
    link = safe_url(cited.get("link")) or safe_url(article.get("link"))
    if not link:
        cid = article.get("citation_id", "")
        query = {"user": AUTHOR, "view_op": "view_citation", "citation_for_view": cid}
        link = "https://scholar.google.com/citations?" + urllib.parse.urlencode(query)
    return {
        "title": article["title"],
        "count": value,
        "url": link,
        "citation_id": article.get("citation_id"),
        "updated_at": now,
    }

def fetch_articles(api_key):
    articles = []
    # One request is sufficient for profiles with <=100 papers; paginate if needed.
    for start in range(0, 500, 100):
        params = {"engine": "google_scholar_author", "author_id": AUTHOR,
                  "hl": "en", "num": 100, "start": start, "api_key": api_key}
        url = "https://serpapi.com/search.json?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={"User-Agent": "SelectedScholarCitations/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = json.load(resp)
        except Exception as error:
            # Avoid printing a URL that could contain the API secret.
            raise RuntimeError(f"SerpApi request failed: {type(error).__name__}") from None
        if data.get("error") or data.get("search_metadata", {}).get("status") == "Error":
            raise RuntimeError("SerpApi returned an error. Check the API key and quota.")
        returned = data.get("articles")
        if not isinstance(returned, list):
            raise RuntimeError("Unexpected SerpApi response: no article list.")
        articles.extend(returned)
        if len(match_results(articles)) == len(TARGETS) or len(returned) < 100:
            break
    return articles

def update(articles, output):
    previous = {}
    if output.exists():
        previous = json.loads(output.read_text(encoding="utf-8")).get("papers", {})
    papers = {key: previous[key] for key in TARGETS if key in previous}
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    refreshed = 0
    for key, article in match_results(articles).items():
        record = extract_record(article, now)
        if record:
            papers[key] = record
            refreshed += 1
            print(f"{key}: {record['count']}")
    if not refreshed:
        raise RuntimeError("No target article was reliably resolved; previous snapshot was not modified.")
    for key in TARGETS:
        if key not in papers:
            print(f"Warning: {key} unavailable; its badge stays hidden.", file=sys.stderr)
        elif papers[key].get("updated_at") != now:
            print(f"Warning: {key} retained from the previous update.", file=sys.stderr)
    result = {"source": "Google Scholar via SerpApi", "author_id": AUTHOR, "papers": papers}
    output.parent.mkdir(parents=True, exist_ok=True)
    temp = output.with_suffix(".tmp")
    temp.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    temp.replace(output)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--fixture", type=Path, help="Local API response JSON for testing (does not query SerpApi)")
    args = parser.parse_args()
    if args.fixture:
        articles = json.loads(args.fixture.read_text(encoding="utf-8"))["articles"]
    else:
        key = os.environ.get("SERPAPI_KEY")
        if not key:
            parser.error("Set the repository Actions secret SERPAPI_KEY.")
        articles = fetch_articles(key)
    update(articles, args.output)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Update failed: {e}", file=sys.stderr)
        sys.exit(1)
