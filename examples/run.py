"""Run the YellowPages.ca Scraper & API on Apify and save the rows to yellowpages-canada-scraper.json / .csv.

pip install apify-client
Set APIFY_TOKEN in your environment (Apify console > Settings > Integrations).
"""
import csv
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ.get("APIFY_TOKEN", "<YOUR_APIFY_TOKEN>"))

run_input = {
    "searchTerms": [
        "plumber",
        "restaurants"
    ],
    "locations": [
        "Calgary AB",
        "Montreal QC"
    ],
    "startUrls": [
        "https://www.yellowpages.ca/search/si/1/dentist/Vancouver+BC"
    ],
    "maxResultsPerSearch": 100,
    "scrapeDetails": True,
    "requireWebsite": True
}

run = client.actor("rel8ble/yellowpages-ca-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"{len(items)} rows")

with open("yellowpages-canada-scraper.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

if items:
    fields = sorted({k for row in items for k, v in row.items() if not isinstance(v, (dict, list))})
    with open("yellowpages-canada-scraper.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(items)

for row in items[:5]:
    print(row.get("id"), row.get("name"), row.get("category"))
