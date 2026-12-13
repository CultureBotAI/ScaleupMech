# Independent re-review of corrected L22F inoculum approximation

- Review: 20261213T085117Z-l22f-corrected-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T08:50:59Z
- Finished UTC: 2026-12-13T08:51:17Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The corrected 50-L inoculum preserves the source's combined approximate dose wording, uses APPROXIMATE as its structured qualifier and keeps value 350 as a transcription. Repeated source claims retain the same qualification. F1 is resolved against its exact prior occurrence; all other reported volumes, eight outcomes, timepoints and source limitations remain intact. No new defect was confirmed.

## Scope And Provenance

All fields of the corrected canonical L22F record, with particular reinspection of the inoculum qualifier, repeated evidence claims and preservation of every other volume, outcome and comparison.

Selection: Independent reinspection after the native append-only EDIT resolving issue #16.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ce512aba6bfe343166ab03f97a97f320c07b48c5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer | data/scale_transfers/lactiplantibacillus-plantarum-22f-scale-transfer.yaml | maintained | Lactiplantibacillus plantarum 22F scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary publication cross-check | passed | True | ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer | Reinspected the primary inoculum sentence, all modified canonical claims, complete condition/measurement/comparison content and native history. The exact source approximation is now retained structurally and in evidence wording; unchanged claims remain supported. |
| Native schema, references and append-only history validation | passed | True | ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer | Actual native read-only validation completed with exit code 0 after the canonical L22F qualifier correction. |

## Scientific And Domain Assessments

### Source-reported strain at both observed scales

identity: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer.

The record correctly identifies Lactiplantibacillus plantarum 22F and does not import a different strain or a model condition.

### Separate vessel, initial-medium, inoculum and working volumes

representation: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer.

All volume values and kinds are source-supported and seed-flask volumes remain separate. The corrected 50-L inoculum now uses APPROXIMATE, retains the exact combined source wording and numeric transcription, and carries the same qualifier in repeated evidence claims. Other volumes are unchanged.

### Eight measured outcomes with retained units and timepoints

quantity: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer.

The record faithfully transcribes all eight endpoint literals and their uncertainty, preserves approximate 50-L pH, and keeps 12-h harvest measurements separate from the 15-h and 18-h maxima.

### Common modified medium and fermentation context

evidence: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer.

The medium formulation, prior SIP hydrolysis, food-grade substitutions and common 37 °C/200 rpm cultivation are supported. Initial pH adjustment is not recast as continuous pH control.

### Common harvest basis with replicate and statistical limits

scope: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer.

The comparison references the actual harvest measurement IDs at both scales, preserves three-versus-two experiment counts and the general statistics conflict, and does not claim equivalence or compare asynchronous maxima.

### Narrow primary-source locators, licence and native history

provenance: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer.

The source citation, CC-BY-4.0 attribution, condition/measurement-specific locators and native CREATE provenance are supported; deterministic validation passes.

## Findings

### F1: 50-L inoculum approximation is absent from the structured qualifier

minor / resolved / confirmed; issue key: l22f-50l-inoculum-approximation.

The initial record lost the source's approximate inoculum dose from the structured qualifier and repeated 50-L methods evidence, while retaining it only in the basis. The source sentence describes the dose as Approximately 1% (350 mL). The corrected record now consistently preserves this qualification and does not change other volume categories or endpoint claims.

