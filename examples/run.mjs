// Run the YellowPages.ca Scraper & API on Apify from Node.js.
// npm install apify-client   then   APIFY_TOKEN=... node run.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN ?? '<YOUR_APIFY_TOKEN>' });

const input = {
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
};

const run = await client.actor('rel8ble/yellowpages-ca-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} rows`);
writeFileSync('yellowpages-canada-scraper.json', JSON.stringify(items, null, 2));
for (const row of items.slice(0, 5)) console.log(row.id, row.name, row.category);
