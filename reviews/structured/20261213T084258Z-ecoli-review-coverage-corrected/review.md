# Corrective observation: historical E. coli review validation coverage

- Review: 20261213T084258Z-ecoli-review-coverage-corrected
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T08:42:58Z
- Finished UTC: 2026-12-13T08:42:58Z
- Reviewer: Codex subagent /root/review_yanglinensis (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

META-001 is resolved by this append-only clarification. All three historical native checks reported three records. The 013030 pre-correction review captured CREATE only; the 013250 and 013339 post-correction reviews captured CREATE plus EDIT. The fresh current native validation separately reports four records. No prior bundle is edited.

## Scope And Provenance

Append-only clarification of native validation counts and history coverage in exactly the same three historical E. coli review targets as META-001.

Selection: Reassess every affected target from the exact preceding META-001 observation; no sampling and no target omission.
Coverage: full; 3 reviewed / 3 in the declared population.
Source: working_tree at Git base ce512aba6bfe343166ab03f97a97f320c07b48c5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMechReview:20261213T013030Z-ecoli-pilot-qualifier | reviews/structured/20261213T013030Z-ecoli-pilot-qualifier/review.yaml | source | 20261213T013030Z-ecoli-pilot-qualifier validation-coverage assessment |
| ScaleupMechReview:20261213T013250Z-ecoli-qualifier-resolved | reviews/structured/20261213T013250Z-ecoli-qualifier-resolved/review.yaml | source | 20261213T013250Z-ecoli-qualifier-resolved validation-coverage assessment |
| ScaleupMechReview:20261213T013339Z-ecoli-final-checks | reviews/structured/20261213T013339Z-ecoli-final-checks/review.yaml | source | 20261213T013339Z-ecoli-final-checks validation-coverage assessment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Canonical validation of the three target reviews | passed | True | ScaleupMechReview:20261213T013030Z-ecoli-pilot-qualifier, ScaleupMechReview:20261213T013250Z-ecoli-qualifier-resolved, ScaleupMechReview:20261213T013339Z-ecoli-final-checks | The canonical validator exited 0 and reported valid_reviews: 3. Structural validity does not establish consistency of the prose. |
| Fresh native corpus validation | passed | False | ScaleupMechReview:20261213T013030Z-ecoli-pilot-qualifier, ScaleupMechReview:20261213T013250Z-ecoli-qualifier-resolved, ScaleupMechReview:20261213T013339Z-ecoli-final-checks | Fresh command exited 0 and validated four current scale-transfer records; it does not change the scope of the historical three-record checks. |
| Fresh full native suite and vendored check | not_applicable | False | ScaleupMechReview:20261213T013030Z-ecoli-pilot-qualifier, ScaleupMechReview:20261213T013250Z-ecoli-qualifier-resolved, ScaleupMechReview:20261213T013339Z-ecoli-final-checks | No scientific, implementation or governed artifact was changed in this metadata-only observation. Historical successful suite output was inspected; current full suites remain the parent integration gate. |

## Scientific And Domain Assessments

### Historical native validation count and history scope

provenance: supported. Targets: ScaleupMechReview:20261213T013030Z-ecoli-pilot-qualifier, ScaleupMechReview:20261213T013250Z-ecoli-qualifier-resolved, ScaleupMechReview:20261213T013339Z-ecoli-final-checks.

Corrected historical reading: 20261213T013030Z-ecoli-pilot-qualifier validated three records and captured E. coli CREATE history before its EDIT; 20261213T013250Z-ecoli-qualifier-resolved and 20261213T013339Z-ecoli-final-checks each report three-record validation and capture E. coli CREATE plus EDIT. The old assessment phrase both current records is stale in all three. This new observation is the authoritative clarification; the original evidence remains intact.

### Canonical report shape and preserved scientific disposition

schema: supported. Targets: ScaleupMechReview:20261213T013030Z-ecoli-pilot-qualifier, ScaleupMechReview:20261213T013250Z-ecoli-qualifier-resolved, ScaleupMechReview:20261213T013339Z-ecoli-final-checks.

All three target reports pass canonical validation. The metadata inconsistency does not invalidate their separately evidenced ECOLI-001 finding and resolution lineage.

### Separate current corpus validation from historical checks

scope: supported. Targets: ScaleupMechReview:20261213T013030Z-ecoli-pilot-qualifier, ScaleupMechReview:20261213T013250Z-ecoli-qualifier-resolved, ScaleupMechReview:20261213T013339Z-ecoli-final-checks.

The reviewer-run current native command at metadata review time exited 0 and reported four records. That new count includes the uncommitted fourth record and does not retroactively describe the three-record checks or certify a fresh four-record full test suite.

## Findings

### META-001: Clarify validation coverage in immutable E. coli review assessments

minor / resolved / confirmed; issue key: ecoli-review-validation-coverage-wording.

The three immutable target assessments retain their historical copied wording. This linked corrective observation explicitly supplies the correct three-record scope for each and distinguishes the pre-correction CREATE-only history from CREATE plus EDIT captured afterward. It separately states the fresh current four-record native result. No historical bytes or scientific claims are rewritten.

Disposition: Resolved through the append-only mechanism required by docs/record-reviews.md: this observation names every affected review, clarifies all historical count/history wording against their own checks and hashed inputs, and distinguishes the fresh four-record result. All three original YAML targets retain the same SHA-256 values captured in the initial metadata finding. The scientific ECOLI-001 lineage is unchanged. Independent inspection of this correction is requested separately.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| bundle-1 | reviews/structured/20261213T013030Z-ecoli-pilot-qualifier/review.yaml; checks[check_id=native-validate], evidence[evidence_id=native-validation], assessments[assessment_id=native-validation], source.inputs | refutes | The native check and validation evidence report three records, but the assessment says both current records. This pre-correction review captures the E. coli CREATE history only, which is appropriate at that time. |
| bundle-2 | reviews/structured/20261213T013250Z-ecoli-qualifier-resolved/review.yaml; checks[check_id=native-validate], evidence[evidence_id=native-validation], assessments[assessment_id=native-validation], source.inputs | refutes | The native check and validation evidence report three records, but the assessment says both current records. The captured source inputs contain both E. coli CREATE and EDIT history, but the assessment mentions only CREATE. |
| bundle-3 | reviews/structured/20261213T013339Z-ecoli-final-checks/review.yaml; checks[check_id=native-validate], evidence[evidence_id=native-validation], assessments[assessment_id=native-validation], source.inputs | refutes | The native check and validation evidence report three records, but the assessment says both current records. The captured source inputs contain both E. coli CREATE and EDIT history, but the assessment mentions only CREATE. |
| historical-suite | .temp/oa-20261213/check-batch1-final.log; Complete retained log; native validation and pytest final lines | supports | The historical post-correction suite reports Validated 3 scale-transfer records, lint success, 231 passed, 3 skipped and 7 subtests passed. The parent observed process exit 0; this reviewer independently read the log. This is historical evidence, not a fresh four-record full-suite execution. |
| current-native | .temp/oa-20261213/review-ecoli-metadata-native.log; Fresh reviewer-run native validation output | supports | UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate exited 0 and reported Validated 4 scale-transfer records. This current count is separate from the historical three-record checks. |
| append-only-contract | docs/record-reviews.md; Capture And Save; Triage And Follow-Up | supports | Historical bundles are immutable. Correct coverage wording by appending a linked observation, preserving affected targets, stable issue key and exact previous_occurrences. |
| history | data/scale_transfers/ecoli-bl21-isoprene-2020.yaml; curation_history and the two referenced history/records/ecoli-bl21-isoprene-2020 sidecars | supports | The current E. coli record has a CREATE at 2026-12-13T01:24:22Z and an EDIT at 2026-12-13T01:31:21Z. The earlier qualifier finding predates the EDIT; the two later target reviews include both history files in their source inputs. |
| issue-15 | https://github.com/CultureBotAI/ScaleupMech/issues/15; Issue title and body read using gh issue view 15 --json number,title,state,url,body | supports | Issue 15 names these three review IDs and the stable key ecoli-review-validation-coverage-wording, requires immutable corrective observation, and distinguishes historical three-record validation from later current-corpus checks. |
| previous-finding | reviews/structured/20261213T084222Z-ecoli-review-coverage-initial/review.yaml; findings[finding_id=META-001] and captured target hashes | supports | The initial metadata finding identifies all three immutable review targets, the three-record versus both wording conflict, and the CREATE-plus-EDIT omission in the two later assessments. Its affected-target set and stable issue key are preserved in this successor. |

## Limits And Additional Notes

- This report reviews provenance wording only and has scientific_review false. It does not revalidate primary-paper claims or underlying experiments.
- Historical commands were not rerun against their old working trees. Their counts are supported by retained attestations and the inspected final three-record log; the current native validator separately reports four records.
- The third target 20261213T013339Z-ecoli-final-checks was untracked and outside PR head ce512aba at inspection; its inclusion here does not broaden the separate exact-head review.
- No full current test suite or vendored check was rerun for this metadata-only finding. No old bundle, scientific record, Git state or GitHub issue was changed by this reviewer.
- This corrective observation is authored by the same reviewer who found the metadata defect. It does not itself claim independent audit of its newly written correction artifacts or closure of issue 15.
- Historical correction: replace the interpretation of both current records with three records for all three target checks; retain CREATE-only history for 013030 and read CREATE plus EDIT for 013250 and 013339. This note is appended here because historical bundles are immutable.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T084258Z-ecoli-review-coverage-corrected
kind: batch
repository: CultureBotAI/ScaleupMech
title: 'Corrective observation: historical E. coli review validation coverage'
started_at: '2026-12-13T08:42:58Z'
finished_at: '2026-12-13T08:42:58Z'
reviewer:
  identity: Codex subagent /root/review_yanglinensis
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The reviewer did not author or edit the three affected E. coli
    review targets or the scientific record. It authored the preceding metadata finding
    and this new corrective observation; independent inspection of these new artifacts
    is a separate follow-up, not claimed here. Literature support is not reassessed.
skill: docs/record-reviews.md
completion: completed
verdict: pass_with_limitations
scientific_review: false
summary: META-001 is resolved by this append-only clarification. All three historical
  native checks reported three records. The 013030 pre-correction review captured
  CREATE only; the 013250 and 013339 post-correction reviews captured CREATE plus
  EDIT. The fresh current native validation separately reports four records. No prior
  bundle is edited.
source:
  git_revision: ce512aba6bfe343166ab03f97a97f320c07b48c5
  state: working_tree
  inputs:
  - path: data/scale_transfers/ecoli-bl21-isoprene-2020.yaml
    sha256: 901aa31ec78c73e5ac0029ab29b7e128151b06ad30cea698f56a8082aa60c330
    role: context
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: history/records/ecoli-bl21-isoprene-2020/2026-12-13T012422Z-codex-discover-bacterial-bd5ab2.yaml
    sha256: 07ee6811f07816c3c515a2d7455f275c1900a8ac1545ad2a1700afd49c8de176
    role: context
  - path: history/records/ecoli-bl21-isoprene-2020/2026-12-13T013121Z-codex-ee3c39.yaml
    sha256: fb4803210face1d987f8ef4df174b71f775ee73e6fd6c4209753e1b3541f222e
    role: context
  - path: reviews/structured/20261213T013030Z-ecoli-pilot-qualifier/review.yaml
    sha256: c938097f35936d64cf2c11bda58aef1560c23fadb3e56bbaa7d7e7b0666d1e31
    role: target
  - path: reviews/structured/20261213T013250Z-ecoli-qualifier-resolved/review.yaml
    sha256: 372c141057582645fbcee53a879a78b4a49dce173d90c2a6d2c97129474c2b6a
    role: target
  - path: reviews/structured/20261213T013339Z-ecoli-final-checks/review.yaml
    sha256: ed3a1b543eca01529ff660948388d71a2c44c0aef9208d46551e0db1906ac5f9
    role: target
  - path: reviews/structured/20261213T084222Z-ecoli-review-coverage-initial/review.yaml
    sha256: 2adc2f48ff5f4c19b88400fa2fab337fa71bf4c5a58bee08563aa76b63ba140b
    role: context
scope:
  description: Append-only clarification of native validation counts and history coverage
    in exactly the same three historical E. coli review targets as META-001.
  selection: Reassess every affected target from the exact preceding META-001 observation;
    no sampling and no target omission.
  coverage: full
  population_size: 3
  reviewed_target_ids:
  - ScaleupMechReview:20261213T013030Z-ecoli-pilot-qualifier
  - ScaleupMechReview:20261213T013250Z-ecoli-qualifier-resolved
  - ScaleupMechReview:20261213T013339Z-ecoli-final-checks
  exclusions:
  - target: Scientific source support and native scientific record content
    reason: Metadata-only review; no literature claims are re-reviewed here.
  - target: Other immutable reviews and final PR head certification
    reason: Outside this bounded metadata finding; exact-head PR review is a separate
      report.
targets:
- target_id: ScaleupMechReview:20261213T013030Z-ecoli-pilot-qualifier
  path: reviews/structured/20261213T013030Z-ecoli-pilot-qualifier/review.yaml
  label: 20261213T013030Z-ecoli-pilot-qualifier validation-coverage assessment
  kind: source
  record_class: RecordReview
  ownership_note: Immutable historical review bundle; correct provenance through a
    new linked observation under reviews/structured/, never by editing this target.
- target_id: ScaleupMechReview:20261213T013250Z-ecoli-qualifier-resolved
  path: reviews/structured/20261213T013250Z-ecoli-qualifier-resolved/review.yaml
  label: 20261213T013250Z-ecoli-qualifier-resolved validation-coverage assessment
  kind: source
  record_class: RecordReview
  ownership_note: Immutable historical review bundle; correct provenance through a
    new linked observation under reviews/structured/, never by editing this target.
- target_id: ScaleupMechReview:20261213T013339Z-ecoli-final-checks
  path: reviews/structured/20261213T013339Z-ecoli-final-checks/review.yaml
  label: 20261213T013339Z-ecoli-final-checks validation-coverage assessment
  kind: source
  record_class: RecordReview
  ownership_note: Immutable historical review bundle; correct provenance through a
    new linked observation under reviews/structured/, never by editing this target.
checks:
- check_id: canonical-targets
  name: Canonical validation of the three target reviews
  status: passed
  required: true
  summary: 'The canonical validator exited 0 and reported valid_reviews: 3. Structural
    validity does not establish consistency of the prose.'
  target_ids:
  - ScaleupMechReview:20261213T013030Z-ecoli-pilot-qualifier
  - ScaleupMechReview:20261213T013250Z-ecoli-qualifier-resolved
  - ScaleupMechReview:20261213T013339Z-ecoli-final-checks
  command: UV_CACHE_DIR=.temp/uv-cache uv run --locked python scripts/record_review.py
    validate reviews/structured/20261213T013030Z-ecoli-pilot-qualifier/review.yaml
    reviews/structured/20261213T013250Z-ecoli-qualifier-resolved/review.yaml reviews/structured/20261213T013339Z-ecoli-final-checks/review.yaml
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - bundle-1
  - bundle-2
  - bundle-3
- check_id: current-native
  name: Fresh native corpus validation
  status: passed
  required: false
  summary: Fresh command exited 0 and validated four current scale-transfer records;
    it does not change the scope of the historical three-record checks.
  target_ids:
  - ScaleupMechReview:20261213T013030Z-ecoli-pilot-qualifier
  - ScaleupMechReview:20261213T013250Z-ecoli-qualifier-resolved
  - ScaleupMechReview:20261213T013339Z-ecoli-final-checks
  command: UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - current-native
- check_id: full-suite-current
  name: Fresh full native suite and vendored check
  status: not_applicable
  required: false
  summary: No scientific, implementation or governed artifact was changed in this
    metadata-only observation. Historical successful suite output was inspected; current
    full suites remain the parent integration gate.
  target_ids:
  - ScaleupMechReview:20261213T013030Z-ecoli-pilot-qualifier
  - ScaleupMechReview:20261213T013250Z-ecoli-qualifier-resolved
  - ScaleupMechReview:20261213T013339Z-ecoli-final-checks
  evidence_ids:
  - historical-suite
evidence:
- evidence_id: bundle-1
  kind: prior_review
  reference: reviews/structured/20261213T013030Z-ecoli-pilot-qualifier/review.yaml
  locator: checks[check_id=native-validate], evidence[evidence_id=native-validation],
    assessments[assessment_id=native-validation], source.inputs
  accessed_at: '2026-12-13T08:42:22Z'
  support: refutes
  summary: The native check and validation evidence report three records, but the
    assessment says both current records. This pre-correction review captures the
    E. coli CREATE history only, which is appropriate at that time.
  snapshot_sha256: c938097f35936d64cf2c11bda58aef1560c23fadb3e56bbaa7d7e7b0666d1e31
- evidence_id: bundle-2
  kind: prior_review
  reference: reviews/structured/20261213T013250Z-ecoli-qualifier-resolved/review.yaml
  locator: checks[check_id=native-validate], evidence[evidence_id=native-validation],
    assessments[assessment_id=native-validation], source.inputs
  accessed_at: '2026-12-13T08:42:22Z'
  support: refutes
  summary: The native check and validation evidence report three records, but the
    assessment says both current records. The captured source inputs contain both
    E. coli CREATE and EDIT history, but the assessment mentions only CREATE.
  snapshot_sha256: 372c141057582645fbcee53a879a78b4a49dce173d90c2a6d2c97129474c2b6a
- evidence_id: bundle-3
  kind: prior_review
  reference: reviews/structured/20261213T013339Z-ecoli-final-checks/review.yaml
  locator: checks[check_id=native-validate], evidence[evidence_id=native-validation],
    assessments[assessment_id=native-validation], source.inputs
  accessed_at: '2026-12-13T08:42:22Z'
  support: refutes
  summary: The native check and validation evidence report three records, but the
    assessment says both current records. The captured source inputs contain both
    E. coli CREATE and EDIT history, but the assessment mentions only CREATE.
  snapshot_sha256: ed3a1b543eca01529ff660948388d71a2c44c0aef9208d46551e0db1906ac5f9
- evidence_id: historical-suite
  kind: validation
  reference: .temp/oa-20261213/check-batch1-final.log
  locator: Complete retained log; native validation and pytest final lines
  accessed_at: '2026-12-13T08:42:22Z'
  support: supports
  summary: The historical post-correction suite reports Validated 3 scale-transfer
    records, lint success, 231 passed, 3 skipped and 7 subtests passed. The parent
    observed process exit 0; this reviewer independently read the log. This is historical
    evidence, not a fresh four-record full-suite execution.
  snapshot_sha256: 5456969dc842e50ddd3c2543676484699285e7d1ab39524dc3652ac0f78b01be
- evidence_id: current-native
  kind: validation
  reference: .temp/oa-20261213/review-ecoli-metadata-native.log
  locator: Fresh reviewer-run native validation output
  accessed_at: '2026-12-13T08:42:22Z'
  support: supports
  summary: UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate exited
    0 and reported Validated 4 scale-transfer records. This current count is separate
    from the historical three-record checks.
  snapshot_sha256: 4a1f8afbb28ea95142e5f8df175ae73ce57e70843a7b0b7af610270b1ee569f1
- evidence_id: append-only-contract
  kind: authority
  reference: docs/record-reviews.md
  locator: Capture And Save; Triage And Follow-Up
  accessed_at: '2026-12-13T08:42:22Z'
  support: supports
  summary: Historical bundles are immutable. Correct coverage wording by appending
    a linked observation, preserving affected targets, stable issue key and exact
    previous_occurrences.
- evidence_id: history
  kind: record_content
  reference: data/scale_transfers/ecoli-bl21-isoprene-2020.yaml
  locator: curation_history and the two referenced history/records/ecoli-bl21-isoprene-2020
    sidecars
  accessed_at: '2026-12-13T08:42:22Z'
  support: supports
  summary: The current E. coli record has a CREATE at 2026-12-13T01:24:22Z and an
    EDIT at 2026-12-13T01:31:21Z. The earlier qualifier finding predates the EDIT;
    the two later target reviews include both history files in their source inputs.
  snapshot_sha256: 901aa31ec78c73e5ac0029ab29b7e128151b06ad30cea698f56a8082aa60c330
- evidence_id: issue-15
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/15
  locator: Issue title and body read using gh issue view 15 --json number,title,state,url,body
  accessed_at: '2026-12-13T08:42:22Z'
  support: supports
  summary: Issue 15 names these three review IDs and the stable key ecoli-review-validation-coverage-wording,
    requires immutable corrective observation, and distinguishes historical three-record
    validation from later current-corpus checks.
- evidence_id: previous-finding
  kind: prior_review
  reference: reviews/structured/20261213T084222Z-ecoli-review-coverage-initial/review.yaml
  locator: findings[finding_id=META-001] and captured target hashes
  accessed_at: '2026-12-13T08:42:58Z'
  support: supports
  summary: The initial metadata finding identifies all three immutable review targets,
    the three-record versus both wording conflict, and the CREATE-plus-EDIT omission
    in the two later assessments. Its affected-target set and stable issue key are
    preserved in this successor.
  snapshot_sha256: 2adc2f48ff5f4c19b88400fa2fab337fa71bf4c5a58bee08563aa76b63ba140b
assessments:
- assessment_id: coverage-wording
  area: provenance
  topic: Historical native validation count and history scope
  outcome: supported
  summary: 'Corrected historical reading: 20261213T013030Z-ecoli-pilot-qualifier validated
    three records and captured E. coli CREATE history before its EDIT; 20261213T013250Z-ecoli-qualifier-resolved
    and 20261213T013339Z-ecoli-final-checks each report three-record validation and
    capture E. coli CREATE plus EDIT. The old assessment phrase both current records
    is stale in all three. This new observation is the authoritative clarification;
    the original evidence remains intact.'
  target_ids:
  - ScaleupMechReview:20261213T013030Z-ecoli-pilot-qualifier
  - ScaleupMechReview:20261213T013250Z-ecoli-qualifier-resolved
  - ScaleupMechReview:20261213T013339Z-ecoli-final-checks
  evidence_ids:
  - bundle-1
  - bundle-2
  - bundle-3
  - history
  - historical-suite
- assessment_id: structural-integrity
  area: schema
  topic: Canonical report shape and preserved scientific disposition
  outcome: supported
  summary: All three target reports pass canonical validation. The metadata inconsistency
    does not invalidate their separately evidenced ECOLI-001 finding and resolution
    lineage.
  target_ids:
  - ScaleupMechReview:20261213T013030Z-ecoli-pilot-qualifier
  - ScaleupMechReview:20261213T013250Z-ecoli-qualifier-resolved
  - ScaleupMechReview:20261213T013339Z-ecoli-final-checks
  evidence_ids:
  - bundle-1
  - bundle-2
  - bundle-3
- assessment_id: current-versus-historical
  area: scope
  topic: Separate current corpus validation from historical checks
  outcome: supported
  summary: The reviewer-run current native command at metadata review time exited
    0 and reported four records. That new count includes the uncommitted fourth record
    and does not retroactively describe the three-record checks or certify a fresh
    four-record full test suite.
  target_ids:
  - ScaleupMechReview:20261213T013030Z-ecoli-pilot-qualifier
  - ScaleupMechReview:20261213T013250Z-ecoli-qualifier-resolved
  - ScaleupMechReview:20261213T013339Z-ecoli-final-checks
  evidence_ids:
  - current-native
  - historical-suite
findings:
- finding_id: META-001
  issue_key: ecoli-review-validation-coverage-wording
  category: provenance
  severity: minor
  status: resolved
  certainty: confirmed
  title: Clarify validation coverage in immutable E. coli review assessments
  description: The three immutable target assessments retain their historical copied
    wording. This linked corrective observation explicitly supplies the correct three-record
    scope for each and distinguishes the pre-correction CREATE-only history from CREATE
    plus EDIT captured afterward. It separately states the fresh current four-record
    native result. No historical bytes or scientific claims are rewritten.
  target_ids:
  - ScaleupMechReview:20261213T013030Z-ecoli-pilot-qualifier
  - ScaleupMechReview:20261213T013250Z-ecoli-qualifier-resolved
  - ScaleupMechReview:20261213T013339Z-ecoli-final-checks
  field_paths:
  - assessments[assessment_id=native-validation].summary
  evidence_ids:
  - bundle-1
  - bundle-2
  - bundle-3
  - history
  - historical-suite
  - previous-finding
  ownership_note: These immutable artifacts must remain byte-for-byte unchanged. Append
    a corrective observation under reviews/structured/ naming all three target reviews.
  native_severity: minor
  normalization_reason: Non-blocking coverage wording with accurate native check evidence
    elsewhere; no changed biological identity or result.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/15
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T084222Z-ecoli-review-coverage-initial
    finding_id: META-001
  disposition_reason: 'Resolved through the append-only mechanism required by docs/record-reviews.md:
    this observation names every affected review, clarifies all historical count/history
    wording against their own checks and hashed inputs, and distinguishes the fresh
    four-record result. All three original YAML targets retain the same SHA-256 values
    captured in the initial metadata finding. The scientific ECOLI-001 lineage is
    unchanged. Independent inspection of this correction is requested separately.'
actions: []
limitations:
- This report reviews provenance wording only and has scientific_review false. It
  does not revalidate primary-paper claims or underlying experiments.
- Historical commands were not rerun against their old working trees. Their counts
  are supported by retained attestations and the inspected final three-record log;
  the current native validator separately reports four records.
- The third target 20261213T013339Z-ecoli-final-checks was untracked and outside PR
  head ce512aba at inspection; its inclusion here does not broaden the separate exact-head
  review.
- No full current test suite or vendored check was rerun for this metadata-only finding.
  No old bundle, scientific record, Git state or GitHub issue was changed by this
  reviewer.
- This corrective observation is authored by the same reviewer who found the metadata
  defect. It does not itself claim independent audit of its newly written correction
  artifacts or closure of issue 15.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T084222Z-ecoli-review-coverage-initial
  relationship: Resolves META-001 using exact previous_occurrences and retains all
    three affected immutable review targets.
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T013030Z-ecoli-pilot-qualifier
  relationship: Affected historical review whose native-validation assessment wording
    is clarified through new observations.
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T013250Z-ecoli-qualifier-resolved
  relationship: Affected historical review whose native-validation assessment wording
    is clarified through new observations.
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T013339Z-ecoli-final-checks
  relationship: Affected historical review whose native-validation assessment wording
    is clarified through new observations.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/15
tags:
- metadata-only
- independent-review
- immutable-review-correction
notes:
- 'Historical correction: replace the interpretation of both current records with
  three records for all three target checks; retain CREATE-only history for 013030
  and read CREATE plus EDIT for 013250 and 013339. This note is appended here because
  historical bundles are immutable.'
```