Disposition: Direct inspection confirms qualifier APPROXIMATE, numeric transcription 350 and exact combined source wording Approximately 1% (350 mL). Repeated 50-L methods claims retain approximation, and the separately reported 35,000-mL working volume remains unchanged. All eight outcomes and the common 12-h comparison are unchanged; native validation passes.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| identity | https://doi.org/10.14202/vetworld.2025.1759-1776; Article title; Methods: Probiotic strain and culture conditions (sec2-3), both fermenter methods (sec2-12 and sec2-13); Figure 3 caption | supports | The primary source identifies Lactiplantibacillus plantarum strain 22F, abbreviated L22F, in both observed fermenter experiments. The record retains that reported label without inferring a collection accession or taxonomy identifier. |
| volumes-methods | https://doi.org/10.14202/vetworld.2025.1759-1776; Methods: Batch fermentation of L22F in a 5 L bioreactor (sec2-12) and in a 50-L fermenter (sec2-13); Results sec2-21; Figure 3 caption | supports | The nominal vessels are 5 L and 50 L. At 5 L, production uses 3,465 mL medium and 35 mL inoculum, with an explicitly reported 3,500-mL (3.5-L) working volume. At 50 L, source wording is Approximately 1% (350 mL) inoculum into 34,650 mL medium, with an explicitly reported 35,000-mL (35-L) working volume. The approximation modifies the inoculum dose expressed as ratio and parenthetical volume; the source does not separately establish an exact 350-mL dose. Both production batches use 37 °C for 24 h, 200 rpm, 3-h sampling and initial pH adjustment to 6.5 ± 0.05; seed-flask volumes are separate. The corrected canonical quantity and repeated 50-L evidence claims now preserve the source's approximate inoculum dose, without changing the separately stated working volume. |
| medium | https://doi.org/10.14202/vetworld.2025.1759-1776; Methods sec2-6 and sec2-7; Results sec2-20 final formulation and sec2-22; Methods sec2-12 and sec2-13 | supports | The selected modified medium contains 9 g/L glucose, 14.1 g/L soy isolate protein and 14.1 g/L yeast extract with the described minerals and buffers. Sec2-7 explicitly applies prior SIP hydrolysis and 14.1 g/L to flask, bioreactor and fermenter experiments. Both fermenter preparations use food-grade mineral/buffer substitutions except ammonium citrate. The earlier commercial-MRS flask comparator is a distinct medium. |
| outcomes | https://doi.org/10.14202/vetworld.2025.1759-1776; Results: Batch fermentation of L22F in a 5 L bioreactor (sec2-23) and Batch fermentation in a 50-L fermenter (sec2-24); Figure 3; Table 5 | supports | At 12 h, the 5-L values are 9.26 ± 0.10 log CFU/mL, pH 4.04 ± 0.03 and residual sugar 1.94 ± 0.19 g/L; the 50-L values are 9.20 ± 0.00 log CFU/mL, approximately pH 3.99 ± 0.01 and residual sugar 1.50 ± 0.51 g/L. The later viable-cell maxima are 9.28 ± 0.09 log CFU/mL at 15 h and 9.27 ± 0.02 log CFU/mL at 18 h, respectively. All eight record quantities, units, uncertainty literals and timepoints agree, including the approximate 50-L pH qualifier. |
| statistics-comparison | https://doi.org/10.14202/vetworld.2025.1759-1776; Methods: Statistical analysis (sec2-16) and fermenter methods (sec2-12/sec2-13); Results sec2-23/sec2-24; Table 5 caption and header | supports | Specific methods report three 5-L experiments and two 50-L experiments, whereas general statistical text states three independent replicates and mean ± SD. The record preserves this unresolved replicate conflict. Table 5 explicitly compares the 12-h harvest, despite its maximum-number-of-cells header; later within-scale maxima are not significantly different from 12 h. The authors' qualitative almost-the-same cross-scale statement does not establish statistical equivalence or a sole-scale causal effect. |
| assays-rights | https://doi.org/10.14202/vetworld.2025.1759-1776; Methods: Measurement parameters (sec2-8); article permissions and copyright statement | supports | Viable counts use drop-plate enumeration on MRS agar; pH uses a meter; residual reducing sugars use a DNS assay and glucose calibration. The record keeps log CFU/mL instead of converting to counts or biomass mass. The primary article attributes copyright to Myo et al. 2025 under CC-BY-4.0, with the stated CC0 data waiver unless otherwise indicated. |
| native-check | .temp/oa-20261213/review-l22f-native-corrected.log | supports | The reviewer executed native read-only validation against the corrected canonical record and observed exit code 0 for all six current records. |
| record-history | history/records/lactiplantibacillus-plantarum-22f-scale-transfer/2026-12-13T085031Z-codex-researcher-e35c04.yaml | supports | The original CREATE remains intact and an AI-attributed native EDIT documents the bounded inoculum-qualifier correction. Both history sidecars are included in the current inspection inputs. |
| previous-review | reviews/structured/20261213T084634Z-l22f-initial-independent/review.yaml; Finding F1, l22f-50l-inoculum-approximation | context_only | The immutable initial review identified the bounded loss of the inoculum approximation from the machine-readable qualifier and repeated evidence claims. This successor preserves the same issue key and exact finding lineage. |

