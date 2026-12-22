# Repository Operations

This runbook covers bounded repository operations. It does not certify a deployment,
provider outcome, ranking, traffic, adoption, or release publication. The machine-readable
registry in `governance/repository-operations.json` is authoritative for control IDs, owners,
issues, status, verification commands, blockers, and rollback triggers. This document supplies
the verify, fail, recover, escalate, and stop procedures for those exact seven controls.
The six open-issue implementation contracts and closure boundaries are separately authoritative in
`governance/open-issue-remediation.json` and explained in `docs/OPEN-ISSUE-REMEDIATION.md`.

Run verification from a clean checkout at the repository root. Preserve command output and the
exact commit SHA. A role records accountability; it does not prove that a second person exists.
The owner-selected solo-maintainer policy in `governance/github-controls.json` permits normal
squash-only PR merges after exact-head `repository-certification` passes and all review threads
are resolved; it does not claim a second human approval. Backup ownership remains
`OWNER_ACTION_REQUIRED` until provider evidence verifies an eligible backup. That backup gap
is distinct from the approved merge policy, and release authorization remains separate.

## Operating rules

1. Stop on a failed required check; do not relabel it as unavailable or out of scope.
2. Keep source, automated, CI, provider, deployed, operational, and external-result evidence
   separate.
3. Record decisions, exceptions, and recovery evidence in the issue bound by the registry.
4. Never put credentials, tokens, private URLs, client data, vulnerability details, or private
   conduct reports in public issues, pull requests, logs, or fixtures.
5. Revert only the affected bounded change and preserve prior verified phases and evidence.

<a id="ops-architecture-quality-debt"></a>
## architecture-quality-debt

- **Owner:** Repository maintainer, with architecture and quality owners accountable for their
  respective debt inventories.
- **Verify:** Run `python scripts/validate_architecture_contract.py`,
  `python scripts/validate_architecture_exception_disposition.py`, and
  `python scripts/validate_quality_ratchets.py`. Compare exact counts and digests with issue #26.
- **Fail:** Fail on a new edge or fingerprint, raised ceiling, unowned or overdue exception,
  count/digest drift, or phase change without issue-backed acceptance criteria.
- **Recover:** Revert the unauthorized edge or ceiling. If immediate removal is unsafe, restore
  the last non-regressing disposition and keep issue #26 open with exact scope and verification.
- **Escalate:** Architecture owner decides boundary changes; quality owner owns ceilings; security
  owner reviews network-boundary exceptions.
- **Stop:** Do not delete a ratchet, broaden an allowlist, or repeatedly replan debt without exact
  scope, ownership, acceptance criteria, and evidence.

<a id="ops-repository-governance"></a>
## repository-governance

- **Owner:** Repository maintainer operating the explicitly approved solo-maintainer policy.
- **Verify:** Run `python scripts/validate_repository_governance.py`. Use only centralized provider
  authentication to confirm the required certification, thread resolution, squash-only merge,
  linear history, deletion protection, force-push protection, and issue #27 closure.
- **Fail:** Fail when any required automated or structural protection weakens, evidence is stale,
  or the contract claims an unavailable second human reviewer.
- **Recover:** Restore the exact versioned solo-maintainer GitHub-controls contract and reopen
  issue #27 before another merge.
- **Escalate:** The maintainer owns access and ruleset changes; independent engineering agents may
  review evidence but never impersonate GitHub human approvals.
- **Stop:** Never invent a collaborator, approval, or provider observation. Do not merge unless the
  exact-head `repository-certification` check passes and all review threads are resolved.

<a id="ops-network-provider-boundaries"></a>
## network-provider-boundaries

- **Owner:** Repository maintainer, with capability and evidence owners responsible for individual
  claims.
- **Verify:** Run `python scripts/validate_product_contract.py`,
  `python scripts/validate_capability_certification.py`, `python scripts/inventory_comparator.py`,
  schema/evidence validators, and focused runtime tests.
  Reconcile results with issue #28.
- **Fail:** Fail on invented capability, duplicate authority, unbound evidence, stale target
  inventory, maturity inflation, or a score changed without a separately reviewed package.
- **Recover:** Revert the unsupported claim or capability together with derived artifacts; retain
  the gap as open in issue #28 until executable evidence exists.
