# Head Metadata Expanded Reference Pack

- Owner: SEO Technical Agent
- Last verified: 2026-12-10
- Freshness class: quarterly
- Evidence posture: treat final rendered head, response headers, and visible page purpose as the evidence source.
- Verification evidence: [December 2026 source review](../reference-refresh-2026-12-10.json)

## Primary sources

- https://developers.google.com/search/docs/appearance/title-link
- https://developers.google.com/search/docs/appearance/snippet
- https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/viewport
- https://ogp.me/
- https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag

<a id="minimum-head-evidence"></a>
## Minimum head evidence

Technical audits should inspect the final head evidence, not only source templates. Record title,
description, canonical, viewport, charset, robots directives, Open Graph metadata, Twitter metadata,
and deprecated tags separately.

FACT: Robots controls can appear in HTTP headers as well as HTML; Google must crawl the resource to see them. [Robots specifications](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)

ANALYSIS: Compare initial HTML, completed DOM, and response headers for conflicts. Record the delivery mode and crawler capability before treating metadata outside the initial head as missing; consult the [framework pack](framework-seo-implementation-expanded.md#framework-metadata-boundary) for streamed metadata.

FACT: A responsive viewport uses device width. Disabling user zoom can prevent people with low vision from reading the page. [MDN viewport reference](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/viewport)

<a id="snippet-and-title-quality"></a>
## Snippet and title quality

Title and description work is advisory until it is tied to page purpose and visible content. Search
engines may rewrite snippets, but missing, duplicate, generic, or misleading metadata still indicates
template quality risk.

FACT: Google sets no fixed character maximum for titles or descriptions; displayed results may be truncated for device width. Title links and snippets can be generated from other page signals, and a snippet can vary with the query. [Title guidance](https://developers.google.com/search/docs/appearance/title-link) and [snippet guidance](https://developers.google.com/search/docs/appearance/snippet)

ANALYSIS: Treat character-count targets as editorial conventions. Evaluate meaning, distinctness, visible-content accuracy, and observed result quality. Compare performance by query and page before attributing changes to a metadata edit.

<a id="head-social-preview"></a>
## Social preview metadata

Open Graph and Twitter metadata do not create rankings by themselves. They are useful when pages are
shared, cited, embedded, or reused by tools that need a clean preview.

FACT: Open Graph specifies `og:title`, `og:type`, `og:image`, and `og:url` as core properties, and recommends `og:image:alt` when an image is supplied. [Open Graph protocol](https://ogp.me/)

ANALYSIS: Check the preview asset's availability and intended crop as well as the tags. Record the platform and preview observation; a valid Open Graph object is not a guarantee of how every service will display it.

<a id="head-deprecated-noise"></a>
## Deprecated head noise

Deprecated or low-value metadata should not be maintained as SEO work unless another documented system
requires it. Keep deterministic rules focused on observable risk and remove legacy noise.

ANALYSIS: Separate unsupported SEO claims from metadata used by other consumers. Before removing a tag, identify its documented owner and purpose. Keep changes reviewable and avoid deleting accessibility, verification, or application metadata because an SEO checker does not use it.
