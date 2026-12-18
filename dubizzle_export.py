#!/usr/bin/env python3
"""Scrape Dubizzle UAE listings & compute AED/sqft via devil_port369-owner/dubizzle-property."""
import argparse
import csv
import os
import sys
from apify_client import ApifyClient

ACTOR_ID = "devil_port369-owner/dubizzle-property"
FIELDS = ["title", "price(AED)", "aed_per_sqft", "property_type", "city", "location", "bedrooms", "bathrooms", "size_sqft", "agent_name", "agency_name", "listing_url"]


def to_num(val):
    if isinstance(val, (int, float)):
        return float(val)
    if isinstance(val, str):
        cleaned = "".join(ch for ch in val if ch.isdigit() or ch == ".")
        try:
            return float(cleaned) if cleaned else 0.0
        except ValueError:
            return 0.0
    return 0.0


def main() -> int:
    p = argparse.ArgumentParser(description="Export Dubizzle UAE property listings with AED/sqft pricing.")
    p.add_argument("--url", required=True, help="Dubizzle UAE property search URL")
    p.add_argument("--max-results", type=int, default=100, help="Max listings to extract (default: 100)")
    p.add_argument("--out", default="dubizzle_uae_properties.csv", help="Output CSV path")
    args = p.parse_args()

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: Set APIFY_TOKEN environment variable first.", file=sys.stderr)
        return 1

    client = ApifyClient(token)
    run = client.actor(ACTOR_ID).call(run_input={"url": args.url, "max_result": args.max_results})
    rows = []
    for item in client.dataset(run["defaultDatasetId"]).iterate_items():
        price = to_num(item.get("price(AED)"))
        sqft = to_num(item.get("size_sqft"))
        row = {k: item.get(k, "") for k in FIELDS}
        row["aed_per_sqft"] = round(price / sqft, 2) if price > 0 and sqft > 0 else ""
        rows.append(row)

    with open(args.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"Exported {len(rows)} Dubizzle UAE listings -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
