# Independent re-review of corrected S. yanglinensis 3–10 sampling scope

- Review: 20261213T012450Z-yanglinensis-corrected
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T01:24:50Z
- Finished UTC: 2026-12-13T01:24:50Z
- Reviewer: Codex subagent /root/review_yanglinensis (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

YANG-001 is resolved: the 5 L description retains only the supported 72 h comparison endpoint, while the every-24-h schedule is explicitly confined to the 15/30 L runs. No new findings were identified; source volume and endpoint-statistic limits remain.

## Scope And Provenance

All scientific fields in the corrected S. yanglinensis 3–10 record, both native history entries, and the exact prior finding YANG-001.

Selection: Re-review all previously affected targets after the canonical EDIT; compare changed sampling text and recheck all retained scientific fields.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 9e7997ad84562ecf3b710fc5f22b08d95d0de5fc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer | data/scale_transfers/s-yanglinensis-3-10-antifungal-activity-scale-transfer.yaml | maintained | Streptomyces yanglinensis 3–10 antifungal activity at 5, 15 and 30 L fermenter scales |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native closed schema, references and history validation | passed | True | ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer | Fresh post-correction validation exited 0 and reported Validated 1 scale-transfer records. |
| Full native lint and test suite | skipped | False | ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer | Full batch lint/tests remain a parent integration gate after all batch records are applied; not claimed by this single-record scientific re-review. |
| Vendored governance verification | skipped | False | ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer | Parent integration gate remains responsible for current batch governance check. Prior run matched 22 governed artifacts; this re-review does not claim a new run. |

## Scientific And Domain Assessments

### Production and indicator strain separation

identity: supported. Targets: ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer.

Reported production identity and strain label are preserved without invented taxonomy or accessions.

### Vessel labels and unresolved medium volumes

quantity: supported. Targets: ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer.

Source-labelled nominal sizes are not converted to working volumes. The 5/5.7/4.5 L ambiguity is explicitly retained.

### Sampling schedule by scale

scope: supported. Targets: ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer.

The corrected 5 L description specifies the 72 h comparison endpoint without adopting the larger-run schedule. The 15/30 L condition schedules remain source-supported; YANG-001 is resolved.

### Source-attributed antifungal-activity comparison

evidence: supported. Targets: ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer.

SOURCE_REPORTED_COMPARABLE records the authors’ explicit qualitative claim. Largest 5 L and mean 30 L statistics, assay identity and 72 h endpoint remain explicit, with no numeric equivalence or ratio inferred.

### Medium and excluded calculated titers

completeness: supported. Targets: ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer.

OPM literal quantities match the source; percentage denominators are not invented. Calculated AFS yield and prior compound identifications are not promoted to observed reveromycin concentrations.

### Licence and native authoring provenance

provenance: supported. Targets: ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer.

The source remains CC BY 4.0. Native CREATE history is preserved, the correction has a distinct ai_agent EDIT history, and fresh native validation passes. No PISCES payload or process-equivalence claim is introduced.

## Findings

### YANG-001: Restrict the larger-fermenter sampling schedule to its source scope

minor / resolved / confirmed; issue key: yanglinensis-3-10-sampling-scope.

The predecessor identified an unsupported every-24-h sampling assertion in the 5 L condition. The new description preserves the Figure 4 72 h endpoint and explicitly assigns that sampling schedule only to the 15 L and 30 L runs.

Disposition: Inspected the corrected record and source Sections 2.5–2.6/Figure 4; the exact unsupported assertion is removed, both larger-scale schedules remain, and fresh native validation passes.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-identity | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full; Sections 2.1 and 2.3 | supports | Production strain S. yanglinensis 3–10 is distinct from indicator A. niger A-1; cultural-filtrate activity is measured with an Oxford-cup assay. |
| primary-volume | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full; Sections 2.5–2.7; Figure 4 caption | supports | The scale labels are 5, 15 and 30 L. Other small-scale descriptions state a 5.7 L vessel, 4.5 L production medium and 5 L medium capacity; the record retains this unresolved discrepancy. |
| primary-sampling | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full; Section 2.5; Section 2.6 final paragraph; Figure 4 caption | supports | Re-read Section 2.5, Section 2.6 final paragraph and Figure 4 caption. The corrected record limits every-24-h sampling to 15/30 L and retains the shared 72 h comparison endpoint, matching source scope. |
| primary-comparison | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full; Section 3.5 and Section 5; Figure 4 caption | supports | The authors explicitly describe similar antifungal activity across scales, reporting largest IZD 50 mm at 5 L and average IZD 44 mm at 30 L. This supports source-attributed qualitative similarity only; the retained statistics are not matched means. |
| primary-medium | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full; Sections 2.1, 2.6, 2.7 and 2.8 | supports | OPM ingredient amounts match the record. Larger fermenters use the stated starch-based running conditions. AFS yield is estimated through IZD calibration and is not a direct reveromycin chemical measurement. |
| license | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full; Copyright section; linked Creative Commons licence | supports | Article copyright identifies CC BY and links to https://creativecommons.org/licenses/by/4.0/. |
| record | data/scale_transfers/s-yanglinensis-3-10-antifungal-activity-scale-transfer.yaml; Complete corrected record; CREATE and EDIT history entries | supports | The scientific change is confined to conditions[0].description; prior CREATE history is preserved and a separate EDIT event records the source-scope correction. Both 15/30 L schedules remain unchanged. |
| native-validation | UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate; Observed command output | supports | Fresh post-correction command exited 0 and reported Validated 1 scale-transfer records. This validates structure and history, not experimental truth. |
| prior-finding | reviews/structured/20261213T012206Z-yanglinensis-initial/review.yaml; finding YANG-001; issue_key yanglinensis-3-10-sampling-scope | supports | The immutable predecessor reports the minor sampling-scope error and its exact acceptance criteria; the corrected target now meets those scientific-content criteria. |

## Limits And Additional Notes

- The source contains unresolved small-scale vessel/medium-volume descriptions; the record preserves them without constructing a working volume.
- The authors’ qualitative similarity statement does not make the largest 5 L IZD and average 30 L IZD matched estimands; no new ratio or chemical titer is inferred.
- Article text and Figure 4 caption were inspected. The raw Figure 4 endpoint failed earlier; no figure digitization is claimed.
- Full batch tests, vendored checks and exact-head PR review remain separate parent integration gates. This review neither closes GitHub issue 11 nor approves merge.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T012450Z-yanglinensis-corrected
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent re-review of corrected S. yanglinensis 3–10 sampling scope
started_at: '2026-12-13T01:24:50Z'
finished_at: '2026-12-13T01:24:50Z'
reviewer:
  identity: Codex subagent /root/review_yanglinensis
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The reviewer did not author or edit the record or its correction.
    It independently re-read the source sampling paragraphs and Figure 4 caption,
    inspected the complete corrected record and both history entries, and verified
    the correction against its prior finding.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: 'YANG-001 is resolved: the 5 L description retains only the supported 72
  h comparison endpoint, while the every-24-h schedule is explicitly confined to the
  15/30 L runs. No new findings were identified; source volume and endpoint-statistic
  limits remain.'
source:
  git_revision: 9e7997ad84562ecf3b710fc5f22b08d95d0de5fc
  state: working_tree
  inputs:
  - path: data/scale_transfers/s-yanglinensis-3-10-antifungal-activity-scale-transfer.yaml
    sha256: 2aff008b22effb434dc6137987ef21ee9f01e3453282468d660cf88852397a21
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/s-yanglinensis-3-10-antifungal-activity-scale-transfer/2026-12-13T011959Z-codex-82c97e.yaml
    sha256: 49858e4ab4eaa2cf809098f92b0b416e7b2942dc611dec27dc1b00df1aca618b
    role: context
  - path: history/records/s-yanglinensis-3-10-antifungal-activity-scale-transfer/2026-12-13T012304Z-codex-9a6b0a.yaml
    sha256: 639ed0479d9356203aea88d026864ba96e335f9f2a4b296784e0b68924eb70c8
    role: context
  - path: reviews/structured/20261213T012206Z-yanglinensis-initial/review.yaml
    sha256: b7c3c19a8f891da7859d978b2a501fe05ffcba76ae250f8c23a341a18fab8a14
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: All scientific fields in the corrected S. yanglinensis 3–10 record,
    both native history entries, and the exact prior finding YANG-001.
  selection: Re-review all previously affected targets after the canonical EDIT; compare
    changed sampling text and recheck all retained scientific fields.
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
  summary: Fresh post-correction validation exited 0 and reported Validated 1 scale-transfer
    records.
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
  summary: Full batch lint/tests remain a parent integration gate after all batch
    records are applied; not claimed by this single-record scientific re-review.
  target_ids:
  - ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer
- check_id: vendored-check
  name: Vendored governance verification
  status: skipped
  required: false
  summary: Parent integration gate remains responsible for current batch governance
    check. Prior run matched 22 governed artifacts; this re-review does not claim
    a new run.
  target_ids:
  - ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer
evidence:
- evidence_id: primary-identity
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full
  locator: Sections 2.1 and 2.3
  accessed_at: '2026-12-13T01:24:50Z'
  support: supports
  summary: Production strain S. yanglinensis 3–10 is distinct from indicator A. niger
    A-1; cultural-filtrate activity is measured with an Oxford-cup assay.
- evidence_id: primary-volume
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full
  locator: Sections 2.5–2.7; Figure 4 caption
  accessed_at: '2026-12-13T01:24:50Z'
  support: supports
  summary: The scale labels are 5, 15 and 30 L. Other small-scale descriptions state
    a 5.7 L vessel, 4.5 L production medium and 5 L medium capacity; the record retains
    this unresolved discrepancy.
- evidence_id: primary-sampling
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full
  locator: Section 2.5; Section 2.6 final paragraph; Figure 4 caption
  accessed_at: '2026-12-13T01:24:50Z'
  support: supports
  summary: Re-read Section 2.5, Section 2.6 final paragraph and Figure 4 caption.
    The corrected record limits every-24-h sampling to 15/30 L and retains the shared
    72 h comparison endpoint, matching source scope.
- evidence_id: primary-comparison
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full
  locator: Section 3.5 and Section 5; Figure 4 caption
  accessed_at: '2026-12-13T01:24:50Z'
  support: supports
  summary: The authors explicitly describe similar antifungal activity across scales,
    reporting largest IZD 50 mm at 5 L and average IZD 44 mm at 30 L. This supports
    source-attributed qualitative similarity only; the retained statistics are not
    matched means.
- evidence_id: primary-medium
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full
  locator: Sections 2.1, 2.6, 2.7 and 2.8
  accessed_at: '2026-12-13T01:24:50Z'
  support: supports
  summary: OPM ingredient amounts match the record. Larger fermenters use the stated
    starch-based running conditions. AFS yield is estimated through IZD calibration
    and is not a direct reveromycin chemical measurement.
- evidence_id: license
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1378834/full
  locator: Copyright section; linked Creative Commons licence
  accessed_at: '2026-12-13T01:24:50Z'
  support: supports
  summary: Article copyright identifies CC BY and links to https://creativecommons.org/licenses/by/4.0/.
- evidence_id: record
  kind: record_content
  reference: data/scale_transfers/s-yanglinensis-3-10-antifungal-activity-scale-transfer.yaml
  locator: Complete corrected record; CREATE and EDIT history entries
  accessed_at: '2026-12-13T01:24:50Z'
  support: supports
  summary: The scientific change is confined to conditions[0].description; prior CREATE
    history is preserved and a separate EDIT event records the source-scope correction.
    Both 15/30 L schedules remain unchanged.
- evidence_id: native-validation
  kind: validation
  reference: UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate
  locator: Observed command output
  accessed_at: '2026-12-13T01:24:50Z'
  support: supports
  summary: Fresh post-correction command exited 0 and reported Validated 1 scale-transfer
    records. This validates structure and history, not experimental truth.
- evidence_id: prior-finding
  kind: prior_review
  reference: reviews/structured/20261213T012206Z-yanglinensis-initial/review.yaml
  locator: finding YANG-001; issue_key yanglinensis-3-10-sampling-scope
  accessed_at: '2026-12-13T01:24:50Z'
  support: supports
  summary: The immutable predecessor reports the minor sampling-scope error and its
    exact acceptance criteria; the corrected target now meets those scientific-content
    criteria.
  snapshot_sha256: b7c3c19a8f891da7859d978b2a501fe05ffcba76ae250f8c23a341a18fab8a14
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
  outcome: supported
  summary: The corrected 5 L description specifies the 72 h comparison endpoint without
    adopting the larger-run schedule. The 15/30 L condition schedules remain source-supported;
    YANG-001 is resolved.
  target_ids:
  - ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer
  evidence_ids:
  - primary-sampling
  - record
  - prior-finding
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
  summary: The source remains CC BY 4.0. Native CREATE history is preserved, the correction
    has a distinct ai_agent EDIT history, and fresh native validation passes. No PISCES
    payload or process-equivalence claim is introduced.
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
  status: resolved
  certainty: confirmed
  title: Restrict the larger-fermenter sampling schedule to its source scope
  description: The predecessor identified an unsupported every-24-h sampling assertion
    in the 5 L condition. The new description preserves the Figure 4 72 h endpoint
    and explicitly assigns that sampling schedule only to the 15 L and 30 L runs.
  target_ids:
  - ScaleupMech:s-yanglinensis-3-10-antifungal-activity-scale-transfer
  field_paths:
  - conditions[condition_id=fermenter-5l].description
  evidence_ids:
  - primary-sampling
  - record
  - prior-finding
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/s-yanglinensis-3-10-antifungal-activity-scale-transfer.yaml
    role: native record maintained through just new-history
  native_severity: minor
  normalization_reason: Bounded non-blocking context error; the retained endpoint
    values and 72 h comparison remain source-supported.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/11
  disposition_reason: Inspected the corrected record and source Sections 2.5–2.6/Figure
    4; the exact unsupported assertion is removed, both larger-scale schedules remain,
    and fresh native validation passes.
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T012206Z-yanglinensis-initial
    finding_id: YANG-001
actions: []
limitations:
- The source contains unresolved small-scale vessel/medium-volume descriptions; the
  record preserves them without constructing a working volume.
- The authors’ qualitative similarity statement does not make the largest 5 L IZD
  and average 30 L IZD matched estimands; no new ratio or chemical titer is inferred.
- Article text and Figure 4 caption were inspected. The raw Figure 4 endpoint failed
  earlier; no figure digitization is claimed.
- Full batch tests, vendored checks and exact-head PR review remain separate parent
  integration gates. This review neither closes GitHub issue 11 nor approves merge.
links:
- https://doi.org/10.3389/fmicb.2024.1378834
- https://github.com/CultureBotAI/ScaleupMech/issues/11
tags:
- independent-review
- scale-transfer
- sampling-scope
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T012206Z-yanglinensis-initial
  relationship: Successor observation explicitly resolving YANG-001 after a canonical
    record EDIT.
```
