# Hi-SA2: sampling scope and primary locators resolved

- Review: 20261213T105505Z-hisa2-source-resolved
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T10:53:14.073301Z
- Finished UTC: 2026-12-13T10:55:05.331783Z
- Reviewer: Codex independent review agent (/root/review_yanglinensis) (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Both issue 23 canonical findings are resolved. All five six-hour claims now attribute the schedule to the Methods protocol; all six workbook evidence copies and selected sampling/limitation/gap context preserve the nonuniform, repeated labels and supported 48 h endpoint. Nine heading locators and exact worksheet references are corrected. Exactly 29 scientific strings changed; all five quantitative cores and original CREATE are unchanged, with one native EDIT appended.

## Scope And Provenance

Bounded re-review of every affected field from the exact initial finding(s), source-supported correction, unchanged quantitative cores and append-only history. No new complete scientific review of other claims is asserted.

Selection: Exact corrected canonical record held at Git base 14a3e1153372d9a05621ec2906f03c207fc4db06 after root native EDIT; all initial finding fields included, no sampling.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 14a3e1153372d9a05621ec2906f03c207fc4db06.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer | data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml | maintained | Yarrowia lipolytica Hi-SA2 modified-CM1 succinic-acid scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent source correction and complete field comparison | passed | True | ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer | Every initial affected field was checked against the primary evidence; exactly the bounded corrections are present, with no changes to quantitative cores. Both original observation and new disposition remain explicit. |
| Fresh native schema, references and history validation | passed | True | ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer | Actual reviewer execution exited 0 and validated twenty current records. This is deterministic support only. |
| Root corrected twenty-record integration gate | passed | True | ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer | Root observed actual terminal exit 0; reviewer inspected the full log: twenty records; 231 passed, 3 skipped, 7 subtests in 19.70 s. |
| Root corrected governed-artifact gate | passed | True | ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer | Root observed actual terminal exit 0; reviewer inspected the complete log confirming 22 governed artifacts. |

## Scientific And Domain Assessments

### Exact primary support and canonical evidence precision

evidence: supported. Targets: ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.

Both issue 23 canonical findings are resolved. All five six-hour claims now attribute the schedule to the Methods protocol; all six workbook evidence copies and selected sampling/limitation/gap context preserve the nonuniform, repeated labels and supported 48 h endpoint. Nine heading locators and exact worksheet references are corrected. Exactly 29 scientific strings changed; all five quantitative cores and original CREATE are unchanged, with one native EDIT appended.

### Current target, immutable prior observation and structural validation

provenance: supported. Targets: ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.

Original CREATE, original clean review and exact initial finding report remain immutable. Current canonical has one appended native EDIT, all quantitative cores unchanged, and fresh native validation passes. Exact predecessor references resolve only the listed canonical findings.

## Findings

### HISA2-001: Distinguish the six-hour protocol from the selected 5-L time labels

minor / resolved / confirmed; issue key: hisa2-protocol-observed-sampling-scope.

Five copies say fermentation measurements are made every 6 h. The nearby Source Data evidence preserves the final time and header conflict but omits the actual nonuniform and repeated time labels. Qualify the six-hour statement as the Methods protocol and state the observed workbook labels separately, preserving unexplained repeated labels and the supported 48 h endpoint.

Disposition: Verified all 14 affected fields: the five repeated statements are explicitly Methods protocol, the six workbook claims preserve 0, 5, 18, 22, 24, 24, 29, 29, 39, 39, 42 and 48 h, and sampling context, limitation and gap preserve the unexplained repeated labels and 48 h endpoint. No replicate grouping or time repair was introduced.

### HISA2-002: Use the primary Methods headings and exact workbook sheet names

minor / resolved / confirmed; issue key: hisa2-primary-headings-worksheet-locators.

Five medium locators name Strains and media and four assay locators name Analytical methods; neither is the actual subsection heading. Assay locators also call the later mitochondrial preparation a distinct subsection although it occurs within Metabolite extraction and quantification. Six workbook claim/locator pairs and one limitation omit the spaces in the sheet names. Correct the anchors without changing assay, medium or titer content.

Disposition: Verified all 22 affected fields: five medium locators use Strains, reagents, and medium paragraph 2; four assay locators use Metabolite extraction and quantification paragraph 1 and accurately distinguish later mitochondrial paragraphs in that same subsection. All six workbook claim/locator pairs and the limitation use exact Supplementary Fig. 13 and Fig. 6a sheet names.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| protocol | https://www.nature.com/articles/s41467-023-44245-4; Methods, Fed-batch fermentation in bioreactors, first HTML paragraph (Sec18) | supports | The Methods protocol says glucose was measured every six hours, with succinic acid and biomass detected at the same time. This protocol statement is supported, but does not resolve the different time labels in the selected 5-L workbook. |
| observed-time | https://pmc-oa-opendata.s3.amazonaws.com/PMC10733433.1/41467_2023_44245_MOESM9_ESM.xlsx; Source Data, Supplementary Fig. 13, A1:A13; Fig. 6a, A1:A13 | supports | Direct in-memory XLSX XML inspection confirms the exact sheet names Supplementary Fig. 13 and Fig. 6a. The small-culture A2:A13 time labels are 0, 5, 18, 22, 24, 24, 29, 29, 39, 39, 42 and 48 h, with repeated labels unexplained by those cells. A13=48 remains supported. No new schedule, replicate grouping, time correction or calculation follows. Workbook SHA256 495d84112140dc780af88c7344754c13bb5bf55fa8e423bf1a94bfdff3fda207. |
| primary-headings | https://www.nature.com/articles/s41467-023-44245-4; Methods HTML headings Sec10 and Sec20 and their complete paragraph elements | supports | The primary headings are Strains, reagents, and medium and Metabolite extraction and quantification. The medium formulation is paragraph 2 under Sec10. Fermentation-broth HPLC is paragraph 1 under Sec20; mitochondrial isolation/reaction preparations occur later within that same subsection, rather than a separately titled mitochondrial subsection. |
| canonical | data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml; Complete original-to-corrected parsed comparison; all finding field paths; original CREATE and appended EDIT history/records/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer/2026-12-13T105119Z-codex-researcher-51781e.yaml | supports | Exact corrected SHA256 e3242c6774c7e3b2647dafec1929fab7b21d57049d32a304be17a3b178722be9. Independent parsed comparison finds exactly 29 changed scientific strings, equal to the union of initial finding paths, plus one appended EDIT. All 5 quantity cores are unchanged. Original CREATE and earlier review inputs remain byte-identical. Every changed value was read and assessed against the primary evidence. |
| old-review | reviews/structured/20261213T103522Z-hisa2-independent/review.yaml; Identity, verdict, findings and relevant assessment metadata only | context_only | The earlier clean canonical review remains byte-identical and is related context only. The exact initial finding report, rather than this clean report, is the predecessor of each resolved occurrence. No independent certification of reviewer-authored older artifacts is claimed. |
| native-log | .temp/oa-20261213/four-findings-successor-native.log; Fresh direct native validator invocation and observed exit | supports | This reviewer freshly executed the documented native validator after all three native EDITs; actual exit 0 validated twenty current records. This deterministic check is distinct from the scoped primary correction assessment. |
| initial-findings | reviews/structured/20261213T104812Z-hisa2-source-initial/review.yaml; Exact initial open finding identifiers, affected targets/fields and source evidence | supports | The initial report and its Markdown remain immutable. This successor retains every affected target, field path and issue key, with exact previous_occurrences references. Original clean canonical reviews have no finding occurrence and are not substituted as predecessors. |
| full-log | .temp/oa-20261213/check-twenty-corrected.log; Complete root-executed corrected-corpus gate output | supports | Root observed actual process exit 0; this reviewer independently read the complete log: lint passed, twenty records validated, 231 passed, 3 skipped, 7 subtests in 19.70 s. This was root execution, not this reviewer’s full-suite invocation. |
| vendored-log | .temp/oa-20261213/check-vendored-twenty-corrected.log; Complete root-executed governed-artifact gate output | supports | Root observed actual process exit 0; this reviewer independently read the completed log confirming all 22 governed artifacts match the pin. This is attributed integration evidence only. |

## Limits And Additional Notes

- This successor resolves only the exact canonical source-wording/locator findings. Primary evidence was read during the initial review in this same session and its access metadata is retained; current corrected strings were freshly inspected. No new complete source review or experimental reproduction is asserted.
- All retained quantitative cores remain unchanged; unexplained sampling labels, raw-run overlap, assay limits and other original source uncertainties remain unresolved where applicable. No ratio, conversion, numerical uncertainty or new time assignment was calculated.
- Root executed the full and vendored checks and reported actual terminal exits; this reviewer inspected the logs and separately executed fresh native validation for twenty records. Three tests were skipped.
- Original clean reports and exact initial finding bundles remain immutable. This canonical successor does not self-certify an older reviewer-authored artifact or resolve a separate metadata finding.
- Primary HTML and workbook evidence was read through anonymous public access in memory; no source-file acquisition, library ingestion, Drive-publication claim, canonical record/history edit or Git/GitHub mutation was performed by this reviewer.
- Independent parsed change proof is retained privately in .temp/oa-20261213/four-findings-successor-delta-verification.json. Changed string sets exactly equal the union of the initial finding paths.
- Native EDIT actor is codex-researcher, model GPT-Rosalind, tool Codex; actual sidecar and inline event were read. Original CREATE and all earlier review bytes remain unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T105505Z-hisa2-source-resolved
kind: record
repository: CultureBotAI/ScaleupMech
title: 'Hi-SA2: sampling scope and primary locators resolved'
started_at: '2026-12-13T10:53:14.073301Z'
finished_at: '2026-12-13T10:55:05.331783Z'
reviewer:
  identity: Codex independent review agent (/root/review_yanglinensis)
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: Root authored and applied the native correction after this reviewer
    saved the initial findings. This reviewer did not edit the scientific record or
    history. It independently compared the exact corrected canonical bytes with its
    retained pre-edit snapshot, inspected every changed string against the primary
    evidence read for the initial observation, verified the actual appended EDIT and
    all unchanged quantitative cores, and executed fresh native validation. Earlier
    reviewer-authored reports are not independently certified by this successor.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Both issue 23 canonical findings are resolved. All five six-hour claims now
  attribute the schedule to the Methods protocol; all six workbook evidence copies
  and selected sampling/limitation/gap context preserve the nonuniform, repeated labels
  and supported 48 h endpoint. Nine heading locators and exact worksheet references
  are corrected. Exactly 29 scientific strings changed; all five quantitative cores
  and original CREATE are unchanged, with one native EDIT appended.
source:
  git_revision: 14a3e1153372d9a05621ec2906f03c207fc4db06
  state: working_tree
  inputs:
  - path: data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml
    sha256: e3242c6774c7e3b2647dafec1929fab7b21d57049d32a304be17a3b178722be9
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer/2026-12-13T103211Z-codex-researcher-f2f0cf.yaml
    sha256: 465de8cc18fcba24af891f4f0baba6bea3511d4863081e6bdcce4c970a20dfbd
    role: context
  - path: history/records/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer/2026-12-13T105119Z-codex-researcher-51781e.yaml
    sha256: 230295a3026fa99674cc72f74881616d287026d3f8c9b1b41d588a225355bc86
    role: context
  - path: reviews/structured/20261213T103522Z-hisa2-independent/review.yaml
    sha256: 1800e6289cd782190b41de294fb10b01012e51a9d2297b2f850321bd03b9e0c0
    role: context
  - path: reviews/structured/20261213T104812Z-hisa2-source-initial/review.yaml
    sha256: 08a85fca5c92a2c7f48d002f1f869f360e0b312f5c8afa2ac481774bfd8dbbe5
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Bounded re-review of every affected field from the exact initial finding(s),
    source-supported correction, unchanged quantitative cores and append-only history.
    No new complete scientific review of other claims is asserted.
  selection: Exact corrected canonical record held at Git base 14a3e1153372d9a05621ec2906f03c207fc4db06
    after root native EDIT; all initial finding fields included, no sampling.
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
    reason: Earlier clean reports and metadata clarifications remain separate immutable
      observations. This successor resolves the canonical finding(s) only; it does
      not independently certify this reviewer’s older artifacts.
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
  name: Independent source correction and complete field comparison
  status: passed
  required: true
  summary: Every initial affected field was checked against the primary evidence;
    exactly the bounded corrections are present, with no changes to quantitative cores.
    Both original observation and new disposition remain explicit.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - protocol
  - observed-time
  - primary-headings
  - canonical
  - initial-findings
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
- check_id: full-suite
  name: Root corrected twenty-record integration gate
  command: just check
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: 'Root observed actual terminal exit 0; reviewer inspected the full log:
    twenty records; 231 passed, 3 skipped, 7 subtests in 19.70 s.'
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - full-log
  scope_note: Root executed this integration check. Fresh native validation was separately
    executed by this reviewer; no scientific coverage of the other nineteen records
    is implied.
- check_id: vendored
  name: Root corrected governed-artifact gate
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Root observed actual terminal exit 0; reviewer inspected the complete log
    confirming 22 governed artifacts.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - vendored-log
  scope_note: Root executed this integration check. Fresh native validation was separately
    executed by this reviewer; no scientific coverage of the other nineteen records
    is implied.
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
  support: supports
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
  support: supports
  summary: The primary headings are Strains, reagents, and medium and Metabolite extraction
    and quantification. The medium formulation is paragraph 2 under Sec10. Fermentation-broth
    HPLC is paragraph 1 under Sec20; mitochondrial isolation/reaction preparations
    occur later within that same subsection, rather than a separately titled mitochondrial
    subsection.
- evidence_id: canonical
  kind: record_content
  reference: data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml
  locator: Complete original-to-corrected parsed comparison; all finding field paths;
    original CREATE and appended EDIT history/records/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer/2026-12-13T105119Z-codex-researcher-51781e.yaml
  accessed_at: '2026-12-13T10:55:05.331783Z'
  support: supports
  summary: Exact corrected SHA256 e3242c6774c7e3b2647dafec1929fab7b21d57049d32a304be17a3b178722be9.
    Independent parsed comparison finds exactly 29 changed scientific strings, equal
    to the union of initial finding paths, plus one appended EDIT. All 5 quantity
    cores are unchanged. Original CREATE and earlier review inputs remain byte-identical.
    Every changed value was read and assessed against the primary evidence.
- evidence_id: old-review
  kind: prior_review
  reference: reviews/structured/20261213T103522Z-hisa2-independent/review.yaml
  locator: Identity, verdict, findings and relevant assessment metadata only
  accessed_at: '2026-12-13T10:55:05.331783Z'
  support: context_only
  summary: The earlier clean canonical review remains byte-identical and is related
    context only. The exact initial finding report, rather than this clean report,
    is the predecessor of each resolved occurrence. No independent certification of
    reviewer-authored older artifacts is claimed.
- evidence_id: native-log
  kind: validation
  reference: .temp/oa-20261213/four-findings-successor-native.log
  locator: Fresh direct native validator invocation and observed exit
  accessed_at: '2026-12-13T10:55:05.331783Z'
  support: supports
  summary: This reviewer freshly executed the documented native validator after all
    three native EDITs; actual exit 0 validated twenty current records. This deterministic
    check is distinct from the scoped primary correction assessment.
- evidence_id: initial-findings
  kind: prior_review
  reference: reviews/structured/20261213T104812Z-hisa2-source-initial/review.yaml
  locator: Exact initial open finding identifiers, affected targets/fields and source
    evidence
  accessed_at: '2026-12-13T10:55:05.331783Z'
  support: supports
  summary: The initial report and its Markdown remain immutable. This successor retains
    every affected target, field path and issue key, with exact previous_occurrences
    references. Original clean canonical reviews have no finding occurrence and are
    not substituted as predecessors.
- evidence_id: full-log
  kind: validation
  reference: .temp/oa-20261213/check-twenty-corrected.log
  locator: Complete root-executed corrected-corpus gate output
  accessed_at: '2026-12-13T10:55:05.331783Z'
  support: supports
  summary: 'Root observed actual process exit 0; this reviewer independently read
    the complete log: lint passed, twenty records validated, 231 passed, 3 skipped,
    7 subtests in 19.70 s. This was root execution, not this reviewer’s full-suite
    invocation.'
- evidence_id: vendored-log
  kind: validation
  reference: .temp/oa-20261213/check-vendored-twenty-corrected.log
  locator: Complete root-executed governed-artifact gate output
  accessed_at: '2026-12-13T10:55:05.331783Z'
  support: supports
  summary: Root observed actual process exit 0; this reviewer independently read the
    completed log confirming all 22 governed artifacts match the pin. This is attributed
    integration evidence only.
assessments:
- assessment_id: source-correction
  area: evidence
  topic: Exact primary support and canonical evidence precision
  outcome: supported
  summary: Both issue 23 canonical findings are resolved. All five six-hour claims
    now attribute the schedule to the Methods protocol; all six workbook evidence
    copies and selected sampling/limitation/gap context preserve the nonuniform, repeated
    labels and supported 48 h endpoint. Nine heading locators and exact worksheet
    references are corrected. Exactly 29 scientific strings changed; all five quantitative
    cores and original CREATE are unchanged, with one native EDIT appended.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - protocol
  - observed-time
  - primary-headings
  - canonical
  - initial-findings
- assessment_id: scope-and-history
  area: provenance
  topic: Current target, immutable prior observation and structural validation
  outcome: supported
  summary: Original CREATE, original clean review and exact initial finding report
    remain immutable. Current canonical has one appended native EDIT, all quantitative
    cores unchanged, and fresh native validation passes. Exact predecessor references
    resolve only the listed canonical findings.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - canonical
  - old-review
  - native-log
  - initial-findings
  - full-log
  - vendored-log
findings:
- finding_id: HISA2-001
  issue_key: hisa2-protocol-observed-sampling-scope
  category: evidence
  severity: minor
  status: resolved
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
  - initial-findings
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
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T104812Z-hisa2-source-initial
    finding_id: HISA2-001
  disposition_reason: 'Verified all 14 affected fields: the five repeated statements
    are explicitly Methods protocol, the six workbook claims preserve 0, 5, 18, 22,
    24, 24, 29, 29, 39, 39, 42 and 48 h, and sampling context, limitation and gap
    preserve the unexplained repeated labels and 48 h endpoint. No replicate grouping
    or time repair was introduced.'
- finding_id: HISA2-002
  issue_key: hisa2-primary-headings-worksheet-locators
  category: evidence
  severity: minor
  status: resolved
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
  - initial-findings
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
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T104812Z-hisa2-source-initial
    finding_id: HISA2-002
  disposition_reason: 'Verified all 22 affected fields: five medium locators use Strains,
    reagents, and medium paragraph 2; four assay locators use Metabolite extraction
    and quantification paragraph 1 and accurately distinguish later mitochondrial
    paragraphs in that same subsection. All six workbook claim/locator pairs and the
    limitation use exact Supplementary Fig. 13 and Fig. 6a sheet names.'
actions: []
limitations:
- This successor resolves only the exact canonical source-wording/locator findings.
  Primary evidence was read during the initial review in this same session and its
  access metadata is retained; current corrected strings were freshly inspected. No
  new complete source review or experimental reproduction is asserted.
- All retained quantitative cores remain unchanged; unexplained sampling labels, raw-run
  overlap, assay limits and other original source uncertainties remain unresolved
  where applicable. No ratio, conversion, numerical uncertainty or new time assignment
  was calculated.
- Root executed the full and vendored checks and reported actual terminal exits; this
  reviewer inspected the logs and separately executed fresh native validation for
  twenty records. Three tests were skipped.
- Original clean reports and exact initial finding bundles remain immutable. This
  canonical successor does not self-certify an older reviewer-authored artifact or
  resolve a separate metadata finding.
- Primary HTML and workbook evidence was read through anonymous public access in memory;
  no source-file acquisition, library ingestion, Drive-publication claim, canonical
  record/history edit or Git/GitHub mutation was performed by this reviewer.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T103522Z-hisa2-independent
  relationship: Earlier clean canonical observation retained unchanged as context,
    with no finding predecessor implied.
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T104812Z-hisa2-source-initial
  relationship: Exact initial canonical finding occurrence(s) resolved here; every
    affected target and field is retained with explicit previous_occurrences.
links:
- https://www.nature.com/articles/s41467-023-44245-4
- https://pmc-oa-opendata.s3.amazonaws.com/PMC10733433.1/41467_2023_44245_MOESM9_ESM.xlsx
- https://github.com/CultureBotAI/ScaleupMech/issues/23
tags:
- independent
- scientific-review
- resolved-finding
- append-only-lineage
notes:
- Independent parsed change proof is retained privately in .temp/oa-20261213/four-findings-successor-delta-verification.json.
  Changed string sets exactly equal the union of the initial finding paths.
- Native EDIT actor is codex-researcher, model GPT-Rosalind, tool Codex; actual sidecar
  and inline event were read. Original CREATE and all earlier review bytes remain
  unchanged.
```
