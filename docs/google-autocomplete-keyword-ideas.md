---
layout: post
title: "Long-tail keyword research from Google and YouTube autocomplete (1,000 ideas for $0.50)"
description: "Collect hundreds of real search queries from Google and YouTube autocomplete with a short Python script, then turn the question keywords into a content plan."
tags: [seo, python, marketing, tutorial]
---

Autocomplete is the cheapest keyword research tool there is. Every suggestion under the search box is a
query that real people type often enough for Google to offer it. The suggestions don't come with search
volumes, but they give you something keyword tools often miss: fresh, long-tail phrasing in your
customers' own words.

Typing "espresso machine a", "espresso machine b" and so on by hand gets old fast. This guide collects them
all with a short Python script: one seed keyword gives **1,000 ideas in under a minute, for $0.50**.

## What you need

- A free [Apify](https://console.apify.com/sign-up) account (the free plan's monthly credits cover this).
- Your API token from **Settings → Integrations**.
- Python 3.11+ and `pip install apify-client`.

The script uses the [Google Autocomplete Scraper](https://apify.com/hyraxdata/google-autocomplete-scraper)
Actor. It expands a seed keyword with letters, numbers, question words and prepositions, and asks Google
web, YouTube and Google Shopping autocomplete for each variant.

## The script

```python
import csv
import os
from collections import Counter

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("hyraxdata/google-autocomplete-scraper").call(
    run_input={
        "keywords": ["espresso machine"],
        "expansion": "all",  # letters, numbers, questions and prepositions
        "sources": ["web", "youtube"],
        "country": "us",
        "language": "en",
        "maxResults": 1000,
    }
)

ideas = list(client.dataset(run.default_dataset_id).iterate_items())
with open("keyword_ideas.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f, fieldnames=["seed", "suggestion", "source", "modifier", "position"], extrasaction="ignore"
    )
    writer.writeheader()
    writer.writerows(ideas)

print("By source:", dict(Counter(i["source"] for i in ideas)))
question_words = {"how", "what", "why", "which", "can", "is", "does", "should"}
questions = [i["suggestion"] for i in ideas if i["suggestion"].split()[0] in question_words]
print(len(questions), "question keywords")
```

Full version: [keyword_ideas_autocomplete.py](https://github.com/hyraxdata/apify-examples/blob/main/examples/keyword_ideas_autocomplete.py).

## What came back

A real run for "espresso machine" (December 2026):

```text
Saved 1000 keyword ideas to keyword_ideas.csv
By source: {'web': 794, 'youtube': 206}

134 question keywords (blog post ideas), for example:
  - how espresso machine works
  - what espresso machine is the best
  - what espresso machine is best for home
  - what espresso machine is best for beginners
  - what espresso machine is plastic free
  - what espresso machine starbucks
```

Each row in the CSV has the seed, the suggestion, where it came from (`web` or `youtube`), the modifier
that produced it (`a`, `how`, `for` ...) and its position in the dropdown.

## Turning the list into a content plan

1. **Questions become articles.** "what espresso machine is best for beginners" is a ready title with
   clear intent. The 134 question keywords above add up to a few months of posts.
2. **YouTube suggestions are video topics.** They differ from web queries: more "review", "unboxing",
   "how to clean". If you make videos, filter `source == "youtube"`.
3. **Modifiers show the angles.** Group by `modifier` to see what people combine with your product:
   "for" gives use cases (for home, for beginners), "vs" gives comparisons, "with" gives features.
4. **Go deeper on the winners.** Put the best suggestions back in as seeds, or set `"depth": 2` to expand
   each suggestion once more.

Autocomplete has no search volumes. Check the shortlist in a volume tool you already use, or rank by
`position`: suggestions near the top of the dropdown are usually the popular ones.

## Other countries and languages

`country` and `language` change the market: `"country": "de", "language": "de"` gives German queries from
Google Germany. Run a few markets with the same seed to see how demand differs.

## Cost

$0.0005 per suggestion plus $0.005 per run: 1,000 ideas = $0.505. Set `maxResults` to cap the run, or
`max_total_charge_usd` in `.call()` for a hard spending limit.

No code? Open the [Actor page](https://apify.com/hyraxdata/google-autocomplete-scraper), type your keywords
and click **Start**. The results download as CSV or Excel.
