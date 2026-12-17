# YellowPages.ca Scraper & API - Canada Business Leads, Phones

This **YellowPages.ca scraper** turns yellowpages.ca into clean **B2B lead lists**: give it search terms like `plumber`, `dentist` or `restaurants` and Canadian cities like `Toronto ON` or `Montreal QC`, and get one row per business with **name, all phone numbers, website, full address, categories, rating and reviews, opening hours, social links, services, service areas, languages, payment methods and coordinates**, as JSON, CSV or Excel.
Use it as a **YellowPages Canada API**, a **Canadian business directory scraper**, a **Canada lead generation** tool for cold outreach and sales prospecting, or a **Pages Jaunes Canada extractor** from your own code, Make, Zapier or n8n.

It reads the public search and business pages over plain HTTP, with **no headless browser and no login**. The 20-business demo with hours, coordinates and social links took 4 to 47 seconds across our cloud runs. 300 businesses cost $0.30: **$1.00 per 1,000 businesses, details included, no start fee**.

> **Store page:** [YellowPages.ca Scraper & API - Canada Business Leads, Phones](https://apify.com/rel8ble/yellowpages-ca-scraper) on Apify. I built and maintain this actor; it is a paid tool that runs on your own Apify account (Apify's free plan includes monthly credit). This repo holds free, copy-paste examples for calling it from Python and Node.

## What it extracts

- **Contact**: business name, every phone number on the listing (plus the main one in +1 format), website (the real URL, not YellowPages' redirect), Facebook / Instagram / X / LinkedIn links.
- **Address**: street with unit, city, province, postal code, one-line address, latitude and longitude.
- **Reputation**: average YellowPages rating and number of reviews.
- **Business profile**: main category and all categories, products and services, specialties, features, service areas, languages spoken, rates, brands, professional memberships (BBB ...), payment methods, opening hours per day, open-now text, description, logo.
- **Ad signals**: `sponsored` (paid top placement) and `listingTier` (YellowPages advertising tier), handy for spotting businesses that already pay for marketing.
- **Search context**: the search term and location that found it, its position in the results and how many results that search has.

## Sample output

Real rows from `sample-output.json` (a cloud run of the actor), trimmed to a few columns. The full rows are in [`sample-output.json`](sample-output.json).

| name | phone | website | city | country | category |
|---|---|---|---|---|---|
| Polarity Group Inc | 437-529-1968 | https://www.polaritygroupinc.com/ | Toronto | CA | Electricians & Electrical Contractors |
| Aa Electrical Services Inc | 647-556-2973 |  | Inglewood | CA | Electricians & Electrical Contractors |
| Expert GTA Electric | 647-846-8903 | https://expertgta.com/ | East York | CA | Electricians & Electrical Contractors |
| Signature Lighting Maintenance Ltd | 647-849-3318 | http://www.signaturelighting.ca/ | Etobicoke | CA | Electricians & Electrical Contractors |
| Argon Electric Ltd | 416-213-1516 | http://www.argonelectric.ca/ | Etobicoke | CA | Electricians & Electrical Contractors |

## Run it

Get an API token at [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations) and replace `<YOUR_APIFY_TOKEN>` (or set `APIFY_TOKEN`). Both scripts are in [`examples/`](examples/).

### Python

```bash
pip install "apify-client>=3"
python examples/run.py
```

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("rel8ble/yellowpages-ca-scraper").call(run_input={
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
})
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item)
```

### Node.js

```bash
npm install apify-client
node examples/run.mjs
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });
const run = await client.actor('rel8ble/yellowpages-ca-scraper').call({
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
    "scrapeDetails": true,
    "requireWebsite": true
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

### One HTTP call (curl)

```bash
curl -X POST "https://api.apify.com/v2/acts/rel8ble~yellowpages-ca-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"searchTerms":["plumber","restaurants"],"locations":["Calgary AB","Montreal QC"],"startUrls":["https://www.yellowpages.ca/search/si/1/dentist/Vancouver+BC"],"maxResultsPerSearch":100,"scrapeDetails":true,"requireWebsite":true}'
```

All input fields are documented on the [Store page](https://apify.com/rel8ble/yellowpages-ca-scraper) (Input tab). It also runs from the Apify console with no code, on a schedule, and from Make, Zapier, n8n or an AI agent via the [Apify MCP server](https://mcp.apify.com?tools=rel8ble/yellowpages-ca-scraper).

## Pricing

**Pay per result: $1.00 per 1,000 results** (raised from $0.50 on 1 Dec 2026; one result = one business saved to the dataset).

## Use cases

- **B2B lead generation in Canada**: build call lists of contractors, clinics, law firms, restaurants or any other trade, city by city, in English or French Canada
- **Local SEO and marketing agencies**: find businesses with few reviews, a low rating or no social profiles, and pitch them; `listingTier` shows who already buys ads
- **Sales territory planning**: count and map every business of a type across your cities (coordinates and service areas included)
- **Market research**: compare how many providers a trade has across Canadian cities and what services they offer
- **CRM enrichment**: add phones, website, hours, address and social links to the companies you already track
- **Scheduled monitoring**: run the same trades and cities weekly on an Apify schedule and diff on `id` to catch new and closed businesses, changed phones or websites

## FAQ

### Does it need a browser, cookies or a YellowPages account?

No. Plain HTTPS requests to the public pages, no login.

### Which proxy should I use?

None: leave the default. The actor connects directly and retries any blocked request through Apify Proxy automatically (datacenter, then Canadian residential).

### Is scraping YellowPages.ca legal?

The actor only reads public business listings on pages robots.txt allows (search result pages and the main business page; review, map and redirect pages are never requested). You are responsible for how you use the data: Canada's anti-spam law (CASL) restricts commercial electronic messages, and PIPEDA applies to sole traders' personal data, so check your outreach before sending.

### Why did my search return nothing?

Check the spelling, and write the location as `City PROVINCE` (e.g. `Saskatoon SK`). Searches with no results are listed in `RUN_SUMMARY` and cost nothing.

### Is there a cheaper mode without business pages?

The price per business is the same; turning `scrapeDetails` off only makes the run faster (about 25 businesses per request instead of one request per business) and drops hours, coordinates and social links.

### Is there an official YellowPages.ca API?

No public one. Yellow Pages Canada offers advertising and listing-management products for businesses, but no open search or data API. This actor is the API: start it over REST or from Make, Zapier, n8n or an AI agent and get JSON back.

## Limits

- **Canada only.** For US businesses use our YellowPages (yellowpages.com) scraper.
- **No emails**: YellowPages.ca does not publish email addresses; chain the Website Contact Extractor for those.
- **Up to 100 result pages per term-location pair** (about 2,500 unique businesses). For big cities, split by neighbourhood or postal code, or use narrower terms.
- Opening hours, social links, service areas, languages and payment methods are only there when the business listed them, and need `scrapeDetails` on.
- YellowPages widens a search to nearby cities when the city has few matches, so some rows can sit outside the city you typed (`city` shows where each one is).
- Results come in YellowPages' own relevance order.

## More scrapers

This is one of 150+ scrapers in the [rel8ble catalog](https://github.com/Rel8ble/rel8ble-scrapers-mcp) (leads, trade-fair exhibitors, company registers, B2B suppliers, e-commerce, jobs, real estate). All of them: [apify.com/rel8ble](https://apify.com/rel8ble).

## License

The example code in this repo is MIT licensed. The actor itself is a hosted Apify service, used under Apify's terms.
