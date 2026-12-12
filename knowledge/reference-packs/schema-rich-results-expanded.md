# Schema and Rich Results Expanded Reference Pack

- Owner: Senior SEO Engineer Agent
- Last verified: 2026-12-10
- Freshness class: quarterly
- Verification evidence: [December 10 review](../reference-refresh-2026-12-10.json)
- Evidence posture: supported structured-data syntax is necessary but not sufficient for rich results; JSON-LD is recommended, not the only supported format.

FACT denotes Level 1 primary-source guidance. ANALYSIS denotes Level 3 operating recommendations; these are not promises of ranking or revenue.

## Primary sources

- [cm06: Structured data introduction](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)
- [cm07: Supported structured data gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery)
- [cm08: Structured data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)
- [cm19: Review snippets](https://developers.google.com/search/docs/appearance/structured-data/review-snippet)
- [cm20: Google Search documentation updates](https://developers.google.com/search/updates)
- [cm29: Schema.org FAQPage](https://schema.org/FAQPage)

<a id="schema-eligibility"></a>
## Schema eligibility

Schema must describe visible page content, satisfy feature-specific requirements, and avoid marking up claims, reviews, products, jobs, events, or organizations that are not actually present.

**FACT:** Google supports JSON-LD, Microdata and RDFa. Its supported-feature gallery and feature-specific requirements determine rich-result eligibility; general vocabulary validity alone does not establish that eligibility. [cm08], [cm07]

**FACT:** Google ended FAQ rich results on May 7, 2026 and removed their documentation in June. The former FAQ documentation redirects to the update log. Schema.org still defines FAQPage. [cm20], [cm29]

**ANALYSIS:** Maintain distinct outcomes for vocabulary validity, active Google support, feature eligibility and observed appearance. Retire any promise of FAQ rich results, including the older government/health-only exception. Preserve useful visible questions and answers. Do not automatically remove valid semantic markup used by another consumer solely because Google retired a display feature.

**FACT:** A LocalBusiness or Organization cannot obtain review stars from reviews about itself that it controls, including an embedded review widget. [cm19]

**ANALYSIS:** Before generating markup, record the page's real entity, desired feature, source facts and current support URL. Missing evidence is a blocker for the proposed claim, never permission to fabricate a review, product, job, event, rating or organization.

<a id="rich-result-validation"></a>
## Rich result validation

Validate syntax, required properties, policy eligibility, rendered-page presence, and Search Console enhancement feedback separately. Rich-result appearance is not guaranteed.

**FACT:** Automated testing cannot establish all quality-policy requirements, and valid markup does not guarantee display. Google recommends testing with the Rich Results Test and URL Inspection while keeping intended pages accessible. [cm08]

**ANALYSIS:** For each changed template, retain a raw/rendered sample, feature-specific required-field result, visible-fact comparison and URL Inspection outcome when authorized access exists. Classify errors separately from recommendations. Save the test date and target URL; retest after material CMS or template changes. Do not report a missing enhancement report or an unrun live inspection as a pass.

**Validation:** A release recommendation needs a feature-support decision and evidence for every claimed property. External deployment, recrawl requests and account actions keep their existing approval requirements. Recheck current feature support before promising a client-facing appearance.

[cm06]: https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
[cm07]: https://developers.google.com/search/docs/appearance/structured-data/search-gallery
[cm08]: https://developers.google.com/search/docs/appearance/structured-data/sd-policies
[cm19]: https://developers.google.com/search/docs/appearance/structured-data/review-snippet
[cm20]: https://developers.google.com/search/updates
[cm29]: https://schema.org/FAQPage
