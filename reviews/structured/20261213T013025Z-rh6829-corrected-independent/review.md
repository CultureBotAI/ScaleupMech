# Independent re-review of corrected RH6829 cholesterol medium attribution

- Review: 20261213T013025Z-rh6829-corrected-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T01:28:36Z
- Finished UTC: 2026-12-13T01:30:25Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The corrected record directly attributes M10 to the 5-L glucose-only arm from Figure 5C and restricts the Methods M11 statement to the separate citric-acid cofeed arm. Finding F1 is resolved against the exact prior review. The correct titer pair, source-reported 9.05% change, nominal volumes and authentic 50-L medium ambiguity remain intact. No new findings were confirmed.

## Scope And Provenance

One corrected native RH6829 record, all fields with particular reinspection of medium-attribution changes and preservation of the original comparison.

Selection: Reinspection of the exact canonical target after root's append-only EDIT to resolve issue #12.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 24f2f1c3bdc3c5204cd04cb1f583965a528a742a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml | maintained | Saccharomyces cerevisiae RH6829 glucose-fed cholesterol scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native schema, references and append-only history validation | passed | True | ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | The native read-only validation command completed successfully for the current corpus containing this target. |
| Independent primary-source claim comparison | passed | True | ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | Independently reinspected primary XML and canonical corrected content; the condition-specific medium attribution now matches the source and the paired quantities remain unchanged. |
| Final native lint, validation and tests | passed | True | ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | The root agent ran the complete native check against the corrected three-record batch; the completed log was independently inspected. |
| Pinned governed artifact verification | passed | True | ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | The root agent's vendored check verified all 22 artifacts against the immutable pin. |

## Scientific And Domain Assessments

### Reported strain and intervention identity

identity: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol.

RH6829 is correctly retained, with no inferred taxon or accession. The glucose-only comparison is separated from the intensified cofeed arm.

### Titer literals, units and reported relative calculation

quantity: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol.

302.72 mg/l, 330.11 mg/l and source-reported 9.05%higher match the inspected prose. No ratio, conversion, error bar or precise graph timepoint was invented.

### Condition-specific medium attribution

evidence: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol.

The corrected 5-L glucose-only field cites Figure 5C's M10 label and explicitly separates the Methods M11 cofeed intervention. The genuine 50-L M11/M10 conflict and missing dedicated 5-L glucose-only Methods remain scoped limitations.

### Nominal volumes, assay denominator and comparison limits

scope: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol.

The record uses nominal vessel volumes, retains missing working volumes and does not infer volume from inoculum or feed. Source comparability is qualified, and the assay-normalization gap is explicit.

### Native record and history integrity

schema: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol.

The native validator accepts the target's schema, quantities, condition/measurement references and canonical history link.

## Findings

### F1: 5-L glucose-only medium conflict borrows the distinct cofeed Methods

minor / resolved / confirmed; issue key: rh6829-glucose-only-medium-scope.

In the initial record, the 5-L glucose-only condition says its medium identity is unresolved because Methods names M11 while Figure 5C names M10. However, the inspected Methods sec7 explicitly describes the glucose-plus-citric-acid cofeed intervention. Its M11 statement does not directly assign that medium to the glucose-only arm. State the direct Figure 5C M10 support, explain the missing dedicated glucose-only Methods description, and retain the genuine M11-versus-M10 conflict for the 50-L arm. Broad descriptions and limitations should preserve the same scope.

