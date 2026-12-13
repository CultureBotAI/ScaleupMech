# Independent primary-source review of RH6829 cholesterol scale transfer

- Review: 20261213T012659Z-rh6829-initial-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T01:26:28Z
- Finished UTC: 2026-12-13T01:26:59Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The strain identity, nominal reactor sizes, paired glucose-fed titers and source-reported 9.05% increase are supported. One minor evidence-attribution defect treats a Methods statement about the distinct 5-L citric-acid cofeed arm as a direct conflict for the 5-L glucose-only arm. The direct medium-label conflict at 50 L remains a legitimate source limitation.

## Scope And Provenance

One initial native RH6829 record, all organism, condition, measurement, comparison, source and limitation fields.

Selection: Exact changed record selected for independent review before its curation correction.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 9e7997ad84562ecf3b710fc5f22b08d95d0de5fc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml | maintained | Saccharomyces cerevisiae RH6829 glucose-fed cholesterol scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native schema, references and append-only history validation | passed | True | ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | The native read-only validation command completed successfully for the current corpus containing this target. |
| Independent primary-source claim comparison | passed | True | ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | Read primary XML identity, Table 1, reactor Methods, analytical Methods, Results and Figure 5 caption; one evidence-scope defect is retained as finding F1. |

## Scientific And Domain Assessments

### Reported strain and intervention identity

identity: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol.

RH6829 is correctly retained, with no inferred taxon or accession. The glucose-only comparison is separated from the intensified cofeed arm.

### Titer literals, units and reported relative calculation

quantity: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol.

302.72 mg/l, 330.11 mg/l and source-reported 9.05%higher match the inspected prose. No ratio, conversion, error bar or precise graph timepoint was invented.

### Condition-specific medium attribution

evidence: concern. Targets: ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol.

The 5-L glucose-only medium paragraph incorrectly presents the different cofeed arm's Methods medium as a direct competing assignment. The authentic 50-L conflict is correctly preserved.

### Nominal volumes, assay denominator and comparison limits

scope: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol.

The record uses nominal vessel volumes, retains missing working volumes and does not infer volume from inoculum or feed. Source comparability is qualified, and the assay-normalization gap is explicit.

### Native record and history integrity

schema: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol.

The native validator accepts the target's schema, quantities, condition/measurement references and canonical history link.

## Findings

### F1: 5-L glucose-only medium conflict borrows the distinct cofeed Methods

minor / open / confirmed; issue key: rh6829-glucose-only-medium-scope.

The 5-L glucose-only condition says its medium identity is unresolved because Methods names M11 while Figure 5C names M10. However, the inspected Methods sec7 explicitly describes the glucose-plus-citric-acid cofeed intervention. Its M11 statement does not directly assign that medium to the glucose-only arm. State the direct Figure 5C M10 support, explain the missing dedicated glucose-only Methods description, and retain the genuine M11-versus-M10 conflict for the 50-L arm. Broad descriptions and limitations should preserve the same scope.

## Recommended Actions And Acceptance Checks

### A1

Correct only the medium-attribution scope through dry-run then apply of just new-history, preserving the endpoint pair and source-reported relative calculation; obtain independent re-review.

- Figure 5C M10 is directly attributed to glucose-only 5 L; the Methods sec7 M11 statement is explicitly restricted to the distinct cofeed arm.
- The authentic 50-L Methods/Figure 5E M11/M10 conflict remains visible.
- Native validation, just check, just check-vendored and independent corrected-record review pass without changing the reported titers or their paired condition IDs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-identity | https://doi.org/10.4014/jmb.2106.06026; Materials and Methods, Strain and Media (PMC9628975 sec3) | supports | The experimental organism is S. cerevisiae RH6829. No collection accession or taxon ID is asserted by the record. |
| primary-titers | https://doi.org/10.4014/jmb.2106.06026; Results, Batch and Fed-Batch Fermentation in 5-L &amp; 50-L Bioreactors (sec15); Figure 5C-E caption | supports | The glucose-fed 5-L titer is 302.72 mg/l and the glucose-fed 50-L titer is 330.11 mg/l, with a source-reported 9.05%higher comparison. The separate glucose-plus-citric-acid 5-L arm gives 339.87 mg/l and is excluded from the paired comparator. The relative value is correctly typed as a reported calculation. |
| primary-media | https://doi.org/10.4014/jmb.2106.06026; Methods sec7 and sec8; Table 1 M10/M11 rows; Figure 5C-E caption | partial | Figure 5C explicitly identifies the 5-L glucose-only arm as M10. Methods sec7 describes the different glucose-plus-citric-acid cofeed arm as M11, so it does not directly assign M11 to the glucose-only 5-L arm. At 50 L, Methods sec8 does identify the glucose-fed arm as M11 while Figure 5E says M10, establishing a genuine conflict. Table 1 distinguishes the two recipes by 4 g/l citric acid. |
| primary-volumes-assay | https://doi.org/10.4014/jmb.2106.06026; Methods sec7, sec8 and Cholesterol Extraction and Qualitative Analysis sec11; Figure 5 caption | supports | The reported reactor sizes are 5 L and 50 L; the inspected methods and caption provide feed amounts and inoculation percentages, not working broth volumes. The cell extraction and HPLC assay description does not explicitly derive the final fermentation-titer denominator; the record retains that uncertainty rather than calculating a basis. |
| native-check | .temp/oa-20261213/review-yeast-native-initial.log | supports | Actual native validation completed with exit code 0. This establishes structural/history checks only, not scientific support. |

