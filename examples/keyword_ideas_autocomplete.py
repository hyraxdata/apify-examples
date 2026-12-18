"""Long-tail keyword ideas from Google and YouTube autocomplete, grouped by modifier, saved to CSV.

Actor: https://apify.com/hyraxdata/google-autocomplete-scraper
Costs $0.0005 per suggestion: 1,000 keyword ideas = $0.50.

    pip install apify-client
    export APIFY_TOKEN=...   # https://console.apify.com/settings/integrations
    python keyword_ideas_autocomplete.py "espresso machine"
"""

import csv
import os
import sys
from collections import Counter

from apify_client import ApifyClient

seeds = sys.argv[1:] or ["espresso machine"]

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("hyraxdata/google-autocomplete-scraper").call(
    run_input={
        "keywords": seeds,
        # "alphabet" = "seed a", "seed b", ...; "questions" = "how seed", "why seed", ...; "all" = everything
        "expansion": "all",
        "sources": ["web", "youtube"],
        "country": "us",
        "language": "en",
        "maxResults": 1000,
    }
)

ideas = list(client.dataset(run.default_dataset_id).iterate_items())
fields = ["seed", "suggestion", "source", "modifier", "position"]
with open("keyword_ideas.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(ideas)

print(f"Saved {len(ideas)} keyword ideas to keyword_ideas.csv")
print("By source:", dict(Counter(i["source"] for i in ideas)))
question_words = {"how", "what", "why", "which", "can", "is", "does", "should"}
questions = [i["suggestion"] for i in ideas if i["suggestion"].split()[0] in question_words]
print(f"\n{len(questions)} question keywords (blog post ideas), for example:")
for q in questions[:10]:
    print("  -", q)
