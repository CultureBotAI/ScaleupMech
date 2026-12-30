# Append-only clarification of the original CW-S review verification locator

- Review: 20261213T093949Z-cw-s-review-locator-clarified
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T09:38:51Z
- Finished UTC: 2026-12-13T09:39:49Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

F1 is resolved by this append-only clarification for both immutable original review artifacts: read the verification evidence locator as Results: Verification test (single HTML paragraph; heading Sec11); Methods: Model validation; Abstract. The original YAML and both Markdown renderings remain historical bytes. Their hashes are unchanged. No scientific quantities, classifications or historical conclusions are replaced by this artifact-provenance observation.

## Scope And Provenance

Bounded successor for the original CW-S YAML verification evidence locator and both corresponding generated Markdown renderings. Rechecked both original artifacts and exact initial F1; this new linked observation is the corrective artifact.

Selection: Same two artifact targets as the exact initial finding 20261213T093833Z-cw-s-review-locator-initial/F1, retained without sampling or loss of predecessor targets.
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
| Reinspect original pair and compare captured hashes | passed | True | CW-S-review-20261213T092755Z-yaml, CW-S-review-20261213T092755Z-md | Fresh helper inspection and direct SHA-256 reads reproduce both initial target hashes exactly. The same two affected target IDs are retained. No original bytes changed. |
| Canonical integrity after saving the initial finding | passed | True | CW-S-review-20261213T092755Z-yaml, CW-S-review-20261213T092755Z-md | Direct execution after the initial finding was saved exited 0 and reported 25 valid review bundles. This includes the original artifacts and the separate initial finding. |

## Scientific And Domain Assessments

### Append-only verification locator correction

provenance: supported. Targets: CW-S-review-20261213T092755Z-yaml, CW-S-review-20261213T092755Z-md.

For both original targets, this new observation supplies the accurate single-paragraph Verification test heading anchor. It supersedes only the inaccurate locator wording, without changing the historical bundle or its scientific conclusions.

### Both historical artifacts and exact finding lineage preserved

consistency: supported. Targets: CW-S-review-20261213T092755Z-yaml, CW-S-review-20261213T092755Z-md.

Both original SHA-256 hashes match the initial capture; the previous finding is retained as an immutable observation. This successor keeps every affected target and names the exact predecessor repository, review and F1.

## Findings

### F1: Original review locator incorrectly describes two verification paragraphs

minor / resolved / confirmed; issue key: cw-s-review-verification-locator.

The original review evidence item verification has locator Results: Verification test, both paragraphs; Methods: Model validation; Abstract. Publisher HTML contains one paragraph under Verification test. The generated Markdown reproduces the same defect in its evidence table and complete embedded YAML. Append a linked correction clarifying the locator to Results: Verification test (single HTML paragraph; heading Sec11); Methods: Model validation; Abstract. Preserve both original files and the historical scientific observation.

Disposition: This new immutable observation supplies the corrected verification locator for both original artifacts and all affected renderings: Results: Verification test (single HTML paragraph; heading Sec11); Methods: Model validation; Abstract. That clarification is the authorized remediation under the append-only review contract. The historical YAML and Markdown hashes remain unchanged; resolution does not claim their old text was edited, nor does it revise scientific results or adjudicate the separate canonical-record finding.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| original-artifacts | reviews/structured/20261213T092755Z-cw-s-independent/review.yaml; evidence[1] (evidence_id verification).locator, YAML line 151; sibling Markdown evidence table line 96 and embedded YAML line 272 | supports | The complete YAML has one occurrence of both paragraphs in this locator. The complete Markdown has two, once in the rendered evidence table and once in its embedded YAML. The embedded complete YAML exactly equals the authoritative sibling. Both original SHA-256 hashes are captured by inspect; neither file was edited. |
| publisher-heading | https://www.nature.com/articles/s41598-022-15366-5#Sec11; Results, Verification test, h3 id Sec11; the single following p element before the next h3 Cell concentration stability in liquid formulation | refutes | An anonymous public publisher HTML request succeeded. The Verification test heading is followed by one p element containing the prediction, laboratory validation and two larger-scale results, then the next subsection heading. The locator phrase both paragraphs is inaccurate. This checks paragraph structure and source anchoring, not all quantitative or methodological claims in the original review. |
| correction-contract | docs/record-reviews.md; Capture And Save, immutable pair rule and Correct a review by adding a new linked observation; Triage And Follow-Up | supports | Original review YAML and Markdown must remain unchanged. A later linked observation with exact predecessor identity and all affected targets is the authorized way to clarify the locator and change this finding disposition. |
| issue-context | https://github.com/CultureBotAI/ScaleupMech/issues/19; Issue body, paragraph addressing the immutable 20261213T092755Z-cw-s-independent review | context_only | The inspected issue explicitly includes the original review locator and requests append-only clarification. Its separate canonical-record paragraph-locator key is not reused here. The issue reports that the one paragraph continues across PDF pages 5–6; this audit independently verified the HTML structure, not that PDF pagination. |
| integrity-check | .temp/oa-20261213/review-cws-artifact-after-initial-check.log | supports | Direct execution after saving the initial finding exited 0 and reported 25 valid review bundles; coverage remains declared_scopes_only. |
| corrected-locator | https://www.nature.com/articles/s41598-022-15366-5#Sec11; Results: Verification test (single HTML paragraph; heading Sec11); Methods: Model validation; Abstract | supports | Corrective interpretation for original evidence_id verification: replace only the locator phrase both paragraphs with single HTML paragraph; heading Sec11. This applies to review.yaml evidence[1].locator, the verification row in review.md and that Markdown file’s embedded YAML. The publisher heading and its one following paragraph were directly inspected. The Methods and Abstract parts of the original locator are retained, not newly re-audited. |
| initial-finding | reviews/structured/20261213T093833Z-cw-s-review-locator-initial/review.yaml; F1, issue_key cw-s-review-verification-locator; both original artifact target IDs; companion Markdown | supports | The saved initial minor/open finding names the exact affected YAML and Markdown artifacts. This successor retains both targets and resolves that exact F1 through a new corrective observation, as required by the immutable-review contract. The initial observation remains intact. |

