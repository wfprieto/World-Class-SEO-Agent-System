# Legacy Checklist Triage Reference Pack

- Owner: SEO Research and Development Agent
- Last verified: 2026-12-10
- Freshness class: quarterly
- Evidence posture: checklist items are candidates until reconciled with current primary sources, runtime evidence, or a controlled test.
- Verification evidence: [December 2026 review](../reference-refresh-2026-12-10.json)

## Primary sources

- https://developers.google.com/search/docs/fundamentals/seo-starter-guide
- https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- https://developers.google.com/search/docs/essentials/spam-policies
- https://www.w3.org/WAI/standards-guidelines/wcag/
- https://developers.google.com/search/docs/fundamentals/third-party-seo
- https://developers.google.com/search/docs/fundamentals/ai-optimization-guide

<a id="checklist-status-taxonomy"></a>
## Checklist status taxonomy

Classify every imported checklist idea as `current`, `needs-primary-source-confirmation`, `dated`,
`deprecated`, `implementation-specific`, or `rejected`. Only `current` items with matching evidence
may become deterministic rules.

**FACT (level 1):** Google's [SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) does not support meta-keywords optimization or minimum/maximum word-count targets. Its [AI guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) says Google Search ignores llms.txt. [WCAG](https://www.w3.org/WAI/standards-guidelines/wcag/) defines versioned success criteria; WCAG 3 remains a draft, not a replacement conformance target.

**ANALYSIS (level 3):** Reject these SEO myths as release blockers. Keep readability improvements advisory. Map accessibility checks to the applicable WCAG version, level, and criterion, and preserve existing accessibility gates. A marketing checklist must not redefine a technical standard or legal obligation.

<a id="checklist-rule-promotion-gate"></a>
## Checklist rule promotion gate

A checklist item can become an enforced rule only when it has a current primary source or direct
runtime evidence, a fixture, expected findings, severity logic, and a rollback path if it proves too noisy.

**ANALYSIS (level 3):** Record exact URL, final redirect destination, retrieval date, supported claim, platform/version scope, and contradictory evidence. Review the destination's contents: an unrelated redirect cannot verify the old rule. A source refresh changes a rule only after its implications and existing safeguards are reviewed; updating a timestamp is not substantive verification.

<a id="checklist-advisory-use"></a>
## Checklist advisory use

Checklist items without enough evidence may still support training, audit prompts, and analyst review.
They must be labeled advisory and must not block releases or claim ranking impact.

**FACT (level 1):** Google [warns](https://developers.google.com/search/docs/fundamentals/third-party-seo) that third-party predictions and claimed endorsements do not guarantee performance.

**ANALYSIS (level 3):** Separate FACT, ANALYSIS, and HYPOTHESIS in the disposition record. A useful local experiment may inform local priorities without becoming a universal ranking rule. Missing or conflicting source evidence remains visible until resolved.
