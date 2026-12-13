# MT01 dry-biomass endpoint classification: initial bounded finding

- Review: 20261213T112130Z-mt01-classification-initial
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T11:20:16.948119Z
- Finished UTC: 2026-12-13T11:21:30.683022Z
- Reviewer: Codex discover_yeast_fungal review agent (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One new minor representation finding: classify dw-5l and dw-200l as BIOMASS for consistent biomass retrieval. The source supports both dry-biomass observations and their existing numerical/timing caveats. TITER remains schema-valid; this is an accepted corpus-specificity correction, not evidence of wrong values or an invalid record. The earlier clean review and optional-category judgment are preserved.

## Scope And Provenance

Bounded scientific representation review of the two dry-biomass endpoint categories only, using their source paragraphs, existing names/bases, native enum and contextual corpus categories.

Selection: Exact current MT01 canonical bytes at held bb6ccf24, SHA256 b824bb679295caac304f716774c3031d2ff832e48ea138bbbc5b22ec059bfcc1.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base bb6ccf24ec7d31d406139261f260520f5ff016e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer | data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml | maintained | Chlorella vulgaris MT01 heterotrophic biomass scale transfer in 5-L and 200-L fermenters |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Fresh source, field and corpus-category inspection | passed | True | ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer | The primary dry-biomass identity, current TITER fields, BIOMASS corpus convention and native enum were independently checked. |
| Fresh native validation | passed | True | ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer | Actual reviewer exit 0; 24 records validated. Native validity does not negate the bounded representation finding. |

## Scientific And Domain Assessments

### Existing dry-biomass meaning and quantitative scope

quantity: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

The values, units, biomass bases and distinct maximum/final timepoints are source-supported and remain outside this corrective change.

### Consistent controlled-category retrieval

representation: concern. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

Use the more specific BIOMASS category for both retained biomass concentrations as accepted by the curator, without changing quantity science or the rate comparison.

### First occurrence of the new bounded finding

provenance: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

The earlier clean review is unchanged and is related context only. This is the first canonical occurrence of issue key mt01-dry-biomass-endpoint-classification; no previous_occurrences are fabricated.

## Findings

### MT01-001: Use BIOMASS for the two dry-biomass concentration endpoints

minor / open / confirmed; issue key: mt01-dry-biomass-endpoint-classification.

The source and existing quantity bases identify whole-culture dry biomass, but dw-5l and dw-200l use TITER. The accepted corpus convention uses BIOMASS for comparable dry-cell/biomass concentrations. Reclassify these two endpoint fields to make biomass retrieval consistent. The existing TITER values are schema-valid and their numbers, units, source evidence and timing are not wrong.

## Recommended Actions And Acceptance Checks

### classify-dry-biomass

Through a native EDIT, change only the dw-5l and dw-200l endpoint fields from TITER to BIOMASS, with the required append-only history event.

- Both named measurements use BIOMASS.
- All twelve quantity literals/values/units/bases, source evidence, sampling times, conditions and the mean-productivity comparison remain unchanged.
- Native validation and independent re-review pass; the successor links this exact finding and issue 26 without overwriting any earlier bundle.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-biomass | https://doi.org/10.3389/fbioe.2020.00469; Sampling and Growth Assessment, dry-weight determination paragraph; Scale-Up Case Study: MT01 Growth Validation in 5-L and 200-L Fermenters, paragraph beginning In the 5-L fermenters | supports | A fresh anonymous in-memory read of NLM JATS, 102930 bytes, SHA256 bfe520e9f7591dfc3f64673d9e4e388a39d6d9bbf844a2ec2317b41e706c598c, confirms whole-culture dry biomass. Methods uses washed-filter dry mass or the DW/OD fallback. Results assigns MT01 maximum DW 110.85 g L−1 near 60 h and final DW 97.13 g L−1 near 75 h. These are biomass concentrations rather than a separate product concentration; no numerical or analytical claim is changed. |
| current-endpoints | data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml; measurements[measurement_id=dw-5l].endpoint and measurements[measurement_id=dw-200l].endpoint, with their existing names and quantity bases | supports | Both canonical endpoint fields are TITER although their names and bases explicitly identify Biomass dry-weight concentration. The values, maximum/final distinction, approximate times, uncertainty and fallback-assay caveats already faithfully preserve the source. |
| corpus-convention | data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml; batch-2l-phosphoric-dcw and batch-50l-phosphoric-dcw endpoints; context record rhodotorula-glutinis-kaec61-lipid-scale-context.yaml, baseline-glucose-flask-biomass and optimized-xylose-batch-reactor-biomass endpoints | supports | The directly inspected corpus records use BIOMASS for dry-cell-weight/biomass concentrations while reserving their TITER entries for cell-associated lipid. Selecting BIOMASS for the two MT01 biomass observations makes their controlled category consistent for endpoint-based retrieval. These records are context examples only; their literature claims receive no new scientific review here. |
| schema-validity | src/scaleupmech/schema/scaleupmech.yaml; Endpoint enum and measurement endpoint slot | context_only | The native schema permits both TITER and BIOMASS and does not impose a stricter semantic definition that makes the existing record invalid. The finding concerns accepted corpus categorization and retrieval specificity, not a schema or quantity-validation failure. |
| clean-context | reviews/structured/20261213T111603Z-mt01-independent/review.yaml; Entire immutable report, especially optional endpoint-specificity note | context_only | The earlier complete review found the source quantities faithful and considered BIOMASS a more specific optional category under the current schema. Its YAML and Markdown bytes remain unchanged. The coordinator subsequently requested, and root accepted, the bounded retrieval-consistency correction in issue 26. This report creates its first canonical finding occurrence; it does not rewrite the earlier judgment or pretend that review contained an open finding. |
| native | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/mt01-classification-initial-native.log | supports | Fresh reviewer .venv/bin/scaleupmech validate completed with actual exit 0 and validated 24 records, corroborating that the accepted representation correction is independent of schema validity. |

## Limits And Additional Notes

- This is a two-field classification finding; it does not retract source support or imply that the previous schema-validity judgment was false.
- No record or history is edited by this reviewer. No new source file, library transport, Git mutation or calculation occurred.
- The source was freshly read in memory for the relevant biomass paragraphs. Other scientific fields and figures were not newly re-reviewed for this bounded observation.
- The current native validation passed. Fresh full integration gates after the prospective correction are the parent’s responsibility; no correction or later gate is yet attested.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T112130Z-mt01-classification-initial
kind: record
repository: CultureBotAI/ScaleupMech
title: 'MT01 dry-biomass endpoint classification: initial bounded finding'
started_at: '2026-12-13T11:20:16.948119Z'
finished_at: '2026-12-13T11:21:30.683022Z'
reviewer:
  identity: Codex discover_yeast_fungal review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The bacterial agent authored the record and root performed CREATE.
    This reviewer authored neither canonical science nor history and has made no correction.
    It independently reread the relevant primary paragraphs, both endpoint fields
    and contextual corpus categories. Its earlier clean review remains immutable.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: 'One new minor representation finding: classify dw-5l and dw-200l as BIOMASS
  for consistent biomass retrieval. The source supports both dry-biomass observations
  and their existing numerical/timing caveats. TITER remains schema-valid; this is
  an accepted corpus-specificity correction, not evidence of wrong values or an invalid
  record. The earlier clean review and optional-category judgment are preserved.'
source:
  git_revision: bb6ccf24ec7d31d406139261f260520f5ff016e1
  state: working_tree
  inputs:
  - path: data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml
    sha256: b824bb679295caac304f716774c3031d2ff832e48ea138bbbc5b22ec059bfcc1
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
  - path: reviews/structured/20261213T111603Z-mt01-independent/review.yaml
    sha256: 72d693de325181ca0aeafe501dc9f92fb3a26e231a7b981961642347c3a504bf
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Bounded scientific representation review of the two dry-biomass endpoint
    categories only, using their source paragraphs, existing names/bases, native enum
    and contextual corpus categories.
  selection: Exact current MT01 canonical bytes at held bb6ccf24, SHA256 b824bb679295caac304f716774c3031d2ff832e48ea138bbbc5b22ec059bfcc1.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  exclusions:
  - target: Other fields and quantitative outcomes in MT01
    reason: The earlier full scientific review remains available; this observation
      addresses the newly accepted two-field classification correction only.
  - target: Other corpus records, future changes and raw-data reproduction
    reason: NCYC4331 and KAEC61 are category-use context, not newly reviewed scientific
      targets.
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
- check_id: primary-and-categories
  name: Fresh source, field and corpus-category inspection
  status: passed
  required: true
  summary: The primary dry-biomass identity, current TITER fields, BIOMASS corpus
    convention and native enum were independently checked.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - primary-biomass
  - current-endpoints
  - corpus-convention
  - schema-validity
- check_id: native
  name: Fresh native validation
  command: .venv/bin/scaleupmech validate
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Actual reviewer exit 0; 24 records validated. Native validity does not
    negate the bounded representation finding.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - native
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
- evidence_id: current-endpoints
  kind: record_content
  reference: data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml
  locator: measurements[measurement_id=dw-5l].endpoint and measurements[measurement_id=dw-200l].endpoint,
    with their existing names and quantity bases
  accessed_at: '2026-12-13T11:21:30.683022Z'
  support: supports
  summary: Both canonical endpoint fields are TITER although their names and bases
    explicitly identify Biomass dry-weight concentration. The values, maximum/final
    distinction, approximate times, uncertainty and fallback-assay caveats already
    faithfully preserve the source.
- evidence_id: corpus-convention
  kind: record_content
  reference: data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml
  locator: batch-2l-phosphoric-dcw and batch-50l-phosphoric-dcw endpoints; context
    record rhodotorula-glutinis-kaec61-lipid-scale-context.yaml, baseline-glucose-flask-biomass
    and optimized-xylose-batch-reactor-biomass endpoints
  accessed_at: '2026-12-13T11:21:30.683022Z'
  support: supports
  summary: The directly inspected corpus records use BIOMASS for dry-cell-weight/biomass
    concentrations while reserving their TITER entries for cell-associated lipid.
    Selecting BIOMASS for the two MT01 biomass observations makes their controlled
    category consistent for endpoint-based retrieval. These records are context examples
    only; their literature claims receive no new scientific review here.
- evidence_id: schema-validity
  kind: record_content
  reference: src/scaleupmech/schema/scaleupmech.yaml
  locator: Endpoint enum and measurement endpoint slot
  accessed_at: '2026-12-13T11:21:30.683022Z'
  support: context_only
  summary: The native schema permits both TITER and BIOMASS and does not impose a
    stricter semantic definition that makes the existing record invalid. The finding
    concerns accepted corpus categorization and retrieval specificity, not a schema
    or quantity-validation failure.
- evidence_id: clean-context
  kind: prior_review
  reference: reviews/structured/20261213T111603Z-mt01-independent/review.yaml
  locator: Entire immutable report, especially optional endpoint-specificity note
  accessed_at: '2026-12-13T11:21:30.683022Z'
  support: context_only
  summary: The earlier complete review found the source quantities faithful and considered
    BIOMASS a more specific optional category under the current schema. Its YAML and
    Markdown bytes remain unchanged. The coordinator subsequently requested, and root
    accepted, the bounded retrieval-consistency correction in issue 26. This report
    creates its first canonical finding occurrence; it does not rewrite the earlier
    judgment or pretend that review contained an open finding.
- evidence_id: native
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/mt01-classification-initial-native.log
  accessed_at: '2026-12-13T11:21:30.683022Z'
  support: supports
  summary: Fresh reviewer .venv/bin/scaleupmech validate completed with actual exit
    0 and validated 24 records, corroborating that the accepted representation correction
    is independent of schema validity.
assessments:
- assessment_id: biomass-meaning
  area: quantity
  topic: Existing dry-biomass meaning and quantitative scope
  outcome: supported
  summary: The values, units, biomass bases and distinct maximum/final timepoints
    are source-supported and remain outside this corrective change.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - primary-biomass
  - current-endpoints
- assessment_id: classification
  area: representation
  topic: Consistent controlled-category retrieval
  outcome: concern
  summary: Use the more specific BIOMASS category for both retained biomass concentrations
    as accepted by the curator, without changing quantity science or the rate comparison.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - primary-biomass
  - current-endpoints
  - corpus-convention
  - schema-validity
- assessment_id: provenance
  area: provenance
  topic: First occurrence of the new bounded finding
  outcome: supported
  summary: The earlier clean review is unchanged and is related context only. This
    is the first canonical occurrence of issue key mt01-dry-biomass-endpoint-classification;
    no previous_occurrences are fabricated.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - clean-context
  - native
findings:
- finding_id: MT01-001
  issue_key: mt01-dry-biomass-endpoint-classification
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: Use BIOMASS for the two dry-biomass concentration endpoints
  description: The source and existing quantity bases identify whole-culture dry biomass,
    but dw-5l and dw-200l use TITER. The accepted corpus convention uses BIOMASS for
    comparable dry-cell/biomass concentrations. Reclassify these two endpoint fields
    to make biomass retrieval consistent. The existing TITER values are schema-valid
    and their numbers, units, source evidence and timing are not wrong.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  field_paths:
  - measurements[measurement_id=dw-5l].endpoint
  - measurements[measurement_id=dw-200l].endpoint
  evidence_ids:
  - primary-biomass
  - current-endpoints
  - corpus-convention
  - schema-validity
  - clean-context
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
actions:
- action_id: classify-dry-biomass
  description: Through a native EDIT, change only the dw-5l and dw-200l endpoint fields
    from TITER to BIOMASS, with the required append-only history event.
  finding_ids:
  - MT01-001
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  acceptance_checks:
  - Both named measurements use BIOMASS.
  - All twelve quantity literals/values/units/bases, source evidence, sampling times,
    conditions and the mean-productivity comparison remain unchanged.
  - Native validation and independent re-review pass; the successor links this exact
    finding and issue 26 without overwriting any earlier bundle.
limitations:
- This is a two-field classification finding; it does not retract source support or
  imply that the previous schema-validity judgment was false.
- No record or history is edited by this reviewer. No new source file, library transport,
  Git mutation or calculation occurred.
- The source was freshly read in memory for the relevant biomass paragraphs. Other
  scientific fields and figures were not newly re-reviewed for this bounded observation.
- The current native validation passed. Fresh full integration gates after the prospective
  correction are the parent’s responsibility; no correction or later gate is yet attested.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T111603Z-mt01-independent
  relationship: Earlier complete scientific review is preserved unchanged, including
    its optional BIOMASS-specificity note. The present report records the first canonical
    finding after the curator accepted a bounded retrieval-consistency correction;
    the earlier report contained no finding to resolve.
links:
- https://doi.org/10.3389/fbioe.2020.00469
- https://github.com/CultureBotAI/ScaleupMech/issues/26
tags:
- independent
- scientific-review
- classification
- initial-finding
```
