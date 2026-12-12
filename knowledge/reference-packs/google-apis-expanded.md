# Google APIs Expanded Reference Pack

- Owner: SEO Diagnostic Infrastructure Agent
- Last verified: 2026-12-10
- Freshness class: quarterly
- Evidence posture: treat API exports as scoped evidence; distinguish sampling, row limits, thresholding, incomplete dates, and unavailable dimensions.
- Verification evidence: [December 2026 source review](../reference-refresh-2026-12-10.json)

## Primary sources

- https://developers.google.com/webmaster-tools/v1/searchanalytics/query
- https://developers.google.com/analytics/devguides/reporting/data/v1
- https://developers.google.com/speed/docs/insights/v5/get-started
- https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms
- https://developers.google.com/analytics/devguides/reporting/data/v1/rest/v1beta/ResponseMetaData
- https://developers.google.com/analytics/devguides/reporting/data/v1/quotas
- https://developer.chrome.com/docs/crux/api

<a id="api-scope-and-sampling"></a>
## API scope and sampling

Before interpreting API data, record property, date range, filters, dimensions, row limits, quota errors, sampling or thresholding notes, and pagination status.

FACT: Search Analytics returns top rows rather than guaranteeing every row. `rowLimit` is 1-25,000 and pagination uses `startRow`; pagination alone does not prove completeness. Dates use Pacific time, and `dataState` distinguishes final from fresh or partial data. Retain incomplete-period metadata. [Search Analytics query](https://developers.google.com/webmaster-tools/v1/searchanalytics/query)

FACT: On December 9, 2026, Google added generative-AI and platform-property API reporting. `scope=generativeAi` supports `web`, `webMultimodal`, and `discover`, with history from May 18, 2026. It returns clicks, impressions, and CTR, without query-level breakdowns or average position. Platform properties use the `siteUrl` from `sites.list`; their history starts at property verification. [Official release](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms)

ANALYSIS: Store `type` and `scope` in the dataset identity. Do not add the generative-AI subset to an overall total that already includes it. Check adapter support and actual response fields before promising a new report; documentation of availability is not a live credential or integration test. Absence of an unsupported metric is not zero performance.

FACT, REPOSITORY: At the reviewed base, `GoogleSearchConsoleAdapter.query` ignores unknown keyword arguments, does not send `scope`, and excludes `webMultimodal` from its allowed search types. Passing `scope=generativeAi` to that adapter does not produce an AI-only request. [Adapter implementation](../../integrations/google/gsc.py)

ANALYSIS: Keep existing adapter output labeled according to the request actually sent. Adding the provider's new reporting features requires a separate implementation with request, response, authorization, and limit validation. Do not bypass current allowlists or relabel existing overall data as generative-AI-only.

FACT: The GA4 Data API supports Analytics report data, not legacy Universal Analytics. Response metadata can expose sampling, high-cardinality aggregation, thresholding, timezone, currency, and empty-report reasons. `subjectToThresholding=true` does not necessarily mean rows were removed. [Data API overview](https://developers.google.com/analytics/devguides/reporting/data/v1) and [response metadata](https://developers.google.com/analytics/devguides/reporting/data/v1/rest/v1beta/ResponseMetaData)

FACT: GA4 quotas apply to properties and requests, with token costs affected by query complexity. `returnPropertyQuota=true` returns quota status. [Quota documentation](https://developers.google.com/analytics/devguides/reporting/data/v1/quotas)

ANALYSIS: Preserve quota and permission failures as unavailable evidence. Keep existing credential, budget, concurrency, timeout, and retry limits. Do not replace an API error or a thresholded result with a fabricated zero.

<a id="diagnostic-join-rules"></a>
## Diagnostic join rules

Join GSC, GA4, crawl, log, and performance data only when URL normalization, date windows, device types, and country filters are explicit.

FACT: PageSpeed Insights documentation announces planned removal of embedded CrUX field data and recommends the CrUX API or History API instead; it does not state a removal date. [PageSpeed API guidance](https://developers.google.com/speed/docs/insights/v5/get-started)

FACT: The CrUX API distinguishes page and origin requests and exposes the collection period. Its 28-day window is an aggregation period, not proof that a new page contributed observations for every day. [CrUX API](https://developer.chrome.com/docs/crux/api)

ANALYSIS: Record page-versus-origin scope, form factor, collection period, metric, and percentile. Label origin fallback explicitly and retain lab diagnostics separately. Document each join's grain and unmatched rows; neither GSC clicks nor a search-impression count is interchangeable with GA4 sessions, revenue, or a controlled causal measurement.
