from slop_check.journal import load_blacklist, scan, summarize


def test_scan_counts_blacklist_phrases():
    bl = load_blacklist(["delve", "# comment", "let's dive in"])
    hits = dict(scan("Let's dive in and delve, then delve again.", bl))
    assert hits == {"let's dive in": 1, "delve": 2}
    row = summarize(list(hits.items()))
    assert row["matched"] == 2 and row["total_matches"] == 3
