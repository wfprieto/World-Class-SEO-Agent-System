# Framework SEO Implementation Expanded Reference Pack

- Owner: Senior SEO Engineer Agent
- Last verified: 2026-12-10
- Freshness class: quarterly
- Evidence posture: framework implementation notes are advisory until mapped to the target stack, runtime, deployment mode, and generated HTML.
- Verification evidence: [December 2026 source review](../reference-refresh-2026-12-10.json)

## Primary sources

- https://nextjs.org/docs/app/api-reference/functions/generate-metadata
- https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
- https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview
- https://developers.google.com/search/docs/crawling-indexing/robots/intro
- https://developers.google.com/search/apis/indexing-api/v3/quickstart
- https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
- https://developers.google.com/search/docs/crawling-indexing/sitemaps/large-sitemaps

<a id="framework-metadata-boundary"></a>
## Framework metadata boundary

Framework libraries can help generate metadata and JSON-LD, but the SEO system must validate the rendered output, not the component intent. For Next.js App Router projects, prefer native metadata generation for standard title, description, canonical, robots, and social tags, then use JSON-LD helpers only where they produce valid structured data for the page type.

Do not assume a framework package fixes duplicate titles, missing canonical URLs, stale product data, or weak content. The Senior SEO Engineer Agent must inspect final HTML, response status, canonical destination, robots directives, and structured-data validation results.

FACT: Current Next.js documentation limits `metadata` and `generateMetadata` exports to Server Components and does not permit both in one route segment. Dynamic metadata can stream after the initial response; HTML-limited bots receive blocking metadata. `viewport`/`generateViewport` replace the deprecated viewport fields on `metadata`. [Next.js metadata API](https://nextjs.org/docs/app/api-reference/functions/generate-metadata)

ANALYSIS: Record the installed framework version before applying current documentation. Validate metadata using both completed DOM evidence and the delivery behavior for the intended consumer. Do not disable streaming or change bot handling merely to satisfy a source-only checker; investigate the actual missing signal and performance tradeoff first.

<a id="structured-data-component-gate"></a>
## Structured data component gate

Structured-data components are implementation conveniences, not proof of eligibility. Before recommending generated schema, verify page type, required and recommended properties, visible-content alignment, canonical URL consistency, image availability, date freshness, and policy eligibility. Invalid or misleading schema must be removed or corrected rather than hidden behind a helper component.

When multiple page templates share one schema helper, test representative pages from each template, including missing optional fields, empty arrays, multiple authors, out-of-stock products, events, local pages, and paginated or filtered pages.

ANALYSIS: Compare the generated object with the rendered page and feature-specific Google requirements. Treat a helper upgrade as an implementation change requiring output review, not as evidence that previously unsupported rich results are now available.

<a id="sitemap-generation-patterns"></a>
## Sitemap generation patterns

Sitemap tooling should match the deployment model. Static builds may generate sitemaps after build; server-side or frequently changing applications may require dynamic sitemap endpoints or scheduled generation. Large sites should use sitemap indexes, stable shard boundaries, canonical-only URL inclusion, lastmod discipline, and separate treatment for image, video, news, and hreflang alternates where applicable.

Robots.txt should point to the sitemap index or canonical sitemap locations without duplicating every child sitemap unless there is a specific operational reason. Sitemaps are discovery hints, not indexing guarantees.

FACT: Split sitemaps above 50,000 URLs or 50 MB uncompressed. Use UTF-8 and absolute URLs. Google does not accept HTML navigation pages as submitted sitemaps, and sitemap indexes cannot reference other indexes. [Sitemap construction](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) and [index rules](https://developers.google.com/search/docs/crawling-indexing/sitemaps/large-sitemaps)

ANALYSIS: Validate generated XML after the actual build or endpoint response. Include date-only and offset-bearing `lastmod` examples, deleted URLs, shard boundaries, and escaping in acceptance checks. Use actual significant content updates, not every deployment time, as the modification signal.

<a id="adapter-hardening-patterns"></a>
## Adapter hardening patterns

Live adapters and crawler-style integrations must use explicit credential gates, budget gates, bounded concurrency, timeout limits, retry/backoff for retryable failures, URL safety validation, robots or policy awareness where applicable, and structured missing-evidence states. Indexing API adapters must also enforce eligibility gates: the Google Indexing API is not a generic ranking lever and is restricted to supported content types.

FACT: Indexing API eligibility is limited to `JobPosting` pages or `BroadcastEvent` embedded in `VideoObject`. A notification receipt establishes receipt, not indexing or ranking. [Indexing API quickstart](https://developers.google.com/search/apis/indexing-api/v3/quickstart)

ANALYSIS: Keep API eligibility separate from authorization to submit. A knowledge refresh does not enable live execution, increase request budgets, bypass URL safety, or authorize publication.

Broken-link and redirect checks should account for relative URLs, base URLs, compression, redirects, authentication boundaries, nofollow/noindex directives, robots exclusions, non-HTML resources, and paused or resumable queues. A single tool failure must not erase other evidence gathered in the same audit.
