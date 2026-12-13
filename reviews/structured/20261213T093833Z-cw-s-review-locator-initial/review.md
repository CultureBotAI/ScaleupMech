# Independent audit of the original CW-S review verification locator

- Review: 20261213T093833Z-cw-s-review-locator-initial
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T09:37:00Z
- Finished UTC: 2026-12-13T09:38:33Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: false

## Summary

One confirmed minor locator defect occurs in both original review artifacts. The verification evidence says both paragraphs, while publisher Results subsection Verification test contains one paragraph. The Markdown repeats the authoritative YAML wording in its evidence table and embedded complete record. Preserve the originals and append a linked corrective observation.

## Scope And Provenance

Bounded audit of the verification evidence locator in the immutable original CW-S YAML and its generated Markdown companion; complete artifact contents read for context.

Selection: Explicit two-artifact batch named by root after issue 19 identified the source-paragraph mismatch.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: working_tree at Git base 9c350b4ccc4dbbfd25058934c1a3612ff971e18a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| CW-S-review-20261213T092755Z-yaml | reviews/structured/20261213T092755Z-cw-s-independent/review.yaml | maintained | Original CW-S independent review YAML artifact |
| CW-S-review-20261213T092755Z-md | reviews/structured/20261213T092755Z-cw-s-independent/review.md | generated | Original CW-S independent review MD artifact |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Compare exact artifact locator with public publisher HTML | passed | True | CW-S-review-20261213T092755Z-yaml, CW-S-review-20261213T092755Z-md | Read the entire YAML and rendered Markdown, verified embedded YAML equality, counted exact defective occurrences, and independently inspected publisher h3#Sec11 and its sibling structure. This completed inspection identifies F1. |
| Canonical structured-review integrity check | passed | True | CW-S-review-20261213T092755Z-yaml, CW-S-review-20261213T092755Z-md | Fresh direct execution exited 0 with 24 valid review bundles. An immediately preceding check saw another agent mid-save; after that save completed, this fresh check passed. |

## Scientific And Domain Assessments

### Verification source locator accuracy

provenance: concern. Targets: CW-S-review-20261213T092755Z-yaml, CW-S-review-20261213T092755Z-md.

F1 affects both the authoritative verification evidence locator and its two Markdown renderings. The source heading is sound, but the extra paragraph-count phrase is false.

### Original artifact identity, pairing and preservation

consistency: supported. Targets: CW-S-review-20261213T092755Z-yaml, CW-S-review-20261213T092755Z-md.

The YAML and Markdown are the exact named original bundle. Their embedded structured content agrees, the canonical checker passes, and both original inputs remain unchanged. Corrective work must append a new observation.

## Findings

### F1: Original review locator incorrectly describes two verification paragraphs

minor / open / confirmed; issue key: cw-s-review-verification-locator.

The original review evidence item verification has locator Results: Verification test, both paragraphs; Methods: Model validation; Abstract. Publisher HTML contains one paragraph under Verification test. The generated Markdown reproduces the same defect in its evidence table and complete embedded YAML. Append a linked correction clarifying the locator to Results: Verification test (single HTML paragraph; heading Sec11); Methods: Model validation; Abstract. Preserve both original files and the historical scientific observation.

## Recommended Actions And Acceptance Checks

### A1

Append a new linked review observation giving the accurate Verification test heading locator and explicitly superseding this artifact-locator wording for both original files.

