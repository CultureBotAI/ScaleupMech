# Independent scientific review of S. yanglinensis 3–10 scale-transfer record

- Review: 20261213T012206Z-yanglinensis-initial
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T01:22:06Z
- Finished UTC: 2026-12-13T01:22:06Z
- Reviewer: Codex subagent /root/review_yanglinensis (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One minor confirmed sampling-scope error needs correction. The source-attributed cross-scale comparison is supportable with the recorded largest-versus-average and volume-ambiguity limits.

## Scope And Provenance

All scientific fields in the single canonical S. yanglinensis 3–10 scale-transfer record and its CREATE history.

Selection: Exact target requested for independent review; all three conditions and both retained measurements assessed.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 9e7997ad84562ecf3b710fc5f22b08d95d0de5fc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer | data/scale_transfers/s-yanglinensis-3-10-antifungal-activity-scale-transfer.yaml | maintained | Streptomyces yanglinensis 3–10 antifungal activity at 5, 15 and 30 L fermenter scales |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native closed schema, references and history validation | passed | True | ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer | Validated 1 scale-transfer records; exit 0. |
| Full native lint and test suite | skipped | False | ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer | Deferred by parent to the corrected-record pass; this initial finding report does not claim final PR check coverage. |
| Vendored governance verification | skipped | False | ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer | Deferred by parent to the corrected-record pass; no governed files are changed by this review. |

## Scientific And Domain Assessments

### Production and indicator strain separation

identity: supported. Targets: ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer.

Reported production identity and strain label are preserved without invented taxonomy or accessions.

### Vessel labels and unresolved medium volumes

quantity: supported. Targets: ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer.

Source-labelled nominal sizes are not converted to working volumes. The 5/5.7/4.5 L ambiguity is explicitly retained.

### Sampling schedule by scale

scope: concern. Targets: ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer.

The 5 L condition overextends the every-24-h schedule stated for larger runs. A shared 72 h Figure 4 endpoint remains supported.

### Source-attributed antifungal-activity comparison

evidence: supported. Targets: ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer.

SOURCE_REPORTED_COMPARABLE records the authors’ explicit qualitative claim. Largest 5 L and mean 30 L statistics, assay identity and 72 h endpoint remain explicit, with no numeric equivalence or ratio inferred.

### Medium and excluded calculated titers

completeness: supported. Targets: ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer.

OPM literal quantities match the source; percentage denominators are not invented. Calculated AFS yield and prior compound identifications are not promoted to observed reveromycin concentrations.

### Licence and native authoring provenance

provenance: supported. Targets: ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer.

The source is CC BY 4.0. CREATE history identifies an ai_agent, and native validation passed. No PISCES resource or process-equivalence claim is invented.

## Findings

### YANG-001: Restrict the larger-fermenter sampling schedule to its source scope

minor / open / confirmed; issue key: yanglinensis-3-10-sampling-scope.

The 5 L condition asserts samples every 24 h through 72 h. Section 2.6 places that schedule in the paragraph describing 15 L and 30 L runs. Section 2.5 instead reports 12 h sampling for initial optimization. Figure 4 supports a 72 h endpoint at all scales, but not this inferred complete sampling schedule for 5 L.

## Recommended Actions And Acceptance Checks

### correct-sampling

Use just new-history dry-run then apply to remove the unsupported 24 h schedule from the 5 L condition while preserving its Figure 4 72 h endpoint and all prior history.

- 5 L description asserts only the source-supported 72 h comparison endpoint, without assigning the larger-fermenter sample schedule.
- 15 L and 30 L descriptions retain their reported every-24-h sampling.
- Native validation and full required checks pass; independent successor review links and resolves YANG-001.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-identity | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full; Sections 2.1 and 2.3 | supports | Production strain S. yanglinensis 3–10 is distinct from indicator A. niger A-1; cultural-filtrate activity is measured with an Oxford-cup assay. |
| primary-volume | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full; Sections 2.5–2.7; Figure 4 caption | supports | The scale labels are 5, 15 and 30 L. Other small-scale descriptions state a 5.7 L vessel, 4.5 L production medium and 5 L medium capacity; the record retains this unresolved discrepancy. |
| primary-sampling | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full; Section 2.5; Section 2.6 final paragraph; Figure 4 caption | refutes | Every-24-h sampling is stated in the 15/30 L paragraph, while initial optimization used every-12-h sampling. Figure 4 establishes the 72 h comparison endpoint, not an unambiguous every-24-h schedule at 5 L. |
| primary-comparison | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full; Section 3.5 and Section 5; Figure 4 caption | supports | The authors explicitly describe similar antifungal activity across scales, reporting largest IZD 50 mm at 5 L and average IZD 44 mm at 30 L. This supports source-attributed qualitative similarity only; the retained statistics are not matched means. |
| primary-medium | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full; Sections 2.1, 2.6, 2.7 and 2.8 | supports | OPM ingredient amounts match the record. Larger fermenters use the stated starch-based running conditions. AFS yield is estimated through IZD calibration and is not a direct reveromycin chemical measurement. |
| license | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full; Copyright section; linked Creative Commons licence | supports | Article copyright identifies CC BY and links to https://creativecommons.org/licenses/by/4.0/. |
| record | data/scale_transfers/s-yanglinensis-3-10-antifungal-activity-scale-transfer.yaml; Complete record and linked CREATE history | supports | Reviewed the complete canonical record and ai_agent-attributed CREATE history. The 5 L sampling sentence remains the sole confirmed corrective finding. |
| native-validation | UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate; Observed command output | supports | Command exited 0 and reported Validated 1 scale-transfer records. Structural validity does not establish source support. |

## Limits And Additional Notes

- Underlying experimental data and source reporting inconsistencies are not independently resolved.
- Article text and Figure 4 caption were inspected; the raw Figure 4 image endpoint failed in the web tool. No figure digitization was attempted.
- Full lint/test and vendored suites remain for the corrected-record pass. This report is neither a final branch-head PR review nor merge approval.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T012206Z-yanglinensis-initial
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent scientific review of S. yanglinensis 3–10 scale-transfer record
started_at: '2026-12-13T01:22:06Z'
finished_at: '2026-12-13T01:22:06Z'
reviewer:
  identity: Codex subagent /root/review_yanglinensis
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The reviewer did not author or edit this record. It independently
    read the primary publisher article, checked the full draft and canonical CREATE
    bytes, and reported its own finding.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: One minor confirmed sampling-scope error needs correction. The source-attributed
  cross-scale comparison is supportable with the recorded largest-versus-average and
  volume-ambiguity limits.
source:
  git_revision: 9e7997ad84562ecf3b710fc5f22b08d95d0de5fc
  state: working_tree
  inputs:
  - path: data/scale_transfers/s-yanglinensis-3-10-antifungal-activity-scale-transfer.yaml
    sha256: 6cb11caeceb5756eaefcbcd69012573159e302e9ecba462b359ef3e6b09319b2
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/s-yanglinensis-3-10-antifungal-activity-scale-transfer/2026-12-13T011959Z-codex-82c97e.yaml
    sha256: 49858e4ab4eaa2cf809098f92b0b416e7b2942dc611dec27dc1b00df1aca618b
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: All scientific fields in the single canonical S. yanglinensis 3–10
    scale-transfer record and its CREATE history.
  selection: Exact target requested for independent review; all three conditions and
    both retained measurements assessed.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer
  exclusions:
  - target: Other publications and scale-transfer records
    reason: Outside this single-record review.
  - target: Numeric digitization of Figure 4 and new AFS/reveromycin calculations
    reason: Not performed; preserve source-reported text values and explicit exclusions.
targets:
- target_id: ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer
  path: data/scale_transfers/s-yanglinensis-3-10-antifungal-activity-scale-transfer.yaml
  label: Streptomyces yanglinensis 3–10 antifungal activity at 5, 15 and 30 L fermenter
    scales
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/s-yanglinensis-3-10-antifungal-activity-scale-transfer.yaml
    role: native record maintained through just new-history
checks:
- check_id: native-validate
  name: Native closed schema, references and history validation
  status: passed
  required: true
  summary: Validated 1 scale-transfer records; exit 0.
  target_ids:
  - ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer
  command: UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - native-validation
- check_id: full-check
  name: Full native lint and test suite
  status: skipped
  required: false
  summary: Deferred by parent to the corrected-record pass; this initial finding report
    does not claim final PR check coverage.
  target_ids:
  - ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer
- check_id: vendored-check
  name: Vendored governance verification
  status: skipped
  required: false
  summary: Deferred by parent to the corrected-record pass; no governed files are
    changed by this review.
  target_ids:
  - ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer
evidence:
- evidence_id: primary-identity
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full
  locator: Sections 2.1 and 2.3
  accessed_at: '2026-12-13T01:22:06Z'
  support: supports
  summary: Production strain S. yanglinensis 3–10 is distinct from indicator A. niger
    A-1; cultural-filtrate activity is measured with an Oxford-cup assay.
- evidence_id: primary-volume
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full
  locator: Sections 2.5–2.7; Figure 4 caption
  accessed_at: '2026-12-13T01:22:06Z'
  support: supports
  summary: The scale labels are 5, 15 and 30 L. Other small-scale descriptions state
    a 5.7 L vessel, 4.5 L production medium and 5 L medium capacity; the record retains
    this unresolved discrepancy.
- evidence_id: primary-sampling
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full
  locator: Section 2.5; Section 2.6 final paragraph; Figure 4 caption
  accessed_at: '2026-12-13T01:22:06Z'
  support: refutes
  summary: Every-24-h sampling is stated in the 15/30 L paragraph, while initial optimization
    used every-12-h sampling. Figure 4 establishes the 72 h comparison endpoint, not
    an unambiguous every-24-h schedule at 5 L.
- evidence_id: primary-comparison
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full
  locator: Section 3.5 and Section 5; Figure 4 caption
  accessed_at: '2026-12-13T01:22:06Z'
  support: supports
  summary: The authors explicitly describe similar antifungal activity across scales,
    reporting largest IZD 50 mm at 5 L and average IZD 44 mm at 30 L. This supports
    source-attributed qualitative similarity only; the retained statistics are not
    matched means.
- evidence_id: primary-medium
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full
  locator: Sections 2.1, 2.6, 2.7 and 2.8
  accessed_at: '2026-12-13T01:22:06Z'
  support: supports
  summary: OPM ingredient amounts match the record. Larger fermenters use the stated
    starch-based running conditions. AFS yield is estimated through IZD calibration
    and is not a direct reveromycin chemical measurement.
- evidence_id: license
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full
  locator: Copyright section; linked Creative Commons licence
  accessed_at: '2026-12-13T01:22:06Z'
  support: supports
  summary: Article copyright identifies CC BY and links to https://creativecommons.org/licenses/by/4.0/.
- evidence_id: record
  kind: record_content
  reference: data/scale_transfers/s-yanglinensis-3-10-antifungal-activity-scale-transfer.yaml
  locator: Complete record and linked CREATE history
  accessed_at: '2026-12-13T01:22:06Z'
  support: supports
  summary: Reviewed the complete canonical record and ai_agent-attributed CREATE history.
    The 5 L sampling sentence remains the sole confirmed corrective finding.
- evidence_id: native-validation
  kind: validation
  reference: UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate
  locator: Observed command output
  accessed_at: '2026-12-13T01:22:06Z'
  support: supports
  summary: Command exited 0 and reported Validated 1 scale-transfer records. Structural
    validity does not establish source support.
assessments:
- assessment_id: identity
  area: identity
  topic: Production and indicator strain separation
  outcome: supported
  summary: Reported production identity and strain label are preserved without invented
    taxonomy or accessions.
  target_ids:
  - ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer
  evidence_ids:
  - primary-identity
  - record
- assessment_id: volume
  area: quantity
  topic: Vessel labels and unresolved medium volumes
  outcome: supported
  summary: Source-labelled nominal sizes are not converted to working volumes. The
    5/5.7/4.5 L ambiguity is explicitly retained.
  target_ids:
  - ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer
  evidence_ids:
  - primary-volume
  - record
- assessment_id: sampling
  area: scope
  topic: Sampling schedule by scale
  outcome: concern
  summary: The 5 L condition overextends the every-24-h schedule stated for larger
    runs. A shared 72 h Figure 4 endpoint remains supported.
  target_ids:
  - ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer
  evidence_ids:
  - primary-sampling
  - record
- assessment_id: comparison
  area: evidence
  topic: Source-attributed antifungal-activity comparison
  outcome: supported
  summary: SOURCE_REPORTED_COMPARABLE records the authors’ explicit qualitative claim.
    Largest 5 L and mean 30 L statistics, assay identity and 72 h endpoint remain
    explicit, with no numeric equivalence or ratio inferred.
  target_ids:
  - ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer
  evidence_ids:
  - primary-comparison
  - primary-identity
  - record
- assessment_id: medium
  area: completeness
  topic: Medium and excluded calculated titers
  outcome: supported
  summary: OPM literal quantities match the source; percentage denominators are not
    invented. Calculated AFS yield and prior compound identifications are not promoted
    to observed reveromycin concentrations.
  target_ids:
  - ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer
  evidence_ids:
  - primary-medium
  - record
- assessment_id: provenance
  area: provenance
  topic: Licence and native authoring provenance
  outcome: supported
  summary: The source is CC BY 4.0. CREATE history identifies an ai_agent, and native
    validation passed. No PISCES resource or process-equivalence claim is invented.
  target_ids:
  - ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer
  evidence_ids:
  - license
  - record
  - native-validation
findings:
- finding_id: YANG-001
  issue_key: yanglinensis-3-10-sampling-scope
  category: scope
  severity: minor
  status: open
  certainty: confirmed
  title: Restrict the larger-fermenter sampling schedule to its source scope
  description: The 5 L condition asserts samples every 24 h through 72 h. Section
    2.6 places that schedule in the paragraph describing 15 L and 30 L runs. Section
    2.5 instead reports 12 h sampling for initial optimization. Figure 4 supports
    a 72 h endpoint at all scales, but not this inferred complete sampling schedule
    for 5 L.
  target_ids:
  - ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer
  field_paths:
  - conditions[condition_id=fermenter-5l].description
  evidence_ids:
  - primary-sampling
  - record
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/s-yanglinensis-3-10-antifungal-activity-scale-transfer.yaml
    role: native record maintained through just new-history
  native_severity: minor
  normalization_reason: Bounded non-blocking context error; the retained endpoint
    values and 72 h comparison remain source-supported.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/11
actions:
- action_id: correct-sampling
  description: Use just new-history dry-run then apply to remove the unsupported 24
    h schedule from the 5 L condition while preserving its Figure 4 72 h endpoint
    and all prior history.
  finding_ids:
  - YANG-001
  target_ids:
  - ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/s-yanglinensis-3-10-antifungal-activity-scale-transfer.yaml
    role: native record maintained through just new-history
  acceptance_checks:
  - 5 L description asserts only the source-supported 72 h comparison endpoint, without
    assigning the larger-fermenter sample schedule.
  - 15 L and 30 L descriptions retain their reported every-24-h sampling.
  - Native validation and full required checks pass; independent successor review
    links and resolves YANG-001.
limitations:
- Underlying experimental data and source reporting inconsistencies are not independently
  resolved.
- Article text and Figure 4 caption were inspected; the raw Figure 4 image endpoint
  failed in the web tool. No figure digitization was attempted.
- Full lint/test and vendored suites remain for the corrected-record pass. This report
  is neither a final branch-head PR review nor merge approval.
links:
- https://doi.org/10.3389/fmicb.2024.1378834
- https://github.com/CultureBotAI/ScaleupMech/issues/11
tags:
- independent-review
- scale-transfer
- sampling-scope
```
