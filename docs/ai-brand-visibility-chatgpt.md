---
layout: post
title: "Is ChatGPT recommending your brand? Measure AI search visibility with Python"
description: "Ask ChatGPT, Perplexity, Gemini and Claude the questions your customers ask, and measure how often they mention your brand, in what position, which competitors they prefer and which sites they cite."
tags: [seo, ai, marketing, python]
---

More and more buyers ask an AI assistant instead of searching: "what's the best CRM for a 10-person
team?", "which note-taking app should we use?". The answer names three to five products. If yours isn't
one of them, you never hear about the lost lead, and no analytics tool shows it.

This guide measures it. You give it the questions your customers ask, your brand and a few competitors. It
asks **ChatGPT, Perplexity, Gemini or Claude with live web search** and reports how often each one
mentions you, in which position, who it recommends instead and which websites it cites as sources.

## What you need

- A free [Apify](https://console.apify.com/sign-up) account and your API token (**Settings → Integrations**).
- Python 3.11+ and `pip install apify-client`.

The script uses the [AI Brand Visibility Tracker](https://apify.com/hyraxdata/ai-brand-visibility-tracker)
Actor. One **check** = one prompt asked to one engine, and costs $0.20.

## The script

```python
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("hyraxdata/ai-brand-visibility-tracker").call(
    run_input={
        "brand": "Notion",
        "brandDomain": "notion.com",
        "competitors": ["Obsidian", "Evernote", "Coda"],
        "prompts": [
            "What is the best note-taking app for a small team?",
            "Which tool should a startup use for its internal wiki?",
            "Best alternative to Confluence for a 10-person company?",
        ],
        "engines": ["chatgpt", "perplexity"],  # also "gemini", "claude"
    },
    max_total_charge_usd=2,  # hard spending cap
)

items = list(client.dataset(run.default_dataset_id).iterate_items())
s = next(i for i in items if i["type"] == "summary")
print(f"{s['brand']}: mentioned in {s['brandMentionRate']:.0%} of {s['checks']} answers")
for b in s["brands"]:
    print(f"  {b['brand']:<10} {b['mentionRate']:.0%} of answers, {b['firstPlace']} times first")
print("Recommended but not tracked:", [b["brand"] for b in s["topOtherBrands"][:5]])
print("Most cited sources:", [d["domain"] for d in s["topCitedDomains"][:5]])
```

Full version: [ai_brand_visibility.py](https://github.com/hyraxdata/apify-examples/blob/main/examples/ai_brand_visibility.py).

## What came back

A real run, December 2026: 3 prompts × 2 engines = 6 checks, 33 seconds, $1.205.

```text
Notion: mentioned in 100% of 6 answers
Share of voice 100%, average position 1
  perplexity  mentioned 100%, site cited 33%
  chatgpt     mentioned 100%, site cited 100%

Competitors:
  Notion     100% of answers, 6 times first
  Obsidian   0% of answers, 0 times first
  Evernote   0% of answers, 0 times first
  Coda       0% of answers, 0 times first

Brands the AI recommends that you don't track: ['Confluence', 'Slab', 'Microsoft 365', 'OneNote', 'Craft']
Sources the AI cites most: ['notion.com', 'saascritique.com', 'altaitools.com', 'itserva.com', 'guideflow.com']
```

Three things stand out, and you would get the same kinds of findings for your own brand:

1. **Notion wins every answer, in first place.** For a market leader that is the baseline to protect.
   For a challenger, the same table shows how far you are from it.
2. **The competitors we picked are not the ones the AI picks.** Obsidian, Evernote and Coda never came up.
   For "team wiki" questions the AI compares Notion with Confluence, Slab and Microsoft 365. The
   `topOtherBrands` list shows who you really compete with in AI answers, and it often differs from your
   own competitor list.
3. **The engines cite different sources.** ChatGPT linked notion.com in every answer, Perplexity in a
   third. The rest came from review and comparison sites (saascritique.com, altaitools.com ...). Those
   sites are where to get listed or reviewed if you want AI engines to mention you.

## Every answer is kept

Besides the summary, the dataset has one item per check: the full AI answer, every brand mentioned with
its position, sentiment and whether it was recommended, the cited URLs and the web searches the engine
ran. So when a number moves, you can read exactly what the AI said.

## Writing good prompts

- Ask the way customers ask, **without your brand name**: "best X for Y", "alternative to [competitor]",
  "X vs Y for a small business".
- Cover several intents: best-of lists, alternatives, problem questions ("how do I organize team docs").
- 5–10 prompts per product line is a good start. AI answers vary, so for important prompts set
  `runsPerPrompt` to 2–3 and look at rates, not single answers.

## Track it over time

Create an Apify **Schedule** (for example every Monday) with the same input. Each run's summary gives
mention rate, share of voice and average position per engine: put them in a sheet and you have an AI
visibility trend line, the AI-search version of rank tracking.

## Cost

$0.20 per check + $0.005 per run. The summary is free. 10 prompts × 4 engines = $8.005 per run. Set
**Maximum cost per run** (or `max_total_charge_usd`) and the Actor checks the budget before every AI call and
stops cleanly at the limit.

No code? Open the [Actor page](https://apify.com/hyraxdata/ai-brand-visibility-tracker), enter your
brand, competitors and prompts, and click **Start**.
