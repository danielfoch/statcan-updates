# statcan-updates

Reusable HOMIE subagent skill for turning relevant Statistics Canada **The Daily** releases into list.house articles, charts, and user follow-up prompts.

Status: scaffold/spec ready. No public GitHub repository has been created from this folder yet.

## What it does

Once per week, the subagent:

1. Scans Statistics Canada The Daily releases since the last successful run.
2. Matches housing/economic release types such as GDP, Labour Force Survey, CPI/inflation, housing starts, building permits, population, income, rents, credit, and household debt.
3. Fetches the full release page and stores a raw-source reference.
4. Summarizes the article in plain English for a real estate audience.
5. Extracts tables/charts/data points into normalized datasets.
6. Creates embedded interactive visuals for the user's `list.house` website.
7. Publishes or drafts a list.house article through the publishing contract.
8. Sends the user the report link.
9. Asks whether they want to:
   - send it to their database/newsletter list, or
   - turn it into social media content.

## Repository layout

```text
statcan-updates/
  README.md
  SKILL.md
  workflow.md
  config.schema.json
  rules/statcan-the-daily-matching-rules.json
  contracts/list-house-publishing-contract.json
  contracts/homies-notification-contract.json
  fixtures/*.json
  scripts/validate.py
```

## MVP operating mode

The first implementation should publish drafts, not blast campaigns.

- Weekly schedule: Monday 7:30 AM user local time.
- Lookback: 8 days by default, so missed jobs are caught on the next run.
- Idempotency key: `statcan_daily:{statcan_release_id}:{user_id}`.
- Outbound database/newsletter/social publishing requires explicit user approval.

## Public repo creation

Do not create the public GitHub repo without operator approval. When approved:

```bash
cd /Users/clyde/.openclaw/workspace-lite/statcan-updates
git init
git add .
git commit -m "feat: scaffold StatCan updates HOMIE subagent skill"
gh repo create danielfoch/statcan-updates --public --source=. --remote=origin --push
```

Then wire HOMIE to pull from:

```text
https://github.com/danielfoch/statcan-updates.git
```
