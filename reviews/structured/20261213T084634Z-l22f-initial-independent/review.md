# Independent source review of Lactiplantibacillus plantarum 22F scale transfer

- Review: 20261213T084634Z-l22f-initial-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T08:45:02Z
- Finished UTC: 2026-12-13T08:46:34Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Strain 22F, both observed batches, all eight outcome quantities and the common 12-h harvest comparison are supported. The later 15-h and 18-h maxima, unequal experiment counts and statistical limits are correctly separate. One minor representation defect remains: the 50-L inoculum's approximate source wording survives in its basis but is lost from the machine-readable qualifier and repeated evidence claims.

## Scope And Provenance

All fields of one initial canonical L22F record, including the reported strain, eight volume entries, medium and cultivation context, eight outcome measurements, one comparison, source licence, limitations, research gaps and native history.

Selection: Exact new L22F record selected for independent adversarial source review before its correction and publication.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ce512aba6bfe343166ab03f97a97f320c07b48c5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer | data/scale_transfers/lactiplantibacillus-plantarum-22f-scale-transfer.yaml | maintained | Lactiplantibacillus plantarum 22F scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary publication cross-check | passed | True | ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer | Read primary XML identity, medium and fermenter Methods, analytical and statistical Methods, relevant Results, Figure 3, Table 5 and licence. All canonical scientific content matches the reviewed draft; the CREATE history was separately inspected. Finding F1 retains the one confirmed source-qualifier defect. |
| Native schema, references and append-only history validation | passed | True | ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer | Actual native read-only validation completed successfully for the current corpus containing the initial canonical L22F record. |

## Scientific And Domain Assessments

### Source-reported strain at both observed scales

identity: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer.

The record correctly identifies Lactiplantibacillus plantarum 22F and does not import a different strain or a model condition.

### Separate vessel, initial-medium, inoculum and working volumes

representation: concern. Targets: ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer.

All volume values and kinds are supported and seed-flask volumes remain separate. F1 identifies the bounded loss of the 50-L inoculum approximation from its structured qualifier and repeated evidence claims.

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

minor / open / confirmed; issue key: l22f-50l-inoculum-approximation.

Methods sec2-13 describes one inoculum dose as Approximately 1% (350 mL). The current inoculum quantity has reported_value 350 and qualifier REPORTED, while only its basis retains the approximate wording; the repeated 50-L methods evidence also states 350 mL without qualification. Treat the source approximation as applying to the described dose, use APPROXIMATE in the structured quantity, preserve the exact combined source wording and numeric transcription, and retain the qualifier in the repeated source claims. Do not infer that the separately stated working volume is approximate or alter other volume kinds.

## Recommended Actions And Acceptance Checks

### A1

Correct the 50-L inoculum qualifier and repeated evidence wording through native dry-run then apply, retaining the source dose literal and all other reported quantities; obtain independent re-review.