Disposition: Inspected corrected canonical bytes directly attribute Figure 5C M10 to the 5-L glucose-only arm and restrict Methods sec7 M11 to the separate cofeed arm. The description, limitation and condition-specific research gaps now preserve that scope; the genuine 50-L Methods/Figure 5E conflict remains visible. Titers and their paired condition IDs are unchanged.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-identity | https://doi.org/10.4014/jmb.2106.06026; Materials and Methods, Strain and Media (PMC9628975 sec3) | supports | The experimental organism is S. cerevisiae RH6829. No collection accession or taxon ID is asserted by the record. |
| primary-titers | https://doi.org/10.4014/jmb.2106.06026; Results, Batch and Fed-Batch Fermentation in 5-L &amp; 50-L Bioreactors (sec15); Figure 5C-E caption | supports | The glucose-fed 5-L titer is 302.72 mg/l and the glucose-fed 50-L titer is 330.11 mg/l, with a source-reported 9.05%higher comparison. The separate glucose-plus-citric-acid 5-L arm gives 339.87 mg/l and is excluded from the paired comparator. The relative value is correctly typed as a reported calculation. |
| primary-media | https://doi.org/10.4014/jmb.2106.06026; Methods sec7 and sec8; Table 1 M10/M11 rows; Figure 5C-E caption | supports | Figure 5C explicitly identifies the 5-L glucose-only arm as M10. Methods sec7 describes the different glucose-plus-citric-acid cofeed arm as M11, so it does not directly assign M11 to the glucose-only 5-L arm. At 50 L, Methods sec8 does identify the glucose-fed arm as M11 while Figure 5E says M10, establishing a genuine conflict. Table 1 distinguishes the two recipes by 4 g/l citric acid. The corrected record now preserves these intervention boundaries in the 5-L medium field, overall description, comparison interpretation and condition-specific gaps. |
| primary-volumes-assay | https://doi.org/10.4014/jmb.2106.06026; Methods sec7, sec8 and Cholesterol Extraction and Qualitative Analysis sec11; Figure 5 caption | supports | The reported reactor sizes are 5 L and 50 L; the inspected methods and caption provide feed amounts and inoculation percentages, not working broth volumes. The cell extraction and HPLC assay description does not explicitly derive the final fermentation-titer denominator; the record retains that uncertainty rather than calculating a basis. |
| native-check | .temp/oa-20261213/review-yeast-native-corrected.log | supports | Actual native validation completed with exit code 0. This establishes structural/history checks only, not scientific support. |
| previous-review | reviews/structured/20261213T012659Z-rh6829-initial-independent/review.yaml; Finding F1, rh6829-glucose-only-medium-scope | context_only | The immutable initial review identified a minor source-attribution defect in the 5-L glucose-only medium description; this observation retains the same finding identity and resolves it against corrected evidence. |
| full-check | .temp/oa-20261213/check-batch1.log | supports | Root's final three-record just check run passed lint, native validation and 231 tests, with 3 declared skips and 7 subtests passed. The reviewer inspected the completed output. |
| vendored-check | .temp/oa-20261213/check-vendored-batch1.log | supports | Root's just check-vendored completed successfully: 22 governed artifacts match the pinned claw revision. The reviewer inspected its output. |

## Limits And Additional Notes

- Primary-source reporting remains inconsistent for the 50-L medium label; the corrected record retains this uncertainty and this review does not resolve it experimentally.
- Working volumes, exact endpoint timepoints and a fully specified assay-normalization basis remain source limitations. The 5-L glucose-only arm lacks a dedicated Methods description beyond Figure 5C and Results.
- The authors' same-conditions comparison is retained as source-reported comparability rather than an independently demonstrated equivalence of every operating condition.
- The source XML snapshot was independently read from the coordination cache and hash-bound here. Shared-library publication is a separate operation owned by root; this review does not certify successful Drive publication.
- Three tests were skipped by the final native suite; hosted PR checks and the user's merge decision remain separate gates.
- iModulonDB is not applicable because this record makes no regulatory or transcriptomic mechanism claims.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T013025Z-rh6829-corrected-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent re-review of corrected RH6829 cholesterol medium attribution
started_at: '2026-12-13T01:28:36Z'
finished_at: '2026-12-13T01:30:25Z'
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
verdict: pass_with_limitations
scientific_review: true
summary: The corrected record directly attributes M10 to the 5-L glucose-only arm
  from Figure 5C and restricts the Methods M11 statement to the separate citric-acid
  cofeed arm. Finding F1 is resolved against the exact prior review. The correct titer
  pair, source-reported 9.05% change, nominal volumes and authentic 50-L medium ambiguity
  remain intact. No new findings were confirmed.
source:
  git_revision: 24f2f1c3bdc3c5204cd04cb1f583965a528a742a
  state: working_tree
  inputs:
  - path: data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml
    sha256: 0dc97254f8e6decc1f0cb3e3e1fc5fae793e55baa9613058fc5bb4fa61472370
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: One corrected native RH6829 record, all fields with particular reinspection
    of medium-attribution changes and preservation of the original comparison.
  selection: 'Reinspection of the exact canonical target after root''s append-only
    EDIT to resolve issue #12.'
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
  summary: Independently reinspected primary XML and canonical corrected content;
    the condition-specific medium attribution now matches the source and the paired
    quantities remain unchanged.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - primary-identity
  - primary-titers
  - primary-media
  - primary-volumes-assay
