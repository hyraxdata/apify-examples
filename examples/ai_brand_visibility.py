"""Does ChatGPT, Perplexity, Gemini or Claude recommend your brand? Mention rate, position and competitors.

Actor: https://apify.com/hyraxdata/ai-brand-visibility-tracker
Costs $0.20 per check (one prompt x one engine), so the example below is 3 prompts x 2 engines = $1.20.

    pip install apify-client
    export APIFY_TOKEN=...   # https://console.apify.com/settings/integrations
    python ai_brand_visibility.py
"""

import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("hyraxdata/ai-brand-visibility-tracker").call(
    run_input={
        "brand": "Notion",
        "brandDomain": "notion.com",
        "competitors": ["Obsidian", "Evernote", "Coda"],
        # Write prompts the way your customers ask, not with your brand name in them.
        "prompts": [
            "What is the best note-taking app for a small team?",
            "Which tool should a startup use for its internal wiki?",
            "Best alternative to Confluence for a 10-person company?",
        ],
        "engines": ["chatgpt", "perplexity"],  # also: "gemini", "claude"
    },
    max_total_charge_usd=2,  # hard cap on what this run may cost
)

items = list(client.dataset(run.default_dataset_id).iterate_items())
s = next(i for i in items if i["type"] == "summary")  # the run summary

print(f"{s['brand']}: mentioned in {s['brandMentionRate']:.0%} of {s['checks']} answers")
print(f"Share of voice {s['brandShareOfVoice']:.0%}, average position {s.get('brandAveragePosition')}")
for e in s["byEngine"]:
    print(f"  {e['engine']:<11} mentioned {e['brandMentionRate']:.0%}, site cited {e['brandCitedRate']:.0%}")

print("\nCompetitors:")
for b in s["brands"]:
    print(f"  {b['brand']:<10} {b['mentionRate']:.0%} of answers, {b['firstPlace']} times first")
print("\nBrands the AI recommends that you don't track:", [b["brand"] for b in s["topOtherBrands"][:5]])
print("Prompts where you are missing:", s["promptsWithoutBrand"])
print("Sources the AI cites most:", [d["domain"] for d in s["topCitedDomains"][:5]])
