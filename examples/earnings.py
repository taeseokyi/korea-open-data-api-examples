#!/usr/bin/env python3
"""Print Korean listed-company net income by quarter, split by market.

Standard library only. Usage: RAPIDAPI_KEY=... python3 examples/earnings.py
"""
import json
import os
import sys
import urllib.request

HOST = "korea-open-data-api.p.rapidapi.com"


def get(path):
    key = os.environ.get("RAPIDAPI_KEY")
    if not key:
        sys.exit("set RAPIDAPI_KEY to your RapidAPI key")
    req = urllib.request.Request(
        f"https://{HOST}/v1/{path}",
        headers={"x-rapidapi-host": HOST, "x-rapidapi-key": key},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def trillion(won):
    return "n/a" if won is None else f"{won / 1e12:,.1f}tn KRW"


def main():
    doc = get("market/earnings.json")
    print(f"updated {doc['_updated_at']}  source: {doc['_source']}")
    for p in doc["periods"]:
        markets = p.get("markets") or {}
        kospi, kosdaq = markets.get("Y") or {}, markets.get("K") or {}
        print(
            f"{p['period']}  companies {p['corps_counted']:>5}  "
            f"total {trillion(p['net_income_sum']):>16} ({p.get('change') or 'n/a'})  "
            f"KOSPI {kospi.get('change') or 'n/a'}  KOSDAQ {kosdaq.get('change') or 'n/a'}"
        )


if __name__ == "__main__":
    main()
