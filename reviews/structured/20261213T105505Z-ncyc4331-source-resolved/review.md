# NCYC 4331: Fermentation control locators resolved

- Review: 20261213T105505Z-ncyc4331-source-resolved
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T10:53:14.073301Z
- Finished UTC: 2026-12-13T10:55:05.341531Z
- Reviewer: Codex independent review agent (/root/review_yanglinensis) (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Issue 24 is resolved. All three common-control evidence locators now point to the first Fermentation paragraph and its opening anchor. The separately supported batch-timing evidence is unchanged. Only those three locator strings and one appended native EDIT differ; all ten quantitative cores and original CREATE are unchanged.

## Scope And Provenance

Bounded re-review of every affected field from the exact initial finding(s), source-supported correction, unchanged quantitative cores and append-only history. No new complete scientific review of other claims is asserted.

Selection: Exact corrected canonical record held at Git base 14a3e1153372d9a05621ec2906f03c207fc4db06 after root native EDIT; all initial finding fields included, no sampling.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 14a3e1153372d9a05621ec2906f03c207fc4db06.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml | maintained | Metschnikowia pulcherrima NCYC 4331 phosphoric-acid batch lipid scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent source correction and complete field comparison | passed | True | ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | Every initial affected field was checked against the primary evidence; exactly the bounded corrections are present, with no changes to quantitative cores. Both original observation and new disposition remain explicit. |
| Fresh native schema, references and history validation | passed | True | ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | Actual reviewer execution exited 0 and validated twenty current records. This is deterministic support only. |
| Root corrected twenty-record integration gate | passed | True | ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | Root observed actual terminal exit 0; reviewer inspected the full log: twenty records; 231 passed, 3 skipped, 7 subtests in 19.70 s. |
| Root corrected governed-artifact gate | passed | True | ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | Root observed actual terminal exit 0; reviewer inspected the complete log confirming 22 governed artifacts. |

## Scientific And Domain Assessments

### Exact primary support and canonical evidence precision

evidence: supported. Targets: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.

Issue 24 is resolved. All three common-control evidence locators now point to the first Fermentation paragraph and its opening anchor. The separately supported batch-timing evidence is unchanged. Only those three locator strings and one appended native EDIT differ; all ten quantitative cores and original CREATE are unchanged.

### Current target, immutable prior observation and structural validation

provenance: supported. Targets: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.

Original CREATE, original clean review and exact initial finding report remain immutable. Current canonical has one appended native EDIT, all quantitative cores unchanged, and fresh native validation passes. Exact predecessor references resolve only the listed canonical findings.

## Findings

### NCYC4331-001: Bind the repeated batch-control evidence to Fermentation paragraph 1

minor / resolved / confirmed; issue key: ncyc4331-fermentation-control-locators.

All three copies of the common-control evidence point to Fermentation paragraphs 2 and 3. The source support for that particular claim is in paragraph 1 beginning Fermentation experiments were conducted. Paragraph 2 supports separate batch-timing claims; paragraph 3 is semi-continuous dilution context. Correct each control locator to its actual supporting paragraph.

Disposition: All three affected control-evidence locator strings now identify Fermentation paragraph 1 and its actual opening. That primary paragraph contains the common controls; the separate timing/sampling evidence remains unchanged and does not borrow the semi-continuous paragraph. No scientific quantity or interpretation was altered.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-controls | https://link.springer.com/article/10.1186/s13068-020-01756-2; Materials and methods, Fermentation (HTML h3 Sec10), first three original paragraph elements | supports | Direct original-HTML paragraph inspection places reactor identities, common scale-comparison parameters, pH agents, constant vvm, DO control, 20 C, pH 4, DO 50%, 0.5 vvm and 100–500 rpm in paragraph 1. Paragraph 2 begins the seven-day batch description and includes second inoculation and sampling. Paragraph 3 explains the semi-continuous dilution equation and regimens. Reader line wrapping is not treated as paragraph boundaries. |
| canonical | data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml; Complete original-to-corrected parsed comparison; all finding field paths; original CREATE and appended EDIT history/records/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer/2026-12-13T105121Z-codex-researcher-acba4c.yaml | supports | Exact corrected SHA256 95f7d9cc0eac32d459cae6d572f1b9766892989888e3a1292b1afe1581564fe3. Independent parsed comparison finds exactly 3 changed scientific strings, equal to the union of initial finding paths, plus one appended EDIT. All 10 quantity cores are unchanged. Original CREATE and earlier review inputs remain byte-identical. Every changed value was read and assessed against the primary evidence. |
| old-review | reviews/structured/20261213T103536Z-ncyc4331-independent/review.yaml; Identity, verdict, findings and relevant assessment metadata only | context_only | The earlier clean canonical review remains byte-identical and is related context only. The exact initial finding report, rather than this clean report, is the predecessor of each resolved occurrence. No independent certification of reviewer-authored older artifacts is claimed. |
| native-log | .temp/oa-20261213/four-findings-successor-native.log; Fresh direct native validator invocation and observed exit | supports | This reviewer freshly executed the documented native validator after all three native EDITs; actual exit 0 validated twenty current records. This deterministic check is distinct from the scoped primary correction assessment. |
| initial-findings | reviews/structured/20261213T104812Z-ncyc4331-source-initial/review.yaml; Exact initial open finding identifiers, affected targets/fields and source evidence | supports | The initial report and its Markdown remain immutable. This successor retains every affected target, field path and issue key, with exact previous_occurrences references. Original clean canonical reviews have no finding occurrence and are not substituted as predecessors. |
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
review_id: 20261213T105505Z-ncyc4331-source-resolved
kind: record
repository: CultureBotAI/ScaleupMech
title: 'NCYC 4331: Fermentation control locators resolved'
started_at: '2026-12-13T10:53:14.073301Z'
finished_at: '2026-12-13T10:55:05.341531Z'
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
summary: Issue 24 is resolved. All three common-control evidence locators now point
  to the first Fermentation paragraph and its opening anchor. The separately supported
  batch-timing evidence is unchanged. Only those three locator strings and one appended
  native EDIT differ; all ten quantitative cores and original CREATE are unchanged.
source:
  git_revision: 14a3e1153372d9a05621ec2906f03c207fc4db06
  state: working_tree
  inputs:
  - path: data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml
    sha256: 95f7d9cc0eac32d459cae6d572f1b9766892989888e3a1292b1afe1581564fe3
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer/2026-12-13T103203Z-codex-discover-yeast-fungal-49e55d.yaml
    sha256: 6559ac977a28e517e700a586053d4fe4c23f0b3f50fbc731def29b5c6c7aef83
    role: context
  - path: history/records/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer/2026-12-13T105121Z-codex-researcher-acba4c.yaml
    sha256: 18d82a2521fa8cc0f09b4dce335ea2519d9f18694b143ece54630d783886f381
    role: context
  - path: reviews/structured/20261213T103536Z-ncyc4331-independent/review.yaml
    sha256: d76d64bfafb5d4249e3e0c53b004d2dc4bca1c57802184007a3ae85962d715d9
    role: context
  - path: reviews/structured/20261213T104812Z-ncyc4331-source-initial/review.yaml
    sha256: 78c4f855baadaff3f6244918caf9555182f0fd44d34be57a79198276bb111fdc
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
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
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
- target_id: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  path: data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml
  label: Metschnikowia pulcherrima NCYC 4331 phosphoric-acid batch lipid scale transfer
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml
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
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - primary-controls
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
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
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
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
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
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - vendored-log
  scope_note: Root executed this integration check. Fresh native validation was separately
    executed by this reviewer; no scientific coverage of the other nineteen records
    is implied.
evidence:
- evidence_id: primary-controls
  kind: primary_source
  reference: https://link.springer.com/article/10.1186/s13068-020-01756-2
  locator: Materials and methods, Fermentation (HTML h3 Sec10), first three original
    paragraph elements
  accessed_at: '2026-12-13T10:45:22.434102Z'
  support: supports
  summary: Direct original-HTML paragraph inspection places reactor identities, common
    scale-comparison parameters, pH agents, constant vvm, DO control, 20 C, pH 4,
    DO 50%, 0.5 vvm and 100–500 rpm in paragraph 1. Paragraph 2 begins the seven-day
    batch description and includes second inoculation and sampling. Paragraph 3 explains
    the semi-continuous dilution equation and regimens. Reader line wrapping is not
    treated as paragraph boundaries.
- evidence_id: canonical
  kind: record_content
  reference: data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml
  locator: Complete original-to-corrected parsed comparison; all finding field paths;
    original CREATE and appended EDIT history/records/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer/2026-12-13T105121Z-codex-researcher-acba4c.yaml
  accessed_at: '2026-12-13T10:55:05.341531Z'
  support: supports
  summary: Exact corrected SHA256 95f7d9cc0eac32d459cae6d572f1b9766892989888e3a1292b1afe1581564fe3.
    Independent parsed comparison finds exactly 3 changed scientific strings, equal
    to the union of initial finding paths, plus one appended EDIT. All 10 quantity
    cores are unchanged. Original CREATE and earlier review inputs remain byte-identical.
    Every changed value was read and assessed against the primary evidence.
- evidence_id: old-review
  kind: prior_review
  reference: reviews/structured/20261213T103536Z-ncyc4331-independent/review.yaml
  locator: Identity, verdict, findings and relevant assessment metadata only
  accessed_at: '2026-12-13T10:55:05.341531Z'
  support: context_only
  summary: The earlier clean canonical review remains byte-identical and is related
    context only. The exact initial finding report, rather than this clean report,
    is the predecessor of each resolved occurrence. No independent certification of
    reviewer-authored older artifacts is claimed.
- evidence_id: native-log
  kind: validation
  reference: .temp/oa-20261213/four-findings-successor-native.log
  locator: Fresh direct native validator invocation and observed exit
  accessed_at: '2026-12-13T10:55:05.341531Z'
  support: supports
  summary: This reviewer freshly executed the documented native validator after all
    three native EDITs; actual exit 0 validated twenty current records. This deterministic
    check is distinct from the scoped primary correction assessment.
- evidence_id: initial-findings
  kind: prior_review
  reference: reviews/structured/20261213T104812Z-ncyc4331-source-initial/review.yaml
  locator: Exact initial open finding identifiers, affected targets/fields and source
    evidence
  accessed_at: '2026-12-13T10:55:05.341531Z'
  support: supports
  summary: The initial report and its Markdown remain immutable. This successor retains
    every affected target, field path and issue key, with exact previous_occurrences
    references. Original clean canonical reviews have no finding occurrence and are
    not substituted as predecessors.
- evidence_id: full-log
  kind: validation
  reference: .temp/oa-20261213/check-twenty-corrected.log
  locator: Complete root-executed corrected-corpus gate output
  accessed_at: '2026-12-13T10:55:05.341531Z'
  support: supports
  summary: 'Root observed actual process exit 0; this reviewer independently read
    the complete log: lint passed, twenty records validated, 231 passed, 3 skipped,
    7 subtests in 19.70 s. This was root execution, not this reviewer’s full-suite
    invocation.'
- evidence_id: vendored-log
  kind: validation
  reference: .temp/oa-20261213/check-vendored-twenty-corrected.log
  locator: Complete root-executed governed-artifact gate output
  accessed_at: '2026-12-13T10:55:05.341531Z'
  support: supports
  summary: Root observed actual process exit 0; this reviewer independently read the
    completed log confirming all 22 governed artifacts match the pin. This is attributed
    integration evidence only.
assessments:
- assessment_id: source-correction
  area: evidence
  topic: Exact primary support and canonical evidence precision
  outcome: supported
  summary: Issue 24 is resolved. All three common-control evidence locators now point
    to the first Fermentation paragraph and its opening anchor. The separately supported
    batch-timing evidence is unchanged. Only those three locator strings and one appended
    native EDIT differ; all ten quantitative cores and original CREATE are unchanged.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - primary-controls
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
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - canonical
  - old-review
  - native-log
  - initial-findings
  - full-log
  - vendored-log
findings:
- finding_id: NCYC4331-001
  issue_key: ncyc4331-fermentation-control-locators
  category: evidence
  severity: minor
  status: resolved
  certainty: confirmed
  title: Bind the repeated batch-control evidence to Fermentation paragraph 1
  description: All three copies of the common-control evidence point to Fermentation
    paragraphs 2 and 3. The source support for that particular claim is in paragraph
    1 beginning Fermentation experiments were conducted. Paragraph 2 supports separate
    batch-timing claims; paragraph 3 is semi-continuous dilution context. Correct
    each control locator to its actual supporting paragraph.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  field_paths:
  - conditions[0].evidence[3].locator
  - conditions[1].evidence[3].locator
  - evidence[3].locator
  evidence_ids:
  - primary-controls
  - canonical
  - initial-findings
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  native_severity: minor
  normalization_reason: Bounded evidence wording/provenance precision gap. Existing
    numerical outcomes and source limitations prevent an unsupported new quantity
    or identity claim; correction does not require changing retained quantitative
    cores.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/24
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T104812Z-ncyc4331-source-initial
    finding_id: NCYC4331-001
  disposition_reason: All three affected control-evidence locator strings now identify
    Fermentation paragraph 1 and its actual opening. That primary paragraph contains
    the common controls; the separate timing/sampling evidence remains unchanged and
    does not borrow the semi-continuous paragraph. No scientific quantity or interpretation
    was altered.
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
  review_id: 20261213T103536Z-ncyc4331-independent
  relationship: Earlier clean canonical observation retained unchanged as context,
    with no finding predecessor implied.
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T104812Z-ncyc4331-source-initial
  relationship: Exact initial canonical finding occurrence(s) resolved here; every
    affected target and field is retained with explicit previous_occurrences.
links:
- https://link.springer.com/article/10.1186/s13068-020-01756-2
- https://github.com/CultureBotAI/ScaleupMech/issues/24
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