## Limits And Additional Notes

- The source's general three-replicate statement conflicts with its explicit two-run 50-L method; the precise replicate structure behind each uncertainty value remains unresolved.
- The source qualitatively compares the common 12-h harvest but does not supply a between-scale equivalence test. Within-scale comparisons of harvest versus later maxima do not establish equivalence across scales.
- Table 5's maximum-number-of-cells label summarizes harvest values; the later time-course maxima remain distinct. No figure values were digitized, exponentiated or converted.
- This corrected scientific review includes current native validation. Root owns final full native, vendored and hosted checks for integration; no checks-only successor is implied.
- The primary XML was read from the coordination source cache outside the repository; shared-library transport/publication status is managed separately by root and is not certified here.
- No gene-regulatory or transcriptomic mechanism is asserted; iModulonDB is not applicable. PISCES context and probiotic efficacy are not asserted by this record.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T085117Z-l22f-corrected-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent re-review of corrected L22F inoculum approximation
started_at: '2026-12-13T08:50:59Z'
finished_at: '2026-12-13T08:51:17Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This reviewer originally discovered the candidate publication
    but did not author or edit the L22F record. The discover_yeast_fungal agent drafted
    it and root applied it. This reviewer independently read the cached primary XML
    and compared every condition, measurement, comparison, limitation and evidence
    claim with the inspected canonical record and its append-only CREATE/EDIT history.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The corrected 50-L inoculum preserves the source's combined approximate dose
  wording, uses APPROXIMATE as its structured qualifier and keeps value 350 as a transcription.
  Repeated source claims retain the same qualification. F1 is resolved against its
  exact prior occurrence; all other reported volumes, eight outcomes, timepoints and
  source limitations remain intact. No new defect was confirmed.
source:
  git_revision: ce512aba6bfe343166ab03f97a97f320c07b48c5
  state: working_tree
  inputs:
  - path: data/scale_transfers/lactiplantibacillus-plantarum-22f-scale-transfer.yaml
    sha256: 2f6677620481beab8a59ec58f4c9c16a86e8c114be4bc9d713ab1e2831d6d03a
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/lactiplantibacillus-plantarum-22f-scale-transfer/2026-12-13T084434Z-codex-discover-yeast-fungal-34c754.yaml
    sha256: e94f8e119af3adb67e48d8411b07d9b1d391e0b2996660d223d37f74549785f7
    role: context
  - path: history/records/lactiplantibacillus-plantarum-22f-scale-transfer/2026-12-13T085031Z-codex-researcher-e35c04.yaml
    sha256: be1be85afe30e2898f9cbc0f6b3a2f250123b1592471d9b7108e804306e985fd
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: All fields of the corrected canonical L22F record, with particular
    reinspection of the inoculum qualifier, repeated evidence claims and preservation
    of every other volume, outcome and comparison.
  selection: 'Independent reinspection after the native append-only EDIT resolving
    issue #16.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer
  exclusions:
  - target: Other ScaleupMech records
    reason: Outside this single-record scientific review; native validation also checks
      the current corpus.
  - target: Flask medium optimization, probiotic-function experiments, animal efficacy
      and cost comparisons
    reason: Read where necessary to establish medium and scope, but not imported as
      additional paired cultivation endpoints.
targets:
- target_id: ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer
  path: data/scale_transfers/lactiplantibacillus-plantarum-22f-scale-transfer.yaml
  label: Lactiplantibacillus plantarum 22F scale transfer
  record_class: ScaleTransferRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/lactiplantibacillus-plantarum-22f-scale-transfer.yaml
    role: Native record maintained through just new-history
checks:
- check_id: primary-source-review
  name: Independent primary publication cross-check
  status: passed
  required: true
  summary: Reinspected the primary inoculum sentence, all modified canonical claims,
    complete condition/measurement/comparison content and native history. The exact
    source approximation is now retained structurally and in evidence wording; unchanged
    claims remain supported.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer
  evidence_ids:
  - identity
  - volumes-methods
  - medium
  - outcomes
  - statistics-comparison
  - assays-rights
