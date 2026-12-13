# MT01 dry-biomass endpoint classification: resolved successor

- Review: 20261213T112750Z-mt01-classification-resolved
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T11:25:56.497943Z
- Finished UTC: 2026-12-13T11:27:50.467312Z
- Reviewer: Codex discover_yeast_fungal review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

MT01-001 is resolved: dw-5l and dw-200l now use BIOMASS for consistent biomass retrieval. Those are the only scientific changes; all twelve quantity objects, maximum/final timing distinctions, assay caveats and mean-productivity comparison remain intact. Original CREATE and earlier clean/initial reviews are unchanged. Reviewer native validation and corrected root full/vendored gates passed.

## Scope And Provenance

Bounded independent re-review of both endpoint-category fields from MT01-001, exact unchanged scientific content, native EDIT/CREATE continuity and immutable review lineage.

Selection: Exact requested corrected MT01 file at held bb6ccf24, SHA256 d1b14c3bf82a1a9b4c3e980798163cc3975026aff0c59235497e78d3d4715b80; no sampling.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base bb6ccf24ec7d31d406139261f260520f5ff016e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer | data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml | maintained | Chlorella vulgaris MT01 heterotrophic biomass scale transfer in 5-L and 200-L fermenters |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent source classification and exact scientific delta | passed | True | ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer | Source dry-biomass meaning, corrected BIOMASS fields and unchanged quantity/claim content verified; CREATE preserved and native EDIT consistent. |
| Reviewer native validation | passed | True | ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer | Actual reviewer exit 0; 24 corrected records validated. |
| Root corrected full integration gate | passed | True | ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer | Actual root exit 0; 24 records, 231 passed, 3 skipped, 7 subtests in 21.89s. |
| Root corrected governed-artifact gate | passed | True | ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer | Actual root exit 0; 22 artifacts match the pin. |

## Scientific And Domain Assessments

### Both dry-biomass categories match the accepted corpus convention

representation: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

Both retained concentrations now carry BIOMASS, consistent with their source meaning and explicit names/bases. This implements category-specific retrieval without claiming that prior TITER was schema-invalid.

### All other scientific fields and quantities unchanged

consistency: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

Independent complete comparison permits only the two endpoint substitutions. All twelve quantities, assay/timing limitations and the structured rate comparison are preserved.

### Exact finding resolution and append-only records

provenance: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

The successor points to the initial MT01-001 occurrence and retains both affected fields/target. It preserves original CREATE and both previous immutable bundles; the earlier clean report remains context only.

### Fresh corrected-corpus validation

schema: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

Reviewer native validation and separately attributed root corrected 24 full/vendored gates passed.

## Findings

### MT01-001: Dry-biomass endpoints now use BIOMASS

minor / resolved / confirmed; issue key: mt01-dry-biomass-endpoint-classification.

The two source-reported dry-biomass concentrations dw-5l and dw-200l now use BIOMASS, implementing the accepted corpus retrieval-consistency correction. Prior TITER typing was schema-valid. No numerical values, units, timings, assay caveats or mean-productivity comparison changed.