## Limits And Additional Notes

- Artifact-provenance assessment only, with scientific_review false. The original scientific claims, quantities, source supplements and historical tests are outside this successor’s reassessment scope.
- The incorrect phrase remains visible in the immutable historical files. This successor explicitly supplies its corrected interpretation; it does not claim a byte-level replacement or regeneration.
- Only the Verification test paragraph structure was independently checked here. The other retained locator components are unchanged, and PDF pagination remains issue context rather than a newly verified pagination claim.
- The direct canonical check covered 25 saved bundles before this successor. Its own validate/save/check results are integration evidence recorded by the executing agent, not preclaimed scientific support.
- No source snapshot, library transport, canonical scientific edit, Git mutation or external publication was performed by this reviewer.
- Effective corrected locator for original evidence_id verification: Results: Verification test (single HTML paragraph; heading Sec11); Methods: Model validation; Abstract.
- Affected original artifact fields: YAML evidence[1].locator; Markdown verification evidence row; Markdown embedded complete YAML evidence[1].locator.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T093949Z-cw-s-review-locator-clarified
kind: batch
repository: CultureBotAI/ScaleupMech
title: Append-only clarification of the original CW-S review verification locator
started_at: '2026-12-13T09:38:51Z'
finished_at: '2026-12-13T09:39:49Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This reviewer authored the CW-S scientific draft but did not
    author or edit the original independent scientific review. It independently verified
    the publisher HTML locator and authored the separate initial artifact finding.
    This successor supplies the requested append-only locator clarification and resolves
    that exact finding; it does not claim independent scientific re-review of this
    reviewer-authored record or independent review of its own newly written clarification.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: false
summary: 'F1 is resolved by this append-only clarification for both immutable original
  review artifacts: read the verification evidence locator as Results: Verification
  test (single HTML paragraph; heading Sec11); Methods: Model validation; Abstract.
  The original YAML and both Markdown renderings remain historical bytes. Their hashes
  are unchanged. No scientific quantities, classifications or historical conclusions
  are replaced by this artifact-provenance observation.'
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
  - path: reviews/structured/20261213T093833Z-cw-s-review-locator-initial/review.md
    sha256: 8463c6f1f40d26308f5357324bc1eb6852f873d22d102e2dd18fa6f74ad67321
    role: context
  - path: reviews/structured/20261213T093833Z-cw-s-review-locator-initial/review.yaml
    sha256: 4f1e552e138f8531fc4bb4077ce9f801bb41bbf55f210caed7c3a2cf4fc49cfd
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
scope:
  description: Bounded successor for the original CW-S YAML verification evidence
    locator and both corresponding generated Markdown renderings. Rechecked both original
    artifacts and exact initial F1; this new linked observation is the corrective
    artifact.
  selection: Same two artifact targets as the exact initial finding 20261213T093833Z-cw-s-review-locator-initial/F1,
    retained without sampling or loss of predecessor targets.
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
- check_id: artifact-preservation
  name: Reinspect original pair and compare captured hashes
  status: passed
  required: true
  summary: Fresh helper inspection and direct SHA-256 reads reproduce both initial
    target hashes exactly. The same two affected target IDs are retained. No original
    bytes changed.
  target_ids:
  - CW-S-review-20261213T092755Z-yaml
  - CW-S-review-20261213T092755Z-md
  evidence_ids:
  - original-artifacts
  - corrected-locator
  - initial-finding
- check_id: canonical-integrity
  name: Canonical integrity after saving the initial finding
  command: .venv/bin/python scripts/record_review.py check
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Direct execution after the initial finding was saved exited 0 and reported
    25 valid review bundles. This includes the original artifacts and the separate
    initial finding.
  target_ids:
  - CW-S-review-20261213T092755Z-yaml
  - CW-S-review-20261213T092755Z-md
  evidence_ids:
  - integrity-check
  scope_note: The successor itself still passes the canonical validate/save rechecks
    before publication. No fresh scientific corpus or full-suite claim is made.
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
  reference: .temp/oa-20261213/review-cws-artifact-after-initial-check.log
  accessed_at: '2026-12-13T09:39:49Z'
  support: supports
  summary: Direct execution after saving the initial finding exited 0 and reported
    25 valid review bundles; coverage remains declared_scopes_only.
