# Local, Ecommerce, and Programmatic Reference Pack

- Owner: SEO E-commerce Agent
- Last verified: 2026-12-10
- Freshness class: quarterly
- Verification evidence: [December 10 review](../reference-refresh-2026-12-10.json)

FACT denotes Level 1 primary-source guidance. ANALYSIS denotes Level 3 operating recommendations; these are not promises of ranking or revenue.

## Primary sources

- [cm01: Ecommerce SEO overview](https://developers.google.com/search/docs/specialty/ecommerce)
- [cm02: LocalBusiness structured data](https://developers.google.com/search/docs/appearance/structured-data/local-business)
- [cm03: Google Search spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- [cm04: Business Profile representation guidelines](https://support.google.com/business/answer/3038177)
- [cm05: Product structured data overview](https://developers.google.com/search/docs/appearance/structured-data/product)
- [cm24: Faceted navigation](https://developers.google.com/crawling/docs/faceted-navigation)

<a id="local-seo"></a>
## Local SEO

Resolve business identity, location or service-area scope, and source tier before comparing NAP or local landing pages. LocalBusiness markup must match visible facts.

**FACT:** Google's LocalBusiness feature requires a business name and physical address. Business Profile eligibility is a separate policy decision. [cm02], [cm04]

**ANALYSIS:** Keep a location evidence record containing the business-approved identity, customer-facing address or service area, opening hours, source URL, retrieval date and approver. Do not publish a private residential address merely to satisfy markup requirements. Escalate an eligibility conflict before recommending a feature.

<a id="ecommerce-merchant"></a>
## Ecommerce and merchant data

Coordinate site structure, product data, structured data, URL design, reviews, pagination, and merchant feeds. Provider and feed states remain distinct from page evidence.

**FACT:** Product snippets address pages including non-purchasable product reviews; merchant listings address pages where customers can purchase. Their requirements overlap but are not interchangeable. [cm05]

**ANALYSIS:** Select the intended feature first. For sampled products, retain the landing-page URL, SKU, price/currency, stock state, visible delivery terms, markup observation and separately authorized feed status. Report mismatches by field and observation time; a valid page does not prove feed acceptance.

<a id="programmatic-seo"></a>
## Programmatic SEO

Scaled pages require user value, unique decision-useful information, crawl and index controls, monitoring, and rollback. Avoid doorway patterns and fabricated local relevance.

**FACT:** Producing many pages primarily to manipulate rankings without helping users can violate scaled-content policy; doorway pages are also prohibited. [cm03]

**ANALYSIS:** Approve one representative template and its real data dependencies before expanding. Set a pilot cohort, content owner, quality sample and rollback trigger. Stop expansion when records lack inventory, local service evidence or meaningful answers. Page count alone is neither an objective nor proof of value.

<a id="faceted-navigation"></a>
## Faceted navigation

Control crawlable combinations, canonical strategy, internal linking, and index eligibility. Do not apply one rule blindly across all inventory and demand patterns.

**FACT:** Google recommends preventing crawl of facets that need no search presence. For crawlable facets, keep filter ordering consistent; empty, duplicate or nonsensical combinations and nonexistent pagination URLs should return HTTP 404 at the requested URL. [cm24]

**ANALYSIS:** Maintain an explicit decision table for useful demand-led landing pages, navigation-only filters and invalid combinations. Verify that approved product discovery paths still work after a restriction. Use the technical pack's separate crawl/index checks before release; do not treat a canonical hint as a guaranteed crawl budget control.

[cm01]: https://developers.google.com/search/docs/specialty/ecommerce
[cm02]: https://developers.google.com/search/docs/appearance/structured-data/local-business
[cm03]: https://developers.google.com/search/docs/essentials/spam-policies
[cm04]: https://support.google.com/business/answer/3038177
[cm05]: https://developers.google.com/search/docs/appearance/structured-data/product
[cm24]: https://developers.google.com/crawling/docs/faceted-navigation