- The 50-L inoculum uses APPROXIMATE and retains the exact source wording Approximately 1% (350 mL) with numeric value 350 as a transcription.
- Repeated 50-L inoculum claims retain approximation, while other reported volume kinds and values remain unchanged.
- Native validation and independent corrected-record review pass; root completes final just check, just check-vendored and hosted integration checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| identity | https://doi.org/10.14202/vetworld.2025.1759-1776; Article title; Methods: Probiotic strain and culture conditions (sec2-3), both fermenter methods (sec2-12 and sec2-13); Figure 3 caption | supports | The primary source identifies Lactiplantibacillus plantarum strain 22F, abbreviated L22F, in both observed fermenter experiments. The record retains that reported label without inferring a collection accession or taxonomy identifier. |
| volumes-methods | https://doi.org/10.14202/vetworld.2025.1759-1776; Methods: Batch fermentation of L22F in a 5 L bioreactor (sec2-12) and in a 50-L fermenter (sec2-13); Results sec2-21; Figure 3 caption | partial | The nominal vessels are 5 L and 50 L. At 5 L, production uses 3,465 mL medium and 35 mL inoculum, with an explicitly reported 3,500-mL (3.5-L) working volume. At 50 L, source wording is Approximately 1% (350 mL) inoculum into 34,650 mL medium, with an explicitly reported 35,000-mL (35-L) working volume. The approximation modifies the inoculum dose expressed as ratio and parenthetical volume; the source does not separately establish an exact 350-mL dose. Both production batches use 37 °C for 24 h, 200 rpm, 3-h sampling and initial pH adjustment to 6.5 ± 0.05; seed-flask volumes are separate. |
| medium | https://doi.org/10.14202/vetworld.2025.1759-1776; Methods sec2-6 and sec2-7; Results sec2-20 final formulation and sec2-22; Methods sec2-12 and sec2-13 | supports | The selected modified medium contains 9 g/L glucose, 14.1 g/L soy isolate protein and 14.1 g/L yeast extract with the described minerals and buffers. Sec2-7 explicitly applies prior SIP hydrolysis and 14.1 g/L to flask, bioreactor and fermenter experiments. Both fermenter preparations use food-grade mineral/buffer substitutions except ammonium citrate. The earlier commercial-MRS flask comparator is a distinct medium. |
| outcomes | https://doi.org/10.14202/vetworld.2025.1759-1776; Results: Batch fermentation of L22F in a 5 L bioreactor (sec2-23) and Batch fermentation in a 50-L fermenter (sec2-24); Figure 3; Table 5 | supports | At 12 h, the 5-L values are 9.26 ± 0.10 log CFU/mL, pH 4.04 ± 0.03 and residual sugar 1.94 ± 0.19 g/L; the 50-L values are 9.20 ± 0.00 log CFU/mL, approximately pH 3.99 ± 0.01 and residual sugar 1.50 ± 0.51 g/L. The later viable-cell maxima are 9.28 ± 0.09 log CFU/mL at 15 h and 9.27 ± 0.02 log CFU/mL at 18 h, respectively. All eight record quantities, units, uncertainty literals and timepoints agree, including the approximate 50-L pH qualifier. |
| statistics-comparison | https://doi.org/10.14202/vetworld.2025.1759-1776; Methods: Statistical analysis (sec2-16) and fermenter methods (sec2-12/sec2-13); Results sec2-23/sec2-24; Table 5 caption and header | supports | Specific methods report three 5-L experiments and two 50-L experiments, whereas general statistical text states three independent replicates and mean ± SD. The record preserves this unresolved replicate conflict. Table 5 explicitly compares the 12-h harvest, despite its maximum-number-of-cells header; later within-scale maxima are not significantly different from 12 h. The authors' qualitative almost-the-same cross-scale statement does not establish statistical equivalence or a sole-scale causal effect. |
| assays-rights | https://doi.org/10.14202/vetworld.2025.1759-1776; Methods: Measurement parameters (sec2-8); article permissions and copyright statement | supports | Viable counts use drop-plate enumeration on MRS agar; pH uses a meter; residual reducing sugars use a DNS assay and glucose calibration. The record keeps log CFU/mL instead of converting to counts or biomass mass. The primary article attributes copyright to Myo et al. 2025 under CC-BY-4.0, with the stated CC0 data waiver unless otherwise indicated. |
| native-check | .temp/oa-20261213/review-l22f-native-initial.log | supports | The reviewer executed the native validation command and observed successful completion, exit code 0, for the initial target and current corpus. |
| record-history | history/records/lactiplantibacillus-plantarum-22f-scale-transfer/2026-12-13T084434Z-codex-discover-yeast-fungal-34c754.yaml | supports | The native CREATE sidecar identifies the AI curator and correct record path, and is included among the inspected input hashes. |

## Limits And Additional Notes

