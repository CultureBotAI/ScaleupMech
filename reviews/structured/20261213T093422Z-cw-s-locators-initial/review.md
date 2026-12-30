# Independent CW-S reassessment: repeated source paragraph locators

- Review: 20261213T093422Z-cw-s-locators-initial
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T09:33:10Z
- Finished UTC: 2026-12-13T09:34:22Z
- Reviewer: Codex independent review agent (/root/review_yanglinensis) (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One confirmed minor locator defect: ten Verification test locators incorrectly specify two paragraphs, and eight Discussion locators mistake an internal sentence for a paragraph opening. Original publisher HTML resolves both anchors. The scientific quantities and experimental/model separation remain supported; a bounded native locator correction is required.

## Scope And Provenance

Bounded reassessment of all eighteen repeated paragraph locators in the complete CW-S record at the held ten-record head, plus CREATE history and preservation of the earlier full review.

Selection: Exact current CW-S record selected after issue 19; canonical bytes match the previously fully read and reviewed record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 9c350b4ccc4dbbfd25058934c1a3612ff971e18a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:bacillus-subtilis-cw-s-scale-transfer | data/scale_transfers/bacillus-subtilis-cw-s-scale-transfer.yaml | maintained | Bacillus subtilis CW-S viable-cell production at laboratory, pilot and industrial scales |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Original publisher paragraph-boundary inspection | passed | True | ScaleupMech:bacillus-subtilis-cw-s-scale-transfer | Directly inspected full p elements from original public HTML in memory, rather than treating web-reader line breaks as paragraph boundaries. Matched every repeated canonical locator. CWS-001 records the confirmed mismatch. |
| Fresh native schema, references and history validation | passed | True | ScaleupMech:bacillus-subtilis-cw-s-scale-transfer | Reviewer observed exit 0 and ten validated records. Structural validity does not negate the locator defect. |
| Post-correction integration gates | not_applicable | False | ScaleupMech:bacillus-subtilis-cw-s-scale-transfer | This is the initial open finding before correction. Root owns fresh integration checks after the native edit. |

## Scientific And Domain Assessments

### Source subsection and paragraph anchors

evidence: concern. Targets: ScaleupMech:bacillus-subtilis-cw-s-scale-transfer.

CWS-001 confirms that eighteen repeated source locators incorrectly describe the primary HTML paragraph structure. Use the subsection heading and correct paragraph or sentence anchor consistently.

### Supported quantitative content

quantity: supported. Targets: ScaleupMech:bacillus-subtilis-cw-s-scale-transfer.

The numerical result claims remain supported and the correction can be limited to locators plus native history.

### Immutable earlier observations and valid current target

provenance: supported. Targets: ScaleupMech:bacillus-subtilis-cw-s-scale-transfer.

Current record and CREATE history hashes are bound by inspect; direct native validation passes. Earlier review remains unchanged and is not silently treated as resolving this finding.

## Findings

### CWS-001: Correct repeated Verification and Discussion paragraph anchors

minor / open / confirmed; issue key: cw-s-verification-discussion-locators.

The Verification test is one publisher HTML paragraph, but ten record locators describe both paragraphs. Eight additional locators identify the CW-S manufacturing sentence as a Discussion paragraph beginning, although it sits inside the paragraph beginning Additional parameters such as pH. Correct all repeated anchors without changing supported scientific quantities.

## Recommended Actions And Acceptance Checks

### correct-locators

Use a native EDIT to correct all ten Verification test anchors and eight Discussion anchors, then obtain independent re-review of the exact correction.

- All eighteen affected locator strings use the actual subsection, paragraph or internal sentence anchor.
- Scientific content is unchanged outside locator strings and appended native history.
- Fresh native validation and corrected-corpus integration checks pass.
- A successor references this exact repository/review/finding occurrence and issue 19; the original full review and this initial finding stay immutable.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| publisher-paragraphs | https://www.nature.com/articles/s41598-022-15366-5; Results: Verification test, single HTML paragraph; Discussion paragraph beginning Additional parameters such as pH, internal CW-S manufacturing sentence | refutes | One HTML p element contains both the prediction and all three observed validation results. The manufacturing sentence is inside the Discussion paragraph beginning Additional parameters such as pH. The original HTML paragraph structure contradicts both repeated locator descriptions. Public HTML was read in memory; no source file or snapshot hash is claimed. |
| canonical-locators | data/scale_transfers/bacillus-subtilis-cw-s-scale-transfer.yaml; All eighteen field paths listed in CWS-001 | supports | Ten locator strings say both paragraphs under Verification test; eight describe the internal manufacturing sentence as a paragraph beginning. The entire record was previously read, identical current bytes were verified, and all eighteen occurrences were enumerated again. |
| quantities | https://www.nature.com/articles/s41598-022-15366-5; Results: Verification test; Discussion internal manufacturing sentence | supports | The locator defect does not alter source support for 9.84 × 10^8, 2.05 × 10^9 and 2.01 × 10^9 CFU/mL observed results, the separate 9.78 × 10^8 prediction, or the source scale labels. No scientific value or qualifier correction is requested. |
| old-review | reviews/structured/20261213T092755Z-cw-s-independent/review.yaml; Original full review, preserved unchanged | context_only | The earlier pass-with-limitations report overlooked the paragraph-anchor precision defect and itself repeats both paragraphs once. It is retained as a historical observation; its metadata clarification is assigned for separate independent assessment. |
| issue19 | https://github.com/CultureBotAI/ScaleupMech/issues/19; Issue title and body read through gh issue view 19 | supports | The open issue requests correction of the repeated Verification and Discussion anchors, retaining scientific results and appending native history. |
| native-log | .temp/oa-20261213/review-cws-locators-initial-native.log; Complete direct validator output | supports | Fresh execution exited 0 and validated ten scale-transfer records. |

## Limits And Additional Notes

- This review newly assesses the canonical record locator defect only; it does not independently certify the reviewer-authored historical report. Separate append-only metadata clarification is root-coordinated.
- The original public HTML was read directly in memory. No source snapshot hash, saved full text, library acquisition or publication success is claimed.
- No claim that PDF visual line or page breaks define paragraph boundaries is made. No figure digitization, new calculation or quantity adjustment is warranted.
- Fresh native validation covers ten current records, while this scientific finding concerns CW-S only. Full integration after correction remains pending.
- No canonical scientific record, history, Git or GitHub mutation was performed by this reviewer.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T093422Z-cw-s-locators-initial
kind: record
repository: CultureBotAI/ScaleupMech
title: 'Independent CW-S reassessment: repeated source paragraph locators'
started_at: '2026-12-13T09:33:10Z'
finished_at: '2026-12-13T09:34:22Z'
reviewer:
  identity: Codex independent review agent (/root/review_yanglinensis)
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This reviewer did not author or edit the CW-S scientific record
    or CREATE history. It authored the earlier full review, which remains immutable.
    Prompted by issue 19 during the exact-head PR audit, it independently read original
    public publisher HTML paragraph elements, confirmed all repeated canonical locator
    occurrences and retained the supported scientific values. The earlier review artifact
    is context, not an independently audited target of this assessment; root coordinates
    separate independent clarification of that report.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: 'One confirmed minor locator defect: ten Verification test locators incorrectly
  specify two paragraphs, and eight Discussion locators mistake an internal sentence
  for a paragraph opening. Original publisher HTML resolves both anchors. The scientific
  quantities and experimental/model separation remain supported; a bounded native
  locator correction is required.'
source:
  git_revision: 9c350b4ccc4dbbfd25058934c1a3612ff971e18a
  state: working_tree
  inputs:
  - path: data/scale_transfers/bacillus-subtilis-cw-s-scale-transfer.yaml
    sha256: 202e6d6e62de05ab58be359b8a43aee2db59cc5e00c68c685bd9453e4f20531d
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/bacillus-subtilis-cw-s-scale-transfer/2026-12-13T092457Z-codex-discover-bacterial-188800.yaml
    sha256: 74f82f2e904c41723dd78216a6b9010406abbe2b5b9d351b0b929c876e0cd866
    role: context
  - path: reviews/structured/20261213T092755Z-cw-s-independent/review.yaml
    sha256: 79261fe24d802c701ad534b39768dbd229b9f6a2701c94df14ab3b6b75720d5f
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Bounded reassessment of all eighteen repeated paragraph locators in
    the complete CW-S record at the held ten-record head, plus CREATE history and
    preservation of the earlier full review.
  selection: Exact current CW-S record selected after issue 19; canonical bytes match
    the previously fully read and reviewed record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  exclusions:
  - target: Other scientific claims and other records
    reason: No fresh complete source re-review is claimed; unchanged CW-S quantities/contexts
      retain the preceding full assessment and the exact-head audit checked the canonical
      bytes.
  - target: Earlier CW-S review as an independent metadata-audit target
    reason: This reviewer authored that report, which repeats the paragraph description
      once. Root coordinates a separate independent append-only clarification; the
      original is not edited.
targets:
- target_id: ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  path: data/scale_transfers/bacillus-subtilis-cw-s-scale-transfer.yaml
  label: Bacillus subtilis CW-S viable-cell production at laboratory, pilot and industrial
    scales
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/bacillus-subtilis-cw-s-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-paragraphs
  name: Original publisher paragraph-boundary inspection
  status: passed
  required: true
  summary: Directly inspected full p elements from original public HTML in memory,
    rather than treating web-reader line breaks as paragraph boundaries. Matched every
    repeated canonical locator. CWS-001 records the confirmed mismatch.
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  evidence_ids:
  - publisher-paragraphs
  - canonical-locators
- check_id: native
  name: Fresh native schema, references and history validation
  status: passed
  required: true
  command: UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: Reviewer observed exit 0 and ten validated records. Structural validity
    does not negate the locator defect.
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  evidence_ids:
  - native-log
- check_id: corrected-integration
  name: Post-correction integration gates
  status: not_applicable
  required: false
  summary: This is the initial open finding before correction. Root owns fresh integration
    checks after the native edit.
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
evidence:
- evidence_id: publisher-paragraphs
  kind: primary_source
  reference: https://www.nature.com/articles/s41598-022-15366-5
  locator: 'Results: Verification test, single HTML paragraph; Discussion paragraph
    beginning Additional parameters such as pH, internal CW-S manufacturing sentence'
  accessed_at: '2026-12-13T09:34:22Z'
  support: refutes
  summary: One HTML p element contains both the prediction and all three observed
    validation results. The manufacturing sentence is inside the Discussion paragraph
    beginning Additional parameters such as pH. The original HTML paragraph structure
    contradicts both repeated locator descriptions. Public HTML was read in memory;
    no source file or snapshot hash is claimed.
- evidence_id: canonical-locators
  kind: record_content
  reference: data/scale_transfers/bacillus-subtilis-cw-s-scale-transfer.yaml
  locator: All eighteen field paths listed in CWS-001
  accessed_at: '2026-12-13T09:34:22Z'
  support: supports
  summary: Ten locator strings say both paragraphs under Verification test; eight
    describe the internal manufacturing sentence as a paragraph beginning. The entire
    record was previously read, identical current bytes were verified, and all eighteen
    occurrences were enumerated again.
- evidence_id: quantities
  kind: primary_source
  reference: https://www.nature.com/articles/s41598-022-15366-5
  locator: 'Results: Verification test; Discussion internal manufacturing sentence'
  accessed_at: '2026-12-13T09:34:22Z'
  support: supports
  summary: The locator defect does not alter source support for 9.84 × 10^8, 2.05
    × 10^9 and 2.01 × 10^9 CFU/mL observed results, the separate 9.78 × 10^8 prediction,
    or the source scale labels. No scientific value or qualifier correction is requested.
- evidence_id: old-review
  kind: prior_review
  reference: reviews/structured/20261213T092755Z-cw-s-independent/review.yaml
  locator: Original full review, preserved unchanged
  accessed_at: '2026-12-13T09:34:22Z'
  support: context_only
  summary: The earlier pass-with-limitations report overlooked the paragraph-anchor
    precision defect and itself repeats both paragraphs once. It is retained as a
    historical observation; its metadata clarification is assigned for separate independent
    assessment.
- evidence_id: issue19
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/19
  locator: Issue title and body read through gh issue view 19
  accessed_at: '2026-12-13T09:34:22Z'
  support: supports
  summary: The open issue requests correction of the repeated Verification and Discussion
    anchors, retaining scientific results and appending native history.
- evidence_id: native-log
  kind: validation
  reference: .temp/oa-20261213/review-cws-locators-initial-native.log
  locator: Complete direct validator output
  accessed_at: '2026-12-13T09:34:22Z'
  support: supports
  summary: Fresh execution exited 0 and validated ten scale-transfer records.
assessments:
- assessment_id: locator-precision
  area: evidence
  topic: Source subsection and paragraph anchors
  outcome: concern
  summary: CWS-001 confirms that eighteen repeated source locators incorrectly describe
    the primary HTML paragraph structure. Use the subsection heading and correct paragraph
    or sentence anchor consistently.
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  evidence_ids:
  - publisher-paragraphs
  - canonical-locators
- assessment_id: retained-values
  area: quantity
  topic: Supported quantitative content
  outcome: supported
  summary: The numerical result claims remain supported and the correction can be
    limited to locators plus native history.
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  evidence_ids:
  - quantities
- assessment_id: history-and-scope
  area: provenance
  topic: Immutable earlier observations and valid current target
  outcome: supported
  summary: Current record and CREATE history hashes are bound by inspect; direct native
    validation passes. Earlier review remains unchanged and is not silently treated
    as resolving this finding.
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  evidence_ids:
  - canonical-locators
  - old-review
  - native-log
findings:
- finding_id: CWS-001
  issue_key: cw-s-verification-discussion-locators
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Correct repeated Verification and Discussion paragraph anchors
  description: The Verification test is one publisher HTML paragraph, but ten record
    locators describe both paragraphs. Eight additional locators identify the CW-S
    manufacturing sentence as a Discussion paragraph beginning, although it sits inside
    the paragraph beginning Additional parameters such as pH. Correct all repeated
    anchors without changing supported scientific quantities.
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  field_paths:
  - process_context.evidence[1].locator
  - conditions[0].volumes[0].quantity.evidence[0].locator
  - conditions[0].evidence[1].locator
  - conditions[0].evidence[2].locator
  - conditions[1].volumes[0].quantity.evidence[0].locator
  - conditions[1].evidence[1].locator
  - conditions[1].evidence[2].locator
  - conditions[2].volumes[0].quantity.evidence[0].locator
  - conditions[2].evidence[1].locator
  - conditions[2].evidence[2].locator
  - measurements[0].quantity.evidence[0].locator
  - measurements[1].quantity.evidence[0].locator
  - measurements[2].quantity.evidence[0].locator
  - measurements[3].quantity.evidence[0].locator
  - comparisons[0].evidence[0].locator
  - comparisons[0].evidence[3].locator
  - evidence[1].locator
  - evidence[2].locator
  evidence_ids:
  - publisher-paragraphs
  - canonical-locators
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/bacillus-subtilis-cw-s-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  native_severity: minor
  normalization_reason: Bounded locator precision defect. The cited source, strain,
    reported quantities and observation/model distinction remain supported; no identity
    change or unsupported numerical result was identified.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/19
actions:
- action_id: correct-locators
  description: Use a native EDIT to correct all ten Verification test anchors and
    eight Discussion anchors, then obtain independent re-review of the exact correction.
  finding_ids:
  - CWS-001
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/bacillus-subtilis-cw-s-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  acceptance_checks:
  - All eighteen affected locator strings use the actual subsection, paragraph or
    internal sentence anchor.
  - Scientific content is unchanged outside locator strings and appended native history.
  - Fresh native validation and corrected-corpus integration checks pass.
  - A successor references this exact repository/review/finding occurrence and issue
    19; the original full review and this initial finding stay immutable.
limitations:
- This review newly assesses the canonical record locator defect only; it does not
  independently certify the reviewer-authored historical report. Separate append-only
  metadata clarification is root-coordinated.
- The original public HTML was read directly in memory. No source snapshot hash, saved
  full text, library acquisition or publication success is claimed.
- No claim that PDF visual line or page breaks define paragraph boundaries is made.
  No figure digitization, new calculation or quantity adjustment is warranted.
- Fresh native validation covers ten current records, while this scientific finding
  concerns CW-S only. Full integration after correction remains pending.
- No canonical scientific record, history, Git or GitHub mutation was performed by
  this reviewer.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T092755Z-cw-s-independent
  relationship: Earlier full independent source review retained unchanged; this new
    observation records a missed source-locator defect.
links:
- https://www.nature.com/articles/s41598-022-15366-5
- https://github.com/CultureBotAI/ScaleupMech/issues/19
tags:
- independent
- scientific-review
- source-locators
- initial-finding
```
