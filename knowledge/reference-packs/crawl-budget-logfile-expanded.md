# Crawl Budget and Logfile Expanded Reference Pack

- Owner: SEO Diagnostic Infrastructure Agent
- Last verified: 2026-12-10
- Freshness class: quarterly
- Evidence posture: crawl budget claims require scale, server-log evidence, crawl stats, and business-priority URL mapping.
- Verification evidence: [December 2026 source review](../reference-refresh-2026-12-10.json)

## Primary sources

- https://developers.google.com/crawling/docs/crawl-budget
- https://developers.google.com/search/docs/crawling-indexing/robots/intro
- https://developers.google.com/search/docs/monitor-debug/search-console-start
- https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops
- https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests
- https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors

<a id="crawl-budget-materiality"></a>
## Crawl budget materiality

Crawl budget is usually material for large, fast-changing, or technically inefficient sites. A small crawl does not prove a crawl-budget problem. Require affected URL volume, crawl demand, server response quality,
duplicate-space evidence, and priority-page crawl frequency.

FACT: Google's scale examples are approximate, not qualification thresholds. Its guidance targets very large or rapidly updated inventories and substantial discovery backlogs; improving crawl efficiency does not itself guarantee indexing. [Crawl-budget guidance](https://developers.google.com/crawling/docs/crawl-budget)

ANALYSIS: Require a specific delayed-discovery or stale-content problem before recommending crawl-budget work. Compare the same templates and time periods in logs, Crawl Stats, and the Page Indexing report. Missing access to those inputs is a limitation, not a diagnosis.

<a id="logfile-bot-analysis"></a>
## Logfile bot analysis

Log analysis should separate Googlebot, Bingbot, AI crawlers, spoofed user agents, CDN cache hits, blocked
requests, status classes, response times, and URL templates. User-agent strings alone are not security proof.

FACT: Google documents both published crawler/fetcher IP ranges and reverse-then-forward DNS verification. Common crawlers, special crawlers, and user-triggered fetchers are different categories; a Google-owned request is not automatically a Googlebot Search crawl. [Request verification](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests)

ANALYSIS: Record the identification method and preserve an unverified category. Aggregate operational logs by template and outcome; redact personal data, tokens, and sensitive query strings from audit artifacts. Do not infer authenticated bot identity from a user-agent label.

<a id="crawl-waste-patterns"></a>
## Crawl waste patterns

Common crawl-waste candidates include faceted URL explosions, sort/order variants, internal redirects,
soft 404s, expired inventory still presented as live, duplicate paths, calendar traps, parameter loops, and blocked resources needed
for rendering.

FACT: Expected `404`/`410` responses are not a site-wide ranking defect. Already-known `404` URLs do not meaningfully drain crawl budget. Remove deleted URLs from sitemaps, allow crawlers to see the status, and redirect only to a relevant replacement, not indiscriminately to the home page. [Crawling-error troubleshooting](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors)

FACT: `noindex` is not a crawl-saving mechanism because Google must fetch it. A robots block cannot guarantee deindexing; temporary blocking does not automatically redistribute crawling to important pages. [Crawl-budget guidance](https://developers.google.com/crawling/docs/crawl-budget) and [robots introduction](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

<a id="crawl-priority-map"></a>
## Crawl priority map

Map crawl evidence to business-priority templates. The goal is not fewer crawled URLs; it is reliable crawling
of canonical, indexable, revenue or mission-critical pages.

ANALYSIS: Track a fixed cohort's last crawl, last significant update, response outcome, and indexed-state evidence. Define success as improved coverage or timeliness for that cohort with acceptable server load. Before blaming a traffic drop on crawling, check seasonality and differences by page, country, device, and search appearance. [Traffic-drop investigation](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops)
