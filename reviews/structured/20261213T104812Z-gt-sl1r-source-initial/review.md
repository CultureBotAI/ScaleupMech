# GT-SL1R: initial earlier-experiment attribution finding

- Review: 20261213T104812Z-gt-sl1r-source-initial
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T10:44:17.889203Z
- Finished UTC: 2026-12-13T10:48:12.175498Z
- Reviewer: Codex independent review agent (/root/review_yanglinensis) (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One confirmed minor finding: three evidence claims and limitation 6 reduce the reactor Results attribution to prior optimal conditions. The primary opening instead attributes performance of the production experiment to the earlier 2024 study; Methods credits an adapted method and Table 7 marks both selected outcomes as this study. The existing uncertainty about raw-run independence is appropriate but the conflict must be represented more precisely.

## Scope And Provenance

Bounded primary-source reassessment of the listed source wording/locator findings in the complete current record; CREATE history and unchanged earlier review context also inspected.

Selection: Exact canonical record selected from the lead four-findings report while HEAD and all twenty records are held.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 14a3e1153372d9a05621ec2906f03c207fc4db06.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer | data/scale_transfers/starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer.yaml | maintained | Starmerella riodocensis GT-SL1R crude sophorolipid scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Fresh primary evidence and complete occurrence inspection | passed | True | ScaleupMech:starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer | Primary passages/cells and exact canonical occurrences were directly inspected; the confirmed mismatches are recorded as open findings. |
| Fresh native schema, references and history validation | passed | True | ScaleupMech:starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer | Actual reviewer execution exited 0 and validated twenty current records. This is deterministic support only. |
| Integration after source correction | not_applicable | False | ScaleupMech:starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer | Initial open finding before any native correction. Existing full20/vendored gates passed before this reassessment; root will execute fresh gates after native edits. No corrected-state gate is claimed. |

## Scientific And Domain Assessments

### Exact primary support and canonical evidence precision

evidence: concern. Targets: ScaleupMech:starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer.

One confirmed minor finding: three evidence claims and limitation 6 reduce the reactor Results attribution to prior optimal conditions. The primary opening instead attributes performance of the production experiment to the earlier 2024 study; Methods credits an adapted method and Table 7 marks both selected outcomes as this study. The existing uncertainty about raw-run independence is appropriate but the conflict must be represented more precisely.

### Current target, immutable prior observation and structural validation

provenance: supported. Targets: ScaleupMech:starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer.

Exact current canonical and actual CREATE are bound by inspect. Native validation passes. The prior clean report remains unchanged and is not a finding predecessor or an independently certified metadata target.

## Findings

### GTSL1R-001: Preserve the prior-experiment attribution alongside method and table attribution

minor / open / confirmed; issue key: gt-sl1r-prior-experiment-attribution.

Three evidence claims and limitations[5] say only the optimal production conditions are credited to 2024. Results instead attributes performance of the experiment to the prior study. Methods credits an adapted procedure, while Table 7 labels both selected results as this study. Preserve the exact scope of this discrepancy and the unresolved possibility of overlapping raw runs; do not claim new experimental independence or silently choose one attribution.

## Recommended Actions And Acceptance Checks

### correct-gtsl1r-001

Native EDIT of the three repeated provenance evidence claims and limitations[5], explicitly distinguishing prior experiment performance, adapted method and this-study table rows while retaining unresolved run overlap.

- Each of the three evidence claims and limitation 6 states that Results attributes performance of the reactor experiment, not merely conditions, to the prior 2024 study.
- Methods adaptation and Table 7 this-study row labels remain distinct and accurately attributed.
- Unresolved raw-run overlap/non-independence remains explicit; no new provenance resolution or numerical change is introduced.
- Append native EDIT history without rewriting CREATE or earlier review bundles.
- Run fresh native validation and corrected-corpus integration gates.
- Save a successor preserving this exact repository/review/finding as previous_occurrences and linking the assigned issue.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| prior-experiment | https://academic.oup.com/femsyr/article/doi/10.1093/femsyr/foag007/8465374; Results, Comparison of sophorolipid production from S. riodocensis GT-SL1R and S. bombicola BCC5426 in a 5 L fermenter, opening paragraph | refutes | The opening attributes performance of optimal production in the 5-l fermenter to the authors previous 2024 study, then lists the conditions and presents the strain comparison. It does not merely credit discovery of optimum conditions. The four current canonical strings narrow that attribution. |
| method-attribution | https://academic.oup.com/femsyr/article/doi/10.1093/femsyr/foag007/8465374; Materials and methods, Upscaling of sophorolipid production in a 5 l fermenter, first paragraph | supports | Methods credits a procedure modified from the previous study and then describes the selected scale-up. This is method attribution, not independent proof that every present reactor run is new or nonoverlapping. |
| table-attribution | https://academic.oup.com/femsyr/article/doi/10.1093/femsyr/foag007/8465374; Table 7, first two GT-SL1R rows; Discussion same-strain scale-comparison paragraph | supports | Table 7 explicitly attributes both the flask 26.71 ± 2.01 and reactor 55.94 ± 1.17 outcome rows to this study, and Discussion compares the same strain under identical media. Preserve those table attributions alongside the Results/Methods wording without resolving which raw runs overlap. No quantity correction or new dataset-independence assertion follows. |
| canonical | data/scale_transfers/starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer.yaml; Entire record and all enumerated finding field paths; actual CREATE sidecar in source.inputs | supports | The entire canonical record was read with all repeated evidence mapped, and the actual CREATE sidecar was inspected. Exact source.input hashes remain unchanged from inspect. Occurrence enumeration covers the complete target JSON tree, including all repeated strings, rather than an ignored-aware filesystem search. |
| old-review | reviews/structured/20261213T103800Z-gt-sl1r-independent/review.yaml; Identity, verdict, findings and relevant assessment metadata only | context_only | The earlier clean canonical review remains immutable. It contained no finding for the present issue key, so it is related context rather than a previous_occurrences predecessor. This report records a newly confirmed canonical finding and does not independently certify the older review artifact. |
| native-log | .temp/oa-20261213/four-findings-initial-native.log; Fresh direct native validator invocation and observed exit | supports | This reviewer executed the documented native validator and observed exit 0 with twenty scale-transfer records. Structural validity does not negate the source wording or locator defects. |

## Limits And Additional Notes

- Scientific scope is the listed source discrepancies, not a new full review of every quantity or experimental mechanism. No new ratio, uncertainty, time correction or source-conflict resolution is calculated.
- Primary HTML/workbook evidence was read through anonymous public access in memory. No source file, library ingestion or Drive-publication claim is made. An unavailable BeautifulSoup import was replaced with successful lxml parsing; direct HTML paragraph elements supplied paragraph boundaries.
- Native validation covers twenty records, while this scientific assessment concerns one. Corrected-corpus full/vendored checks are pending the separately authorized native edits.
- Original reviews and CREATE histories are immutable. These are first canonical finding occurrences; no previous_occurrences is fabricated from a clean review.
- No canonical scientific record/history, Git/GitHub or source-library mutation was performed by this reviewer.
- The GT-SL1R web-reading tool did not expose a wall-clock access timestamp. Evidence accessed_at records the observation documentation time at the end of this review; exact transport time within the stated review interval is unverified.
- Root supplied the tracking issue URL after creating it; this review does not claim an independent inspection of the issue body or any GitHub mutation.
- The first private-content validation rejected YAML aliases produced by serialization; the private document was reserialized without aliases before canonical save. No saved report was rewritten.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T104812Z-gt-sl1r-source-initial
kind: record
repository: CultureBotAI/ScaleupMech
title: 'GT-SL1R: initial earlier-experiment attribution finding'
started_at: '2026-12-13T10:44:17.889203Z'
finished_at: '2026-12-13T10:48:12.175498Z'
reviewer:
  identity: Codex independent review agent (/root/review_yanglinensis)
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This reviewer did not author or edit the scientific record or
    its CREATE history. It freshly inspected the primary source passages and all current
    canonical occurrences after the lead reported the discrepancy. The earlier full
    canonical reviewer was discover_bacterial and the scientific draft author was
    discover_yeast_fungal; their reports are context only.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: 'One confirmed minor finding: three evidence claims and limitation 6 reduce
  the reactor Results attribution to prior optimal conditions. The primary opening
  instead attributes performance of the production experiment to the earlier 2024
  study; Methods credits an adapted method and Table 7 marks both selected outcomes
  as this study. The existing uncertainty about raw-run independence is appropriate
  but the conflict must be represented more precisely.'
source:
  git_revision: 14a3e1153372d9a05621ec2906f03c207fc4db06
  state: working_tree
  inputs:
  - path: data/scale_transfers/starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer.yaml
    sha256: 01cff2a7d6c5492843888b05e084113b52e3863dcaef0981b30b69e19d6d6b77
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer/2026-12-13T103207Z-codex-discover-yeast-fungal-6853f8.yaml
    sha256: 39b3e2d4f1badcc0ec503288185f1c39208dffa792914f58aeda6288a3980784
    role: context
  - path: reviews/structured/20261213T103800Z-gt-sl1r-independent/review.yaml
    sha256: ec826d18adc3bc5705df6c05239e12f2907f5ba092e7b6b0c2e353065c76c059
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Bounded primary-source reassessment of the listed source wording/locator
    findings in the complete current record; CREATE history and unchanged earlier
    review context also inspected.
  selection: Exact canonical record selected from the lead four-findings report while
    HEAD and all twenty records are held.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer
  exclusions:
  - target: Other scientific claims and other nineteen records
    reason: The entire selected record was read, but this report freshly assesses
      only the reported evidence defects; it does not assert a new complete scientific
      review of every retained outcome.
  - target: Original clean canonical review as an independently certified artifact
    reason: Historical review is context only; no old bundle is edited or treated
      as a predecessor finding. Any reviewer-authored artifact clarification receives
      separate independent review.
targets:
- target_id: ScaleupMech:starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer
  path: data/scale_transfers/starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer.yaml
  label: Starmerella riodocensis GT-SL1R crude sophorolipid scale transfer
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-source
  name: Fresh primary evidence and complete occurrence inspection
  status: passed
  required: true
  summary: Primary passages/cells and exact canonical occurrences were directly inspected;
    the confirmed mismatches are recorded as open findings.
  target_ids:
  - ScaleupMech:starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer
  evidence_ids:
  - prior-experiment
  - method-attribution
  - table-attribution
  - canonical
- check_id: native
  name: Fresh native schema, references and history validation
  status: passed
  required: true
  command: UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: Actual reviewer execution exited 0 and validated twenty current records.
    This is deterministic support only.
  target_ids:
  - ScaleupMech:starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer
  evidence_ids:
  - native-log
- check_id: corrected-integration
  name: Integration after source correction
  status: not_applicable
  required: false
  summary: Initial open finding before any native correction. Existing full20/vendored
    gates passed before this reassessment; root will execute fresh gates after native
    edits. No corrected-state gate is claimed.
  target_ids:
  - ScaleupMech:starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer
evidence:
- evidence_id: prior-experiment
  kind: primary_source
  reference: https://academic.oup.com/femsyr/article/doi/10.1093/femsyr/foag007/8465374
  locator: Results, Comparison of sophorolipid production from S. riodocensis GT-SL1R
    and S. bombicola BCC5426 in a 5 L fermenter, opening paragraph
  accessed_at: '2026-12-13T10:48:12.175498Z'
  support: refutes
  summary: The opening attributes performance of optimal production in the 5-l fermenter
    to the authors previous 2024 study, then lists the conditions and presents the
    strain comparison. It does not merely credit discovery of optimum conditions.
    The four current canonical strings narrow that attribution.
- evidence_id: method-attribution
  kind: primary_source
  reference: https://academic.oup.com/femsyr/article/doi/10.1093/femsyr/foag007/8465374
  locator: Materials and methods, Upscaling of sophorolipid production in a 5 l fermenter,
    first paragraph
  accessed_at: '2026-12-13T10:48:12.175498Z'
  support: supports
  summary: Methods credits a procedure modified from the previous study and then describes
    the selected scale-up. This is method attribution, not independent proof that
    every present reactor run is new or nonoverlapping.
- evidence_id: table-attribution
  kind: primary_source
  reference: https://academic.oup.com/femsyr/article/doi/10.1093/femsyr/foag007/8465374
  locator: Table 7, first two GT-SL1R rows; Discussion same-strain scale-comparison
    paragraph
  accessed_at: '2026-12-13T10:48:12.175498Z'
  support: supports
  summary: Table 7 explicitly attributes both the flask 26.71 ± 2.01 and reactor 55.94
    ± 1.17 outcome rows to this study, and Discussion compares the same strain under
    identical media. Preserve those table attributions alongside the Results/Methods
    wording without resolving which raw runs overlap. No quantity correction or new
    dataset-independence assertion follows.
- evidence_id: canonical
  kind: record_content
  reference: data/scale_transfers/starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer.yaml
  locator: Entire record and all enumerated finding field paths; actual CREATE sidecar
    in source.inputs
  accessed_at: '2026-12-13T10:48:12.175498Z'
  support: supports
  summary: The entire canonical record was read with all repeated evidence mapped,
    and the actual CREATE sidecar was inspected. Exact source.input hashes remain
    unchanged from inspect. Occurrence enumeration covers the complete target JSON
    tree, including all repeated strings, rather than an ignored-aware filesystem
    search.
- evidence_id: old-review
  kind: prior_review
  reference: reviews/structured/20261213T103800Z-gt-sl1r-independent/review.yaml
  locator: Identity, verdict, findings and relevant assessment metadata only
  accessed_at: '2026-12-13T10:48:12.175498Z'
  support: context_only
  summary: The earlier clean canonical review remains immutable. It contained no finding
    for the present issue key, so it is related context rather than a previous_occurrences
    predecessor. This report records a newly confirmed canonical finding and does
    not independently certify the older review artifact.
- evidence_id: native-log
  kind: validation
  reference: .temp/oa-20261213/four-findings-initial-native.log
  locator: Fresh direct native validator invocation and observed exit
  accessed_at: '2026-12-13T10:48:12.175498Z'
  support: supports
  summary: This reviewer executed the documented native validator and observed exit
    0 with twenty scale-transfer records. Structural validity does not negate the
    source wording or locator defects.
assessments:
- assessment_id: source-discrepancy
  area: evidence
  topic: Exact primary support and canonical evidence precision
  outcome: concern
  summary: 'One confirmed minor finding: three evidence claims and limitation 6 reduce
    the reactor Results attribution to prior optimal conditions. The primary opening
    instead attributes performance of the production experiment to the earlier 2024
    study; Methods credits an adapted method and Table 7 marks both selected outcomes
    as this study. The existing uncertainty about raw-run independence is appropriate
    but the conflict must be represented more precisely.'
  target_ids:
  - ScaleupMech:starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer
  evidence_ids:
  - prior-experiment
  - method-attribution
  - table-attribution
  - canonical
- assessment_id: scope-and-history
  area: provenance
  topic: Current target, immutable prior observation and structural validation
  outcome: supported
  summary: Exact current canonical and actual CREATE are bound by inspect. Native
    validation passes. The prior clean report remains unchanged and is not a finding
    predecessor or an independently certified metadata target.
  target_ids:
  - ScaleupMech:starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer
  evidence_ids:
  - canonical
  - old-review
  - native-log
findings:
- finding_id: GTSL1R-001
  issue_key: gt-sl1r-prior-experiment-attribution
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Preserve the prior-experiment attribution alongside method and table attribution
  description: Three evidence claims and limitations[5] say only the optimal production
    conditions are credited to 2024. Results instead attributes performance of the
    experiment to the prior study. Methods credits an adapted procedure, while Table
    7 labels both selected results as this study. Preserve the exact scope of this
    discrepancy and the unresolved possibility of overlapping raw runs; do not claim
    new experimental independence or silently choose one attribution.
  target_ids:
  - ScaleupMech:starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer
  field_paths:
  - conditions[1].evidence[4].claim
  - comparisons[0].evidence[4].claim
  - evidence[8].claim
  - limitations[5]
  evidence_ids:
  - prior-experiment
  - method-attribution
  - table-attribution
  - canonical
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  native_severity: minor
  normalization_reason: Bounded evidence wording/provenance precision gap. Existing
    numerical outcomes and source limitations prevent an unsupported new quantity
    or identity claim; correction does not require changing retained quantitative
    cores.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/25
actions:
- action_id: correct-gtsl1r-001
  description: Native EDIT of the three repeated provenance evidence claims and limitations[5],
    explicitly distinguishing prior experiment performance, adapted method and this-study
    table rows while retaining unresolved run overlap.
  finding_ids:
  - GTSL1R-001
  target_ids:
  - ScaleupMech:starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/starmerella-riodocensis-gt-sl1r-sophorolipid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  acceptance_checks:
  - Each of the three evidence claims and limitation 6 states that Results attributes
    performance of the reactor experiment, not merely conditions, to the prior 2024
    study.
  - Methods adaptation and Table 7 this-study row labels remain distinct and accurately
    attributed.
  - Unresolved raw-run overlap/non-independence remains explicit; no new provenance
    resolution or numerical change is introduced.
  - Append native EDIT history without rewriting CREATE or earlier review bundles.
  - Run fresh native validation and corrected-corpus integration gates.
  - Save a successor preserving this exact repository/review/finding as previous_occurrences
    and linking the assigned issue.
limitations:
- Scientific scope is the listed source discrepancies, not a new full review of every
  quantity or experimental mechanism. No new ratio, uncertainty, time correction or
  source-conflict resolution is calculated.
- Primary HTML/workbook evidence was read through anonymous public access in memory.
  No source file, library ingestion or Drive-publication claim is made. An unavailable
  BeautifulSoup import was replaced with successful lxml parsing; direct HTML paragraph
  elements supplied paragraph boundaries.
- Native validation covers twenty records, while this scientific assessment concerns
  one. Corrected-corpus full/vendored checks are pending the separately authorized
  native edits.
- Original reviews and CREATE histories are immutable. These are first canonical finding
  occurrences; no previous_occurrences is fabricated from a clean review.
- No canonical scientific record/history, Git/GitHub or source-library mutation was
  performed by this reviewer.
- The GT-SL1R web-reading tool did not expose a wall-clock access timestamp. Evidence
  accessed_at records the observation documentation time at the end of this review;
  exact transport time within the stated review interval is unverified.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T103800Z-gt-sl1r-independent
  relationship: Earlier clean canonical review retained unchanged as context; this
    report introduces the first canonical finding occurrence for each listed issue
    key, not a successor to an earlier finding.
links:
- https://academic.oup.com/femsyr/article/doi/10.1093/femsyr/foag007/8465374
- https://github.com/CultureBotAI/ScaleupMech/issues/25
tags:
- independent
- scientific-review
- initial-finding
- source-precision
notes:
- Root supplied the tracking issue URL after creating it; this review does not claim
  an independent inspection of the issue body or any GitHub mutation.
- The first private-content validation rejected YAML aliases produced by serialization;
  the private document was reserialized without aliases before canonical save. No
  saved report was rewritten.
```
