# Knowledge refresh: December 10, 2026

## Outcome and acceptance boundary

**FACT:** All 20 affected quarterly reference packs have substantive updates, documented source reviews, and newly calculated content digests. The existing freshness validator passes locally for all **68 reference entries across 21 packs**. The 20 edited packs retain their 64 explicit anchors; the unchanged annual pack retains the remaining four. All 269 tests run for this review passed: 48 focused knowledge/reference tests and the maintenance workflow's 221 regression tests.

**FACT:** The full maintenance sequence is **not green**. The repository-operations validator finds four operational reviews overdue since November 29. The same four failures reproduce in the unmodified base commit. This patch preserves their dates and checks. It is a reviewable knowledge-refresh patch, not authorization to bypass the remaining gate or a claim that GitHub Actions has passed.

The patch is based on commit `5e4d0383d5a4b98fc6abef17ac663a3e712a0491`. A read-only GitHub check confirmed that `main` still pointed to that commit when the bundle was prepared. No remote branch, commit, pull request, issue comment, rerun, merge, release, or deployment was created.

## Failure verified

The [December 7 maintenance run](https://github.com/wfprieto/World-Class-SEO-Agent-System/actions/runs/47789849262) failed at **Validate knowledge freshness**. Its job log reports all 20 quarterly packs as 148 days old, using their July 12 verification dates. The policy allows up to 140 days. Replaying the existing validator on the original commit with `--as-of 2026-12-07` reproduces exactly those 20 failures.

The annual `accessibility-media` pack was not stale and was not refreshed. Its content, verification date, source list, owner, and digest remain unchanged. The registry's 68 entry-to-pack, agent, and skill mappings also remain unchanged.

## What changed

The linked packs contain the full guidance and inline source citations. This table describes changes to this repository; platform facts remain distinguishable from operating recommendations in each pack.

| Pack | Substantive update | Reviewed source records |
| --- | --- | ---: |
| [technical-search](../knowledge/reference-packs/technical-search.md) | Adds initial-noindex/rendering and crawlable-navigation failure cases. Adds sitemap timestamp-zone and significant-update rules. Makes canonical signal hierarchy, redirect choice, and percentile-based Core Web Vitals checks explicit. | 11 |
| [content-and-ai-search](../knowledge/reference-packs/content-and-ai-search.md) | Add metadata review, AI setting verification and organization-identity checks. | 5 |
| [local-ecommerce-programmatic](../knowledge/reference-packs/local-ecommerce-programmatic.md) | Separate LocalBusiness feature requirements from Business Profile eligibility and private-address decisions. Distinguish product snippets from merchant listings and preserve page/feed evidence boundaries. Add pilot-and-rollback programmatic gates and bounded facet handling. | 6 |
| [authority-spam-privacy](../knowledge/reference-packs/authority-spam-privacy.md) | Add EEA treatment, payload privacy checks and evidence-led escalation. | 4 |
| [experimentation-reporting-platforms](../knowledge/reference-packs/experimentation-reporting-platforms.md) | Add separate generative AI reporting, double-count avoidance, aggregation and missing-value handling. Add staged AI query groups and impression-share availability. Add Search-compatible experiment controls and API-pack cross-reference without implying adapter implementation. | 6 |
| [technical-search-expanded](../knowledge/reference-packs/technical-search-expanded.md) | Adds redirect-hop robots diagnosis. Turns triage into an ordered evidence sequence and requires representative acceptance checks and rollback conditions. | 5 |
| [content-quality-expanded](../knowledge/reference-packs/content-quality-expanded.md) | Add batch contribution review and rendered-claim approval checks. | 3 |
| [local-maps-expanded](../knowledge/reference-packs/local-maps-expanded.md) | Add real location, co-working and service-area eligibility evidence. Explicitly exclude review gating, incentives, pressured text and staff review quotas. Separate relevance/distance/prominence from controllable data quality and prohibit self-serving review-star promises. | 5 |
| [ai-search-geo-expanded](../knowledge/reference-packs/ai-search-geo-expanded.md) | Inspect effective AI setting, separate controls and use scoped first-party measurements. | 6 |
| [international-hreflang-expanded](../knowledge/reference-packs/international-hreflang-expanded.md) | Clarifies equivalent hreflang delivery methods, supported codes, canonical alignment and fallback selection. Adds selectable language URLs and language-aware accented spelling guidance. | 3 |
| [sxo-cro-expanded](../knowledge/reference-packs/sxo-cro-expanded.md) | Separate quick accessibility checks from scoped WCAG conformance evaluation. Add experiment safeguards and qualified-action validation. Require compatible measurement denominators, stable event definitions and uncertainty. | 5 |
| [backlink-authority-expanded](../knowledge/reference-packs/backlink-authority-expanded.md) | Add link qualification, disavow criteria and explicit change approval. | 5 |
| [ecommerce-programmatic-expanded](../knowledge/reference-packs/ecommerce-programmatic-expanded.md) | Add crawlable category/product discovery and per-page pagination canonicals. Add variant identifiers, directly selectable URLs and single-page versus multi-page canonical distinction. Expand consistent product/feed/return-policy validation without invented merchant facts. | 9 |
| [google-apis-expanded](../knowledge/reference-packs/google-apis-expanded.md) | Adds December 9 generative-AI scope and platform-property reporting, unsupported dimensions and history boundaries. Records current repository adapter limitation: scope ignored and webMultimodal unsupported. Distinguishes GSC row/freshness limits, GA4 response metadata and quotas, PSI lab diagnostics and dedicated CrUX field-data scope. | 7 |
| [schema-rich-results-expanded](../knowledge/reference-packs/schema-rich-results-expanded.md) | Correct the claim that JSON-LD alone is necessary by recognizing supported alternative formats. Record FAQ rich-result retirement separately from Schema.org vocabulary validity. Require feature support, policy review and observed deployment evidence separately. | 6 |
| [head-metadata-expanded](../knowledge/reference-packs/head-metadata-expanded.md) | Updates migrated MDN viewport URL. Separates response-header, streamed and rendered metadata evidence. Replaces rigid title/description length assumptions with documented truncation behavior and adds concrete Open Graph checks. | 6 |
| [geo-aeo-sro-expanded](../knowledge/reference-packs/geo-aeo-sro-expanded.md) | Replace unrelated FAQ destination; distinguish crawler purposes and qualify grouped-query metrics. | 5 |
| [legacy-checklist-triage](../knowledge/reference-packs/legacy-checklist-triage.md) | Reject unsupported blockers and require relevant source content for rule promotion. | 6 |
| [crawl-budget-logfile-expanded](../knowledge/reference-packs/crawl-budget-logfile-expanded.md) | Updates moved Google crawl-budget URL. Clarifies verified Google request categories and evidence requirements. Distinguishes expected 404/410 responses from soft-404 or server failures and avoids false crawl-budget claims. | 6 |
| [framework-seo-implementation-expanded](../knowledge/reference-packs/framework-seo-implementation-expanded.md) | Adds version-sensitive Next.js metadata export, streaming and viewport guidance. Adds sitemap size/encoding and no-nested-index checks. States exact Indexing API content eligibility and preserves credential, budget, URL-safety and approval gates. | 7 |

### Corrections that affect decisions

**FACT:** The former Google AI-features page now resolves to the current [AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide). The revised packs account for Search generative AI settings, reporting scope, and source eligibility. They retain the distinction between eligibility and actual observed visibility.

**FACT:** Google's [December 9 API announcement](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms) introduces generative AI reporting. The repository's [current adapter](../integrations/google/gsc.py) does not transmit the new scope and excludes the new multimodal search type. The updated knowledge documents both facts. Adding that functionality remains a separate implementation task; existing output must keep the scope of the request actually sent.

**FACT:** Google's [documentation update log](https://developers.google.com/search/updates) records FAQ rich-result retirement. The [Schema.org vocabulary](https://schema.org/FAQPage) still defines FAQPage. The schema pack separates vocabulary validity, current Google support, feature-specific eligibility, and observed display.

**FACT:** An old OpenAI publisher-FAQ citation resolved to an unrelated article. It was replaced by directly reviewed [official bot documentation](https://developers.openai.com/api/docs/bots). The evidence record retains the original URL and observed destination, without accepting the unrelated destination as support.

## Verification evidence and digest method

The [machine-readable review record](../knowledge/reference-refresh-2026-12-10.json) contains **79 reviewed-source records covering 70 distinct current URLs**. It accounts for every one of the 35 distinct original quarterly-pack source URLs. Each pack includes its complete source list, old-source dispositions, before/after hashes, preserved anchors, substantive changes, and a rule-update object that validates against the existing [rule-update schema](../schemas/rule-update.schema.json).

Source observations record the requested and final URLs, review date, retrieval references, evidence level, and a short supported-guidance summary. Redirects were evaluated for relevance. Retrieval references are review observations, not permanent web archives. No source-page byte hash, HTTP response status, live account observation, or provider outcome is invented.

**FACT:** Pack hashes use the validator's existing method: SHA-256 of the complete Markdown file after replacing CRLF with LF. Nothing is trimmed, no BOM is removed, and no Unicode normalization is applied. Dates, citations, and every other byte of the normalized pack are included. All 20 new hashes were calculated from the final files after independent review and written to `content_sha256`; all differ from their baseline hashes.

The bundle's `verify_refresh.py` independently checks the review record, all pack hashes, baseline hashes, source coverage, schema-valid rule records, unchanged routing, protected files, and the original freshness validator. It performs no network requests or repository mutations. Its default clock is the actual date; a fixed date is available only for explicitly historical replay.

## Safeguards preserved

- The freshness validator is unchanged, including the 45/140/400/800-day windows, future-date rejection, owner/source requirements, content hashes, anchors, and skill references.
- The maintenance and certification workflows are unchanged, including read-only maintenance permissions, pinned actions, source-integrity checks, unconditional failure handling, and existing checks.
- Runtime adapters, URL safety, network boundaries, credential gates, request budgets, concurrency limits, and publication controls are unchanged.
- The governance authorities, operational deadlines, dependency locks, skill catalog, and annual pack are unchanged. Ten representative protected files have baseline hashes in the review record; the patch's allowed-file list additionally bounds all changes.
- Existing anti-spam, privacy, source quality, missing-evidence, eligibility, and no-guarantee guidance is retained. Recommendations are labeled ANALYSIS rather than being presented as proven ranking effects.

Three tests previously validated the live registry against July 12, which would incorrectly reject genuine later reviews as future dates. They now validate the live registry against the actual date. Synthetic negative-test copies use a fixed fixture clock so their mutation cases remain reproducible. Existing failure assertions remain, with added exact 140-day/pass and 141-day/fail cases, future-date rejection, and CRLF-versus-content-drift checks.

## Observed local validation

| Check | Observed result |
| --- | --- |
| Original commit, December 7 replay | Expected failure: exactly 20 stale quarterly packs, each 148 days old |
| Refreshed reference validator, December 10 and current-date modes | PASS: 68 entries, 21 packs |
| Focused knowledge/reference tests, 12 test files | PASS: 48 tests |
| Existing maintenance regression suite, 11 test files | PASS: 221 tests |
| Maintenance static validators | 10 PASS; repository operations FAIL with the four pre-existing overdue reviews below |
| Governance validator | Local contract PASS; output explicitly says `provider_verified: false` |
| Capability certification validator | PASS within `STATIC_OFFLINE_ONLY`; no live capabilities certified |
| Refresh evidence verifier | PASS: 20 updated packs, 20 schema-valid rule records, source coverage and protected files |
| Lint for modified tests and delivered verifier | PASS |
| Whitespace validation | PASS |

The full PowerShell validation entry point, OS/Python certification matrix, live provider checks, and remote CI were not run. The bundle contains command outputs and instructions to run the existing gates. Passing local knowledge checks does not substitute for required commit-specific certification.

## Remaining maintenance blocker

These failures are identical in the original commit and the patched tree:

| Operational control | Due date retained | Required follow-through under the existing runbook |
| --- | --- | --- |
| `repository-governance` | 2026-11-29 | Reverify protected-branch/provider controls with fresh evidence. The local contract pass alone is insufficient. |
| `documentation-knowledge-truth` | 2026-11-29 | Finish recurring knowledge/dependency/governance review and record a passing maintenance run on the approved commit. |
| `certification-supply-chain` | 2026-11-29 | Complete the documented recovery/rollback verification and record evidence. |
| `runtime-evidence-integrity` | 2026-11-29 | Complete the required certification and rollback evidence for the reviewed commit. |

**ANALYSIS:** Resolve those reviews through [Repository Operations](REPOSITORY-OPERATIONS.md), then choose evidence-backed next review dates. This patch does not advance a deadline merely to pass a check. A rerun on the patched contents would clear the knowledge-freshness step but still encounter the operational deadline failure unless that separate maintenance is completed.

## Review schedule

**ANALYSIS:** Schedule the next source review for **March 10, 2027**, allowing time to resolve changed or inaccessible sources. With no further content changes, December 10 verification remains within the unchanged 140-day policy through **April 29, 2027** and becomes stale on **April 30, 2027**. No automated schedule was changed.

## Operational traceability and recovery

The applicable control is `documentation-knowledge-truth`, with the **Repository maintainer** accountable and [issue 29](https://github.com/wfprieto/World-Class-SEO-Agent-System/issues/29) as the canonical operational issue. The existing registry's backup status remains `OWNER_ACTION_REQUIRED`; this review does not invent a backup verification or issue-status change. Source evidence, local tests, and GitHub workflow evidence are explicitly separate.

The changed authorities are the 20 quarterly packs and their registry metadata. The added review record and this report document the work. New source guidance has not been promoted to a new runtime rule or live integration. The contribution contains public source URLs and repository-local evidence, with no credentials, private URLs, client data, vulnerability details, or private reports.

Rollback if guidance is unsupported, an anchor or hash drifts, or a required check regresses. In an otherwise clean review checkout, use the exact patch's reverse-check before reversing it. After an approved commit, revert only that bounded change through the existing review process, preserving evidence. A rollback will restore the original stale dates and correctly restore the freshness failure. Never extend the freshness window or disable a failing gate to hide it.
