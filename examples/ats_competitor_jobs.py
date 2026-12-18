"""Track who your competitors are hiring: open jobs from Greenhouse, Lever, Ashby, SmartRecruiters, Recruitee.

Actor: https://apify.com/hyraxdata/ats-jobs-feed
Run it daily with "onlyNew": True to get only jobs posted since the previous run.

    pip install apify-client
    export APIFY_TOKEN=...   # https://console.apify.com/settings/integrations
    python ats_competitor_jobs.py
"""

import os
from collections import Counter

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("hyraxdata/ats-jobs-feed").call(
    run_input={
        "companies": [
            "https://job-boards.greenhouse.io/airbnb",
            "https://jobs.lever.co/palantir",
            "https://jobs.ashbyhq.com/openai",
        ],
        "keywords": ["engineer", "data"],
        "includeDescription": False,
        "maxJobsPerCompany": 200,
        "onlyNew": False,  # True + the same "monitoringId" = only new jobs on each run
    }
)

jobs = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(jobs)} matching open jobs")
for company, count in Counter(j["company"] for j in jobs).most_common():
    teams = Counter(j.get("department") or "?" for j in jobs if j["company"] == company)
    print(f"\n{company}: {count} jobs; top teams: {', '.join(t for t, _ in teams.most_common(3))}")
    for j in [j for j in jobs if j["company"] == company][:3]:
        print(f"  - {j['title']} ({j.get('location') or 'n/a'}) {j['url']}")
