# SXO and CRO Expanded Reference Pack

- Owner: SEO CRO Agent
- Last verified: 2026-12-10
- Freshness class: quarterly
- Verification evidence: [December 10 review](../reference-refresh-2026-12-10.json)
- Evidence posture: tie recommendations to intent, behavior evidence, accessibility, and measurable conversion events.

FACT denotes Level 1 primary-source guidance. ANALYSIS denotes Level 3 operating recommendations; these are not promises of ranking or revenue.

## Primary sources

- [cm11: SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- [cm09: Search Console and Analytics comparison](https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console)
- [cm12: WCAG overview](https://www.w3.org/WAI/standards-guidelines/wcag/)
- [cm21: Search-compatible website testing](https://developers.google.com/search/docs/crawling-indexing/website-testing)
- [cm22: WAI Easy Checks](https://www.w3.org/WAI/test-evaluate/preliminary/)

<a id="intent-to-action-match"></a>
## Intent to action match

Search intent should determine the page's next action. Informational pages may need guides, comparison pages need proof and alternatives, and transactional pages need trust, clarity, friction reduction, and visible calls to action.

**FACT:** WCAG provides testable success criteria with A, AA and AAA conformance levels. WAI's quick checks examine only part of accessibility and cannot certify complete conformance. [cm12], [cm22]

**ANALYSIS:** Define the user's task before changing the page. Check that the offer, price conditions, contact method and next step answer that task. Include keyboard navigation, visible focus, labeled fields, understandable errors, text resizing and media alternatives in review, then arrange fuller testing for the required conformance scope. Do not label an automated score or brief visual review as accessibility certification.

**FACT:** Google's testing guidance requires avoiding cloaking, keeping alternate test URLs canonicalized appropriately and ending experiments when sufficient evidence has been collected. [cm21]

**ANALYSIS:** Specify the target action, event definition and failure guardrails before launch. A larger button-click count is not a qualified lead when the form fails or the user receives misleading terms. Preserve privacy, consent, accessibility and page-indexability safeguards while experimenting.

<a id="seo-cro-measurement"></a>
## SEO CRO measurement

Measure both search progress and business action. A ranking gain without qualified action is incomplete; a conversion lift without search evidence may belong to CRO rather than SEO.

**FACT:** Analytics describes on-site interaction while Search Console describes search exposure and clicks; their totals need not match. [cm09]

**ANALYSIS:** Use a measurement chain with separately named denominators: eligible search impressions, clicks, measured sessions, qualified actions and verified business outcomes. Record missing tracking, consent exclusions, duplicate events and lead-quality rules. Segment by landing-page intent, device and relevant market before interpreting aggregate movement.

**ANALYSIS:** Document the primary metric, assignment unit, comparison group, minimum worthwhile change and stopping rule. Report sample size and uncertainty, including an inconclusive result when the data cannot support a decision. Guard against changing multiple definitions mid-test or declaring success after repeatedly checking for a favorable result.

**Validation:** Require an observed working action, a recorded event with consent respected, stable denominators, and a matching business outcome where available. Treat lifts as measured associations until the design supports causation. Do not promise an organic ranking benefit from a conversion-rate change alone.

[cm11]: https://developers.google.com/search/docs/fundamentals/seo-starter-guide
[cm09]: https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console
[cm12]: https://www.w3.org/WAI/standards-guidelines/wcag/
[cm21]: https://developers.google.com/search/docs/crawling-indexing/website-testing
[cm22]: https://www.w3.org/WAI/test-evaluate/preliminary/