- **Escalate:** Capability owner resolves behavior; evidence owner resolves proof; independent
  reviewers approve methodology or score changes.
- **Stop:** Do not convert documentation, fixtures, deterministic rules, or static coherence into
  live execution, external truth, deployment, adoption, or SEO-effectiveness claims.

<a id="ops-documentation-knowledge-truth"></a>
## documentation-knowledge-truth

- **Owner:** Repository maintainer, with documentation, knowledge, dependency, and security owners
  accountable for their surfaces.
- **Verify:** Run `seoctl system doctor`, `python scripts/validate_reference_freshness.py`,
  dependency and generated-document validation, and `python scripts/validate_repository_governance.py`.
  Confirm the read-only scheduled maintenance workflow passes on `main` and record its exact commit
  and run URL in issue #29.
- **Fail:** Fail on stale provenance, missing digest, generated/manual drift, mutable workflow
  dependency, unsupported count, disabled security service, or undeclared tool requirement.
- **Recover:** Restore canonical registries and pinned dependencies first, regenerate only derived
  artifacts, and revert incompatible examples with their schema changes.
- **Escalate:** Knowledge owner handles sources, documentation owner handles operator instructions,
  security owner handles dependency risk, and maintainer handles provider settings.
- **Stop:** Do not refresh a global date to hide a stale pack or treat a local pass as current
  provider, dependency-service, or external-source evidence.

<a id="ops-security-intake"></a>
## security-intake

- **Owner:** Repository maintainer. The monitored private conduct destination is
  [wfprieto@gmail.com](mailto:wfprieto@gmail.com).
- **Verify:** Run `python scripts/validate_repository_operations.py` and
  `python scripts/validate_private_conduct_intake.py`. The READY contract requires an authenticated
  provider-profile digest and access method; a closure URL alone is not proof of destination,
  access, or monitoring.
- **Fail:** Treat a missing, public-only, unmonitored, inaccessible, or security-only destination
  as failure. The private vulnerability route does not complete conduct intake.
- **Recover:** Remove an invalid destination, mark the control blocked, preserve non-sensitive
  evidence, and reopen issue #30 until a valid channel is provisioned and attested.
- **Escalate:** The maintainer provisions the destination. Security reports continue through the
  private vulnerability route; public support continues through Discussions or the support form.
- **Stop:** Never request or publish identifying conduct details publicly. Do not publish a personal
  email without explicit owner authorization.

### Owner verification and recovery checklist

The owner completed the provisioning and provider-profile access check on 2026-10-29. The
repository validator enforces the non-sensitive result and these ongoing obligations:

1. Revalidate authenticated provider-profile access by 2027-01-31 and after account changes.
2. Keep the 72-hour acknowledgement target, monitoring role, confidentiality limits, and
   conflict-handling instructions consistent across governance and public documentation.
3. Never commit a test message, mailbox content, credentials, reporter identity, report content,
   or a private access URL.
4. If access, monitoring, or owner authorization later fails, remove the invalid public
   instructions, restore `BLOCKED_OWNER_ACTION`, preserve no report contents in the repository,
   and reopen issue #30.

<a id="ops-certification-supply-chain"></a>
## certification-supply-chain

- **Owner:** Repository maintainer; functional owners own recovery steps for their components.
- **Verify:** Run `pwsh -File scripts/validate-repository.ps1`. Confirm every registry runbook path
  and anchor resolves and rehearse bounded rollback in a disposable checkout. Track gaps in issue #31.
  The scheduled maintenance workflow supplements but never replaces exact-head pull-request
  certification and rollback jobs.
- **Fail:** Fail on a missing anchor, destructive or ambiguous step, manual-memory dependency,
  incomplete commit range, absent recovery owner, or procedure that cannot restore last-good state.
- **Recover:** Revert the unsafe runbook change, restore the last verified procedure, and keep issue
  #31 open until an isolated rehearsal passes.
- **Escalate:** Functional owner resolves procedure details; quality owner validates the rehearsal;
  maintainer authorizes provider-affecting recovery.
- **Stop:** Do not rehearse destructive provider changes against production, erase issue history,
  remove a collaborator automatically, or run rollback from a dirty checkout.