- check_id: full-check
  name: Final native lint, validation and tests
  status: passed
  required: true
  summary: The root agent ran the complete native check against the corrected three-record
    batch; the completed log was independently inspected.
  command: just check
  exit_code: 0
  expected_exit_code: 0
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - full-check
  scope_note: Executed by root, observed through completed result and retained log;
    not a substitute for literature review.
- check_id: vendored-check
  name: Pinned governed artifact verification
  status: passed
  required: true
  summary: The root agent's vendored check verified all 22 artifacts against the immutable
    pin.
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - vendored-check
  scope_note: Executed by root; the reviewer inspected the completed log.
evidence:
- evidence_id: primary-identity
  kind: primary_source
  reference: https://doi.org/10.4014/jmb.2106.06026
  locator: Materials and Methods, Strain and Media (PMC9628975 sec3)
  accessed_at: '2026-12-13T01:30:25Z'
  support: supports
  summary: The experimental organism is S. cerevisiae RH6829. No collection accession
    or taxon ID is asserted by the record.
  snapshot_sha256: d6109ae02ef68e6227cde84eb063686e48bca2f012cacb0c1810b9843dd1f76d
- evidence_id: primary-titers
  kind: primary_source
  reference: https://doi.org/10.4014/jmb.2106.06026
  locator: Results, Batch and Fed-Batch Fermentation in 5-L & 50-L Bioreactors (sec15);
    Figure 5C-E caption
  accessed_at: '2026-12-13T01:30:25Z'
  support: supports
  summary: The glucose-fed 5-L titer is 302.72 mg/l and the glucose-fed 50-L titer
    is 330.11 mg/l, with a source-reported 9.05%higher comparison. The separate glucose-plus-citric-acid
    5-L arm gives 339.87 mg/l and is excluded from the paired comparator. The relative
    value is correctly typed as a reported calculation.
  snapshot_sha256: d6109ae02ef68e6227cde84eb063686e48bca2f012cacb0c1810b9843dd1f76d
- evidence_id: primary-media
  kind: primary_source
  reference: https://doi.org/10.4014/jmb.2106.06026
  locator: Methods sec7 and sec8; Table 1 M10/M11 rows; Figure 5C-E caption
  accessed_at: '2026-12-13T01:30:25Z'
  support: supports
  summary: Figure 5C explicitly identifies the 5-L glucose-only arm as M10. Methods
    sec7 describes the different glucose-plus-citric-acid cofeed arm as M11, so it
    does not directly assign M11 to the glucose-only 5-L arm. At 50 L, Methods sec8
    does identify the glucose-fed arm as M11 while Figure 5E says M10, establishing
    a genuine conflict. Table 1 distinguishes the two recipes by 4 g/l citric acid.
    The corrected record now preserves these intervention boundaries in the 5-L medium
    field, overall description, comparison interpretation and condition-specific gaps.
  snapshot_sha256: d6109ae02ef68e6227cde84eb063686e48bca2f012cacb0c1810b9843dd1f76d
- evidence_id: primary-volumes-assay
  kind: primary_source
  reference: https://doi.org/10.4014/jmb.2106.06026
  locator: Methods sec7, sec8 and Cholesterol Extraction and Qualitative Analysis
    sec11; Figure 5 caption
  accessed_at: '2026-12-13T01:30:25Z'
  support: supports
  summary: The reported reactor sizes are 5 L and 50 L; the inspected methods and
    caption provide feed amounts and inoculation percentages, not working broth volumes.
    The cell extraction and HPLC assay description does not explicitly derive the
    final fermentation-titer denominator; the record retains that uncertainty rather
    than calculating a basis.
  snapshot_sha256: d6109ae02ef68e6227cde84eb063686e48bca2f012cacb0c1810b9843dd1f76d
