# Technical Search Reference Pack

- Owner: SEO Technical Agent
- Last verified: 2026-12-10
- Freshness class: quarterly
- Verification evidence: [December 2026 source review](../reference-refresh-2026-12-10.json)

## Primary sources

- https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
- https://developers.google.com/search/docs/crawling-indexing/robots/intro
- https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview
- https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
- https://developers.google.com/search/docs/crawling-indexing/301-redirects
- https://developers.google.com/search/docs/specialty/international/localized-versions
- https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
- https://developers.google.com/search/docs/appearance/core-web-vitals
- https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag
- https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
- https://web.dev/articles/vitals

<a id="crawling-indexing"></a>
## Crawling and indexing

Separate discovery, fetch, render, canonical selection, and indexing evidence. A discovered URL is not automatically fetched, rendered, indexed, or selected as canonical.

ANALYSIS: Record the inspected URL, final URL, retrieval time, evidence type, and missing checkpoints. A successful local fetch does not prove that Google has indexed the page. Distinguish intended exclusions from accidental blocks before recommending changes.

<a id="javascript-rendering"></a>
## JavaScript rendering

Treat crawling, rendering, and indexing as distinct phases. Inspect rendered HTML and HTTP status codes rather than assuming client-side execution succeeded.

FACT: Google may skip JavaScript when the original HTML contains `noindex`; removing it during hydration is unreliable. Crawlable navigation uses links with `href`, not fragment-only application routes. [JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)

<a id="robots-sitemaps"></a>
## Robots and sitemaps

robots.txt controls crawling, not guaranteed index removal. Sitemaps are discovery hints and should contain canonical, indexable URLs with accurate metadata.

FACT: Google must be allowed to fetch a page to read its robots meta or `X-Robots-Tag` directives. Do not combine a crawl block with an expectation that Google will see a newly added `noindex`. [Robots specifications](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)

FACT: Sitemap `lastmod` must describe a significant page change. A date alone is valid; a timestamp requires a time-zone offset. Avoid typographic quotes when editing XML. [Sitemap construction](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)

<a id="canonicals-redirects"></a>
## Canonicals and redirects

Canonical annotations are signals, not commands. Prefer permanent server-side redirects for durable moves and preserve evidence about redirect chains.

FACT: Redirects and canonical annotations are strong canonicalization signals; sitemap inclusion is weaker. Align the preferred destination across those signals. Use `301` or `308` for a permanent move and an appropriate temporary redirect for a temporary detour. [Canonicalization](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) and [redirects](https://developers.google.com/search/docs/crawling-indexing/301-redirects)

<a id="hreflang-localization"></a>
## Hreflang and localization

Localized alternates need valid language or region codes, reciprocal relationships, and canonical alignment.

ANALYSIS: Audit the entire locale cluster with the [international pack](international-hreflang-expanded.md#hreflang-cluster-integrity), including destinations after redirects, instead of accepting a syntactically valid tag on one page.

<a id="structured-data"></a>
## Structured data

Markup must describe visible content and follow feature-specific guidance. Valid syntax does not guarantee rich-result eligibility.

ANALYSIS: Save the feature tested, exact page version, errors, and warnings. Keep syntax validation, policy eligibility, and observed Search appearance as separate results.

<a id="core-web-vitals"></a>
## Core Web Vitals

Keep field and lab evidence separate. No single metric is a complete ranking explanation.

FACT: Assess LCP at 2.5 seconds or less, INP at 200 milliseconds or less, and CLS at 0.1 or less at the 75th percentile, separating mobile and desktop. [Web Vitals](https://web.dev/articles/vitals)

ANALYSIS: Label absent field data as unavailable. A Lighthouse score or one lab run must not be reported as a measured field pass, a guaranteed ranking improvement, or proof of causation.