## Limits And Additional Notes

- Primary-source reporting remains inconsistent for the 50-L medium label; this review does not resolve it experimentally.
- Working volumes, exact endpoint timepoints and a fully specified assay-normalization basis are not established by the inspected text and remain record limitations.
- This initial review runs native validation only; the root agent is separately responsible for final just check, just check-vendored and hosted PR checks after corrections.
- No new source snapshot was reported shared while the configured Drive lookup was still running. Primary XML was read transiently through the anonymous public API.
- iModulonDB is not applicable to this source-specific strain/scale/titer record; no regulatory or transcriptomic mechanism is asserted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T012659Z-rh6829-initial-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent primary-source review of RH6829 cholesterol scale transfer
started_at: '2026-12-13T01:26:28Z'
finished_at: '2026-12-13T01:26:59Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This agent did not author the RH6829 record or its source projections.
    It independently read the primary article through the anonymous Europe PMC full-text
    XML endpoint and compared all target claims.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: The strain identity, nominal reactor sizes, paired glucose-fed titers and
  source-reported 9.05% increase are supported. One minor evidence-attribution defect
  treats a Methods statement about the distinct 5-L citric-acid cofeed arm as a direct
  conflict for the 5-L glucose-only arm. The direct medium-label conflict at 50 L
  remains a legitimate source limitation.
source:
  git_revision: 9e7997ad84562ecf3b710fc5f22b08d95d0de5fc
  state: working_tree
  inputs:
  - path: data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml
    sha256: c07c838f1de90c115b895b1e4540df696554927b98f7a021cde8e3134e4b2d59
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: One initial native RH6829 record, all organism, condition, measurement,
    comparison, source and limitation fields.
  selection: Exact changed record selected for independent review before its curation
    correction.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  exclusions:
  - target: Other records and source screening conditions
    reason: Outside this one-record review; the distinct 5-L glucose-plus-citric-acid
      intervention is assessed only to verify the comparison boundary.
targets:
- target_id: ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  path: data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml
  label: Saccharomyces cerevisiae RH6829 glucose-fed cholesterol scale transfer
  record_class: ScaleTransferRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml
    role: Native record maintained through just new-history
checks:
- check_id: native-validation
  name: Native schema, references and append-only history validation
  status: passed
  required: true
  summary: The native read-only validation command completed successfully for the
    current corpus containing this target.
  command: .venv/bin/scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - native-check
- check_id: primary-source-cross-check
  name: Independent primary-source claim comparison
  status: passed
  required: true
  summary: Read primary XML identity, Table 1, reactor Methods, analytical Methods,
    Results and Figure 5 caption; one evidence-scope defect is retained as finding
    F1.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - primary-identity
  - primary-titers
  - primary-media
  - primary-volumes-assay
evidence:
- evidence_id: primary-identity
  kind: primary_source
  reference: https://doi.org/10.4014/jmb.2106.06026
  locator: Materials and Methods, Strain and Media (PMC9628975 sec3)
  accessed_at: '2026-12-13T01:23:43Z'
  support: supports
  summary: The experimental organism is S. cerevisiae RH6829. No collection accession
    or taxon ID is asserted by the record.
- evidence_id: primary-titers
  kind: primary_source
  reference: https://doi.org/10.4014/jmb.2106.06026
  locator: Results, Batch and Fed-Batch Fermentation in 5-L & 50-L Bioreactors (sec15);
    Figure 5C-E caption
  accessed_at: '2026-12-13T01:23:43Z'
  support: supports
  summary: The glucose-fed 5-L titer is 302.72 mg/l and the glucose-fed 50-L titer
    is 330.11 mg/l, with a source-reported 9.05%higher comparison. The separate glucose-plus-citric-acid
    5-L arm gives 339.87 mg/l and is excluded from the paired comparator. The relative
    value is correctly typed as a reported calculation.
- evidence_id: primary-media
  kind: primary_source
  reference: https://doi.org/10.4014/jmb.2106.06026
  locator: Methods sec7 and sec8; Table 1 M10/M11 rows; Figure 5C-E caption
  accessed_at: '2026-12-13T01:23:43Z'
  support: partial
  summary: Figure 5C explicitly identifies the 5-L glucose-only arm as M10. Methods
    sec7 describes the different glucose-plus-citric-acid cofeed arm as M11, so it
    does not directly assign M11 to the glucose-only 5-L arm. At 50 L, Methods sec8
    does identify the glucose-fed arm as M11 while Figure 5E says M10, establishing
    a genuine conflict. Table 1 distinguishes the two recipes by 4 g/l citric acid.
