# Workflow spec

## Sources

Primary source:

- Statistics Canada The Daily index: `https://www150.statcan.gc.ca/n1/dai-quo/index-eng.htm`
- The Daily release pages under `www150.statcan.gc.ca/n1/daily-quotidien/`

Implementation may use RSS, sitemap, index scraping, or an official API if available. Store the selected source adapter in job metadata.

## Matching topics

Match release titles, summaries, subjects, and article body against:

- GDP / gross domestic product / real GDP
- Labour Force Survey / employment / unemployment / wages / hours worked
- CPI / Consumer Price Index / inflation
- housing starts / building permits / construction investment
- rents / rental market / shelter costs / mortgage interest cost
- population / immigration / interprovincial migration
- household debt / credit / savings / income / wealth
- retail sales and business conditions when housing/consumer demand relevance is explicit

## Extraction plan

For each matching article:

1. Parse article metadata.
2. Identify embedded StatCan charts/tables and download links.
3. Prefer machine-readable CSV/JSON/SDMX where linked.
4. Fall back to HTML table parsing.
5. Normalize into:
   - `series_id`
   - `label`
   - `geography`
   - `frequency`
   - `period`
   - `value`
   - `unit`
   - `source_url`
   - `table_or_chart_id`
6. Generate chart specs in a portable JSON format. Recommended frontend: Vega-Lite or Plotly.

## Article template

1. Headline
2. 2-4 sentence summary
3. Key numbers
4. What changed
5. What this means for buyers
6. What this means for sellers
7. What this means for investors
8. Interactive visuals
9. Source links
10. CTA

## Approval flow

After article creation, notify the user:

```text
Your StatCan update is ready: {{article_url}}

Want me to send this to your database or turn it into social posts?
```

No database send or social publishing happens until explicit user approval is recorded.

## Failure modes

- No matching releases: record skipped run; optionally tell user only if configured.
- Source unavailable: retry with exponential backoff; mark blocked after max attempts.
- Extraction partial: publish only sourced text and clearly label missing visuals.
- list.house publish failure: retain draft payload and notify with retry link/task.
- Duplicate release: skip via idempotency key.