Disposition: Independent exact-field and complete-content comparison confirms both requested category changes, with all other scientific content preserved. Native EDIT history is appended, original CREATE and both earlier review bundles remain unchanged, and fresh native/full/vendored gates pass.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-biomass | https://doi.org/10.3389/fbioe.2020.00469; Sampling and Growth Assessment, dry-weight determination paragraph; Scale-Up Case Study: MT01 Growth Validation in 5-L and 200-L Fermenters, paragraph beginning In the 5-L fermenters | supports | A fresh anonymous in-memory read of NLM JATS, 102930 bytes, SHA256 bfe520e9f7591dfc3f64673d9e4e388a39d6d9bbf844a2ec2317b41e706c598c, confirms whole-culture dry biomass. Methods uses washed-filter dry mass or the DW/OD fallback. Results assigns MT01 maximum DW 110.85 g L−1 near 60 h and final DW 97.13 g L−1 near 75 h. These are biomass concentrations rather than a separate product concentration; no numerical or analytical claim is changed. |
| corrected-fields | data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml; measurements[measurement_id=dw-5l].endpoint and measurements[measurement_id=dw-200l].endpoint, all scientific content and inline history | supports | Current canonical SHA256 d1b14c3bf82a1a9b4c3e980798163cc3975026aff0c59235497e78d3d4715b80. Both named endpoints now read BIOMASS. An independent complete parsed comparison proves those two category substitutions are the only scientific changes. All twelve quantity objects, condition fields, names, values, units, bases, source claims, timing, limits and the mean-productivity comparison remain unchanged. |
| history-continuity | history/records/chlorella-vulgaris-mt01-heterotrophic-scale-transfer/2026-12-13T112533Z-codex-researcher-caaba8.yaml; Sole appended EDIT sidecar and corresponding second inline event; original CREATE sidecar | supports | EDIT caaba8 is timestamped 2026-12-13T11:25:33Z, attributed to codex-researcher/GPT-Rosalind/Codex, identifies the exact record and issue 26 two-category correction, and matches the inline event. Original CREATE sidecar SHA256 8ecc9fa3f5b567612d87e7cedc0a9bc4c199727e11471a37d4403cd511a92f89 remains unchanged. No review event was substituted for scientific curation history. |
| prior-finding | reviews/structured/20261213T112130Z-mt01-classification-initial/review.yaml; MT01-001 / mt01-dry-biomass-endpoint-classification and its two endpoint field paths | supports | The first canonical finding requested BIOMASS for the two dry-biomass concentrations while explicitly acknowledging valid prior TITER typing and unchanged quantitative science. Its YAML and rendered Markdown hashes match the saved originals. This successor resolves that exact finding without changing its first occurrence. |
| earlier-clean | reviews/structured/20261213T111603Z-mt01-independent/review.yaml; Earlier complete review and optional endpoint-specificity note | context_only | The earlier clean report and rendered Markdown remain byte-for-byte unchanged. Their source-support verdict and prior optional-category judgment are retained as historical context, not a predecessor finding to resolve. |
| native | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/mt01-classification-resolved-native.log | supports | Reviewer directly ran .venv/bin/scaleupmech validate after fresh inspection, actual exit 0: 24 records validated, including corrected endpoint references and native append-only history. |
| full-suite | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-twenty-four-corrected.log | supports | Root confirmed terminal exit 0 for corrected 24 session 63745. Reviewer independently read the complete log: lint passed, 24 records validated, 231 tests passed, 3 skipped and 7 subtests passed in 21.89s. This is attributed root execution, not a reviewer-run full suite. |
| vendored | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-vendored-twenty-four-corrected.log | supports | Root confirmed terminal exit 0 for session 10676. The independently read log reports 22 governed artifacts matching the pinned revision. |

## Limits And Additional Notes

- This successor resolves only the two-field category finding and verifies scientific continuity; it is not a new full source audit.
- The source dry-weight fallback route, unequal approximate endpoint times, undefined concentration uncertainty and conflicting Table 3 footnote remain explicit unchanged limitations.
- The prior TITER choice was schema-valid and its numerical scientific content was supported. Resolution implements the accepted corpus retrieval convention without retrospectively changing earlier judgments.
- Relevant primary paragraphs were independently reread for the initial finding in this same session. This successor uses that exact source evidence and newly inspected canonical bytes; no fresh source download, library transport or Git mutation is claimed.
- The record is reviewed as held working-tree data. No future hosted check, publication or issue closure is asserted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T112750Z-mt01-classification-resolved
kind: record
repository: CultureBotAI/ScaleupMech
title: 'MT01 dry-biomass endpoint classification: resolved successor'
started_at: '2026-12-13T11:25:56.497943Z'
finished_at: '2026-12-13T11:27:50.467312Z'
reviewer:
  identity: Codex discover_yeast_fungal review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The bacterial agent authored the record and root performed the
    two-field native EDIT. This reviewer made no record or history change. It independently
    checked source support, exact corrected bytes, complete scientific continuity
    and append-only history; its earlier clean and initial-finding reports remain
    immutable.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: 'MT01-001 is resolved: dw-5l and dw-200l now use BIOMASS for consistent biomass
  retrieval. Those are the only scientific changes; all twelve quantity objects, maximum/final
  timing distinctions, assay caveats and mean-productivity comparison remain intact.
  Original CREATE and earlier clean/initial reviews are unchanged. Reviewer native
  validation and corrected root full/vendored gates passed.'
