---
layout: post
title: "Export App Store reviews to CSV and find what users complain about with AI"
description: "Download thousands of App Store reviews of any app in any country, then get an AI report of the top complaints, praise and feature requests, with counts and real quotes."
tags: [ios, python, ai, tutorial]
---

App Store Connect shows reviews of your own app only, one country at a time, and has no export.
Competitors' reviews are harder still. Yet reviews are the most honest product feedback you can get: what
breaks, what people pay for, what they wish the app did.

This guide downloads **1,000 recent reviews of any iPhone app to CSV** and has AI read them to produce a
report: **top complaints, praise and feature requests, each with how many reviews mention it**. It takes a
couple of minutes and costs about $0.45.

## What you need

- A free [Apify](https://console.apify.com/sign-up) account (the free plan's monthly credits cover this).
- Your API token from **Settings → Integrations**.
- Python 3.11+ and `pip install apify-client`.

The script uses the [App Store Reviews Scraper](https://apify.com/hyraxdata/app-store-reviews-scraper)
Actor. It takes app URLs or ids, a list of countries (each App Store country has its own reviews) and an
optional `insights` switch that adds the AI report.

## The script

```python
import csv
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("hyraxdata/app-store-reviews-scraper").call(
    run_input={
        "apps": ["https://apps.apple.com/us/app/duolingo-language-lessons/id570060128"],
        "countries": ["us", "gb"],
        "sort": "mostrecent",
        "maxReviewsPerCountry": 500,
        "insights": True,  # AI report per app
        "insightsLanguage": "English",
    }
)

# Every review -> CSV
reviews = list(client.dataset(run.default_dataset_id).iterate_items())
with open("reviews.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=["appName", "country", "rating", "title", "text", "version", "date"],
        extrasaction="ignore",
    )
    writer.writeheader()
    writer.writerows(reviews)

# The AI report (one per app) is in the run's key-value store
record = client.key_value_store(run.default_key_value_store_id).get_record("INSIGHTS")
for report in record["value"]:
    print(report["executiveSummary"])
    for topic in report["topComplaints"][:5]:
        print(f"{topic['share']:6.1%}  {topic['topic']}")
```

Full version: [app_store_reviews_insights.py](https://github.com/hyraxdata/apify-examples/blob/main/examples/app_store_reviews_insights.py).

## What came back

A real run for Duolingo, December 2026, 1,000 newest reviews from the US and UK stores:

```text
Saved 1000 reviews to reviews.csv

=== Duolingo: Learn Languages: 1000 reviews, avg 3.96
Across 1,000 reviews the Duolingo app averages 3.96 stars, with 56% of reviews rated 5 stars and
14% rated 1 star. [...] The most widespread complaints are ads (52 mentions), pushy Super subscription
upselling (44), and the energy system that limits lessons (34). [...] Weekly averages drifted down from
4.14 in 2026-W49 to 3.91 in 2026-W51 while the negative share rose from 18.6% to 23.2%.

Complaints:
    5.2%  Too many ads
    4.4%  Pushy Super subscription upselling
    3.4%  Energy system limits lessons
    1.6%  Too many notifications
    1.0%  Limited language courses

Praise:
    7.0%  Overall great or good app
    6.4%  Effective and helpful learning
    6.1%  Fun and enjoyable to use
    5.8%  Chess lessons and improvement

Requests:
    2.0%  Remove or change energy system
    1.6%  Add new language courses
    1.2%  Fewer ads and popups
```

Notice the last sentence of the summary: the rating went down over three weeks while negative reviews went
up. That is the kind of signal a release team wants to see the week it happens, not a month later.

## What is in the report

Each report (JSON, one per app) contains:

- `topComplaints`, `topPraise`, `topFeatureRequests`: topic, number of reviews that mention it, share, and
  real quotes with rating and date;
- `ratingDistribution`, `sentiment` and `averageRating`;
- `trend` by week or month and `versions`: average rating and negative share per app version, so you can
  see which release hurt;
- `executiveSummary` and `keyTakeaways` in the language you choose (`insightsLanguage`).

The counts are computed from per-review labels, not estimated by the AI, so "52 mentions" really means 52
reviews.

## Ideas

- **Competitor research:** run it on the top 3 apps in your category and compare their complaint lists.
  Their users' top complaint is your landing-page headline.
- **Release monitoring:** schedule it weekly on Apify (Schedules → every Monday) with `newerThan: "7 days"`
  and watch the `versions` block after each release.
- **Other markets:** add countries (`"de"`, `"fr"`, `"jp"` ...). Reviews in any language are analyzed, and
  the report comes out in the language you choose.
- **Android too:** the [Google Play Reviews Scraper](https://apify.com/hyraxdata/google-play-reviews-scraper)
  has the same `insights` switch. Reviews from anywhere else (CSV, Trustpilot exports, support tickets) go
  through [Review Insights Analyzer](https://apify.com/hyraxdata/review-insights-analyzer).

## Cost

Reviews: $0.20 per 1,000. AI report: $0.05 per app + $0.20 per 1,000 reviews analyzed. Plus $0.005 per run.
The run above: 1,000 reviews + one report on 1,000 reviews = **$0.455**. Without `insights` it is $0.205.

No code? Open the [Actor page](https://apify.com/hyraxdata/app-store-reviews-scraper), paste the app link,
tick **AI insights** and click **Start**.
