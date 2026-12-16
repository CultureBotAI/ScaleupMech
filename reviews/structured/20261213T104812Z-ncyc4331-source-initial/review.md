# NCYC 4331: initial Fermentation control-locator finding

- Review: 20261213T104812Z-ncyc4331-source-initial
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T10:44:17.889203Z
- Finished UTC: 2026-12-13T10:48:12.172025Z
- Reviewer: Codex independent review agent (/root/review_yanglinensis) (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One confirmed minor finding: three copied batch-control evidence locators name the second and third paragraphs of Fermentation, while the original HTML first paragraph contains those controls. The second paragraph describes batch timing/sampling; the third explains a semi-continuous dilution equation. Correction is restricted to the three locators, preserving scientific claims and quantities.

## Scope And Provenance

Bounded primary-source reassessment of the listed source wording/locator findings in the complete current record; CREATE history and unchanged earlier review context also inspected.

Selection: Exact canonical record selected from the lead four-findings report while HEAD and all twenty records are held.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 14a3e1153372d9a05621ec2906f03c207fc4db06.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml | maintained | Metschnikowia pulcherrima NCYC 4331 phosphoric-acid batch lipid scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Fresh primary evidence and complete occurrence inspection | passed | True | ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | Primary passages/cells and exact canonical occurrences were directly inspected; the confirmed mismatches are recorded as open findings. |
| Fresh native schema, references and history validation | passed | True | ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | Actual reviewer execution exited 0 and validated twenty current records. This is deterministic support only. |
| Integration after source correction | not_applicable | False | ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | Initial open finding before any native correction. Existing full20/vendored gates passed before this reassessment; root will execute fresh gates after native edits. No corrected-state gate is claimed. |

## Scientific And Domain Assessments

### Exact primary support and canonical evidence precision

evidence: concern. Targets: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.

One confirmed minor finding: three copied batch-control evidence locators name the second and third paragraphs of Fermentation, while the original HTML first paragraph contains those controls. The second paragraph describes batch timing/sampling; the third explains a semi-continuous dilution equation. Correction is restricted to the three locators, preserving scientific claims and quantities.

### Current target, immutable prior observation and structural validation

provenance: supported. Targets: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.

Exact current canonical and actual CREATE are bound by inspect. Native validation passes. The prior clean report remains unchanged and is not a finding predecessor or an independently certified metadata target.

## Findings

### NCYC4331-001: Bind the repeated batch-control evidence to Fermentation paragraph 1

minor / open / confirmed; issue key: ncyc4331-fermentation-control-locators.

All three copies of the common-control evidence point to Fermentation paragraphs 2 and 3. The source support for that particular claim is in paragraph 1 beginning Fermentation experiments were conducted. Paragraph 2 supports separate batch-timing claims; paragraph 3 is semi-continuous dilution context. Correct each control locator to its actual supporting paragraph.

## Recommended Actions And Acceptance Checks

### correct-ncyc4331-001

Native EDIT of the three listed locator strings to Fermentation paragraph 1, using its opening anchor if useful. Leave the distinct batch-duration/sampling evidence bound to paragraph 2 and preserve all scientific content.

- All three batch-control locators identify Fermentation paragraph 1, not paragraphs 2 and 3.
- Batch-duration/sampling evidence remains distinct and source-supported.
- No condition, volume, measurement literal, basis, uncertainty, calculation status or comparison changes are required.
- Append native EDIT history without rewriting CREATE or earlier review bundles.
- Run fresh native validation and corrected-corpus integration gates.
- Save a successor preserving this exact repository/review/finding as previous_occurrences and linking the assigned issue.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-controls | https://link.springer.com/article/10.1186/s13068-020-01756-2; Materials and methods, Fermentation (HTML h3 Sec10), first three original paragraph elements | refutes | Direct original-HTML paragraph inspection places reactor identities, common scale-comparison parameters, pH agents, constant vvm, DO control, 20 C, pH 4, DO 50%, 0.5 vvm and 100–500 rpm in paragraph 1. Paragraph 2 begins the seven-day batch description and includes second inoculation and sampling. Paragraph 3 explains the semi-continuous dilution equation and regimens. Reader line wrapping is not treated as paragraph boundaries. |
| canonical | data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml; Entire record and all enumerated finding field paths; actual CREATE sidecar in source.inputs | supports | The entire canonical record was read with all repeated evidence mapped, and the actual CREATE sidecar was inspected. Exact source.input hashes remain unchanged from inspect. Occurrence enumeration covers the complete target JSON tree, including all repeated strings, rather than an ignored-aware filesystem search. |
| old-review | reviews/structured/20261213T103536Z-ncyc4331-independent/review.yaml; Identity, verdict, findings and relevant assessment metadata only | context_only | The earlier clean canonical review remains immutable. It contained no finding for the present issue key, so it is related context rather than a previous_occurrences predecessor. This report records a newly confirmed canonical finding and does not independently certify the older review artifact. |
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
review_id: 20261213T104812Z-ncyc4331-source-initial
kind: record
repository: CultureBotAI/ScaleupMech
title: 'NCYC 4331: initial Fermentation control-locator finding'
started_at: '2026-12-13T10:44:17.889203Z'
finished_at: '2026-12-13T10:48:12.172025Z'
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
summary: 'One confirmed minor finding: three copied batch-control evidence locators
  name the second and third paragraphs of Fermentation, while the original HTML first
  paragraph contains those controls. The second paragraph describes batch timing/sampling;
  the third explains a semi-continuous dilution equation. Correction is restricted
  to the three locators, preserving scientific claims and quantities.'
source:
  git_revision: 14a3e1153372d9a05621ec2906f03c207fc4db06
  state: working_tree
  inputs:
  - path: data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml
    sha256: 0296d31b1729765c63f3d5ac44c8484eef450f2e0f2265e470b1f280fa93299a
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer/2026-12-13T103203Z-codex-discover-yeast-fungal-49e55d.yaml
    sha256: 6559ac977a28e517e700a586053d4fe4c23f0b3f50fbc731def29b5c6c7aef83
    role: context
  - path: reviews/structured/20261213T103536Z-ncyc4331-independent/review.yaml
    sha256: d76d64bfafb5d4249e3e0c53b004d2dc4bca1c57802184007a3ae85962d715d9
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
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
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
  name: Fresh primary evidence and complete occurrence inspection
  status: passed
  required: true
  summary: Primary passages/cells and exact canonical occurrences were directly inspected;
    the confirmed mismatches are recorded as open findings.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - primary-controls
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
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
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
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
evidence:
- evidence_id: primary-controls
  kind: primary_source
  reference: https://link.springer.com/article/10.1186/s13068-020-01756-2
  locator: Materials and methods, Fermentation (HTML h3 Sec10), first three original
    paragraph elements
  accessed_at: '2026-12-13T10:45:22.434102Z'
  support: refutes
  summary: Direct original-HTML paragraph inspection places reactor identities, common
    scale-comparison parameters, pH agents, constant vvm, DO control, 20 C, pH 4,
    DO 50%, 0.5 vvm and 100–500 rpm in paragraph 1. Paragraph 2 begins the seven-day
    batch description and includes second inoculation and sampling. Paragraph 3 explains
    the semi-continuous dilution equation and regimens. Reader line wrapping is not
    treated as paragraph boundaries.
- evidence_id: canonical
  kind: record_content
  reference: data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml
  locator: Entire record and all enumerated finding field paths; actual CREATE sidecar
    in source.inputs
  accessed_at: '2026-12-13T10:48:12.172025Z'
  support: supports
  summary: The entire canonical record was read with all repeated evidence mapped,
    and the actual CREATE sidecar was inspected. Exact source.input hashes remain
    unchanged from inspect. Occurrence enumeration covers the complete target JSON
    tree, including all repeated strings, rather than an ignored-aware filesystem
    search.
- evidence_id: old-review
  kind: prior_review
  reference: reviews/structured/20261213T103536Z-ncyc4331-independent/review.yaml
  locator: Identity, verdict, findings and relevant assessment metadata only
  accessed_at: '2026-12-13T10:48:12.172025Z'
  support: context_only
  summary: The earlier clean canonical review remains immutable. It contained no finding
    for the present issue key, so it is related context rather than a previous_occurrences
    predecessor. This report records a newly confirmed canonical finding and does
    not independently certify the older review artifact.
- evidence_id: native-log
  kind: validation
  reference: .temp/oa-20261213/four-findings-initial-native.log
  locator: Fresh direct native validator invocation and observed exit
  accessed_at: '2026-12-13T10:48:12.172025Z'
  support: supports
  summary: This reviewer executed the documented native validator and observed exit
    0 with twenty scale-transfer records. Structural validity does not negate the
    source wording or locator defects.
assessments:
- assessment_id: source-discrepancy
  area: evidence
  topic: Exact primary support and canonical evidence precision
  outcome: concern
  summary: 'One confirmed minor finding: three copied batch-control evidence locators
    name the second and third paragraphs of Fermentation, while the original HTML
    first paragraph contains those controls. The second paragraph describes batch
    timing/sampling; the third explains a semi-continuous dilution equation. Correction
    is restricted to the three locators, preserving scientific claims and quantities.'
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - primary-controls
  - canonical
- assessment_id: scope-and-history
  area: provenance
  topic: Current target, immutable prior observation and structural validation
  outcome: supported
  summary: Exact current canonical and actual CREATE are bound by inspect. Native
    validation passes. The prior clean report remains unchanged and is not a finding
    predecessor or an independently certified metadata target.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - canonical
  - old-review
  - native-log
findings:
- finding_id: NCYC4331-001
  issue_key: ncyc4331-fermentation-control-locators
  category: evidence
  severity: minor
  status: open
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
actions:
- action_id: correct-ncyc4331-001
  description: Native EDIT of the three listed locator strings to Fermentation paragraph
    1, using its opening anchor if useful. Leave the distinct batch-duration/sampling
    evidence bound to paragraph 2 and preserve all scientific content.
  finding_ids:
  - NCYC4331-001
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  acceptance_checks:
  - All three batch-control locators identify Fermentation paragraph 1, not paragraphs
    2 and 3.
  - Batch-duration/sampling evidence remains distinct and source-supported.
  - No condition, volume, measurement literal, basis, uncertainty, calculation status
    or comparison changes are required.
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
  review_id: 20261213T103536Z-ncyc4331-independent
  relationship: Earlier clean canonical review retained unchanged as context; this
    report introduces the first canonical finding occurrence for each listed issue
    key, not a successor to an earlier finding.
links:
- https://link.springer.com/article/10.1186/s13068-020-01756-2
- https://github.com/CultureBotAI/ScaleupMech/issues/24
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
