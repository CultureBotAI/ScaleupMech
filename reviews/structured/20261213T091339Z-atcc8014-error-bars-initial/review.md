# ATCC 8014 successor review: graphical uncertainty qualifier

- Review: 20261213T091339Z-atcc8014-error-bars-initial
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T09:11:42Z
- Finished UTC: 2026-12-13T09:13:39Z
- Reviewer: Codex discover_yeast_fungal review agent (/root/discover_yeast_fungal) (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One confirmed minor finding: two blanket no-uncertainty statements omit the visible Figure 2 error bars. The source still supplies no numerical uncertainty beside 9.58 and does not define the plotted statistic. A bounded wording correction is required; no digitization or numerical interval is justified.

## Scope And Provenance

Bounded successor assessment of the observed bench maximum, its sampling context and uncertainty gap, with the entire canonical record read previously and current unchanged bytes verified.

Selection: Exact ATCC 8014 record at the held nine-record Git head, selected following issue 17 and a direct Figure 2 inspection.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 6bc6b28dbe19d718ef2a9766664b9b8e4447ce4f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context | data/scale_transfers/lactobacillus-plantarum-atcc8014-bbp-scale-context.yaml | maintained | Lactobacillus plantarum ATCC 8014 BBP cultivation and fitted growth across scales |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent Figure 2 and source-text inspection | passed | True | ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context | Viewed the exact publisher PNG using view_image, verified its SHA256 and read the Figure 2 caption plus adjacent Section 3.1 prose. Directly confirmed vertical bars on the green BBP late points, undefined bar statistic and absent numerical uncertainty beside the prose maximum. |
| Current native structural and history validation | passed | True | ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context | Fresh native validation passed for nine records. Structural success does not negate the source-grounded wording finding. |
| Final corrected-batch integration gates | not_applicable | False | ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context | This is a review-only initial finding before correction; root owns the subsequent full and governed checks after native edits. |

## Scientific And Domain Assessments

### Graphical versus numerical uncertainty reporting

evidence: concern. Targets: ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context.

The current absence wording is too broad because Figure 2 contains visible error bars. It must distinguish their presence from the undefined statistic and the lack of a numerical uncertainty term in the prose.

### Retained maximum and source-attributed time

quantity: supported. Targets: ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context.

The 9.58 log CFU/mL maximum and source-attributed 52-h statement remain supported. The existing timing caveat remains appropriate; the image check does not authorize changing or calculating either quantity.

### Current native record validity

schema: supported. Targets: ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context.

The target remains structurally valid with native history intact; the required correction concerns scientific evidence wording.

## Findings

### ATCC8014-001: Distinguish visible error bars from absent numerical uncertainty

minor / open / confirmed; issue key: atcc8014-bench-maximum-error-bars.

The canonical sampling context says no uncertainty is supplied for 9.58, and its measurement-basis gap says none is reported for the maximum. Figure 2 visibly shows vertical error bars on the green BBP series, including its late points. The caption does not define the statistic and the Results prose supplies no numerical uncertainty alongside the reported maximum. The blanket absence wording omits the graphical uncertainty representation.

## Recommended Actions And Acceptance Checks

### qualify-uncertainty

Through native EDIT history, revise the observed bench sampling context and corresponding measurement-basis gap to state that Figure 2 shows vertical error bars, the source does not define their statistic, and no numerical uncertainty accompanies the reported prose maximum. Preserve 9.58 log CFU/mL, the authors’ 52-h attribution and its sampling caveat.

- No numerical interval, SD/SE assignment or plot digitization is introduced.
- Both affected fields distinguish visible bars from undefined statistic and absent prose numerical uncertainty.
- Native validation and independent source re-review pass; the successor disposition cites this exact finding and issue 17.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| figure2 | https://mdpi-res.com/fermentation/fermentation-06-00045/article_deploy/html/images/fermentation-06-00045-g002.png; Figure 2, green BBP hydrolyzate series, including late-time markers | refutes | Direct visual inspection shows vertical capped error bars at green BBP points, including late points near the stated maximum. The image itself does not identify the statistic; no magnitude or interval was digitized. Original retained outside Git at coordination-20261213/sources/fermentation-06-00045-g002.png. |
| figure2-caption-prose | https://www.mdpi.com/2311-5637/6/2/45; Section 3.1 paragraphs immediately preceding Figure 2; Figure 2 caption; Section 2.7 | supports | The prose reports 9.58 log CFU/mL and associates the BBP maximum with 52 h, without a numerical uncertainty term. The Figure 2 caption describes the BBP/MRS comparison but does not define the plotted error-bar statistic. Methods describe triplicate cultures and 12-h sampling; those facts do not define the bars or reconcile the stated 52-h time. |
| record-wording | data/scale_transfers/lactobacillus-plantarum-atcc8014-bbp-scale-context.yaml; measurements[measurement_id=bench-observed-maximum-viability].sampling_context; research_gaps[scope=measurement_basis,condition_id=bbp-bench-2-5l].reason | supports | The sampling context states no uncertainty is supplied for the 9.58 value and the gap states none is reported for the maximum. The current record SHA256 equals the earlier reviewed bytes. |
| native-log | .temp/oa-20261213/review-atcc8014-uncertainty-initial-native.log | supports | Reviewer-run native validation exited 0 and reported Validated 9 scale-transfer records. |
| issue17 | https://github.com/CultureBotAI/ScaleupMech/issues/17; Issue title and body inspected through gh issue view 17 --json title,body,url,state | supports | The open issue requests qualification of these two fields, preservation of the reported value and time, and no plot-derived numerical interval. |

## Limits And Additional Notes

- This successor is a bounded scientific correction, not a new complete audit of all record claims or the whole corpus.
- The type and numerical size of the error bars remain undefined. Triplicate culture does not establish SD, SE or confidence interval.
- The earlier pass-with-limitations report is preserved; this new observation corrects its overlooked graphical uncertainty evidence.
- The figure file is retained outside Git and independently hashed. Shared-library registration/publication is pending root’s serialized workflow and is not claimed complete.
- No canonical record, Git state or external issue was modified by this reviewer.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T091339Z-atcc8014-error-bars-initial
kind: record
repository: CultureBotAI/ScaleupMech
title: 'ATCC 8014 successor review: graphical uncertainty qualifier'
started_at: '2026-12-13T09:11:42Z'
finished_at: '2026-12-13T09:13:39Z'
reviewer:
  identity: Codex discover_yeast_fungal review agent (/root/discover_yeast_fungal)
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This reviewer did not author or edit the ATCC 8014 scientific
    record. It authored the earlier independent review, which is preserved unchanged,
    and now independently inspects the publisher Figure 2 image in response to issue
    17. The finding is based on direct image inspection and the primary caption/prose,
    not solely the lead report.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: 'One confirmed minor finding: two blanket no-uncertainty statements omit
  the visible Figure 2 error bars. The source still supplies no numerical uncertainty
  beside 9.58 and does not define the plotted statistic. A bounded wording correction
  is required; no digitization or numerical interval is justified.'
source:
  git_revision: 6bc6b28dbe19d718ef2a9766664b9b8e4447ce4f
  state: working_tree
  inputs:
  - path: data/scale_transfers/lactobacillus-plantarum-atcc8014-bbp-scale-context.yaml
    sha256: 4241bb5f941b8c48e057dd42cb0a76c49f02ed9e56373ae12e52c041dcacebe1
    role: target
  - path: history/records/lactobacillus-plantarum-atcc8014-bbp-scale-context/2026-12-13T090128Z-codex-discover-bacterial-ea128d.yaml
    sha256: 81af5c75ef9080821e942b2a8675efef57f853941c48cfe922c1ed748214fcf9
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Bounded successor assessment of the observed bench maximum, its sampling
    context and uncertainty gap, with the entire canonical record read previously
    and current unchanged bytes verified.
  selection: Exact ATCC 8014 record at the held nine-record Git head, selected following
    issue 17 and a direct Figure 2 inspection.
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
  name: Independent Figure 2 and source-text inspection
  status: passed
  required: true
  summary: Viewed the exact publisher PNG using view_image, verified its SHA256 and
    read the Figure 2 caption plus adjacent Section 3.1 prose. Directly confirmed
    vertical bars on the green BBP late points, undefined bar statistic and absent
    numerical uncertainty beside the prose maximum.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - figure2
  - figure2-caption-prose
- check_id: native-validation
  name: Current native structural and history validation
  status: passed
  required: true
  command: .venv/bin/scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: Fresh native validation passed for nine records. Structural success does
    not negate the source-grounded wording finding.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - native-log
- check_id: full-integration
  name: Final corrected-batch integration gates
  status: not_applicable
  required: false
  summary: This is a review-only initial finding before correction; root owns the
    subsequent full and governed checks after native edits.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
evidence:
- evidence_id: figure2
  kind: primary_source
  reference: https://mdpi-res.com/fermentation/fermentation-06-00045/article_deploy/html/images/fermentation-06-00045-g002.png
  locator: Figure 2, green BBP hydrolyzate series, including late-time markers
  accessed_at: '2026-12-13T09:13:39Z'
  support: refutes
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
  accessed_at: '2026-12-13T09:13:39Z'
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
  accessed_at: '2026-12-13T09:13:39Z'
  support: supports
  summary: The sampling context states no uncertainty is supplied for the 9.58 value
    and the gap states none is reported for the maximum. The current record SHA256
    equals the earlier reviewed bytes.
  snapshot_sha256: 4241bb5f941b8c48e057dd42cb0a76c49f02ed9e56373ae12e52c041dcacebe1
- evidence_id: native-log
  kind: validation
  reference: .temp/oa-20261213/review-atcc8014-uncertainty-initial-native.log
  accessed_at: '2026-12-13T09:13:39Z'
  support: supports
  summary: Reviewer-run native validation exited 0 and reported Validated 9 scale-transfer
    records.
- evidence_id: issue17
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/17
  locator: Issue title and body inspected through gh issue view 17 --json title,body,url,state
  accessed_at: '2026-12-13T09:13:39Z'
  support: supports
  summary: The open issue requests qualification of these two fields, preservation
    of the reported value and time, and no plot-derived numerical interval.
assessments:
- assessment_id: uncertainty
  area: evidence
  topic: Graphical versus numerical uncertainty reporting
  outcome: concern
  summary: The current absence wording is too broad because Figure 2 contains visible
    error bars. It must distinguish their presence from the undefined statistic and
    the lack of a numerical uncertainty term in the prose.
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
  summary: The target remains structurally valid with native history intact; the required
    correction concerns scientific evidence wording.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - native-log
findings:
- finding_id: ATCC8014-001
  issue_key: atcc8014-bench-maximum-error-bars
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Distinguish visible error bars from absent numerical uncertainty
  description: The canonical sampling context says no uncertainty is supplied for
    9.58, and its measurement-basis gap says none is reported for the maximum. Figure
    2 visibly shows vertical error bars on the green BBP series, including its late
    points. The caption does not define the statistic and the Results prose supplies
    no numerical uncertainty alongside the reported maximum. The blanket absence wording
    omits the graphical uncertainty representation.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  field_paths:
  - measurements[measurement_id=bench-observed-maximum-viability].sampling_context
  - research_gaps[scope=measurement_basis,condition_id=bbp-bench-2-5l].reason
  evidence_ids:
  - figure2
  - figure2-caption-prose
  - record-wording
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
actions:
- action_id: qualify-uncertainty
  description: Through native EDIT history, revise the observed bench sampling context
    and corresponding measurement-basis gap to state that Figure 2 shows vertical
    error bars, the source does not define their statistic, and no numerical uncertainty
    accompanies the reported prose maximum. Preserve 9.58 log CFU/mL, the authors’
    52-h attribution and its sampling caveat.
  finding_ids:
  - ATCC8014-001
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/lactobacillus-plantarum-atcc8014-bbp-scale-context.yaml
    role: Native scientific record maintained through just new-history
  acceptance_checks:
  - No numerical interval, SD/SE assignment or plot digitization is introduced.
  - Both affected fields distinguish visible bars from undefined statistic and absent
    prose numerical uncertainty.
  - Native validation and independent source re-review pass; the successor disposition
    cites this exact finding and issue 17.
limitations:
- This successor is a bounded scientific correction, not a new complete audit of all
  record claims or the whole corpus.
- The type and numerical size of the error bars remain undefined. Triplicate culture
  does not establish SD, SE or confidence interval.
- The earlier pass-with-limitations report is preserved; this new observation corrects
  its overlooked graphical uncertainty evidence.
- The figure file is retained outside Git and independently hashed. Shared-library
  registration/publication is pending root’s serialized workflow and is not claimed
  complete.
- No canonical record, Git state or external issue was modified by this reviewer.
related_reviews:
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
- uncertainty
```
