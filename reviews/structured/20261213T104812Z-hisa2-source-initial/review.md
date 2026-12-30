# Hi-SA2: initial sampling-scope and primary-locator findings

- Review: 20261213T104812Z-hisa2-source-initial
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T10:44:17.889203Z
- Finished UTC: 2026-12-13T10:48:12.167180Z
- Reviewer: Codex independent review agent (/root/review_yanglinensis) (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Two confirmed minor findings: five repeated evidence claims state a six-hour schedule without distinguishing the Methods protocol from nonuniform Source Data time labels; nine heading locators and repeated worksheet labels do not use the primary headings or exact sheet names. The 48-hour endpoint and retained quantities remain supported. This bounded reassessment preserves the earlier clean review unchanged.

## Scope And Provenance

Bounded primary-source reassessment of the listed source wording/locator findings in the complete current record; CREATE history and unchanged earlier review context also inspected.

Selection: Exact canonical record selected from the lead four-findings report while HEAD and all twenty records are held.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 14a3e1153372d9a05621ec2906f03c207fc4db06.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer | data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml | maintained | Yarrowia lipolytica Hi-SA2 modified-CM1 succinic-acid scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Fresh primary evidence and complete occurrence inspection | passed | True | ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer | Primary passages/cells and exact canonical occurrences were directly inspected; the confirmed mismatches are recorded as open findings. |
| Fresh native schema, references and history validation | passed | True | ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer | Actual reviewer execution exited 0 and validated twenty current records. This is deterministic support only. |
| Integration after source correction | not_applicable | False | ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer | Initial open finding before any native correction. Existing full20/vendored gates passed before this reassessment; root will execute fresh gates after native edits. No corrected-state gate is claimed. |

## Scientific And Domain Assessments

### Exact primary support and canonical evidence precision

evidence: concern. Targets: ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.

Two confirmed minor findings: five repeated evidence claims state a six-hour schedule without distinguishing the Methods protocol from nonuniform Source Data time labels; nine heading locators and repeated worksheet labels do not use the primary headings or exact sheet names. The 48-hour endpoint and retained quantities remain supported. This bounded reassessment preserves the earlier clean review unchanged.

### Current target, immutable prior observation and structural validation

provenance: supported. Targets: ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.

Exact current canonical and actual CREATE are bound by inspect. Native validation passes. The prior clean report remains unchanged and is not a finding predecessor or an independently certified metadata target.

## Findings

### HISA2-001: Distinguish the six-hour protocol from the selected 5-L time labels

minor / open / confirmed; issue key: hisa2-protocol-observed-sampling-scope.

Five copies say fermentation measurements are made every 6 h. The nearby Source Data evidence preserves the final time and header conflict but omits the actual nonuniform and repeated time labels. Qualify the six-hour statement as the Methods protocol and state the observed workbook labels separately, preserving unexplained repeated labels and the supported 48 h endpoint.

### HISA2-002: Use the primary Methods headings and exact workbook sheet names

minor / open / confirmed; issue key: hisa2-primary-headings-worksheet-locators.

Five medium locators name Strains and media and four assay locators name Analytical methods; neither is the actual subsection heading. Assay locators also call the later mitochondrial preparation a distinct subsection although it occurs within Metabolite extraction and quantification. Six workbook claim/locator pairs and one limitation omit the spaces in the sheet names. Correct the anchors without changing assay, medium or titer content.

## Recommended Actions And Acceptance Checks

### correct-hisa2-001

Update all five protocol claims, all six repeated workbook evidence claims and the selected 5-L sampling/limitation/gap context to distinguish protocol from the observed time labels. Preserve each raw time label without inferring duplicate-run assignment or changing the 48 h endpoint.

- All five six-hour statements explicitly attribute the schedule to Methods.
- All repeated workbook evidence uses the exact small-culture time labels or accurately states their nonuniform/repeated character; 48 h remains the endpoint.
- The small-culture sampling context and source-data limitation/gap preserve unexplained repeated labels.
- Append native EDIT history without rewriting CREATE or earlier review bundles.
- Run fresh native validation and corrected-corpus integration gates.
- Save a successor preserving this exact repository/review/finding as previous_occurrences and linking the assigned issue.

### correct-hisa2-002

Replace the nine inaccurate heading locators with the literal primary headings and accurate paragraph anchors; distinguish later paragraphs in the same metabolite subsection from the separate recovery subsection. Correct all six workbook claim/locator pairs and the source-data limitation to exact worksheet names.

- All five medium locators name Strains, reagents, and medium, medium-formulation paragraph 2.
- All four assay locators name Metabolite extraction and quantification, first paragraph, and accurately scope its later mitochondrial paragraphs.
- Worksheet references use Supplementary Fig. 13 and Fig. 6a with exact spacing wherever they denote sheet names.
- Append native EDIT history without rewriting CREATE or earlier review bundles.
- Run fresh native validation and corrected-corpus integration gates.
- Save a successor preserving this exact repository/review/finding as previous_occurrences and linking the assigned issue.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| protocol | https://www.nature.com/articles/s41467-023-44245-4; Methods, Fed-batch fermentation in bioreactors, first HTML paragraph (Sec18) | supports | The Methods protocol says glucose was measured every six hours, with succinic acid and biomass detected at the same time. This protocol statement is supported, but does not resolve the different time labels in the selected 5-L workbook. |
| observed-time | https://pmc-oa-opendata.s3.amazonaws.com/PMC10733433.1/41467_2023_44245_MOESM9_ESM.xlsx; Source Data, Supplementary Fig. 13, A1:A13; Fig. 6a, A1:A13 | refutes | Direct in-memory XLSX XML inspection confirms the exact sheet names Supplementary Fig. 13 and Fig. 6a. The small-culture A2:A13 time labels are 0, 5, 18, 22, 24, 24, 29, 29, 39, 39, 42 and 48 h, with repeated labels unexplained by those cells. A13=48 remains supported. No new schedule, replicate grouping, time correction or calculation follows. Workbook SHA256 495d84112140dc780af88c7344754c13bb5bf55fa8e423bf1a94bfdff3fda207. |
| primary-headings | https://www.nature.com/articles/s41467-023-44245-4; Methods HTML headings Sec10 and Sec20 and their complete paragraph elements | refutes | The primary headings are Strains, reagents, and medium and Metabolite extraction and quantification. The medium formulation is paragraph 2 under Sec10. Fermentation-broth HPLC is paragraph 1 under Sec20; mitochondrial isolation/reaction preparations occur later within that same subsection, rather than a separately titled mitochondrial subsection. |
| canonical | data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml; Entire record and all enumerated finding field paths; actual CREATE sidecar in source.inputs | supports | The entire canonical record was read with all repeated evidence mapped, and the actual CREATE sidecar was inspected. Exact source.input hashes remain unchanged from inspect. Occurrence enumeration covers the complete target JSON tree, including all repeated strings, rather than an ignored-aware filesystem search. |
| old-review | reviews/structured/20261213T103522Z-hisa2-independent/review.yaml; Identity, verdict, findings and relevant assessment metadata only | context_only | The earlier clean canonical review remains immutable. It contained no finding for the present issue key, so it is related context rather than a previous_occurrences predecessor. This report records a newly confirmed canonical finding and does not independently certify the older review artifact. |
| native-log | .temp/oa-20261213/four-findings-initial-native.log; Fresh direct native validator invocation and observed exit | supports | This reviewer executed the documented native validator and observed exit 0 with twenty scale-transfer records. Structural validity does not negate the source wording or locator defects. |

## Limits And Additional Notes

- Scientific scope is the listed source discrepancies, not a new full review of every quantity or experimental mechanism. No new ratio, uncertainty, time correction or source-conflict resolution is calculated.
- Primary HTML/workbook evidence was read through anonymous public access in memory. No source file, library ingestion or Drive-publication claim is made. An unavailable BeautifulSoup import was replaced with successful lxml parsing; direct HTML paragraph elements supplied paragraph boundaries.
- Native validation covers twenty records, while this scientific assessment concerns one. Corrected-corpus full/vendored checks are pending the separately authorized native edits.
- Original reviews and CREATE histories are immutable. These are first canonical finding occurrences; no previous_occurrences is fabricated from a clean review.
- No canonical scientific record/history, Git/GitHub or source-library mutation was performed by this reviewer.
- Root supplied the tracking issue URL after creating it; this review does not claim an independent inspection of the issue body or any GitHub mutation.
- The first private-content validation rejected YAML aliases produced by serialization; the private document was reserialized without aliases before canonical save. No saved report was rewritten.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T104812Z-hisa2-source-initial
kind: record
repository: CultureBotAI/ScaleupMech
title: 'Hi-SA2: initial sampling-scope and primary-locator findings'
started_at: '2026-12-13T10:44:17.889203Z'
finished_at: '2026-12-13T10:48:12.167180Z'
reviewer:
  identity: Codex independent review agent (/root/review_yanglinensis)
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This reviewer did not author or edit the scientific record or
    its CREATE history. It freshly inspected the primary source passages and all current
    canonical occurrences after the lead reported the discrepancy. It supplied an
    earlier evidence handoff and authored the original clean canonical review, which
    missed these bounded defects; that artifact is preserved and explicitly excluded
    from independent artifact certification here. Root coordinates separate independent
    clarification.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: 'Two confirmed minor findings: five repeated evidence claims state a six-hour
  schedule without distinguishing the Methods protocol from nonuniform Source Data
  time labels; nine heading locators and repeated worksheet labels do not use the
  primary headings or exact sheet names. The 48-hour endpoint and retained quantities
  remain supported. This bounded reassessment preserves the earlier clean review unchanged.'
source:
  git_revision: 14a3e1153372d9a05621ec2906f03c207fc4db06
  state: working_tree
  inputs:
  - path: data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml
    sha256: 0613f32757e28bdebd6caaf0895db0c014537a9a5bb3f108eb9f360a26d1bcb1
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer/2026-12-13T103211Z-codex-researcher-f2f0cf.yaml
    sha256: 465de8cc18fcba24af891f4f0baba6bea3511d4863081e6bdcce4c970a20dfbd
    role: context
  - path: reviews/structured/20261213T103522Z-hisa2-independent/review.yaml
    sha256: 1800e6289cd782190b41de294fb10b01012e51a9d2297b2f850321bd03b9e0c0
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
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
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
- target_id: ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  path: data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml
  label: Yarrowia lipolytica Hi-SA2 modified-CM1 succinic-acid scale transfer
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-source
  name: Fresh primary evidence and complete occurrence inspection
  status: passed
  required: true
  summary: Primary passages/cells and exact canonical occurrences were directly inspected;
    the confirmed mismatches are recorded as open findings.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - protocol
  - observed-time
  - primary-headings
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
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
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
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
evidence:
- evidence_id: protocol
  kind: primary_source
  reference: https://www.nature.com/articles/s41467-023-44245-4
  locator: Methods, Fed-batch fermentation in bioreactors, first HTML paragraph (Sec18)
  accessed_at: '2026-12-13T10:45:22.434102Z'
  support: supports
  summary: The Methods protocol says glucose was measured every six hours, with succinic
    acid and biomass detected at the same time. This protocol statement is supported,
    but does not resolve the different time labels in the selected 5-L workbook.
- evidence_id: observed-time
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC10733433.1/41467_2023_44245_MOESM9_ESM.xlsx
  locator: Source Data, Supplementary Fig. 13, A1:A13; Fig. 6a, A1:A13
  accessed_at: '2026-12-13T10:45:22.434102Z'
  support: refutes
  summary: Direct in-memory XLSX XML inspection confirms the exact sheet names Supplementary
    Fig. 13 and Fig. 6a. The small-culture A2:A13 time labels are 0, 5, 18, 22, 24,
    24, 29, 29, 39, 39, 42 and 48 h, with repeated labels unexplained by those cells.
    A13=48 remains supported. No new schedule, replicate grouping, time correction
    or calculation follows. Workbook SHA256 495d84112140dc780af88c7344754c13bb5bf55fa8e423bf1a94bfdff3fda207.
- evidence_id: primary-headings
  kind: primary_source
  reference: https://www.nature.com/articles/s41467-023-44245-4
  locator: Methods HTML headings Sec10 and Sec20 and their complete paragraph elements
  accessed_at: '2026-12-13T10:45:22.434102Z'
  support: refutes
  summary: The primary headings are Strains, reagents, and medium and Metabolite extraction
    and quantification. The medium formulation is paragraph 2 under Sec10. Fermentation-broth
    HPLC is paragraph 1 under Sec20; mitochondrial isolation/reaction preparations
    occur later within that same subsection, rather than a separately titled mitochondrial
    subsection.
- evidence_id: canonical
  kind: record_content
  reference: data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml
  locator: Entire record and all enumerated finding field paths; actual CREATE sidecar
    in source.inputs
  accessed_at: '2026-12-13T10:48:12.167180Z'
  support: supports
  summary: The entire canonical record was read with all repeated evidence mapped,
    and the actual CREATE sidecar was inspected. Exact source.input hashes remain
    unchanged from inspect. Occurrence enumeration covers the complete target JSON
    tree, including all repeated strings, rather than an ignored-aware filesystem
    search.
- evidence_id: old-review
  kind: prior_review
  reference: reviews/structured/20261213T103522Z-hisa2-independent/review.yaml
  locator: Identity, verdict, findings and relevant assessment metadata only
  accessed_at: '2026-12-13T10:48:12.167180Z'
  support: context_only
  summary: The earlier clean canonical review remains immutable. It contained no finding
    for the present issue key, so it is related context rather than a previous_occurrences
    predecessor. This report records a newly confirmed canonical finding and does
    not independently certify the older review artifact.
- evidence_id: native-log
  kind: validation
  reference: .temp/oa-20261213/four-findings-initial-native.log
  locator: Fresh direct native validator invocation and observed exit
  accessed_at: '2026-12-13T10:48:12.167180Z'
  support: supports
  summary: This reviewer executed the documented native validator and observed exit
    0 with twenty scale-transfer records. Structural validity does not negate the
    source wording or locator defects.
assessments:
- assessment_id: source-discrepancy
  area: evidence
  topic: Exact primary support and canonical evidence precision
  outcome: concern
  summary: 'Two confirmed minor findings: five repeated evidence claims state a six-hour
    schedule without distinguishing the Methods protocol from nonuniform Source Data
    time labels; nine heading locators and repeated worksheet labels do not use the
    primary headings or exact sheet names. The 48-hour endpoint and retained quantities
    remain supported. This bounded reassessment preserves the earlier clean review
    unchanged.'
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - protocol
  - observed-time
  - primary-headings
  - canonical
- assessment_id: scope-and-history
  area: provenance
  topic: Current target, immutable prior observation and structural validation
  outcome: supported
  summary: Exact current canonical and actual CREATE are bound by inspect. Native
    validation passes. The prior clean report remains unchanged and is not a finding
    predecessor or an independently certified metadata target.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - canonical
  - old-review
  - native-log
findings:
- finding_id: HISA2-001
  issue_key: hisa2-protocol-observed-sampling-scope
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Distinguish the six-hour protocol from the selected 5-L time labels
  description: Five copies say fermentation measurements are made every 6 h. The nearby
    Source Data evidence preserves the final time and header conflict but omits the
    actual nonuniform and repeated time labels. Qualify the six-hour statement as
    the Methods protocol and state the observed workbook labels separately, preserving
    unexplained repeated labels and the supported 48 h endpoint.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  field_paths:
  - conditions[0].volumes[0].quantity.evidence[0].claim
  - conditions[0].medium.evidence[1].claim
  - conditions[0].evidence[1].claim
  - comparisons[0].evidence[1].claim
  - evidence[3].claim
  - conditions[0].evidence[4].claim
  - conditions[1].evidence[4].claim
  - measurements[0].quantity.evidence[3].claim
  - measurements[1].quantity.evidence[3].claim
  - comparisons[0].evidence[6].claim
  - evidence[8].claim
  - measurements[0].sampling_context
  - limitations[4]
  - research_gaps[1].reason
  evidence_ids:
  - protocol
  - observed-time
  - canonical
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  native_severity: minor
  normalization_reason: Bounded evidence wording/provenance precision gap. Existing
    numerical outcomes and source limitations prevent an unsupported new quantity
    or identity claim; correction does not require changing retained quantitative
    cores.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/23
- finding_id: HISA2-002
  issue_key: hisa2-primary-headings-worksheet-locators
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Use the primary Methods headings and exact workbook sheet names
  description: Five medium locators name Strains and media and four assay locators
    name Analytical methods; neither is the actual subsection heading. Assay locators
    also call the later mitochondrial preparation a distinct subsection although it
    occurs within Metabolite extraction and quantification. Six workbook claim/locator
    pairs and one limitation omit the spaces in the sheet names. Correct the anchors
    without changing assay, medium or titer content.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  field_paths:
  - process_context.evidence[2].locator
  - conditions[0].medium.evidence[0].locator
  - conditions[1].medium.evidence[0].locator
  - comparisons[0].evidence[3].locator
  - evidence[2].locator
  - measurements[0].quantity.evidence[1].locator
  - measurements[1].quantity.evidence[1].locator
  - comparisons[0].evidence[7].locator
  - evidence[9].locator
  - conditions[0].evidence[4].claim
  - conditions[1].evidence[4].claim
  - measurements[0].quantity.evidence[3].claim
  - measurements[1].quantity.evidence[3].claim
  - comparisons[0].evidence[6].claim
  - evidence[8].claim
  - conditions[0].evidence[4].locator
  - conditions[1].evidence[4].locator
  - measurements[0].quantity.evidence[3].locator
  - measurements[1].quantity.evidence[3].locator
  - comparisons[0].evidence[6].locator
  - evidence[8].locator
  - limitations[4]
  evidence_ids:
  - primary-headings
  - observed-time
  - canonical
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  native_severity: minor
  normalization_reason: Bounded evidence wording/provenance precision gap. Existing
    numerical outcomes and source limitations prevent an unsupported new quantity
    or identity claim; correction does not require changing retained quantitative
    cores.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/23
actions:
- action_id: correct-hisa2-001
  description: Update all five protocol claims, all six repeated workbook evidence
    claims and the selected 5-L sampling/limitation/gap context to distinguish protocol
    from the observed time labels. Preserve each raw time label without inferring
    duplicate-run assignment or changing the 48 h endpoint.
  finding_ids:
  - HISA2-001
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  acceptance_checks:
  - All five six-hour statements explicitly attribute the schedule to Methods.
  - All repeated workbook evidence uses the exact small-culture time labels or accurately
    states their nonuniform/repeated character; 48 h remains the endpoint.
  - The small-culture sampling context and source-data limitation/gap preserve unexplained
    repeated labels.
  - Append native EDIT history without rewriting CREATE or earlier review bundles.
  - Run fresh native validation and corrected-corpus integration gates.
  - Save a successor preserving this exact repository/review/finding as previous_occurrences
    and linking the assigned issue.
- action_id: correct-hisa2-002
  description: Replace the nine inaccurate heading locators with the literal primary
    headings and accurate paragraph anchors; distinguish later paragraphs in the same
    metabolite subsection from the separate recovery subsection. Correct all six workbook
    claim/locator pairs and the source-data limitation to exact worksheet names.
  finding_ids:
  - HISA2-002
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  acceptance_checks:
  - All five medium locators name Strains, reagents, and medium, medium-formulation
    paragraph 2.
  - All four assay locators name Metabolite extraction and quantification, first paragraph,
    and accurately scope its later mitochondrial paragraphs.
  - Worksheet references use Supplementary Fig. 13 and Fig. 6a with exact spacing
    wherever they denote sheet names.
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
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T103522Z-hisa2-independent
  relationship: Earlier clean canonical review retained unchanged as context; this
    report introduces the first canonical finding occurrence for each listed issue
    key, not a successor to an earlier finding.
links:
- https://www.nature.com/articles/s41467-023-44245-4
- https://pmc-oa-opendata.s3.amazonaws.com/PMC10733433.1/41467_2023_44245_MOESM9_ESM.xlsx
- https://github.com/CultureBotAI/ScaleupMech/issues/23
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
