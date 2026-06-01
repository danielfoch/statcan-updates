---
name: statcan-updates
description: Weekly HOMIE subagent that scans Statistics Canada The Daily for housing/economic releases, converts matches into list.house articles with embedded charts, sends the report link, and asks for approval to distribute or repurpose into social content.
---

# statcan-updates

## Use when

Use this skill when a HOMIE user wants automated Canadian macro/housing/economic updates published to their `list.house` site, or when the weekly StatCan content job runs.

## Hard rules

1. Never send a newsletter, database email, SMS, or social post without explicit user approval.
2. Publish to `list.house` as `draft` by default unless the user configured `publish_mode: publish`.
3. Preserve source URLs, release dates, table numbers, chart numbers, and retrieval timestamps.
4. Do not invent data. If a chart/table cannot be parsed, quote only sourced text and mark extraction as partial.
5. Jobs must be idempotent by StatCan release ID + user ID.
6. Store raw source references, not scraped personal data.
7. If StatCan is unavailable, retry with backoff and report a blocked job rather than publishing stale content.

## Workflow

1. Load user config and last successful run cursor.
2. Fetch The Daily index/RSS/API feed for the lookback window.
3. Match releases using `rules/statcan-the-daily-matching-rules.json`.
4. Fetch full matched article pages.
5. Extract:
   - title, release date, StatCan URL, article type/category
   - summary bullets
   - tables/charts/download links
   - national/provincial/metro data points where available
   - real estate relevance tags
6. Generate a list.house article:
   - headline
   - executive summary
   - why it matters for buyers/sellers/investors
   - sourced charts/tables
   - interpretation
   - CTA
7. Render interactive visuals from extracted datasets.
8. Publish/draft via the list.house publishing contract.
9. Notify the user with the report URL.
10. Ask for next approval:
    - “Send this to your database?”
    - “Create social posts from this?”

## Outputs

Return structured JSON:

```json
{
  "status": "published|drafted|blocked|skipped",
  "article_url": "https://...",
  "matched_releases": [],
  "summary": "",
  "visuals": [],
  "approvals_requested": ["send_to_database", "create_social_content"],
  "idempotency_keys": [],
  "errors": []
}
```

## Scheduling

Recommended HOMIE worker schedule:

```text
30 7 * * MON
```

Run in the user's timezone. Use an 8-day lookback and dedupe by release ID so holiday/missed runs do not duplicate posts.
