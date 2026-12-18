# Apify examples by hyraxdata

Copy-paste Python scripts for common data jobs: app reviews, AI search visibility, keyword research and
hiring signals. Each script calls a ready-made [Apify](https://apify.com) Actor, so there is no scraper to
build, no proxies to manage and no blocking to deal with. You pay per result, and the free Apify plan's
monthly credits cover all of these examples.

| Script | What you get | Actor | Price |
|---|---|---|---|
| [app_store_reviews_insights.py](examples/app_store_reviews_insights.py) | App Store reviews in CSV + an AI report: top complaints, praise and feature requests | [App Store Reviews Scraper](https://apify.com/hyraxdata/app-store-reviews-scraper) | $0.20 / 1,000 reviews, report $0.05 + $0.20 / 1,000 analyzed |
| [google_play_negative_reviews.py](examples/google_play_negative_reviews.py) | This week's 1–2 star Google Play reviews, and which ones still have no reply | [Google Play Reviews Scraper](https://apify.com/hyraxdata/google-play-reviews-scraper) | $0.20 / 1,000 reviews |
| [ai_brand_visibility.py](examples/ai_brand_visibility.py) | Does ChatGPT, Perplexity, Gemini or Claude recommend your brand, and who it recommends instead | [AI Brand Visibility Tracker](https://apify.com/hyraxdata/ai-brand-visibility-tracker) | $0.20 / check |
| [keyword_ideas_autocomplete.py](examples/keyword_ideas_autocomplete.py) | Hundreds of long-tail keyword and question ideas from Google and YouTube autocomplete | [Google Autocomplete Scraper](https://apify.com/hyraxdata/google-autocomplete-scraper) | $0.50 / 1,000 suggestions |
| [ats_competitor_jobs.py](examples/ats_competitor_jobs.py) | Open jobs of any companies on Greenhouse, Lever, Ashby, SmartRecruiters, Recruitee | [ATS Jobs Scraper](https://apify.com/hyraxdata/ats-jobs-feed) | $4 / 1,000 jobs |

Every run also has a $0.005 start fee.

## Quick start

1. Create a free account at [apify.com](https://console.apify.com/sign-up) and copy your API token from
   **Settings → Integrations**.
2. Run a script:

```bash
pip install -r requirements.txt
export APIFY_TOKEN=your_token      # Windows PowerShell: $env:APIFY_TOKEN="your_token"
python examples/keyword_ideas_autocomplete.py "espresso machine"
```

Prefer no code? Open any Actor link above, fill in the form and click **Start**. Results download as CSV,
Excel or JSON. The same Actors work from Make, Zapier, n8n and Google Sheets through Apify's integrations.

## Tutorials

Step-by-step guides with real output: **https://hyraxdata.github.io/apify-examples/**

- [Export App Store reviews to CSV and find what users complain about with AI](docs/app-store-reviews-ai-insights.md)
- [Is ChatGPT recommending your brand? Measure AI search visibility](docs/ai-brand-visibility-chatgpt.md)
- [Long-tail keyword research from Google and YouTube autocomplete](docs/google-autocomplete-keyword-ideas.md)

## Cost control

Set `max_total_charge_usd` in `.call(...)` (or **Maximum cost per run** in the Apify Console) and the run
stops cleanly at that amount. `maxResults` in the input caps the number of results.

## Questions or ideas

Open an issue here or use the **Issues** tab on the Actor's page. All Actors are maintained by
[hyraxdata](https://apify.com/hyraxdata).

## License

MIT