- evidence_id: corrected-locator
  kind: primary_source
  reference: https://www.nature.com/articles/s41598-022-15366-5#Sec11
  locator: 'Results: Verification test (single HTML paragraph; heading Sec11); Methods:
    Model validation; Abstract'
  accessed_at: '2026-12-13T09:38:33Z'
  support: supports
  summary: 'Corrective interpretation for original evidence_id verification: replace
    only the locator phrase both paragraphs with single HTML paragraph; heading Sec11.
    This applies to review.yaml evidence[1].locator, the verification row in review.md
    and that Markdown file’s embedded YAML. The publisher heading and its one following
    paragraph were directly inspected. The Methods and Abstract parts of the original
    locator are retained, not newly re-audited.'
- evidence_id: initial-finding
  kind: prior_review
  reference: reviews/structured/20261213T093833Z-cw-s-review-locator-initial/review.yaml
  locator: F1, issue_key cw-s-review-verification-locator; both original artifact
    target IDs; companion Markdown
  accessed_at: '2026-12-13T09:39:49Z'
  support: supports
  summary: The saved initial minor/open finding names the exact affected YAML and
    Markdown artifacts. This successor retains both targets and resolves that exact
    F1 through a new corrective observation, as required by the immutable-review contract.
    The initial observation remains intact.
assessments:
- assessment_id: corrected-anchor
  area: provenance
  topic: Append-only verification locator correction
  outcome: supported
  summary: For both original targets, this new observation supplies the accurate single-paragraph
    Verification test heading anchor. It supersedes only the inaccurate locator wording,
    without changing the historical bundle or its scientific conclusions.
  target_ids:
  - CW-S-review-20261213T092755Z-yaml
  - CW-S-review-20261213T092755Z-md
  evidence_ids:
  - publisher-heading
  - corrected-locator
  - initial-finding
- assessment_id: pairing
  area: consistency
  topic: Both historical artifacts and exact finding lineage preserved
  outcome: supported
  summary: Both original SHA-256 hashes match the initial capture; the previous finding
    is retained as an immutable observation. This successor keeps every affected target
    and names the exact predecessor repository, review and F1.
  target_ids:
  - CW-S-review-20261213T092755Z-yaml
  - CW-S-review-20261213T092755Z-md
  evidence_ids:
  - original-artifacts
  - correction-contract
  - initial-finding
  - integrity-check
findings:
- finding_id: F1
  issue_key: cw-s-review-verification-locator
  category: provenance
  severity: minor
  status: resolved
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
  - corrected-locator
  - initial-finding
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
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T093833Z-cw-s-review-locator-initial
    finding_id: F1
  disposition_reason: 'This new immutable observation supplies the corrected verification
    locator for both original artifacts and all affected renderings: Results: Verification
    test (single HTML paragraph; heading Sec11); Methods: Model validation; Abstract.
    That clarification is the authorized remediation under the append-only review
    contract. The historical YAML and Markdown hashes remain unchanged; resolution
    does not claim their old text was edited, nor does it revise scientific results
    or adjudicate the separate canonical-record finding.'
actions: []
limitations:
- Artifact-provenance assessment only, with scientific_review false. The original
  scientific claims, quantities, source supplements and historical tests are outside
  this successor’s reassessment scope.
- The incorrect phrase remains visible in the immutable historical files. This successor
  explicitly supplies its corrected interpretation; it does not claim a byte-level
  replacement or regeneration.
- Only the Verification test paragraph structure was independently checked here. The
  other retained locator components are unchanged, and PDF pagination remains issue
  context rather than a newly verified pagination claim.
- The direct canonical check covered 25 saved bundles before this successor. Its own
  validate/save/check results are integration evidence recorded by the executing agent,
  not preclaimed scientific support.
- No source snapshot, library transport, canonical scientific edit, Git mutation or
  external publication was performed by this reviewer.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T092755Z-cw-s-independent
  relationship: Original scientific review retained intact; this separate audit identifies
    its verification locator wording defect.
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T093833Z-cw-s-review-locator-initial
  relationship: Exact predecessor containing F1; resolved by this new append-only
    locator clarification while preserving both its affected targets.
links:
- https://www.nature.com/articles/s41598-022-15366-5#Sec11
- https://github.com/CultureBotAI/ScaleupMech/issues/19
tags:
- independent-artifact-audit
- source-locator
- append-only-correction
- not-scientific-review
notes:
- 'Effective corrected locator for original evidence_id verification: Results: Verification
  test (single HTML paragraph; heading Sec11); Methods: Model validation; Abstract.'
- 'Affected original artifact fields: YAML evidence[1].locator; Markdown verification
  evidence row; Markdown embedded complete YAML evidence[1].locator.'
```
