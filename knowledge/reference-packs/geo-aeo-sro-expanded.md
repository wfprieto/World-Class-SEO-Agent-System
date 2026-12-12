# GEO, AEO, and SRO Expanded Reference Pack

- Owner: GEO / AIO Optimization Agent
- Last verified: 2026-12-10
- Freshness class: quarterly
- Evidence posture: AI-search visibility must be observed by platform, prompt, date, market, and citation state. Treat SRO/AEO heuristics as advisory unless verified by platform-owned evidence.
- Verification evidence: [December 2026 review](../reference-refresh-2026-12-10.json)

## Primary sources

- https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- https://developers.openai.com/api/docs/bots
- https://docs.perplexity.ai/docs/resources/perplexity-crawlers
- https://developers.google.com/search/blog/2026/12/search-generative-ai-insights

<a id="sro-evidence-pipeline"></a>
## SRO evidence pipeline

Evaluate AI-search selection readiness as a staged evidence chain: query/prompt set, platform observations,
SERP context, page extraction, site/entity context, and final recommendation. Do not turn one platform's
citation into a universal visibility claim.

**ANALYSIS (level 3):** Record search indexing, retrieval access, training preference, and user-initiated fetching as separate decisions. Log approved crawler access without weakening authentication, rate controls, or application protections. An allowed crawler is not an assurance of inclusion.

<a id="aeo-readiness-checks"></a>
## AEO readiness checks

Useful AEO checks include direct-answer placement, heading hierarchy, extractable summaries, structured
data eligibility, entity clarity, and public crawl/index eligibility. `llms.txt` can be recorded as
governance context, but it is not a Google Search ranking or citation factor.

**FACT (level 1):** [OpenAI's crawler documentation](https://developers.openai.com/api/docs/bots) distinguishes OAI-SearchBot for search, GPTBot for potential foundation-model training, and ChatGPT-User for user-triggered visits. Search and training preferences are independent; ChatGPT-User is not the search opt-out control and robots.txt may not apply to those visits. Use the documented crawler identity and published IP ranges when reviewing access.

**FACT (level 1):** [Perplexity's documentation](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) distinguishes PerplexityBot search crawling from Perplexity-User requests. Neither is described as foundation-model training. Its user-triggered fetcher generally ignores robots.txt. Treat robots directives as crawler preferences, not access-control protection for private content.

**ANALYSIS (level 3):** Escalate mismatches between the intended audience and public accessibility to the site owner. Do not remove protective controls simply to improve a crawler test.

<a id="ai-visibility-observation-contract"></a>
## AI visibility observation contract

Every AI visibility observation must record model or search surface, prompt/query, date, locale or market,
brand/page citation state, competitor citation state, linked or unlinked mention state, and evidence limits.

**FACT (level 1):** Google's [December 1 reporting announcement](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) adds AI clicks/CTR and a gradual rollout of grouped-query impression share. Those groups are not exact individual prompts; impression share is shown in ranges.

**ANALYSIS (level 3):** Retain property, report, filters, export date, sample size, and metric definition. Never convert a range into a precise share. Compare like-for-like prompt panels over time and keep their results separate from platform-reported impressions, referral sessions, and conversions.

<a id="citation-opportunity-ethics"></a>
## Citation opportunity ethics

Citation opportunities should favor authoritative pages, source-worthy assets, expert proof, and legitimate
partnerships. Do not recommend fabricated mentions, fake citations, undisclosed sponsorship, or manipulative
third-party placements.

**ANALYSIS (level 3):** Review source provenance and permitted use before outreach. Require explicit approval before external messages. Apply the repository's existing authorization process to publication; proposed opportunities remain proposals until authorized.