- The source's general three-replicate statement conflicts with its explicit two-run 50-L method; the precise replicate structure behind each uncertainty value remains unresolved.
- The source qualitatively compares the common 12-h harvest but does not supply a between-scale equivalence test. Within-scale comparisons of harvest versus later maxima do not establish equivalence across scales.
- Table 5's maximum-number-of-cells label summarizes harvest values; the later time-course maxima remain distinct. No figure values were digitized, exponentiated or converted.
- This initial review runs native validation only. Root owns final full native, vendored and hosted checks after correction; the present scientific review does not substitute for those integration gates.
- The primary XML was read from the coordination source cache outside the repository; shared-library transport/publication status is managed separately by root and is not certified here.
- No gene-regulatory or transcriptomic mechanism is asserted; iModulonDB is not applicable. PISCES context and probiotic efficacy are not asserted by this record.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T084634Z-l22f-initial-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent source review of Lactiplantibacillus plantarum 22F scale transfer
started_at: '2026-12-13T08:45:02Z'
finished_at: '2026-12-13T08:46:34Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This reviewer originally discovered the candidate publication
    but did not author or edit the L22F record. The discover_yeast_fungal agent drafted
    it and root applied it. This reviewer independently read the cached primary XML
    and compared every condition, measurement, comparison, limitation and evidence
    claim with the inspected canonical record and its CREATE history.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: 'Strain 22F, both observed batches, all eight outcome quantities and the
  common 12-h harvest comparison are supported. The later 15-h and 18-h maxima, unequal
  experiment counts and statistical limits are correctly separate. One minor representation
  defect remains: the 50-L inoculum''s approximate source wording survives in its
  basis but is lost from the machine-readable qualifier and repeated evidence claims.'
source:
  git_revision: ce512aba6bfe343166ab03f97a97f320c07b48c5
  state: working_tree
  inputs:
  - path: data/scale_transfers/lactiplantibacillus-plantarum-22f-scale-transfer.yaml
    sha256: 919ad33c3dc9920ac203da7cce16ff4d2952ac727b5e19ebeacc5dce7b0f45ff
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/lactiplantibacillus-plantarum-22f-scale-transfer/2026-12-13T084434Z-codex-discover-yeast-fungal-34c754.yaml
    sha256: e94f8e119af3adb67e48d8411b07d9b1d391e0b2996660d223d37f74549785f7
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: All fields of one initial canonical L22F record, including the reported
    strain, eight volume entries, medium and cultivation context, eight outcome measurements,
    one comparison, source licence, limitations, research gaps and native history.
  selection: Exact new L22F record selected for independent adversarial source review
    before its correction and publication.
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
  summary: Read primary XML identity, medium and fermenter Methods, analytical and
    statistical Methods, relevant Results, Figure 3, Table 5 and licence. All canonical
    scientific content matches the reviewed draft; the CREATE history was separately
    inspected. Finding F1 retains the one confirmed source-qualifier defect.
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
  summary: Actual native read-only validation completed successfully for the current
    corpus containing the initial canonical L22F record.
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
  accessed_at: '2026-12-13T08:44:55Z'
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
  accessed_at: '2026-12-13T08:44:55Z'
  support: partial
  snapshot_sha256: 1fce6c935179b2e4789b57d8c207add378cb1bf51002db812dd1eb89e92381e0
  summary: The nominal vessels are 5 L and 50 L. At 5 L, production uses 3,465 mL
    medium and 35 mL inoculum, with an explicitly reported 3,500-mL (3.5-L) working
    volume. At 50 L, source wording is Approximately 1% (350 mL) inoculum into 34,650
    mL medium, with an explicitly reported 35,000-mL (35-L) working volume. The approximation
    modifies the inoculum dose expressed as ratio and parenthetical volume; the source
    does not separately establish an exact 350-mL dose. Both production batches use
    37 °C for 24 h, 200 rpm, 3-h sampling and initial pH adjustment to 6.5 ± 0.05;
    seed-flask volumes are separate.