- evidence_id: primary-volumes-assay
  kind: primary_source
  reference: https://doi.org/10.4014/jmb.2106.06026
  locator: Methods sec7, sec8 and Cholesterol Extraction and Qualitative Analysis
    sec11; Figure 5 caption
  accessed_at: '2026-12-13T01:23:43Z'
  support: supports
  summary: The reported reactor sizes are 5 L and 50 L; the inspected methods and
    caption provide feed amounts and inoculation percentages, not working broth volumes.
    The cell extraction and HPLC assay description does not explicitly derive the
    final fermentation-titer denominator; the record retains that uncertainty rather
    than calculating a basis.
- evidence_id: native-check
  kind: validation
  reference: .temp/oa-20261213/review-yeast-native-initial.log
  accessed_at: '2026-12-13T01:26:59Z'
  support: supports
  summary: Actual native validation completed with exit code 0. This establishes structural/history
    checks only, not scientific support.
assessments:
- assessment_id: identity
  area: identity
  topic: Reported strain and intervention identity
  outcome: supported
  summary: RH6829 is correctly retained, with no inferred taxon or accession. The
    glucose-only comparison is separated from the intensified cofeed arm.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - primary-identity
  - primary-titers
  dimensions:
  - name: strain
    value: RH6829
    definition: Source-reported Saccharomyces cerevisiae strain label.
    evidence_ids:
    - primary-identity
- assessment_id: quantities
  area: quantity
  topic: Titer literals, units and reported relative calculation
  outcome: supported
  summary: 302.72 mg/l, 330.11 mg/l and source-reported 9.05%higher match the inspected
    prose. No ratio, conversion, error bar or precise graph timepoint was invented.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - primary-titers
- assessment_id: medium-scope
  area: evidence
  topic: Condition-specific medium attribution
  outcome: concern
  summary: The 5-L glucose-only medium paragraph incorrectly presents the different
    cofeed arm's Methods medium as a direct competing assignment. The authentic 50-L
    conflict is correctly preserved.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - primary-media
- assessment_id: volume-basis
  area: scope
  topic: Nominal volumes, assay denominator and comparison limits
  outcome: supported
  summary: The record uses nominal vessel volumes, retains missing working volumes
    and does not infer volume from inoculum or feed. Source comparability is qualified,
    and the assay-normalization gap is explicit.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - primary-volumes-assay
  - primary-titers
- assessment_id: structure
  area: schema
  topic: Native record and history integrity
  outcome: supported
  summary: The native validator accepts the target's schema, quantities, condition/measurement
    references and canonical history link.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - native-check
findings:
- finding_id: F1
  issue_key: rh6829-glucose-only-medium-scope
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: 5-L glucose-only medium conflict borrows the distinct cofeed Methods
  description: The 5-L glucose-only condition says its medium identity is unresolved
    because Methods names M11 while Figure 5C names M10. However, the inspected Methods
    sec7 explicitly describes the glucose-plus-citric-acid cofeed intervention. Its
    M11 statement does not directly assign that medium to the glucose-only arm. State
    the direct Figure 5C M10 support, explain the missing dedicated glucose-only Methods
    description, and retain the genuine M11-versus-M10 conflict for the 50-L arm.
    Broad descriptions and limitations should preserve the same scope.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  field_paths:
  - conditions[0].medium.summary
  - conditions[0].medium.evidence
  - description
  - limitations
  evidence_ids:
  - primary-media
  rule_id: 'docs/record-review-profile.md: bind conditions to exact source locations'
  native_severity: minor
  normalization_reason: Bounded evidence-attribution problem; the record still identifies
    the correct strain, endpoint pair and nominal scales, and its explicit 50-L medium
    uncertainty remains valid.
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml
    role: Native record maintained through just new-history
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/12
actions:
- action_id: A1
  description: Correct only the medium-attribution scope through dry-run then apply
    of just new-history, preserving the endpoint pair and source-reported relative
    calculation; obtain independent re-review.
  finding_ids:
  - F1
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml
    role: Native record maintained through just new-history
  acceptance_checks:
  - Figure 5C M10 is directly attributed to glucose-only 5 L; the Methods sec7 M11
    statement is explicitly restricted to the distinct cofeed arm.
  - The authentic 50-L Methods/Figure 5E M11/M10 conflict remains visible.
  - Native validation, just check, just check-vendored and independent corrected-record
    review pass without changing the reported titers or their paired condition IDs.
limitations:
- Primary-source reporting remains inconsistent for the 50-L medium label; this review
  does not resolve it experimentally.
- Working volumes, exact endpoint timepoints and a fully specified assay-normalization
  basis are not established by the inspected text and remain record limitations.
- This initial review runs native validation only; the root agent is separately responsible
  for final just check, just check-vendored and hosted PR checks after corrections.
- No new source snapshot was reported shared while the configured Drive lookup was
  still running. Primary XML was read transiently through the anonymous public API.
- iModulonDB is not applicable to this source-specific strain/scale/titer record;
  no regulatory or transcriptomic mechanism is asserted.
links:
- https://doi.org/10.4014/jmb.2106.06026
- https://github.com/CultureBotAI/ScaleupMech/issues/12
tags:
- independent
- open-access
- cholesterol
```