- New observation uses Results: Verification test (single HTML paragraph; heading Sec11); Methods: Model validation; Abstract.
- It retains both YAML and Markdown target IDs and exact initial review/F1 lineage under cw-s-review-verification-locator and issue 19.
- Original YAML and Markdown SHA-256 hashes remain unchanged.
- Canonical validate, save and check succeed; no edit or regeneration of the original pair occurs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| original-artifacts | reviews/structured/20261213T092755Z-cw-s-independent/review.yaml; evidence[1] (evidence_id verification).locator, YAML line 151; sibling Markdown evidence table line 96 and embedded YAML line 272 | supports | The complete YAML has one occurrence of both paragraphs in this locator. The complete Markdown has two, once in the rendered evidence table and once in its embedded YAML. The embedded complete YAML exactly equals the authoritative sibling. Both original SHA-256 hashes are captured by inspect; neither file was edited. |
| publisher-heading | https://www.nature.com/articles/s41598-022-15366-5#Sec11; Results, Verification test, h3 id Sec11; the single following p element before the next h3 Cell concentration stability in liquid formulation | refutes | An anonymous public publisher HTML request succeeded. The Verification test heading is followed by one p element containing the prediction, laboratory validation and two larger-scale results, then the next subsection heading. The locator phrase both paragraphs is inaccurate. This checks paragraph structure and source anchoring, not all quantitative or methodological claims in the original review. |
| correction-contract | docs/record-reviews.md; Capture And Save, immutable pair rule and Correct a review by adding a new linked observation; Triage And Follow-Up | supports | Original review YAML and Markdown must remain unchanged. A later linked observation with exact predecessor identity and all affected targets is the authorized way to clarify the locator and change this finding disposition. |
| issue-context | https://github.com/CultureBotAI/ScaleupMech/issues/19; Issue body, paragraph addressing the immutable 20261213T092755Z-cw-s-independent review | context_only | The inspected issue explicitly includes the original review locator and requests append-only clarification. Its separate canonical-record paragraph-locator key is not reused here. The issue reports that the one paragraph continues across PDF pages 5–6; this audit independently verified the HTML structure, not that PDF pagination. |
| integrity-check | .temp/oa-20261213/review-cws-artifact-initial-check.log | supports | Direct post-save retry exited 0 and reported 24 valid review bundles, with declared_scopes_only coverage. |

## Limits And Additional Notes

- Artifact-provenance assessment only; scientific_review is false. The underlying scientific record, quantities, supplemental evidence and historical validation results are not independently reassessed here.
- The public publisher HTML was inspected in memory without a saved source snapshot or any library operation. PDF pagination is issue context, not an independently verified result in this audit.
- The helper integrity pass does not establish source truth or validate the scientific corpus. Root retains final integration and publication ownership.
- The first canonical check overlapped another agent saving its new bundle and reported an incomplete pair. After the save completed, a fresh direct check passed; no persisted defect was inferred from that transient state.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T093833Z-cw-s-review-locator-initial
kind: batch
repository: CultureBotAI/ScaleupMech
title: Independent audit of the original CW-S review verification locator
started_at: '2026-12-13T09:37:00Z'
finished_at: '2026-12-13T09:38:33Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This reviewer authored the CW-S scientific draft but did not
    author or edit the original scientific review artifact or root artifact audit.
    The present assessment independently checks the original review YAML and generated
    Markdown against publisher HTML. It is an artifact-provenance audit, not independent
    re-review of this reviewer-authored scientific record.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: false
summary: One confirmed minor locator defect occurs in both original review artifacts.
  The verification evidence says both paragraphs, while publisher Results subsection
  Verification test contains one paragraph. The Markdown repeats the authoritative
  YAML wording in its evidence table and embedded complete record. Preserve the originals
  and append a linked corrective observation.
source:
  git_revision: 9c350b4ccc4dbbfd25058934c1a3612ff971e18a
  state: working_tree
  inputs:
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: reviews/structured/20261213T092755Z-cw-s-independent/review.md
    sha256: b05f97075130552a064c704a6f2af2b64221b46148112896b2151c43de460814
    role: target
  - path: reviews/structured/20261213T092755Z-cw-s-independent/review.yaml
    sha256: 79261fe24d802c701ad534b39768dbd229b9f6a2701c94df14ab3b6b75720d5f
    role: target
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
scope:
  description: Bounded audit of the verification evidence locator in the immutable
    original CW-S YAML and its generated Markdown companion; complete artifact contents
    read for context.
  selection: Explicit two-artifact batch named by root after issue 19 identified the
    source-paragraph mismatch.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - CW-S-review-20261213T092755Z-yaml
  - CW-S-review-20261213T092755Z-md
  exclusions:
  - target: CW-S canonical scientific record and its independent locator-correction
      lineage
    reason: Handled by root and a separate independent reviewer under cw-s-verification-discussion-locators;
      this artifact finding uses a distinct key.
  - target: All other scientific claims, source supplements, historical test results
      and other review bundles
    reason: This audit does not repeat the original scientific verdict or certify
      its historical checks. The canonical helper checks structure and provenance,
      not source truth.