- check_id: native-validation
  name: Native schema, references and append-only history validation
  status: passed
  required: true
  command: .venv/bin/scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: Actual native read-only validation completed with exit code 0 after the
    canonical L22F qualifier correction.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer
  evidence_ids:
  - native-check
  scope_note: Structural and history integrity does not establish scientific support.
    Final full native, vendored and hosted checks after correction remain integration
    gates owned by root.
evidence:
- evidence_id: identity
  kind: primary_source
  reference: https://doi.org/10.14202/vetworld.2025.1759-1776
  locator: 'Article title; Methods: Probiotic strain and culture conditions (sec2-3),
    both fermenter methods (sec2-12 and sec2-13); Figure 3 caption'
  accessed_at: '2026-12-13T08:51:17Z'
  support: supports
  snapshot_sha256: 1fce6c935179b2e4789b57d8c207add378cb1bf51002db812dd1eb89e92381e0
  summary: The primary source identifies Lactiplantibacillus plantarum strain 22F,
    abbreviated L22F, in both observed fermenter experiments. The record retains that
    reported label without inferring a collection accession or taxonomy identifier.
- evidence_id: volumes-methods
  kind: primary_source
  reference: https://doi.org/10.14202/vetworld.2025.1759-1776
  locator: 'Methods: Batch fermentation of L22F in a 5 L bioreactor (sec2-12) and
    in a 50-L fermenter (sec2-13); Results sec2-21; Figure 3 caption'
  accessed_at: '2026-12-13T08:51:17Z'
  support: supports
  snapshot_sha256: 1fce6c935179b2e4789b57d8c207add378cb1bf51002db812dd1eb89e92381e0
  summary: The nominal vessels are 5 L and 50 L. At 5 L, production uses 3,465 mL
    medium and 35 mL inoculum, with an explicitly reported 3,500-mL (3.5-L) working
    volume. At 50 L, source wording is Approximately 1% (350 mL) inoculum into 34,650
    mL medium, with an explicitly reported 35,000-mL (35-L) working volume. The approximation
    modifies the inoculum dose expressed as ratio and parenthetical volume; the source
    does not separately establish an exact 350-mL dose. Both production batches use
    37 °C for 24 h, 200 rpm, 3-h sampling and initial pH adjustment to 6.5 ± 0.05;
    seed-flask volumes are separate. The corrected canonical quantity and repeated
    50-L evidence claims now preserve the source's approximate inoculum dose, without
    changing the separately stated working volume.
- evidence_id: medium
  kind: primary_source
  reference: https://doi.org/10.14202/vetworld.2025.1759-1776
  locator: Methods sec2-6 and sec2-7; Results sec2-20 final formulation and sec2-22;
    Methods sec2-12 and sec2-13
  accessed_at: '2026-12-13T08:51:17Z'
  support: supports
  snapshot_sha256: 1fce6c935179b2e4789b57d8c207add378cb1bf51002db812dd1eb89e92381e0
  summary: The selected modified medium contains 9 g/L glucose, 14.1 g/L soy isolate
    protein and 14.1 g/L yeast extract with the described minerals and buffers. Sec2-7
    explicitly applies prior SIP hydrolysis and 14.1 g/L to flask, bioreactor and
    fermenter experiments. Both fermenter preparations use food-grade mineral/buffer
    substitutions except ammonium citrate. The earlier commercial-MRS flask comparator
    is a distinct medium.
- evidence_id: outcomes
  kind: primary_source
  reference: https://doi.org/10.14202/vetworld.2025.1759-1776
  locator: 'Results: Batch fermentation of L22F in a 5 L bioreactor (sec2-23) and
    Batch fermentation in a 50-L fermenter (sec2-24); Figure 3; Table 5'
  accessed_at: '2026-12-13T08:51:17Z'
  support: supports
  snapshot_sha256: 1fce6c935179b2e4789b57d8c207add378cb1bf51002db812dd1eb89e92381e0
  summary: At 12 h, the 5-L values are 9.26 ± 0.10 log CFU/mL, pH 4.04 ± 0.03 and
    residual sugar 1.94 ± 0.19 g/L; the 50-L values are 9.20 ± 0.00 log CFU/mL, approximately
    pH 3.99 ± 0.01 and residual sugar 1.50 ± 0.51 g/L. The later viable-cell maxima
    are 9.28 ± 0.09 log CFU/mL at 15 h and 9.27 ± 0.02 log CFU/mL at 18 h, respectively.
    All eight record quantities, units, uncertainty literals and timepoints agree,
    including the approximate 50-L pH qualifier.
