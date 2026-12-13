# Independent re-review resolving ATCC 8014 graphical uncertainty wording

- Review: 20261213T091524Z-atcc8014-error-bars-resolved
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T09:14:33Z
- Finished UTC: 2026-12-13T09:15:24Z
- Reviewer: Codex discover_yeast_fungal review agent (/root/discover_yeast_fungal) (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The minor finding is resolved. Both corrected fields now preserve visible Figure 2 vertical error bars, the undefined statistic, and the lack of a prose numerical uncertainty term. Added evidence is attached to the observed quantity and record. The 9.58 log CFU/mL result, source-attributed 52-h timing, sampling caveat and model parameters are unchanged.

## Scope And Provenance

Bounded independent re-review of issue 17: every canonical change, the corrected bench-maximum sampling context and measurement-basis gap, added Figure 2 evidence, and appended native EDIT history.

Selection: Exact corrected canonical target at held Git base 6bc6b28dbe19d718ef2a9766664b9b8e4447ce4f after the 2026-12-13T09:14:20Z native EDIT.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 6bc6b28dbe19d718ef2a9766664b9b8e4447ce4f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context | data/scale_transfers/lactobacillus-plantarum-atcc8014-bbp-scale-context.yaml | maintained | Lactobacillus plantarum ATCC 8014 BBP cultivation and fitted growth across scales |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary-source and correction comparison | passed | True | ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context | Compared every canonical change with the directly inspected Figure 2 PNG and rechecked its primary caption/prose. Both corrected fields and the added narrow evidence preserve all three uncertainty facts without a derived numerical interval. The reported quantities, source timing, modeled parameters and comparisons are unchanged. |
| Current native structural and history validation | passed | True | ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context | Fresh native validation after the ATCC 8014 correction passed for nine records; the reviewer observed exit 0. |
| Final corrected-batch integration gates | skipped | False | ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context | Root will run full and governed integration gates after all batch corrections. This scoped review does not represent those pending checks as passed. |

## Scientific And Domain Assessments

### Graphical versus numerical uncertainty reporting

evidence: supported. Targets: ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context.

The corrected fields now accurately distinguish visible graphical error bars from their undefined statistic and absent prose numerical uncertainty. Figure 2 evidence is placed at the narrow quantity and record; no interval or SD/SE interpretation is introduced.

### Retained maximum and source-attributed time

quantity: supported. Targets: ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context.

The 9.58 log CFU/mL maximum and source-attributed 52-h statement remain supported. The existing timing caveat remains appropriate; the image check does not authorize changing or calculating either quantity.

### Current native record validity

schema: supported. Targets: ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context.

The corrected target passes native validation, retains its CREATE history and appends a correctly attributed EDIT sidecar.

## Findings

### ATCC8014-001: Distinguish visible error bars from absent numerical uncertainty

minor / resolved / confirmed; issue key: atcc8014-bench-maximum-error-bars.

The preceding review confirmed that two blanket absence statements omitted visible Figure 2 error bars. This re-review verifies the bounded correction: both fields now state that bars are visible, their statistic is undefined, and no numerical uncertainty accompanies the prose maximum. Added primary evidence supports those facts.

Disposition: Independently inspected the canonical diff and appended 2026-12-13T09:14:20Z EDIT against the exact publisher image and caption/prose. Both affected fields now preserve all three required facts; the 9.58 literal, log CFU/mL unit, 52-h source attribution and sampling caveat are unchanged. Fresh native validation passed for nine records.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| figure2 | https://mdpi-res.com/fermentation/fermentation-06-00045/article_deploy/html/images/fermentation-06-00045-g002.png; Figure 2, green BBP hydrolyzate series, including late-time markers | supports | Direct visual inspection shows vertical capped error bars at green BBP points, including late points near the stated maximum. The image itself does not identify the statistic; no magnitude or interval was digitized. Original retained outside Git at coordination-20261213/sources/fermentation-06-00045-g002.png. |
| figure2-caption-prose | https://www.mdpi.com/2311-5637/6/2/45; Section 3.1 paragraphs immediately preceding Figure 2; Figure 2 caption; Section 2.7 | supports | The prose reports 9.58 log CFU/mL and associates the BBP maximum with 52 h, without a numerical uncertainty term. The Figure 2 caption describes the BBP/MRS comparison but does not define the plotted error-bar statistic. Methods describe triplicate cultures and 12-h sampling; those facts do not define the bars or reconcile the stated 52-h time. |
| record-wording | data/scale_transfers/lactobacillus-plantarum-atcc8014-bbp-scale-context.yaml; measurements[measurement_id=bench-observed-maximum-viability].sampling_context; research_gaps[scope=measurement_basis,condition_id=bbp-bench-2-5l].reason | supports | The corrected sampling context and corresponding gap explicitly describe the visible vertical bars, undefined statistic and absent prose numerical uncertainty. Narrow Figure 2 evidence is added to the observed quantity and record. Full diff inspection confirms no value, unit, time attribution, model-parameter or comparison changes. |
| native-log | .temp/oa-20261213/review-atcc8014-uncertainty-resolved-native.log | supports | Reviewer-run native validation exited 0 and reported Validated 9 scale-transfer records. |
| issue17 | https://github.com/CultureBotAI/ScaleupMech/issues/17; Issue title and body inspected through gh issue view 17 --json title,body,url,state | supports | The open issue requests qualification of these two fields, preservation of the reported value and time, and no plot-derived numerical interval. |
| edit-history | history/records/lactobacillus-plantarum-atcc8014-bbp-scale-context/2026-12-13T091420Z-codex-researcher-69c175.yaml; Complete EDIT sidecar and canonical curation_history | supports | The appended native EDIT at 2026-12-13T09:14:20Z names the correct target and AI curator codex-researcher, GPT-Rosalind, Codex. CREATE remains intact. Both sidecar hashes are captured in source.inputs. |

## Limits And Additional Notes

- This is a bounded scientific re-review of the issue 17 correction, not a new complete audit of all record claims or the corpus.
- The plotted statistic and numerical uncertainty magnitudes remain undefined. No plot value was digitized and triplicate culture does not establish SD, SE or confidence intervals.
- The source-attributed 52-h maximum still is not reconciled with the Methods’ 12-h sampling interval; the existing explicit caveat remains.
- The earlier clean review and initial open-finding review are preserved. This successor resolves the exact ATCC8014-001 occurrence without rewriting either report.
- The figure was retained outside Git and independently hashed. Root owns source registration/publication; no shared-library publication success is claimed.
- Full native, vendored and hosted integration gates for the corrected batch remain root-owned and are not certified by this scoped review.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T091524Z-atcc8014-error-bars-resolved
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent re-review resolving ATCC 8014 graphical uncertainty wording
started_at: '2026-12-13T09:14:33Z'
finished_at: '2026-12-13T09:15:24Z'
reviewer:
  identity: Codex discover_yeast_fungal review agent (/root/discover_yeast_fungal)
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This reviewer did not author or edit the ATCC 8014 record or
    its correction. It independently verified the publisher Figure 2 and source caption/prose,
    saved the preceding open finding, then read the complete canonical diff and both
    native history sidecars. Its earlier clean review and open-finding review remain
    immutable.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The minor finding is resolved. Both corrected fields now preserve visible
  Figure 2 vertical error bars, the undefined statistic, and the lack of a prose numerical
  uncertainty term. Added evidence is attached to the observed quantity and record.
  The 9.58 log CFU/mL result, source-attributed 52-h timing, sampling caveat and model
  parameters are unchanged.
source:
  git_revision: 6bc6b28dbe19d718ef2a9766664b9b8e4447ce4f
  state: working_tree
  inputs:
  - path: data/scale_transfers/lactobacillus-plantarum-atcc8014-bbp-scale-context.yaml
    sha256: d694b68dc14a3878f1261af49c0ef3a9de436c568821902181c92b50231a5252
    role: target
  - path: history/records/lactobacillus-plantarum-atcc8014-bbp-scale-context/2026-12-13T090128Z-codex-discover-bacterial-ea128d.yaml
    sha256: 81af5c75ef9080821e942b2a8675efef57f853941c48cfe922c1ed748214fcf9
    role: context
  - path: history/records/lactobacillus-plantarum-atcc8014-bbp-scale-context/2026-12-13T091420Z-codex-researcher-69c175.yaml
    sha256: 9e7385ef13e6fc3d19c1968c9aca1d28a1a01b5cbef14abe694d2781234a5386
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: 'Bounded independent re-review of issue 17: every canonical change,
    the corrected bench-maximum sampling context and measurement-basis gap, added
    Figure 2 evidence, and appended native EDIT history.'
  selection: Exact corrected canonical target at held Git base 6bc6b28dbe19d718ef2a9766664b9b8e4447ce4f
    after the 2026-12-13T09:14:20Z native EDIT.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  exclusions:
  - target: Other scientific fields in this record
    reason: Their bytes match the earlier full review; this successor newly assesses
      the uncertainty wording and retained endpoint/time context only.
  - target: Other records and numerical figure digitization
    reason: Outside this single-record correction. No plotted error magnitude or statistic
      is inferred.
targets:
- target_id: ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  path: data/scale_transfers/lactobacillus-plantarum-atcc8014-bbp-scale-context.yaml
  label: Lactobacillus plantarum ATCC 8014 BBP cultivation and fitted growth across
    scales
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/lactobacillus-plantarum-atcc8014-bbp-scale-context.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-image-and-text
  name: Independent primary-source and correction comparison
  status: passed
  required: true
  summary: Compared every canonical change with the directly inspected Figure 2 PNG
    and rechecked its primary caption/prose. Both corrected fields and the added narrow
    evidence preserve all three uncertainty facts without a derived numerical interval.
    The reported quantities, source timing, modeled parameters and comparisons are
    unchanged.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - figure2
  - figure2-caption-prose
  - record-wording
  - edit-history
- check_id: native-validation
  name: Current native structural and history validation
  status: passed
  required: true
  command: .venv/bin/scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: Fresh native validation after the ATCC 8014 correction passed for nine
    records; the reviewer observed exit 0.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - native-log
- check_id: full-integration
  name: Final corrected-batch integration gates
  status: skipped
  required: false
  summary: Root will run full and governed integration gates after all batch corrections.
    This scoped review does not represent those pending checks as passed.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
evidence:
- evidence_id: figure2
  kind: primary_source
  reference: https://mdpi-res.com/fermentation/fermentation-06-00045/article_deploy/html/images/fermentation-06-00045-g002.png
  locator: Figure 2, green BBP hydrolyzate series, including late-time markers
  accessed_at: '2026-12-13T09:15:24Z'
  support: supports
  summary: Direct visual inspection shows vertical capped error bars at green BBP
    points, including late points near the stated maximum. The image itself does not
    identify the statistic; no magnitude or interval was digitized. Original retained
    outside Git at coordination-20261213/sources/fermentation-06-00045-g002.png.
  snapshot_sha256: fd5f36b889006a14c15a4b89300219e0498e5f3948796560c788acf6e1377747
- evidence_id: figure2-caption-prose
  kind: primary_source
  reference: https://www.mdpi.com/2311-5637/6/2/45
  locator: Section 3.1 paragraphs immediately preceding Figure 2; Figure 2 caption;
    Section 2.7
  accessed_at: '2026-12-13T09:15:24Z'
  support: supports
  summary: The prose reports 9.58 log CFU/mL and associates the BBP maximum with 52
    h, without a numerical uncertainty term. The Figure 2 caption describes the BBP/MRS
    comparison but does not define the plotted error-bar statistic. Methods describe
    triplicate cultures and 12-h sampling; those facts do not define the bars or reconcile
    the stated 52-h time.
- evidence_id: record-wording
  kind: record_content
  reference: data/scale_transfers/lactobacillus-plantarum-atcc8014-bbp-scale-context.yaml
  locator: measurements[measurement_id=bench-observed-maximum-viability].sampling_context;
    research_gaps[scope=measurement_basis,condition_id=bbp-bench-2-5l].reason
  accessed_at: '2026-12-13T09:15:24Z'
  support: supports
  summary: The corrected sampling context and corresponding gap explicitly describe
    the visible vertical bars, undefined statistic and absent prose numerical uncertainty.
    Narrow Figure 2 evidence is added to the observed quantity and record. Full diff
    inspection confirms no value, unit, time attribution, model-parameter or comparison
    changes.
  snapshot_sha256: d694b68dc14a3878f1261af49c0ef3a9de436c568821902181c92b50231a5252
- evidence_id: native-log
  kind: validation
  reference: .temp/oa-20261213/review-atcc8014-uncertainty-resolved-native.log
  accessed_at: '2026-12-13T09:15:24Z'
  support: supports
  summary: Reviewer-run native validation exited 0 and reported Validated 9 scale-transfer
    records.
- evidence_id: issue17
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/17
  locator: Issue title and body inspected through gh issue view 17 --json title,body,url,state
  accessed_at: '2026-12-13T09:15:24Z'
  support: supports
  summary: The open issue requests qualification of these two fields, preservation
    of the reported value and time, and no plot-derived numerical interval.
- evidence_id: edit-history
  kind: record_content
  reference: history/records/lactobacillus-plantarum-atcc8014-bbp-scale-context/2026-12-13T091420Z-codex-researcher-69c175.yaml
  locator: Complete EDIT sidecar and canonical curation_history
  accessed_at: '2026-12-13T09:15:24Z'
  support: supports
  summary: The appended native EDIT at 2026-12-13T09:14:20Z names the correct target
    and AI curator codex-researcher, GPT-Rosalind, Codex. CREATE remains intact. Both
    sidecar hashes are captured in source.inputs.
assessments:
- assessment_id: uncertainty
  area: evidence
  topic: Graphical versus numerical uncertainty reporting
  outcome: supported
  summary: The corrected fields now accurately distinguish visible graphical error
    bars from their undefined statistic and absent prose numerical uncertainty. Figure
    2 evidence is placed at the narrow quantity and record; no interval or SD/SE interpretation
    is introduced.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - figure2
  - figure2-caption-prose
  - record-wording
- assessment_id: endpoint-and-time
  area: quantity
  topic: Retained maximum and source-attributed time
  outcome: supported
  summary: The 9.58 log CFU/mL maximum and source-attributed 52-h statement remain
    supported. The existing timing caveat remains appropriate; the image check does
    not authorize changing or calculating either quantity.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - figure2-caption-prose
- assessment_id: structural
  area: schema
  topic: Current native record validity
  outcome: supported
  summary: The corrected target passes native validation, retains its CREATE history
    and appends a correctly attributed EDIT sidecar.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - native-log
  - edit-history
findings:
- finding_id: ATCC8014-001
  issue_key: atcc8014-bench-maximum-error-bars
  category: evidence
  severity: minor
  status: resolved
  certainty: confirmed
  title: Distinguish visible error bars from absent numerical uncertainty
  description: 'The preceding review confirmed that two blanket absence statements
    omitted visible Figure 2 error bars. This re-review verifies the bounded correction:
    both fields now state that bars are visible, their statistic is undefined, and
    no numerical uncertainty accompanies the prose maximum. Added primary evidence
    supports those facts.'
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  field_paths:
  - measurements[measurement_id=bench-observed-maximum-viability].sampling_context
  - research_gaps[scope=measurement_basis,condition_id=bbp-bench-2-5l].reason
  evidence_ids:
  - figure2
  - figure2-caption-prose
  - record-wording
  - edit-history
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/lactobacillus-plantarum-atcc8014-bbp-scale-context.yaml
    role: Native scientific record maintained through just new-history
  native_severity: minor
  normalization_reason: This is a bounded qualifier/evidence omission. The reported
    concentration, unit, source time attribution, modeled-versus-observed separation
    and record identity remain supported.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/17
  disposition_reason: Independently inspected the canonical diff and appended 2026-12-13T09:14:20Z
    EDIT against the exact publisher image and caption/prose. Both affected fields
    now preserve all three required facts; the 9.58 literal, log CFU/mL unit, 52-h
    source attribution and sampling caveat are unchanged. Fresh native validation
    passed for nine records.
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T091339Z-atcc8014-error-bars-initial
    finding_id: ATCC8014-001
actions: []
limitations:
- This is a bounded scientific re-review of the issue 17 correction, not a new complete
  audit of all record claims or the corpus.
- The plotted statistic and numerical uncertainty magnitudes remain undefined. No
  plot value was digitized and triplicate culture does not establish SD, SE or confidence
  intervals.
- The source-attributed 52-h maximum still is not reconciled with the Methods’ 12-h
  sampling interval; the existing explicit caveat remains.
- The earlier clean review and initial open-finding review are preserved. This successor
  resolves the exact ATCC8014-001 occurrence without rewriting either report.
- The figure was retained outside Git and independently hashed. Root owns source registration/publication;
  no shared-library publication success is claimed.
- Full native, vendored and hosted integration gates for the corrected batch remain
  root-owned and are not certified by this scoped review.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T091339Z-atcc8014-error-bars-initial
  relationship: Exact preceding open ATCC8014-001 occurrence resolved by the present
    independently inspected native correction.
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T090543Z-atcc8014-independent
  relationship: Earlier full source review retained unchanged; this successor identifies
    a bounded graphical-uncertainty omission overlooked by that pass.
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T090932Z-lead-atcc8014-growth
  relationship: Lead report identified the same issue; the present finding independently
    verifies the primary figure and text.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/17
- https://www.mdpi.com/2311-5637/6/2/45
- https://mdpi-res.com/fermentation/fermentation-06-00045/article_deploy/html/images/fermentation-06-00045-g002.png
tags:
- independent
- scientific-review
- successor
- resolved
- uncertainty
```