targets:
- target_id: CW-S-review-20261213T092755Z-yaml
  path: reviews/structured/20261213T092755Z-cw-s-independent/review.yaml
  label: Original CW-S independent review YAML artifact
  kind: maintained
  record_class: RecordReview
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: reviews/structured/20261213T092755Z-cw-s-independent/review.yaml
    role: Immutable authoritative observation; correction must be a new linked review,
      never an edit
- target_id: CW-S-review-20261213T092755Z-md
  path: reviews/structured/20261213T092755Z-cw-s-independent/review.md
  label: Original CW-S independent review MD artifact
  kind: generated
  record_class: RenderedRecordReview
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: reviews/structured/20261213T092755Z-cw-s-independent/review.yaml
    role: Immutable authoritative observation; correction must be a new linked review,
      never an edit
checks:
- check_id: artifact-source-locator
  name: Compare exact artifact locator with public publisher HTML
  status: passed
  required: true
  summary: Read the entire YAML and rendered Markdown, verified embedded YAML equality,
    counted exact defective occurrences, and independently inspected publisher h3#Sec11
    and its sibling structure. This completed inspection identifies F1.
  target_ids:
  - CW-S-review-20261213T092755Z-yaml
  - CW-S-review-20261213T092755Z-md
  evidence_ids:
  - original-artifacts
  - publisher-heading
- check_id: canonical-integrity
  name: Canonical structured-review integrity check
  command: .venv/bin/python scripts/record_review.py check
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Fresh direct execution exited 0 with 24 valid review bundles. An immediately
    preceding check saw another agent mid-save; after that save completed, this fresh
    check passed.
  target_ids:
  - CW-S-review-20261213T092755Z-yaml
  - CW-S-review-20261213T092755Z-md
  evidence_ids:
  - integrity-check
  scope_note: This checks immutable review shape, hashes, pairing and lineage. No
    native scientific record validation or full-suite result is claimed by this artifact
    audit.
evidence:
- evidence_id: original-artifacts
  kind: record_content
  reference: reviews/structured/20261213T092755Z-cw-s-independent/review.yaml
  locator: evidence[1] (evidence_id verification).locator, YAML line 151; sibling
    Markdown evidence table line 96 and embedded YAML line 272
  accessed_at: '2026-12-13T09:38:33Z'
  support: supports
  summary: The complete YAML has one occurrence of both paragraphs in this locator.
    The complete Markdown has two, once in the rendered evidence table and once in
    its embedded YAML. The embedded complete YAML exactly equals the authoritative
    sibling. Both original SHA-256 hashes are captured by inspect; neither file was
    edited.
- evidence_id: publisher-heading
  kind: primary_source
  reference: https://www.nature.com/articles/s41598-022-15366-5#Sec11
  locator: Results, Verification test, h3 id Sec11; the single following p element
    before the next h3 Cell concentration stability in liquid formulation
  accessed_at: '2026-12-13T09:38:33Z'
  support: refutes
  summary: An anonymous public publisher HTML request succeeded. The Verification
    test heading is followed by one p element containing the prediction, laboratory
    validation and two larger-scale results, then the next subsection heading. The
    locator phrase both paragraphs is inaccurate. This checks paragraph structure
    and source anchoring, not all quantitative or methodological claims in the original
    review.
- evidence_id: correction-contract
  kind: authority
  reference: docs/record-reviews.md
  locator: Capture And Save, immutable pair rule and Correct a review by adding a
    new linked observation; Triage And Follow-Up
  accessed_at: '2026-12-13T09:38:33Z'
  support: supports
  summary: Original review YAML and Markdown must remain unchanged. A later linked
    observation with exact predecessor identity and all affected targets is the authorized
    way to clarify the locator and change this finding disposition.
- evidence_id: issue-context
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/19
  locator: Issue body, paragraph addressing the immutable 20261213T092755Z-cw-s-independent
    review
  accessed_at: '2026-12-13T09:38:33Z'
  support: context_only
  summary: The inspected issue explicitly includes the original review locator and
    requests append-only clarification. Its separate canonical-record paragraph-locator
    key is not reused here. The issue reports that the one paragraph continues across
    PDF pages 5–6; this audit independently verified the HTML structure, not that
    PDF pagination.
- evidence_id: integrity-check
  kind: validation
  reference: .temp/oa-20261213/review-cws-artifact-initial-check.log
  accessed_at: '2026-12-13T09:38:33Z'
  support: supports
  summary: Direct post-save retry exited 0 and reported 24 valid review bundles, with
    declared_scopes_only coverage.