- evidence_id: statistics-comparison
  kind: primary_source
  reference: https://doi.org/10.14202/vetworld.2025.1759-1776
  locator: 'Methods: Statistical analysis (sec2-16) and fermenter methods (sec2-12/sec2-13);
    Results sec2-23/sec2-24; Table 5 caption and header'
  accessed_at: '2026-12-13T08:51:17Z'
  support: supports
  snapshot_sha256: 1fce6c935179b2e4789b57d8c207add378cb1bf51002db812dd1eb89e92381e0
  summary: Specific methods report three 5-L experiments and two 50-L experiments,
    whereas general statistical text states three independent replicates and mean
    ± SD. The record preserves this unresolved replicate conflict. Table 5 explicitly
    compares the 12-h harvest, despite its maximum-number-of-cells header; later within-scale
    maxima are not significantly different from 12 h. The authors' qualitative almost-the-same
    cross-scale statement does not establish statistical equivalence or a sole-scale
    causal effect.
- evidence_id: assays-rights
  kind: primary_source
  reference: https://doi.org/10.14202/vetworld.2025.1759-1776
  locator: 'Methods: Measurement parameters (sec2-8); article permissions and copyright
    statement'
  accessed_at: '2026-12-13T08:51:17Z'
  support: supports
  snapshot_sha256: 1fce6c935179b2e4789b57d8c207add378cb1bf51002db812dd1eb89e92381e0
  summary: Viable counts use drop-plate enumeration on MRS agar; pH uses a meter;
    residual reducing sugars use a DNS assay and glucose calibration. The record keeps
    log CFU/mL instead of converting to counts or biomass mass. The primary article
    attributes copyright to Myo et al. 2025 under CC-BY-4.0, with the stated CC0 data
    waiver unless otherwise indicated.
- evidence_id: native-check
  kind: validation
  reference: .temp/oa-20261213/review-l22f-native-corrected.log
  accessed_at: '2026-12-13T08:51:17Z'
  support: supports
  summary: The reviewer executed native read-only validation against the corrected
    canonical record and observed exit code 0 for all six current records.
- evidence_id: record-history
  kind: record_content
  reference: history/records/lactiplantibacillus-plantarum-22f-scale-transfer/2026-12-13T085031Z-codex-researcher-e35c04.yaml
  accessed_at: '2026-12-13T08:51:17Z'
  support: supports
  summary: The original CREATE remains intact and an AI-attributed native EDIT documents
    the bounded inoculum-qualifier correction. Both history sidecars are included
    in the current inspection inputs.
- evidence_id: previous-review
  kind: prior_review
  reference: reviews/structured/20261213T084634Z-l22f-initial-independent/review.yaml
  locator: Finding F1, l22f-50l-inoculum-approximation
  accessed_at: '2026-12-13T08:51:17Z'
  support: context_only
  summary: The immutable initial review identified the bounded loss of the inoculum
    approximation from the machine-readable qualifier and repeated evidence claims.
    This successor preserves the same issue key and exact finding lineage.
assessments:
- assessment_id: identity
  area: identity
  topic: Source-reported strain at both observed scales
  outcome: supported
  summary: The record correctly identifies Lactiplantibacillus plantarum 22F and does
    not import a different strain or a model condition.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer
  evidence_ids:
  - identity
- assessment_id: volumes
  area: representation
  topic: Separate vessel, initial-medium, inoculum and working volumes
  outcome: supported
  summary: All volume values and kinds are source-supported and seed-flask volumes
    remain separate. The corrected 50-L inoculum now uses APPROXIMATE, retains the
    exact combined source wording and numeric transcription, and carries the same
    qualifier in repeated evidence claims. Other volumes are unchanged.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer
  evidence_ids:
  - volumes-methods
- assessment_id: outcomes
  area: quantity
  topic: Eight measured outcomes with retained units and timepoints
  outcome: supported
  summary: The record faithfully transcribes all eight endpoint literals and their
    uncertainty, preserves approximate 50-L pH, and keeps 12-h harvest measurements
    separate from the 15-h and 18-h maxima.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer
  evidence_ids:
  - outcomes
  - assays-rights