<a id="ops-runtime-evidence-integrity"></a>
## runtime-evidence-integrity

- **Owner:** Repository maintainer, with quality and security owners accountable for certification
  gates.
- **Verify:** Run `python scripts/validate_repository_operations.py` and
  `python scripts/validate_open_issue_remediation.py`, then
  `powershell -ExecutionPolicy Bypass -File scripts/validate-repository.ps1`. Require exact-head
  repository certification, OS/Python matrix, dependency audit, security/quality, clean-wheel,
  source-integrity, provider-authentication, and rollback jobs. Track control drift in issue #32.
- **Fail:** Fail on a skipped required job, mutable action, source drift, stale provider evidence,
  unsafe network boundary, unverified wheel, or rollback receipt for another commit.
- **Recover:** Revert the bounded offending range, restore pinned workflows and transports,
  regenerate disposable evidence, and certify the restored tree before retrying.
- **Escalate:** Quality owner handles deterministic gates, security owner handles supply-chain and
  network findings, and maintainer authorizes provider recovery.
- **Stop:** Do not substitute local evidence for CI/provider evidence, a build for publication, or a
  retained artifact URL for permanent proof.

## Closure boundary

Review starts only after every applicable control is verified, failures have linked learning or an
explicit no-material-learning result, exact-head CI and rollback pass, and provider-dependent
controls have fresh authenticated evidence. Publication, deployment, adoption, and real-world SEO
outcomes remain separate decisions.

Issues #29, #31, and #32 are implementation tickets for recurring controls. Their tickets close
after acceptance, while their machine contracts remain `CONTINUOUS` and scheduled. Issues #26 and
#28 close only at their machine-defined acceptance boundaries. Issue #30 closes only while its
authenticated private-destination evidence remains current.

## Recurring operations review (2026-12-21)