- evidence_id: native-check
  kind: validation
  reference: .temp/oa-20261213/review-yeast-native-corrected.log
  accessed_at: '2026-12-13T01:30:25Z'
  support: supports
  summary: Actual native validation completed with exit code 0. This establishes structural/history
    checks only, not scientific support.
- evidence_id: previous-review
  kind: prior_review
  reference: reviews/structured/20261213T012659Z-rh6829-initial-independent/review.yaml
  locator: Finding F1, rh6829-glucose-only-medium-scope
  accessed_at: '2026-12-13T01:30:25Z'
  support: context_only
  summary: The immutable initial review identified a minor source-attribution defect
    in the 5-L glucose-only medium description; this observation retains the same
    finding identity and resolves it against corrected evidence.
- evidence_id: full-check
  kind: validation
  reference: .temp/oa-20261213/check-batch1.log
  accessed_at: '2026-12-13T01:30:25Z'
  support: supports
  summary: Root's final three-record just check run passed lint, native validation
    and 231 tests, with 3 declared skips and 7 subtests passed. The reviewer inspected
    the completed output.
- evidence_id: vendored-check
  kind: validation
  reference: .temp/oa-20261213/check-vendored-batch1.log
  accessed_at: '2026-12-13T01:30:25Z'
  support: supports
  summary: 'Root''s just check-vendored completed successfully: 22 governed artifacts
    match the pinned claw revision. The reviewer inspected its output.'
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
  outcome: supported
  summary: The corrected 5-L glucose-only field cites Figure 5C's M10 label and explicitly
    separates the Methods M11 cofeed intervention. The genuine 50-L M11/M10 conflict
    and missing dedicated 5-L glucose-only Methods remain scoped limitations.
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
  - full-check
  - vendored-check
findings:
- finding_id: F1
  issue_key: rh6829-glucose-only-medium-scope
  category: evidence
  severity: minor
  status: resolved
  certainty: confirmed
  title: 5-L glucose-only medium conflict borrows the distinct cofeed Methods
  description: In the initial record, the 5-L glucose-only condition says its medium
    identity is unresolved because Methods names M11 while Figure 5C names M10. However,
    the inspected Methods sec7 explicitly describes the glucose-plus-citric-acid cofeed
    intervention. Its M11 statement does not directly assign that medium to the glucose-only
    arm. State the direct Figure 5C M10 support, explain the missing dedicated glucose-only
    Methods description, and retain the genuine M11-versus-M10 conflict for the 50-L
    arm. Broad descriptions and limitations should preserve the same scope.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  field_paths:
  - conditions[0].medium.summary
  - conditions[0].medium.evidence
  - description
  - limitations
  evidence_ids:
  - primary-media
  - previous-review
  - native-check
  - full-check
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
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T012659Z-rh6829-initial-independent
    finding_id: F1
  disposition_reason: Inspected corrected canonical bytes directly attribute Figure
    5C M10 to the 5-L glucose-only arm and restrict Methods sec7 M11 to the separate
    cofeed arm. The description, limitation and condition-specific research gaps now
    preserve that scope; the genuine 50-L Methods/Figure 5E conflict remains visible.
    Titers and their paired condition IDs are unchanged.
actions: []
limitations:
- Primary-source reporting remains inconsistent for the 50-L medium label; the corrected
  record retains this uncertainty and this review does not resolve it experimentally.
- Working volumes, exact endpoint timepoints and a fully specified assay-normalization
  basis remain source limitations. The 5-L glucose-only arm lacks a dedicated Methods
  description beyond Figure 5C and Results.
- The authors' same-conditions comparison is retained as source-reported comparability
  rather than an independently demonstrated equivalence of every operating condition.
- The source XML snapshot was independently read from the coordination cache and hash-bound
  here. Shared-library publication is a separate operation owned by root; this review
  does not certify successful Drive publication.
- Three tests were skipped by the final native suite; hosted PR checks and the user's
  merge decision remain separate gates.
- iModulonDB is not applicable because this record makes no regulatory or transcriptomic
  mechanism claims.
links:
- https://doi.org/10.4014/jmb.2106.06026
- https://github.com/CultureBotAI/ScaleupMech/issues/12
tags:
- independent
- open-access
- cholesterol
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T012659Z-rh6829-initial-independent
  relationship: Reassesses the same target and resolves finding F1 without replacing
    the immutable initial observation.
```
