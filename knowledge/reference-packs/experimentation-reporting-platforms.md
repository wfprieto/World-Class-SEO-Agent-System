# Experimentation, Reporting, and Platform Reference Pack

- Owner: SEO Research and Development Agent
- Last verified: 2026-12-10
- Freshness class: quarterly
- Verification evidence: [December 10 review](../reference-refresh-2026-12-10.json)

FACT denotes Level 1 primary-source guidance. ANALYSIS denotes Level 3 operating recommendations; these are not promises of ranking or revenue.

## Primary sources

- [cm09: Search Console and Analytics comparison](https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console)
- [cm10: Debugging Search traffic drops](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops)
- [cm11: SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- [cm21: Search-compatible website testing](https://developers.google.com/search/docs/crawling-indexing/website-testing)
- [cm23: Generative AI performance report for Search](https://support.google.com/webmasters/answer/16984139)
- [cm28: December 1 generative AI reporting announcement](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights)

<a id="experimentation"></a>
## Search experimentation

Define hypothesis, unit, exposure, guardrails, duration, interference risks, and stopping rules before interpreting results. Before-after movement does not establish causation.

**FACT:** Google disallows cloaking during tests. For multiple test URLs, use canonicals toward the original; use temporary 302 redirects for experiment routing and remove experiment artifacts when the test ends. [cm21]

**ANALYSIS:** Log template, release, consent and attribution changes alongside the experiment. Select a comparison cohort before launch and preserve the planned evaluation window. Report uncertainty, low power and concurrent ranking or demand changes; do not claim lift simply because the post-launch line rose.

<a id="reporting-forecasting"></a>
## Reporting and forecasting

Preserve source dates, scope, uncertainty, seasonality, denominator changes, and model assumptions. Forecasts are scenarios, not guaranteed outcomes.

**FACT:** Search Console clicks and Analytics sessions measure different activity. Canonical attribution, time zones, tag coverage and consent can explain discrepancies. Compare equivalent Google organic scope and filters instead of forcing totals to agree. [cm09]

**FACT:** The dedicated Search generative AI report covers AI Overviews and AI Mode with clicks, impressions and CTR; Search Labs and Gemini-app data are excluded. These data are also included within Web performance, so adding both totals double counts. Chart/table aggregation can differ, and preliminary values may change. [cm23]

**FACT:** December 1 guidance adds AI query groups and impression-share ranges, initially for a subset of properties. Individual queries remain private; share is bucketed and needs more than 100 impressions. [cm28]

**ANALYSIS:** State which report, scope, property, filters and extraction date produced each metric. Keep overall and generative-only views separate. Compare business outcomes with a documented attribution method; neither impressions nor a citation alone proves revenue.

<a id="api-limitations"></a>
## API limitations

Record quotas, pagination, sampling, thresholding, missing rows, anonymization, and provider-specific semantics. Missing permission or configuration must not become empty success.

**FACT:** The generative AI report may be absent when impressions are insufficient. In its download, unavailable display values can become zeros. [cm23]

**ANALYSIS:** Preserve an explicit availability flag rather than interpreting every export zero as measured absence. Follow the [Google APIs pack](google-apis-expanded.md) for current generative-AI API scope and supported dimensions; this guidance refresh does not prove that a local adapter implements them. Retain request parameters and provider errors. Do not label an unimplemented connector as a completed pull.

<a id="cms-frameworks"></a>
## CMS and framework patterns

Diagnose generated HTTP and rendered output rather than assuming platform behavior. Defaults, plugins, themes, and deployment layers can change SEO-critical output.

**ANALYSIS:** Capture a representative URL before and after a template release. Record status, index controls, canonical, content and structured-data changes with the exact build or configuration reference. Keep performance diagnoses distinct from guesses about a framework brand.

<a id="drift-observability"></a>
## Drift and observability

Use compatible baselines, integrity checks, schema versions, bounded retention, and explicit severity rules. Missing history is insufficient evidence, not no change.

**FACT:** Traffic-drop diagnosis includes data anomalies, crawl/index faults, policy problems, ranking changes and seasonality; small position shifts do not justify drastic edits. [cm10]

**ANALYSIS:** Triage collection problems before recommending page changes. Compare like-for-like cohorts and calendar periods, annotate releases and external events, and document which explanations remain hypotheses. Escalate material regressions with an owner and rollback plan.

[cm09]: https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console
[cm10]: https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops
[cm11]: https://developers.google.com/search/docs/fundamentals/seo-starter-guide
[cm21]: https://developers.google.com/search/docs/crawling-indexing/website-testing
[cm23]: https://support.google.com/webmasters/answer/16984139
[cm28]: https://developers.google.com/search/blog/2026/12/search-generative-ai-insights
