"""Get this week's 1- and 2-star Google Play reviews of any apps (yours or competitors') as CSV.

Actor: https://apify.com/hyraxdata/google-play-reviews-scraper
Run it daily from cron or an Apify schedule to catch problems after a release.

    pip install apify-client
    export APIFY_TOKEN=...   # https://console.apify.com/settings/integrations
    python google_play_negative_reviews.py com.duolingo com.spotify.music
"""

import csv
import os
import sys

from apify_client import ApifyClient

apps = sys.argv[1:] or ["com.duolingo"]  # package names or Google Play URLs

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("hyraxdata/google-play-reviews-scraper").call(
    run_input={
        "apps": apps,
        "languages": ["en"],
        "sort": "newest",
        "ratings": [1, 2],
        "newerThan": "7 days",
        "maxReviewsPerApp": 5000,
        "includeDeveloperReply": True,
    }
)

reviews = list(client.dataset(run.default_dataset_id).iterate_items())
fields = ["appName", "rating", "text", "version", "date", "thumbsUp", "developerReply"]
with open("negative_reviews.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(reviews)

unanswered = [r for r in reviews if not r.get("developerReply")]
print(f"{len(reviews)} negative reviews in the last 7 days, {len(unanswered)} without a developer reply")
for r in sorted(unanswered, key=lambda r: r.get("thumbsUp", 0), reverse=True)[:5]:
    print(f"- [{r['rating']}*, {r.get('thumbsUp', 0)} likes] {r['text'][:120]}")