- assessment_id: medium-context
  area: evidence
  topic: Common modified medium and fermentation context
  outcome: supported
  summary: The medium formulation, prior SIP hydrolysis, food-grade substitutions
    and common 37 °C/200 rpm cultivation are supported. Initial pH adjustment is not
    recast as continuous pH control.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer
  evidence_ids:
  - medium
  - volumes-methods
- assessment_id: comparability
  area: scope
  topic: Common harvest basis with replicate and statistical limits
  outcome: supported
  summary: The comparison references the actual harvest measurement IDs at both scales,
    preserves three-versus-two experiment counts and the general statistics conflict,
    and does not claim equivalence or compare asynchronous maxima.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer
  evidence_ids:
  - statistics-comparison
  - outcomes
- assessment_id: provenance
  area: provenance
  topic: Narrow primary-source locators, licence and native history
  outcome: supported
  summary: The source citation, CC-BY-4.0 attribution, condition/measurement-specific
    locators and native CREATE provenance are supported; deterministic validation
    passes.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer
  evidence_ids:
  - assays-rights
  - native-check
  - record-history
findings:
- finding_id: F1
  issue_key: l22f-50l-inoculum-approximation
  category: representation
  severity: minor
  status: resolved
  certainty: confirmed
  title: 50-L inoculum approximation is absent from the structured qualifier
  description: The initial record lost the source's approximate inoculum dose from
    the structured qualifier and repeated 50-L methods evidence, while retaining it
    only in the basis. The source sentence describes the dose as Approximately 1%
    (350 mL). The corrected record now consistently preserves this qualification and
    does not change other volume categories or endpoint claims.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer
  field_paths:
  - conditions[1].volumes[2].quantity
  - conditions[1].volumes[*].quantity.evidence
  - conditions[1].evidence
  evidence_ids:
  - volumes-methods
  - previous-review
  - native-check
  - record-history
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/lactiplantibacillus-plantarum-22f-scale-transfer.yaml
    role: Native record maintained through just new-history
  rule_id: 'docs/record-review-profile.md: preserve quantity qualifiers and source
    scope'
  native_severity: minor
  normalization_reason: 'A bounded structured-qualifier and wording problem: the inoculum
    identity and numerical transcription are correct, its basis already preserves
    approximation, and the paired outcomes and working-volume designations are unaffected.'
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/16
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T084634Z-l22f-initial-independent
    finding_id: F1
  disposition_reason: Direct inspection confirms qualifier APPROXIMATE, numeric transcription
    350 and exact combined source wording Approximately 1% (350 mL). Repeated 50-L
    methods claims retain approximation, and the separately reported 35,000-mL working
    volume remains unchanged. All eight outcomes and the common 12-h comparison are
    unchanged; native validation passes.
actions: []
limitations:
- The source's general three-replicate statement conflicts with its explicit two-run
  50-L method; the precise replicate structure behind each uncertainty value remains
  unresolved.
- The source qualitatively compares the common 12-h harvest but does not supply a
  between-scale equivalence test. Within-scale comparisons of harvest versus later
  maxima do not establish equivalence across scales.
- Table 5's maximum-number-of-cells label summarizes harvest values; the later time-course
  maxima remain distinct. No figure values were digitized, exponentiated or converted.
- This corrected scientific review includes current native validation. Root owns final
  full native, vendored and hosted checks for integration; no checks-only successor
  is implied.
- The primary XML was read from the coordination source cache outside the repository;
  shared-library transport/publication status is managed separately by root and is
  not certified here.
- No gene-regulatory or transcriptomic mechanism is asserted; iModulonDB is not applicable.
  PISCES context and probiotic efficacy are not asserted by this record.
links:
- https://doi.org/10.14202/vetworld.2025.1759-1776
- https://pmc.ncbi.nlm.nih.gov/articles/PMC12269936/
- https://github.com/CultureBotAI/ScaleupMech/issues/16
tags:
- independent
- open-access
- lactiplantibacillus
- scale-transfer
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T084634Z-l22f-initial-independent
  relationship: Reassesses the same target and resolves finding F1 without replacing
    the immutable initial observation.
```
