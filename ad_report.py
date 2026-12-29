#!/usr/bin/env python3
"""Show cost per result for each ad in a Meta Ads Manager CSV export."""
import csv
import sys
from collections import defaultdict

COLUMNS = {
    "impressions": ("impressions",),
    "clicks": ("link clicks",),
    "purchases": ("purchases", "website purchases"),
}


def number(text):
    text = (text or "").replace(",", "").replace("$", "").strip()
    return float(text) if text and text not in ("-", "—") else 0.0


def load(path):
    """Return {ad name: totals}, adding up rows that share an ad name."""
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        headers = {(h or "").strip().lower(): h for h in reader.fieldnames or []}
        name_col = headers.get("ad name")
        spend_col = next((h for k, h in headers.items() if k.startswith("amount spent")), None)
        if not name_col or not spend_col:
            raise ValueError("This file needs 'Ad name' and 'Amount spent' columns. Export from the Ads tab.")
        cols = {k: next((headers[n] for n in names if n in headers), None) for k, names in COLUMNS.items()}
        ads = defaultdict(lambda: {"spend": 0.0, **{k: 0.0 if c else None for k, c in cols.items()}})
        for row in reader:
            name = (row[name_col] or "").strip()
            if not name:  # Meta adds a totals row with no ad name
                continue
            ads[name]["spend"] += number(row[spend_col])
            for key, col in cols.items():
                if col:
                    ads[name][key] += number(row[col])
    return dict(ads)


def ratio(top, bottom, scale=1):
    return top / bottom * scale if top is not None and bottom else None


def report(ads):
    rows = [{
        "ad": name,
        "spend": a["spend"],
        "cpm": ratio(a["spend"], a["impressions"], 1000),
        "ctr": ratio(a["clicks"], a["impressions"], 100),
        "cpc": ratio(a["spend"], a["clicks"]),
        "cpp": ratio(a["spend"], a["purchases"]),
    } for name, a in ads.items()]
    # Cheapest sale first, then cheapest click; ads without either go last.
    last = float("inf")
    return sorted(rows, key=lambda r: (r["cpp"] if r["cpp"] is not None else last,
                                       r["cpc"] if r["cpc"] is not None else last, -r["spend"]))


def show(rows):
    money = lambda v: "n/a" if v is None else f"${v:,.2f}"
    line = "{:<32} {:>9} {:>8} {:>9} {:>11} {:>13}"
    print(line.format("Ad", "Spend", "CPM", "Link CTR", "Per click", "Per purchase"))
    for r in rows:
        ctr = "n/a" if r["ctr"] is None else f"{r['ctr']:.2f}%"
        print(line.format(r["ad"][:32], money(r["spend"]), money(r["cpm"]), ctr, money(r["cpc"]), money(r["cpp"])))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 ad_report.py export.csv")
    try:
        show(report(load(sys.argv[1])))
    except (OSError, ValueError) as error:
        sys.exit(str(error))
