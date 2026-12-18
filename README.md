# Dubai & UAE Dubizzle Property Scraper + AED/Sqft Analyzer (Python CLI)

Extract property-for-sale and property-for-rent listings from **Dubizzle UAE** (Dubai, Abu Dhabi, Sharjah, and all emirates), compute **AED per sqft**, and export clean Excel/CSV market intelligence datasets — with **no official Dubizzle API required**.

Powered by **[Dubizzle UAE Property Scraper](https://apify.com/devil_port369-owner/dubizzle-property)** (`5.0★ · 9 reviews` · `From $3.50 / 1,000 listings`).

---

## Quickstart

```bash
pip install -r requirements.txt
export APIFY_TOKEN="your_apify_api_token"

python dubizzle_export.py   --url "https://dubai.dubizzle.com/en/property-for-sale/residential/apartmentflat/"   --max-results 200   --out dubai_apartments_aed.csv
```

Outputs `title`, `price(AED)`, `aed_per_sqft`, `property_type`, `city`, `location`, `bedrooms`, `bathrooms`, `size_sqft`, `agent_name`, `agency_name`, and `listing_url`.

### Hosted 1-Click Apify Tasks
* [Scrape Dubai Apartments for Sale on Dubizzle (AED Prices)](https://apify.com/devil_port369-owner/dubizzle-dubai-apartments-for-sale-aed)
* [Scrape Dubai & UAE Rental Property Listings on Dubizzle](https://apify.com/devil_port369-owner/dubizzle-uae-rental-listings-agent-contacts)

### Apify MCP Server Config

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com/?tools=devil_port369-owner/dubizzle-property"
    }
  }
}
```

MIT License.
