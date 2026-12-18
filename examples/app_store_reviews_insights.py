"""Export App Store reviews to CSV and get an AI report: top complaints, praise and feature requests.

Actor: https://apify.com/hyraxdata/app-store-reviews-scraper

    pip install apify-client
    export APIFY_TOKEN=...   # https://console.apify.com/settings/integrations
    python app_store_reviews_insights.py "https://apps.apple.com/us/app/duolingo-language-lessons/id570060128"
"""

import csv
import os
import sys

from apify_client import ApifyClient

DUOLINGO = "https://apps.apple.com/us/app/duolingo-language-lessons/id570060128"
app = sys.argv[1] if len(sys.argv) > 1 else DUOLINGO  # app URL or numeric id

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("hyraxdata/app-store-reviews-scraper").call(
    run_input={
        "apps": [app],
        "countries": ["us", "gb"],  # each country has its own reviews
        "sort": "mostrecent",
        "maxReviewsPerCountry": 500,
        "insights": True,  # AI report per app, saved in the key-value store
        "insightsLanguage": "English",
    }
)

# 1) Every review -> reviews.csv
reviews = list(client.dataset(run.default_dataset_id).iterate_items())
fields = ["appName", "country", "rating", "title", "text", "version", "date"]
with open("reviews.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(reviews)
print(f"Saved {len(reviews)} reviews to reviews.csv")

# 2) The AI report: one per app
record = client.key_value_store(run.default_key_value_store_id).get_record("INSIGHTS")
for report in record["value"] if record else []:
    print(f"\n=== {report['group']}: {report['reviewsAnalyzed']} reviews, avg {report['averageRating']}")
    print(report["executiveSummary"])
    sections = [("Complaints", "topComplaints"), ("Praise", "topPraise"), ("Requests", "topFeatureRequests")]
    for title, key in sections:
        print(f"\n{title}:")
        for topic in report[key][:5]:
            print(f"  {topic['share']:6.1%}  {topic['topic']}")
