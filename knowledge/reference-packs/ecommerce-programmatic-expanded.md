# Ecommerce and Programmatic Expanded Reference Pack

- Owner: SEO E-commerce Agent
- Last verified: 2026-12-10
- Freshness class: quarterly
- Verification evidence: [December 10 review](../reference-refresh-2026-12-10.json)
- Evidence posture: validate template uniqueness, product facts, merchant data, indexability, and thin-content risk.

FACT denotes Level 1 primary-source guidance. ANALYSIS denotes Level 3 operating recommendations; these are not promises of ranking or revenue.

## Primary sources

- [cm01: Ecommerce SEO overview](https://developers.google.com/search/docs/specialty/ecommerce)
- [cm05: Product structured data overview](https://developers.google.com/search/docs/appearance/structured-data/product)
- [cm03: Google Search spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- [cm15: Product variants](https://developers.google.com/search/docs/appearance/structured-data/product-variants)
- [cm16: Ecommerce navigation](https://developers.google.com/search/docs/specialty/ecommerce/help-google-understand-your-ecommerce-site-structure)
- [cm17: Pagination](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading)
- [cm25: Merchant listing requirements](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing)
- [cm26: Merchant return policies](https://developers.google.com/search/docs/appearance/structured-data/return-policy)
- [cm27: Product snippet requirements](https://developers.google.com/search/docs/appearance/structured-data/product-snippet)

<a id="template-uniqueness"></a>
## Template uniqueness

Programmatic and ecommerce pages need unique, useful content at scale: real inventory, specs, pricing context, availability, comparisons, reviews where valid, and page-specific answers.

**FACT:** Crawlable links should connect categories to products; Googlebot generally does not submit internal search forms. Paginated pages need their own URLs and canonicals, not blanket canonicalization to page one. [cm16], [cm17]

**ANALYSIS:** Sample high-value products, deep pagination, depleted inventory, variants and recently changed records. Verify that navigation reaches each intended item without requiring a search form or discretionary user interaction. A generated description must add verified decision value; another city name or adjective does not create it. Use the programmatic governance gate before scaling templates.

**FACT:** Product variants can use ProductGroup with variesBy, hasVariant and productGroupID. Variants require unique identifiers and directly selectable URLs. Single-page variant groups have one group canonical; multi-page groups need self-contained markup on each page rather than a blanket group-canonical rule. [cm15]

**ANALYSIS:** Test a deep link with a specific size or color and confirm it selects the intended purchasable item. Preserve valid distinctions between variants when planning canonicals, inventory reporting and deduplication.

<a id="merchant-data-consistency"></a>
## Merchant data consistency

Product page claims, structured data, feeds, images, availability, shipping, returns, and pricing should agree. Conflicts reduce trust and create reporting noise.

**FACT:** Check merchant-listing requirements for purchasable pages and product-snippet requirements for editorial reviews. Product markup in initial HTML is recommended for shopping; dynamically generated markup can make price and availability crawling less reliable. [cm25], [cm27], [cm15]

**FACT:** A standard return policy can sit under Organization.hasMerchantReturnPolicy; an Offer can express a product-specific override, with a narrower supported property set. [cm26]

**ANALYSIS:** Retain a time-stamped comparison of visible product facts, raw/rendered markup and authorized merchant data. Include variant ID, currency, sale validity, stock, delivery and return conditions. Flag conflicting values for the merchant to resolve; never invent a discount, rating, certification, GTIN or delivery promise to complete a field. Inspect representative mobile and desktop output after deployment.

**Validation:** Preserve the intended shopping feature, URL cohort, observation times, conflicts, owner and rollback decision. Test syntax and feature eligibility separately. Mark an unavailable feed as unavailable, not consistent. A passing sample supports that sample and template, not an unobserved catalog-wide guarantee.

[cm01]: https://developers.google.com/search/docs/specialty/ecommerce
[cm05]: https://developers.google.com/search/docs/appearance/structured-data/product
[cm03]: https://developers.google.com/search/docs/essentials/spam-policies
[cm15]: https://developers.google.com/search/docs/appearance/structured-data/product-variants
[cm16]: https://developers.google.com/search/docs/specialty/ecommerce/help-google-understand-your-ecommerce-site-structure
[cm17]: https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading
[cm25]: https://developers.google.com/search/docs/appearance/structured-data/merchant-listing
[cm26]: https://developers.google.com/search/docs/appearance/structured-data/return-policy
[cm27]: https://developers.google.com/search/docs/appearance/structured-data/product-snippet
