from __future__ import annotations

import datetime as dt
import re


class EntryError(ValueError):
    pass


def load_blacklist(lines: list[str]) -> list[str]:
    return [line.strip().lower() for line in lines if line.strip() and not line.startswith("#")]


def scan(text: str, blacklist: list[str]) -> list[tuple[str, int]]:
    low = text.lower()
    hits = []
    for phrase in blacklist:
        n = low.count(phrase)
        if n:
            hits.append((phrase, n))
    return hits


def summarize(hits: list[tuple[str, int]]) -> dict:
    from . import session as _session
    _session.require()
    return {
        "date": dt.date.today().isoformat(),
        "matched": len(hits),
        "total_matches": sum(n for _, n in hits),
        "note": "clean" if not hits else ", ".join(p for p, _ in hits)[:120],
    }