- evidence_id: medium
  kind: primary_source
  reference: https://doi.org/10.14202/vetworld.2025.1759-1776
  locator: Methods sec2-6 and sec2-7; Results sec2-20 final formulation and sec2-22;
    Methods sec2-12 and sec2-13
  accessed_at: '2026-12-13T08:44:55Z'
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
  accessed_at: '2026-12-13T08:44:55Z'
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
  accessed_at: '2026-12-13T08:44:55Z'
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
  accessed_at: '2026-12-13T08:44:55Z'
  support: supports
  snapshot_sha256: 1fce6c935179b2e4789b57d8c207add378cb1bf51002db812dd1eb89e92381e0
  summary: Viable counts use drop-plate enumeration on MRS agar; pH uses a meter;
    residual reducing sugars use a DNS assay and glucose calibration. The record keeps
    log CFU/mL instead of converting to counts or biomass mass. The primary article
    attributes copyright to Myo et al. 2025 under CC-BY-4.0, with the stated CC0 data
    waiver unless otherwise indicated.
- evidence_id: native-check
  kind: validation
  reference: .temp/oa-20261213/review-l22f-native-initial.log
  accessed_at: '2026-12-13T08:46:34Z'
  support: supports
  summary: The reviewer executed the native validation command and observed successful
    completion, exit code 0, for the initial target and current corpus.
- evidence_id: record-history
  kind: record_content
  reference: history/records/lactiplantibacillus-plantarum-22f-scale-transfer/2026-12-13T084434Z-codex-discover-yeast-fungal-34c754.yaml
  accessed_at: '2026-12-13T08:46:34Z'
  support: supports
  summary: The native CREATE sidecar identifies the AI curator and correct record
    path, and is included among the inspected input hashes.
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
  outcome: concern
  summary: All volume values and kinds are supported and seed-flask volumes remain
    separate. F1 identifies the bounded loss of the 50-L inoculum approximation from
    its structured qualifier and repeated evidence claims.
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
  status: open
  certainty: confirmed
  title: 50-L inoculum approximation is absent from the structured qualifier
  description: Methods sec2-13 describes one inoculum dose as Approximately 1% (350
    mL). The current inoculum quantity has reported_value 350 and qualifier REPORTED,
    while only its basis retains the approximate wording; the repeated 50-L methods
    evidence also states 350 mL without qualification. Treat the source approximation
    as applying to the described dose, use APPROXIMATE in the structured quantity,
    preserve the exact combined source wording and numeric transcription, and retain
    the qualifier in the repeated source claims. Do not infer that the separately
    stated working volume is approximate or alter other volume kinds.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer
  field_paths:
  - conditions[1].volumes[2].quantity
  - conditions[1].volumes[*].quantity.evidence
  - conditions[1].evidence
  evidence_ids:
  - volumes-methods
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
actions:
- action_id: A1
  description: Correct the 50-L inoculum qualifier and repeated evidence wording through
    native dry-run then apply, retaining the source dose literal and all other reported
    quantities; obtain independent re-review.
  finding_ids:
  - F1
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-22f-scale-transfer
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/lactiplantibacillus-plantarum-22f-scale-transfer.yaml
    role: Native record maintained through just new-history
  acceptance_checks:
  - The 50-L inoculum uses APPROXIMATE and retains the exact source wording Approximately
    1% (350 mL) with numeric value 350 as a transcription.
  - Repeated 50-L inoculum claims retain approximation, while other reported volume
    kinds and values remain unchanged.
  - Native validation and independent corrected-record review pass; root completes
    final just check, just check-vendored and hosted integration checks.
limitations:
- The source's general three-replicate statement conflicts with its explicit two-run
  50-L method; the precise replicate structure behind each uncertainty value remains
  unresolved.
- The source qualitatively compares the common 12-h harvest but does not supply a
  between-scale equivalence test. Within-scale comparisons of harvest versus later
  maxima do not establish equivalence across scales.
- Table 5's maximum-number-of-cells label summarizes harvest values; the later time-course
  maxima remain distinct. No figure values were digitized, exponentiated or converted.
- This initial review runs native validation only. Root owns final full native, vendored
  and hosted checks after correction; the present scientific review does not substitute
  for those integration gates.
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
```