source:
  git_revision: bb6ccf24ec7d31d406139261f260520f5ff016e1
  state: working_tree
  inputs:
  - path: data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml
    sha256: d1b14c3bf82a1a9b4c3e980798163cc3975026aff0c59235497e78d3d4715b80
    role: target
  - path: data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml
    sha256: 95f7d9cc0eac32d459cae6d572f1b9766892989888e3a1292b1afe1581564fe3
    role: context
  - path: data/scale_transfers/rhodotorula-glutinis-kaec61-lipid-scale-context.yaml
    sha256: b20cce735a96be3ad57ea191e27a6d8f67b7713c86fe98f81ee2e649d4a4f0e1
    role: context
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: history/records/chlorella-vulgaris-mt01-heterotrophic-scale-transfer/2026-12-13T111249Z-codex-discover-bacterial-a929bf.yaml
    sha256: 8ecc9fa3f5b567612d87e7cedc0a9bc4c199727e11471a37d4403cd511a92f89
    role: context
  - path: history/records/chlorella-vulgaris-mt01-heterotrophic-scale-transfer/2026-12-13T112533Z-codex-researcher-caaba8.yaml
    sha256: 0603bbe0e788a162ccc52d22c7a0946f9dcaac23eaa4321d969532117e280b66
    role: context
  - path: reviews/structured/20261213T111603Z-mt01-independent/review.yaml
    sha256: 72d693de325181ca0aeafe501dc9f92fb3a26e231a7b981961642347c3a504bf
    role: context
  - path: reviews/structured/20261213T112130Z-mt01-classification-initial/review.yaml
    sha256: 08a2e9ac480323b9864c667421f2508ce12652f4531bac962f4c3c360d40460d
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Bounded independent re-review of both endpoint-category fields from
    MT01-001, exact unchanged scientific content, native EDIT/CREATE continuity and
    immutable review lineage.
  selection: Exact requested corrected MT01 file at held bb6ccf24, SHA256 d1b14c3bf82a1a9b4c3e980798163cc3975026aff0c59235497e78d3d4715b80;
    no sampling.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  exclusions:
  - target: A new full review of every MT01 claim and other scientific records
    reason: The earlier complete source review remains available; this successor resolves
      only the stated two-field finding and verifies content continuity.
  - target: Future revisions, raw-data reproduction, hosted publication and merge
      decisions
    reason: These are outside the current held working-tree re-review.
targets:
- target_id: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  path: data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml
  label: Chlorella vulgaris MT01 heterotrophic biomass scale transfer in 5-L and 200-L
    fermenters
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: bounded-source-and-diff
  name: Independent source classification and exact scientific delta
  status: passed
  required: true
  summary: Source dry-biomass meaning, corrected BIOMASS fields and unchanged quantity/claim
    content verified; CREATE preserved and native EDIT consistent.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - primary-biomass
  - corrected-fields
  - history-continuity
  - prior-finding
  - earlier-clean
- check_id: native
  name: Reviewer native validation
  command: .venv/bin/scaleupmech validate
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Actual reviewer exit 0; 24 corrected records validated.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - native
  scope_note: Root integration executions are attributed separately from reviewer
    native validation. Structural gates do not broaden the bounded scientific scope.
- check_id: full-suite
  name: Root corrected full integration gate
  command: just check
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Actual root exit 0; 24 records, 231 passed, 3 skipped, 7 subtests in 21.89s.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - full-suite
  scope_note: Root integration executions are attributed separately from reviewer
    native validation. Structural gates do not broaden the bounded scientific scope.
- check_id: vendored
  name: Root corrected governed-artifact gate
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Actual root exit 0; 22 artifacts match the pin.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - vendored
  scope_note: Root integration executions are attributed separately from reviewer
    native validation. Structural gates do not broaden the bounded scientific scope.