assessments:
- assessment_id: locator
  area: provenance
  topic: Verification source locator accuracy
  outcome: concern
  summary: F1 affects both the authoritative verification evidence locator and its
    two Markdown renderings. The source heading is sound, but the extra paragraph-count
    phrase is false.
  target_ids:
  - CW-S-review-20261213T092755Z-yaml
  - CW-S-review-20261213T092755Z-md
  evidence_ids:
  - original-artifacts
  - publisher-heading
- assessment_id: pairing
  area: consistency
  topic: Original artifact identity, pairing and preservation
  outcome: supported
  summary: The YAML and Markdown are the exact named original bundle. Their embedded
    structured content agrees, the canonical checker passes, and both original inputs
    remain unchanged. Corrective work must append a new observation.
  target_ids:
  - CW-S-review-20261213T092755Z-yaml
  - CW-S-review-20261213T092755Z-md
  evidence_ids:
  - original-artifacts
  - correction-contract
  - integrity-check
findings:
- finding_id: F1
  issue_key: cw-s-review-verification-locator
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: Original review locator incorrectly describes two verification paragraphs
  description: 'The original review evidence item verification has locator Results:
    Verification test, both paragraphs; Methods: Model validation; Abstract. Publisher
    HTML contains one paragraph under Verification test. The generated Markdown reproduces
    the same defect in its evidence table and complete embedded YAML. Append a linked
    correction clarifying the locator to Results: Verification test (single HTML paragraph;
    heading Sec11); Methods: Model validation; Abstract. Preserve both original files
    and the historical scientific observation.'
  target_ids:
  - CW-S-review-20261213T092755Z-yaml
  - CW-S-review-20261213T092755Z-md
  field_paths:
  - review.yaml:evidence[1].locator (evidence_id=verification)
  - review.md:Evidence table, verification row
  - review.md:Complete Structured Record, evidence[1].locator
  evidence_ids:
  - original-artifacts
  - publisher-heading
  - correction-contract
  - issue-context
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: reviews/structured/20261213T092755Z-cw-s-independent/review.yaml
    role: Immutable authoritative observation; correction must be a new linked review,
      never an edit
  rule_id: 'docs/record-reviews.md: precise evidence locators and append-only corrections'
  native_severity: minor
  normalization_reason: Bounded non-blocking source-locator inaccuracy in a review
    artifact. This finding changes no numerical result, scientific classification
    or source licence and does not reassess the original scientific verdict.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/19
actions:
- action_id: A1
  description: Append a new linked review observation giving the accurate Verification
    test heading locator and explicitly superseding this artifact-locator wording
    for both original files.
  finding_ids:
  - F1
  target_ids:
  - CW-S-review-20261213T092755Z-yaml
  - CW-S-review-20261213T092755Z-md
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: reviews/structured/20261213T092755Z-cw-s-independent/review.yaml
    role: Immutable authoritative observation; correction must be a new linked review,
      never an edit
  acceptance_checks:
  - 'New observation uses Results: Verification test (single HTML paragraph; heading
    Sec11); Methods: Model validation; Abstract.'
  - It retains both YAML and Markdown target IDs and exact initial review/F1 lineage
    under cw-s-review-verification-locator and issue 19.
  - Original YAML and Markdown SHA-256 hashes remain unchanged.
  - Canonical validate, save and check succeed; no edit or regeneration of the original
    pair occurs.
limitations:
- Artifact-provenance assessment only; scientific_review is false. The underlying
  scientific record, quantities, supplemental evidence and historical validation results
  are not independently reassessed here.
- The public publisher HTML was inspected in memory without a saved source snapshot
  or any library operation. PDF pagination is issue context, not an independently
  verified result in this audit.
- The helper integrity pass does not establish source truth or validate the scientific
  corpus. Root retains final integration and publication ownership.
- The first canonical check overlapped another agent saving its new bundle and reported
  an incomplete pair. After the save completed, a fresh direct check passed; no persisted
  defect was inferred from that transient state.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T092755Z-cw-s-independent
  relationship: Original scientific review retained intact; this separate audit identifies
    its verification locator wording defect.
links:
- https://www.nature.com/articles/s41598-022-15366-5#Sec11
- https://github.com/CultureBotAI/ScaleupMech/issues/19
tags:
- independent-artifact-audit
- source-locator
- append-only-correction
- not-scientific-review
```