Reviewed current `main` at [`0b1156caf058c1862236b5111ac89e9b6320bbcf`](https://github.com/wfprieto/World-Class-SEO-Agent-System/commit/0b1156caf058c1862236b5111ac89e9b6320bbcf).
The four December 14 obligations were overdue at the December 21 check.
[Scheduled run #20](https://github.com/wfprieto/World-Class-SEO-Agent-System/actions/runs/49254806208/job/151533655824)
passed 22 of 22 steps on December 14 (04:30 EST). It did not renew the obligations.
[Scheduled run #21](https://github.com/wfprieto/World-Class-SEO-Agent-System/actions/runs/50769281998/job/156667658449)
failed on December 21 (04:23–04:24 EST), attempt 1, on the same commit:
freshness and dependency lock passed; repository operations failed on exactly the four
expired dates. Repository governance, comparative capability dispositions, architecture
exception disposition, and recurring-control mutation tests were skipped, as was Python
setup cleanup. Preserve this failed result and do not count those skipped gates as passed.

| Control | Reviewed evidence | Outstanding verification |
| --- | --- | --- |
| [#27 repository-governance](https://github.com/wfprieto/World-Class-SEO-Agent-System/issues/27) | Live [Protect main ruleset 18955880](https://github.com/wfprieto/World-Class-SEO-Agent-System/rules/18955880) matched all 17 fields in `governance/github-controls.json` on December 21: active default-branch rule, required exact-head repository-certification and strict checks, resolved threads, squash-only, linear history, deletion and force-push protection, zero bypass actors, and the approved solo-maintainer review settings. PRs [#87](https://github.com/wfprieto/World-Class-SEO-Agent-System/pull/87) and [#83](https://github.com/wfprieto/World-Class-SEO-Agent-System/pull/83) are merged and have no unresolved review threads. The [authenticated provider check](https://github.com/wfprieto/World-Class-SEO-Agent-System/actions/runs/48912120613/job/150429878116) passed on current main on December 12 UTC; its captured provider snapshot was 2026-12-12T01:23:07Z. | Keep the historical provider snapshot dated. The live ruleset read does not recertify every security-service setting or collaborator permission. Require fresh provider authentication and exact-head certification for the corrective PR. Backup remains OWNER_ACTION_REQUIRED. |
| [#29 documentation-knowledge-truth](https://github.com/wfprieto/World-Class-SEO-Agent-System/issues/29) | December 21 freshness passed (68 entries, 21 packs) and the dependency lock passed. The [main validation matrix](https://github.com/wfprieto/World-Class-SEO-Agent-System/actions/runs/48912120613/job/150429878473) passed generated operator references, repository contracts, system doctor, and schema examples on December 12 UTC. The [quality and supply-chain job](https://github.com/wfprieto/World-Class-SEO-Agent-System/actions/runs/48912120613/job/150435710382) reported no known vulnerabilities at that audit time. Live ruleset matched the versioned contract. | The latest scheduled run failed; require the next actual scheduled main run to pass and retain the December 14 pass and December 21 failure. Fresh audit and provider checks required for the corrective head. Independent read-only validation of the exact-main snapshot also passed all 21 pack digests, 68 reference entries, dates, anchors, source metadata and skill links on December 21. No pack dates, digests, sources or freshness windows renewed. |
| [#31 certification-supply-chain](https://github.com/wfprieto/World-Class-SEO-Agent-System/issues/31) | [Exact-main CI](https://github.com/wfprieto/World-Class-SEO-Agent-System/actions/runs/48912120613) passed all 14 jobs including six OS/Python matrix jobs, dependency audit, clean wheels, [Phase 0](https://github.com/wfprieto/World-Class-SEO-Agent-System/actions/runs/48912120613/job/150435710390) and [phase rollback](https://github.com/wfprieto/World-Class-SEO-Agent-System/actions/runs/48912120613/job/150435710437). Both rollback jobs proved the restored baseline and sealed successful receipts in disposable CI checkouts. PR #83 tested head `d487e9287b6e915d7f769091592973271af323a9` has the same Git tree as current main (`c3e4978387217b1de91a75aa1a5370050759a113`), including [autonomous P0 rollback](https://github.com/wfprieto/World-Class-SEO-Agent-System/actions/runs/48909259798/job/150429401588). The earlier [rollback failure](https://github.com/wfprieto/World-Class-SEO-Agent-System/actions/runs/48906314371/job/150418854180) on the old deadline baseline remains part of the record. | Rehearse rollback and certify the corrective head through unchanged required CI. No production recovery, deployment, or release authorized. |
| [#32 runtime-evidence-integrity](https://github.com/wfprieto/World-Class-SEO-Agent-System/issues/32) | The exact-main [matrix job](https://github.com/wfprieto/World-Class-SEO-Agent-System/actions/runs/48912120613/job/150429878473) passed schema examples, deterministic product-proof fixture, multi-agent tracer and semantic/runtime suites (3,173 passed, one platform-specific skip on Ubuntu). The [quality job](https://github.com/wfprieto/World-Class-SEO-Agent-System/actions/runs/48912120613/job/150435710382) passed security mutation probes and coverage. [Aggregate repository-certification](https://github.com/wfprieto/World-Class-SEO-Agent-System/actions/runs/48912120613/job/150438447247) passed; the tree-equivalent PR #83 [autonomous certification](https://github.com/wfprieto/World-Class-SEO-Agent-System/actions/runs/48909259798) passed all four jobs. December 21 specialist decision-depth and live-capability receipt validation passed. | The December 21 recurring mutation test step was skipped after the operations failure. Require exact-head certification and the next scheduled run to verify the remaining gates. No new live provider, client outcome, publication or deployment claim. |

The maintainer authorized this bounded review and corrective pull request. The proposed next
action date for these four controls is **2027-01-10**, aligned to the existing 30-day
operations/remediation review checkpoint. The unchanged operations validator reproduced the four expired-date errors on the baseline, passed on the proposed contract as of December 21, December 28 and January 10, and rejected the four obligations on January 11 if not renewed. Weekly checks continue; review each obligation
before the deadline, and earlier if any evidence changes or a required check fails. This
review records observed evidence and remaining verification separately; historical CI is
not a fresh attestation for the corrective head. The other three operational dates,
closure evidence, review policy, ruleset, workflows, validators, dependency locks, registry,
pack dates and all security and certification gates remain unchanged. A new exact-head
certification pass, resolved review threads, and separate owner authorization are required
before merging. After a merge, verify the next scheduled run on main; do not mark maintenance
passed before its actual result. The recurring issue implementation closures remain intact.