evidence:
- evidence_id: primary-biomass
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00469
  locator: 'Sampling and Growth Assessment, dry-weight determination paragraph; Scale-Up
    Case Study: MT01 Growth Validation in 5-L and 200-L Fermenters, paragraph beginning
    In the 5-L fermenters'
  accessed_at: '2026-12-13T11:21:30.683022Z'
  support: supports
  summary: A fresh anonymous in-memory read of NLM JATS, 102930 bytes, SHA256 bfe520e9f7591dfc3f64673d9e4e388a39d6d9bbf844a2ec2317b41e706c598c,
    confirms whole-culture dry biomass. Methods uses washed-filter dry mass or the
    DW/OD fallback. Results assigns MT01 maximum DW 110.85 g L−1 near 60 h and final
    DW 97.13 g L−1 near 75 h. These are biomass concentrations rather than a separate
    product concentration; no numerical or analytical claim is changed.
- evidence_id: corrected-fields
  kind: record_content
  reference: data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml
  locator: measurements[measurement_id=dw-5l].endpoint and measurements[measurement_id=dw-200l].endpoint,
    all scientific content and inline history
  accessed_at: '2026-12-13T11:27:50.467312Z'
  support: supports
  summary: Current canonical SHA256 d1b14c3bf82a1a9b4c3e980798163cc3975026aff0c59235497e78d3d4715b80.
    Both named endpoints now read BIOMASS. An independent complete parsed comparison
    proves those two category substitutions are the only scientific changes. All twelve
    quantity objects, condition fields, names, values, units, bases, source claims,
    timing, limits and the mean-productivity comparison remain unchanged.
- evidence_id: history-continuity
  kind: record_content
  reference: history/records/chlorella-vulgaris-mt01-heterotrophic-scale-transfer/2026-12-13T112533Z-codex-researcher-caaba8.yaml
  locator: Sole appended EDIT sidecar and corresponding second inline event; original
    CREATE sidecar
  accessed_at: '2026-12-13T11:27:50.467312Z'
  support: supports
  summary: EDIT caaba8 is timestamped 2026-12-13T11:25:33Z, attributed to codex-researcher/GPT-Rosalind/Codex,
    identifies the exact record and issue 26 two-category correction, and matches
    the inline event. Original CREATE sidecar SHA256 8ecc9fa3f5b567612d87e7cedc0a9bc4c199727e11471a37d4403cd511a92f89
    remains unchanged. No review event was substituted for scientific curation history.
- evidence_id: prior-finding
  kind: prior_review
  reference: reviews/structured/20261213T112130Z-mt01-classification-initial/review.yaml
  locator: MT01-001 / mt01-dry-biomass-endpoint-classification and its two endpoint
    field paths
  accessed_at: '2026-12-13T11:27:50.467312Z'
  support: supports
  summary: The first canonical finding requested BIOMASS for the two dry-biomass concentrations
    while explicitly acknowledging valid prior TITER typing and unchanged quantitative
    science. Its YAML and rendered Markdown hashes match the saved originals. This
    successor resolves that exact finding without changing its first occurrence.
- evidence_id: earlier-clean
  kind: prior_review
  reference: reviews/structured/20261213T111603Z-mt01-independent/review.yaml
  locator: Earlier complete review and optional endpoint-specificity note
  accessed_at: '2026-12-13T11:27:50.467312Z'
  support: context_only
  summary: The earlier clean report and rendered Markdown remain byte-for-byte unchanged.
    Their source-support verdict and prior optional-category judgment are retained
    as historical context, not a predecessor finding to resolve.
- evidence_id: native
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/mt01-classification-resolved-native.log
  accessed_at: '2026-12-13T11:27:50.467312Z'
  support: supports
  summary: 'Reviewer directly ran .venv/bin/scaleupmech validate after fresh inspection,
    actual exit 0: 24 records validated, including corrected endpoint references and
    native append-only history.'
- evidence_id: full-suite
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-twenty-four-corrected.log
  accessed_at: '2026-12-13T11:27:50.467312Z'
  support: supports
  summary: 'Root confirmed terminal exit 0 for corrected 24 session 63745. Reviewer
    independently read the complete log: lint passed, 24 records validated, 231 tests
    passed, 3 skipped and 7 subtests passed in 21.89s. This is attributed root execution,
    not a reviewer-run full suite.'
