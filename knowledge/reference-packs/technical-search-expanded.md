# Technical Search Expanded Reference Pack

- Owner: SEO Technical Agent
- Last verified: 2026-12-10
- Freshness class: quarterly
- Evidence posture: use official search documentation, crawl/render exports, server logs, and field data before recommendations.
- Verification evidence: [December 2026 source review](../reference-refresh-2026-12-10.json)

## Primary sources

- https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
- https://developers.google.com/search/docs/crawling-indexing/robots/intro
- https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview
- https://developers.google.com/search/docs/appearance/core-web-vitals
- https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors

<a id="technical-triage-sequence"></a>
## Technical triage sequence

Verify URL discovery, crawl permission, HTTP status, canonical selection, renderability, indexability, structured data eligibility, and performance as separate checkpoints. Do not collapse them into one "SEO health" label.

FACT: Google checks robots permissions at redirect hops. If a destination is blocked, Search Console can report the original URL as blocked too. [Crawling-error troubleshooting](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors)

ANALYSIS: Use this evidence sequence for each affected template:

1. Record the intended indexing state and a representative URL set, including successful and failing examples.
2. Compare the initial response, redirect destinations, headers, and rendered page. Identify the first demonstrated failure instead of treating every downstream symptom as an independent cause.
3. Compare important text and navigation in raw and rendered HTML. Record inaccessible resources and errors without assuming that missing evidence proves a page defect.
4. Check the sitemap entry and canonical destination against the business-approved URL inventory.
5. Keep URL Inspection evidence and field-performance evidence separate from the audit crawler's observations.

<a id="technical-fix-priority"></a>
## Technical fix priority

Prioritize defects that block crawling, indexing, canonical consolidation, rendering, or conversion-critical performance before cosmetic warnings. Severity requires affected URL count, template scope, business value, and confidence.

ANALYSIS: A repair recommendation must identify the expected behavior, evidence supporting the diagnosis, affected template, owner, acceptance check, and rollback condition. Test a small representative set after a change before extending it to an entire site. Record intended exclusions as intentional, not failed SEO checks.

FACT: Sitemaps help discovery but neither their inclusion nor removal guarantees indexing outcomes. [Sitemap overview](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview)

ANALYSIS: Escalate a site-wide accidental block or an unavailable critical template before fine-tuning scores. Use performance diagnostics to identify likely bottlenecks, then compare field data over an appropriate period; do not equate a faster test run with a confirmed ranking gain.
