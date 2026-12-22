#!/usr/bin/env python3
"""Gutenberg reserve (plan step 11): sample 50 English PG texts, keep per-word counts only, do NOT score.

Writes results/gutenberg_ids.json and results/gutenberg_counts.tsv (book_id, word, count).
Failed downloads are logged and skipped.
"""
from __future__ import annotations

import io
import json
import re
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from loguru import logger

WS = Path(__file__).resolve().parent
RES = WS / "results"
CATALOG_URL = "https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv"
TEXT_URLS = [
    "https://www.gutenberg.org/cache/epub/{id}/pg{id}.txt",
    "https://www.gutenberg.org/files/{id}/{id}-0.txt",
]
N_SAMPLE = 50
SEED = 0
WORD_RE = re.compile(r"[a-z]+")
HEADERS = {"User-Agent": "research-script/1.0"}
TIMEOUT = 60


def setup_logging() -> None:
    logger.remove()
    logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
    (WS / "logs").mkdir(exist_ok=True)
    logger.add(WS / "logs" / "gutenberg.log", rotation="30 MB", level="DEBUG")


def english_text_ids(catalog_path: Path) -> list[int]:
    df = pd.read_csv(catalog_path, dtype=str)
    text = df[df["Type"].fillna("") == "Text"]
    en = text[text["Language"].fillna("").str.strip() == "en"]
    ids = sorted({int(x) for x in en["Text#"].dropna()})
    logger.info(f"English text IDs in catalogue: {len(ids)}")
    return ids


def strip_gutenberg(raw: str) -> str:
    start = re.search(r"\*\*\* ?START OF (THIS|THE) PROJECT GUTENBERG EBOOK[^\n]*\n", raw)
    end = re.search(r"\*\*\* ?END OF (THIS|THE) PROJECT GUTENBERG EBOOK", raw)
    body = raw[start.end():] if start else raw
    if end and start and end.start() > start.end():
        body = raw[start.end():end.start()]
    elif end and not start:
        body = raw[:end.start()]
    return body


def fetch_text(book_id: int) -> str | None:
    for url_t in TEXT_URLS:
        url = url_t.format(id=book_id)
        try:
            r = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
            if r.status_code == 200 and len(r.content) > 1000:
                return r.content.decode("utf-8", errors="replace")
            logger.warning(f"{book_id}: HTTP {r.status_code} at {url}")
        except requests.RequestException as e:
            logger.error(f"{book_id}: request failed at {url}: {type(e).__name__}: {e}")
    return None


def main() -> None:
    setup_logging()
    RES.mkdir(parents=True, exist_ok=True)
    scratch = WS / "scratch" / "gutenberg"
    scratch.mkdir(parents=True, exist_ok=True)
    catalog = scratch / "pg_catalog.csv"
    if not catalog.exists():
        r = requests.get(CATALOG_URL, headers=HEADERS, timeout=300)
        r.raise_for_status()
        catalog.write_bytes(r.content)
        logger.info(f"Downloaded catalogue ({len(r.content) / 1e6:.1f} MB)")
    ids = english_text_ids(catalog)
    rs = np.random.RandomState(SEED)
    chosen = sorted(int(x) for x in rs.choice(np.array(ids), size=N_SAMPLE, replace=False))
    (RES / "gutenberg_ids.json").write_text(json.dumps({
        "source": CATALOG_URL, "filter": "Type == Text and Language == 'en'",
        "n_candidates": len(ids), "seed": SEED, "ids": chosen}, indent=2), encoding="utf-8")
    logger.info(f"Chose {len(chosen)} IDs with RandomState({SEED})")

    rows = []
    ok = 0
    for k, book_id in enumerate(chosen, start=1):
        t0 = time.time()
        raw = fetch_text(book_id)
        if raw is None:
            logger.error(f"{book_id}: all downloads failed; skipped")
            continue
        body = strip_gutenberg(raw)
        counts = Counter(WORD_RE.findall(body.lower()))
        for w, c in counts.items():
            rows.append((book_id, w, c))
        ok += 1
        logger.info(f"[{k}/{len(chosen)}] {book_id}: {len(counts)} types, {sum(counts.values())} tokens "
                    f"({time.time() - t0:.1f}s)")
        time.sleep(1.0)  # polite pacing
    out = RES / "gutenberg_counts.tsv"
    with out.open("w", encoding="utf-8") as f:
        f.write("book_id\tword\tcount\n")
        for b, w, c in rows:
            f.write(f"{b}\t{w}\t{c}\n")
    logger.info(f"Downloaded and counted {ok}/{len(chosen)} books; {len(rows)} rows -> {out}. Not scored.")


if __name__ == "__main__":
    try:
        main()
    except (requests.RequestException, ValueError, OSError) as e:
        logger.error(f"Gutenberg reserve failed: {type(e).__name__}: {e}")
        raise