- evidence_id: vendored
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-vendored-twenty-four-corrected.log
  accessed_at: '2026-12-13T11:27:50.467312Z'
  support: supports
  summary: Root confirmed terminal exit 0 for session 10676. The independently read
    log reports 22 governed artifacts matching the pinned revision.
assessments:
- assessment_id: classification
  area: representation
  topic: Both dry-biomass categories match the accepted corpus convention
  outcome: supported
  summary: Both retained concentrations now carry BIOMASS, consistent with their source
    meaning and explicit names/bases. This implements category-specific retrieval
    without claiming that prior TITER was schema-invalid.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - primary-biomass
  - corrected-fields
  - prior-finding
- assessment_id: continuity
  area: consistency
  topic: All other scientific fields and quantities unchanged
  outcome: supported
  summary: Independent complete comparison permits only the two endpoint substitutions.
    All twelve quantities, assay/timing limitations and the structured rate comparison
    are preserved.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - corrected-fields
  - history-continuity
- assessment_id: lineage
  area: provenance
  topic: Exact finding resolution and append-only records
  outcome: supported
  summary: The successor points to the initial MT01-001 occurrence and retains both
    affected fields/target. It preserves original CREATE and both previous immutable
    bundles; the earlier clean report remains context only.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - history-continuity
  - prior-finding
  - earlier-clean
- assessment_id: gates
  area: schema
  topic: Fresh corrected-corpus validation
  outcome: supported
  summary: Reviewer native validation and separately attributed root corrected 24
    full/vendored gates passed.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - native
  - full-suite
  - vendored
findings:
- finding_id: MT01-001
  issue_key: mt01-dry-biomass-endpoint-classification
  category: representation
  severity: minor
  status: resolved
  certainty: confirmed
  title: Dry-biomass endpoints now use BIOMASS
  description: The two source-reported dry-biomass concentrations dw-5l and dw-200l
    now use BIOMASS, implementing the accepted corpus retrieval-consistency correction.
    Prior TITER typing was schema-valid. No numerical values, units, timings, assay
    caveats or mean-productivity comparison changed.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  field_paths:
  - measurements[measurement_id=dw-5l].endpoint
  - measurements[measurement_id=dw-200l].endpoint
  evidence_ids:
  - primary-biomass
  - corrected-fields
  - history-continuity
  - prior-finding
  - native
  - full-suite
  - vendored
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  native_severity: minor
  normalization_reason: Two bounded controlled-category fields need retrieval-consistency
    correction. Record identity, all numerical quantities, source-calculated rate
    classifications and the mean-productivity comparison remain supported.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/26
  disposition_reason: Independent exact-field and complete-content comparison confirms
    both requested category changes, with all other scientific content preserved.
    Native EDIT history is appended, original CREATE and both earlier review bundles
    remain unchanged, and fresh native/full/vendored gates pass.
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T112130Z-mt01-classification-initial
    finding_id: MT01-001
actions: []
limitations:
- This successor resolves only the two-field category finding and verifies scientific
  continuity; it is not a new full source audit.
- The source dry-weight fallback route, unequal approximate endpoint times, undefined
  concentration uncertainty and conflicting Table 3 footnote remain explicit unchanged
  limitations.
- The prior TITER choice was schema-valid and its numerical scientific content was
  supported. Resolution implements the accepted corpus retrieval convention without
  retrospectively changing earlier judgments.
- Relevant primary paragraphs were independently reread for the initial finding in
  this same session. This successor uses that exact source evidence and newly inspected
  canonical bytes; no fresh source download, library transport or Git mutation is
  claimed.
- The record is reviewed as held working-tree data. No future hosted check, publication
  or issue closure is asserted.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T112130Z-mt01-classification-initial
  relationship: Exact initial occurrence of MT01-001; this successor resolves that
    bounded classification finding after native EDIT.
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T111603Z-mt01-independent
  relationship: Earlier complete clean scientific review remains unchanged, including
    its optional-category judgment. It is context, not a finding predecessor.
links:
- https://doi.org/10.3389/fbioe.2020.00469
- https://github.com/CultureBotAI/ScaleupMech/issues/26
tags:
- independent
- scientific-review
- classification
- resolved-successor
```
