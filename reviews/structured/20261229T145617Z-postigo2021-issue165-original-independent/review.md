# Postigo 2021 Q1/Q2 results: initial bounded classification review

- Review: 20261229T145617Z-postigo2021-issue165-original-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-29T14:51:57.336731Z
- Finished UTC: 2026-12-29T14:56:17.403337Z
- Reviewer: OpenAI GPT-Rosalind independent review agent /root/review_awad via Codex (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Confirmed one new major issue165 finding: twelve Q1/Q2 entries in five native targets and the private G4 proposal use a different evidence level from the four corresponding G520/S-04 components. The explicitly calculated Trolox-equivalent table stage supports REPORTED_CALCULATION consistently. All source literals and groups are retained. Coverage is bounded, not a renewed eight-record scientific pass.

## Scope And Provenance

Initial scientific classification assessment of sixteen Table 5 Q1/Q2 positions across eight fixed targets, with eight Table 5 Qt and four Table 6 Qt controls and the G4 table/prose discrepancy.

Selection: Exact original target captures in issue165-review-request.json. The six affected targets contain twelve OBSERVED labels; G520 and S-04 supply four existing calculation controls.
Coverage: partial; 8 reviewed / 8 in the declared population.
Source: working_tree at Git base 5269c5345cb90c037d4c2162a37504003298fa4e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context | data/scale_transfers/saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context.yaml | maintained | CLI70 Table 5 Q1/Q2 |
| ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context | data/scale_transfers/saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context.yaml | maintained | CLI275 Table 5 Q1/Q2 |
| ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context | data/scale_transfers/saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context.yaml | maintained | CLI1056 Table 5 Q1/Q2 |
| ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context | data/scale_transfers/saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context.yaml | maintained | CLI1109 Table 5 Q1/Q2 |
| ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context | data/scale_transfers/saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context.yaml | maintained | G354 Table 5 Q1/Q2 |
| ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer | data/scale_transfers/saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer.yaml | maintained | G520 Table 5 Q1/Q2 |
| ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer | data/scale_transfers/saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer.yaml | maintained | S04 Table 5 Q1/Q2 |
| ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context | .temp/oa-20261213/g4-postigo2021-complete-root-v1/complete-candidate.json | generated | G4 Table 5 Q1/Q2 |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Maintained inspection | passed | True | ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer, ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer, ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context | All eight target captures and local inputs inspected; current canonical/index baseline includes the newly saved issue164 observation. |
| Source-sensitive scope audit | passed | True | ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer, ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer, ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context | All sixteen components and twelve Qt controls match source literals and groups. The twelve evidence classifications are the adverse finding. |
| Fresh-process controls | passed | True | ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer, ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer, ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context | All 23 cases produced their designated exit and semantic result; no full mutant file was written. |
| Current issue165 body and comments | passed | True | ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer, ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer, ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context | Fresh read-only query matches the complete frozen issue object; no provider mutation. |
| Native admission and broad gates | not_applicable | False | ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer, ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer, ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context | This bounded review does not edit or admit native records. Broad native gates and publication were not replayed. |

## Scientific And Domain Assessments

### Calculated Trolox-equivalent stage in six affected targets

evidence: concern. Targets: ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context.

The twelve labels classify the Table 5 mmol TE L−1 output as OBSERVED even though §2.3.4 explicitly describes its calculated TEAC stage. Use REPORTED_CALCULATION consistently; keep the measured raw responses conceptually distinct.

### G520 and S-04 classification controls

evidence: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer, ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer.

Their four Q1/Q2 components already describe the calculated Trolox-equivalent stage consistently with source Methods and table units.

### Literal and statistical preservation

quantity: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer, ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer, ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context.

All sixteen means, SDs, units and groups match the primary. Eight Table 5 Qt and four Table 6 Qt occurrences retain separate local groups; G4 9.20 versus 9.50 remains unresolved. No new sum, conversion or uncertainty is calculated.

### Bounded cohort and separate issue164

scope: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer, ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer, ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context.

Eight distinct strain targets share this assay-stage question. Their identities and source occurrences remain separate. Issue164 is an independently retained volatile-total finding, not a predecessor of this new F1.

## Findings

### F1: Classify the represented Q1/Q2 Trolox-equivalent values consistently

major / open / confirmed; issue key: scaleupmech.postigo2021-table5-q1-q2-evidence-level.

The records represent Table 5 values in mmol TE L−1, not raw e-BQC charges in micro-Coulombs. Section 2.3.4 explicitly describes the TEAC calculation using separate Q1/Q2 calibration curves. No strain-specific change in that analytical stage supports the current split. Change the twelve OBSERVED evidence_level fields to REPORTED_CALCULATION and document that the convention describes the reported calculated table value. Existing source claims already preserve Trolox calibration and do not require a new numerical conversion. This assay-specific conclusion is not a general rule that every calibrated concentration is a calculation. Field paths are qualified by target ID before #.

## Recommended Actions And Acceptance Checks

### A-F1

Apply a bounded maintained twelve-label correction for the represented Trolox-equivalent stage, retaining exact source quantities and the distinction from raw measured responses.

- Verify all sixteen Table 5 Q1/Q2 positions use the supported convention; each single-strain/component reversion must fail a source-sensitive guard.
- Retain all complete quantity objects, local source claims, comparison definitions, cultivation volumes and append-only existing histories. An exact inverse must recover every original target.
- Protect four existing Q1/Q2 calculation controls, eight Table 5 Qt, four Table 6 Qt and their separate local groups. Preserve both G4 Qt statements without recomputation.
- Fresh issue checks, supported native previews and independent resolving review of all six affected targets are required. The separate issue164 finding also remains to be resolved before publication.

## Category Boundaries

- retain: ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context, ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer, ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer, ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context. Retain eight distinct strain records in a coherent bounded assay-classification cohort. The common analytical method does not justify merging biological identities, scales or repeated source occurrences.

## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.3390/fermentation7040290; Primary p. 4, complete §2.3.4 | supports | The source separates measured e-BQC responses in micro-Coulombs from an explicitly calculated TEAC result. Q1 and Q2 have their own Trolox calibration curves; the reported table unit is mmol TE L−1. This supports REPORTED_CALCULATION for the represented table values. |
| E2 | https://doi.org/10.3390/fermentation7040290; Primary p. 11, Table 5: eight named strain rows, Q1/Q2/Qt columns and footnote | supports | All sixteen Q1/Q2 values, SDs and letters match the current targets. The common unit and method apply across strains. Table 5 groups are column-wise, with three independent experiments. |
| E3 | https://doi.org/10.3390/fermentation7040290; Primary p. 11, G4 Qt cell and §3.5 prose below Table 5; p. 4 Qt definition | supports | Retain G4 9.20 ± 0.57 in the table and 9.50 in prose as an unresolved source discrepancy. Qt remains a reported calculation; source literals are not replaced by sums of rounded components. |
| E4 | https://doi.org/10.3390/fermentation7040290; Primary p. 15, Table 6 Qt row: G520/S-04, 1 L/100 L; footnote | supports | Four separate Qt occurrences retain their own source groups and uncertainties. The laboratory repeats do not create independent cultures. No Table 6 Q1/Q2 component values are supplied in this row. |
| E5 | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/postigo2021-issue165-original-independent-v1/coverage.json; Sixteen components, eight Table 5 Qt controls, four Table 6 Qt controls and G4 conflict placements | supports | Twelve components use OBSERVED across five native records and G4; four G520/S-04 components already use REPORTED_CALCULATION. The source supports one convention at the represented calculated stage. |
| E6 | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/postigo2021-issue165-original-independent-v1/finding-map.json; Twelve target-qualified evidence_level pointers | supports | The required classification changes leave every whole quantity, local source claim, volume, comparison and existing history unchanged. Shared method evidence already distinguishes the Trolox-equivalent table output from raw charge. |
| E7 | https://github.com/CultureBotAI/ScaleupMech/issues/165; Complete body and all comments, freshly read | supports | Issue 165 is open, has no comments and matches the frozen body. The independent source assessment confirms the unexplained strain-dependent split and supports the stated table-value convention. |
| E8 | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/postigo2021-issue165-original-independent-v1/controls.json; 23 fresh-process cases | supports | The original cohort fails twelve source-stage checks. A transient classification-only model passes; all twelve individual reversions, four control alterations, a Qt alteration, raw-unit substitution, changed G4 Qt literal, changed Table 6 group and lost G4 discrepancy are rejected. |
| E9 | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/reviews/structured/20261229T144717Z-postigo2021-issue164-original-independent/review.yaml; Separate issue164 finding and fixed original snapshots | context_only | The volatile-total classification finding remains open. This new antioxidant-component finding is distinct and has no previous finding occurrence. Neither observation is rewritten. |
| E10 | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/postigo2021-issue165-original-independent-v1/proof.json; Exact request bindings and reversible twelve-label model | supports | All eight target captures, canonical files, index and HEAD remain equal. All quantity objects and other scientific fields survive the simulated classification-only patch and exact inverse. |

## Limits And Additional Notes

- This is complete coverage of the requested antioxidant classification question, but partial coverage of each record. It does not renew full scientific approval of eight records.
- REPORTED_CALCULATION here describes the explicitly calculated TEAC/Trolox-equivalent stage. Raw responses are measured; neither their absent numerical charges nor a new calibration conversion is reconstructed. The convention is not generalized to unrelated calibrated assays.
- Table 5 and Table 6 retain different statistical scopes. Repeated laboratory Qt occurrences are not extra independent cultures. No sum of rounded components or uncertainty propagation replaces source literals.
- The original G4 review and the issue164 adverse review remain immutable. This new issue165 F1 has no prior canonical finding occurrence and does not close issue164.
- The reviewer freshly read issue165 body/comments and the broader inventory metadata/titles, not a new full-backlog triage. Root owns the full admission guard and publication.
- No new source acquisition, source redistribution, supplementary-rights determination, native gate replay or public mutation was performed. The request retains the root optional-reader failure and successful alternative; it is not a reviewer command failure.
- Owned state is /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/postigo2021-issue165-original-independent-v1; repository root is /Users/marcin/agent-work/ScaleupMech/researcher-20261213. No auxiliary clone, full source copy, full mutant file or retry packet.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261229T145617Z-postigo2021-issue165-original-independent
kind: category
repository: CultureBotAI/ScaleupMech
title: 'Postigo 2021 Q1/Q2 results: initial bounded classification review'
started_at: '2026-12-29T14:51:57.336731Z'
finished_at: '2026-12-29T14:56:17.403337Z'
reviewer:
  identity: OpenAI GPT-Rosalind independent review agent /root/review_awad via Codex
  kind: agent
  model: gpt-rosalind
  independence: independent
  independence_basis: Independently inspected the affected primary Methods, actual
    Table 5/Table 6 images and every scoped current component. I did not author or
    mutate these scientific inputs. Earlier full-record reviews by this reviewer are
    retained; this new issue reveals an additional missed classification inconsistency.
skill: review-yaml-category
completion: completed
verdict: needs_curation
scientific_review: true
summary: 'Confirmed one new major issue165 finding: twelve Q1/Q2 entries in five native
  targets and the private G4 proposal use a different evidence level from the four
  corresponding G520/S-04 components. The explicitly calculated Trolox-equivalent
  table stage supports REPORTED_CALCULATION consistently. All source literals and
  groups are retained. Coverage is bounded, not a renewed eight-record scientific
  pass.'
source:
  git_revision: 5269c5345cb90c037d4c2162a37504003298fa4e
  state: working_tree
  inputs:
  - path: .temp/oa-20261213/g4-postigo2021-complete-root-v1/complete-candidate.json
    sha256: b9fcbb82c3e53fc4327634fa885fe2f3f7242a17e9ba8c6455c370f011b16ca1
    role: target
  - path: .temp/oa-20261213/postigo2021-issue164-root-v1/issue165-review-request.json
    sha256: e93b61edfb501b81a5accbec6b59867bb34169aa4699da4b7a74196c5ac5b7d8
    role: context
  - path: data/scale_transfers/saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context.yaml
    sha256: 97bd86d4d4f8fe7fc9310db0cc26ba5d873adfca1a67192f0e3dd7c583dc7584
    role: target
  - path: data/scale_transfers/saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context.yaml
    sha256: 9d669a6447ddb3b469bf52596aa5c22b07ed3b200961d1bc9f31dc05468f5591
    role: target
  - path: data/scale_transfers/saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context.yaml
    sha256: da38a5aa32e91fde8cd9680026181cab3b8aa23b6de3dcc35cf650aea017004b
    role: target
  - path: data/scale_transfers/saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context.yaml
    sha256: 376612a31677818cdcc2841cfbe579b46645cbaf268b421183adf5ef5f367264
    role: target
  - path: data/scale_transfers/saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context.yaml
    sha256: 8706acc676be5bfb135c6534c2449ba3928c764b644aa0985a14ca6e827e7854
    role: target
  - path: data/scale_transfers/saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer.yaml
    sha256: 1c9bb27b13a39619a70eeff92bfa52ae3cf7d6862661fdec4453e5b2ea3ba1eb
    role: target
  - path: data/scale_transfers/saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer.yaml
    sha256: fecd821b6f3a37bce7db88e2096ab9e24cd237b6cd3d9c77369ef2879f029352
    role: target
  - path: docs/record-review-profile.md
    sha256: 8c2d2584aca031281216a2e20ead677dca21c24896681b6cfe33553ae493ca49
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
  - path: .temp/oa-20261213/cli1056-postigo2021-complete-root-v1/sources/publisher-supplement.zip
    sha256: 83e2bf0461c7c8182483880fc79bb1ab302fa304322e6ac95d55b0628c95b1bd
    role: bounded review input
  - path: .temp/oa-20261213/postigo2021-issue164-root-v1/remediation-issue-inventory.json
    sha256: 4fe7c40af892d69ca4987b1494442fae7eff125a7f57cbd0ca6f9d85e047056d
    role: bounded review input
  - path: .temp/oa-20261213/cli1056-postigo2021-complete-root-v1/sources/main-page-11.png
    sha256: 01ac6f38008e0739bbf9e94aee4676522961789a36d5cb37fc4af9399b3d5d88
    role: bounded review input
  - path: AGENTS.md
    sha256: 121383a325204eccff91e11e7f7ee309f8fdfb78c106050c498ff88a0fb911f2
    role: bounded review input
  - path: README.md
    sha256: 6215f397e65e6c245d82d4ff97e4aaa3d7162d4f16b509724b7ee24a552430fc
    role: bounded review input
  - path: justfile
    sha256: 32dbaefb92028101a0f0cf33abc3be0d7fe6ea125ea055f056519045210c25d8
    role: bounded review input
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: bounded review input
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: bounded review input
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: bounded review input
  - path: .claude/skills/review-yaml-category/SKILL.md
    sha256: 0674b1999be59101a00c52ee5a011009c6f7d1cb407bda008783db0abfadbf0f
    role: bounded review input
  - path: reviews/structured/20261229T144717Z-postigo2021-issue164-original-independent/review.yaml
    sha256: b24f61197e7f557fa44be4893a6a6aca70d0e9b78a672971aed1cf8272115c8d
    role: bounded review input
  - path: reviews/structured/20261229T144717Z-postigo2021-issue164-original-independent/review.md
    sha256: 050594255cec37b82b12174ace32a22534006a557ce30392ee0598b660bb7359
    role: bounded review input
  - path: reviews/structured/20261229T143153Z-g4-postigo2021-complete-independent/review.yaml
    sha256: 7c5e75f77b9396c99705874d71dd34be7db9717630845e1167644b23289f331c
    role: bounded review input
  - path: reviews/structured/20261229T143153Z-g4-postigo2021-complete-independent/review.md
    sha256: 196eda352ffc7d86de18b564779838797ac50dd951fcc80d5e8f93f6b6e1358c
    role: bounded review input
  - path: .temp/oa-20261213/g4-postigo2021-complete-independent-v1/source-reading.json
    sha256: 8dd2dc981c32763bbb30c52e15352c806b7be0a9cfc0bb35d0d63cdf4de88971
    role: bounded review input
  - path: .temp/oa-20261213/cli1056-postigo2021-complete-root-v1/build_candidate.py
    sha256: 7210df598f5db7c0331a9a90d553d2d88fb04c0d2e11ae87374d9df66e3f8495
    role: bounded review input
  - path: .temp/oa-20261213/cli1109-postigo2021-complete-root-v1/build_candidate.py
    sha256: 0a9ce8748f9b5ce8f66e1fbd45d080805e7c7941944b5e693bf801853f9322f0
    role: bounded review input
  - path: .temp/oa-20261213/cli275-postigo2021-complete-root-v1/build_candidate.py
    sha256: 2f17f7a26b9c0354d3d5eb3952de1b72649426c6b047783eb74f928b06a469bb
    role: bounded review input
  - path: .temp/oa-20261213/cli70-postigo2021-complete-root-v1/build_candidate.py
    sha256: fa54428612816af03f3b84fac1163b7e417e4ccc5374ef50a43d4ed92c893f56
    role: bounded review input
  - path: .temp/oa-20261213/g354-postigo2021-complete-root-v1/build_candidate.py
    sha256: 2fd52536d2ffe1ae731af3e9d1f090c512a06abbc52f07f8ff4afe874c749025
    role: bounded review input
  - path: .temp/oa-20261213/g4-postigo2021-complete-root-v1/build_candidate.py
    sha256: c2de545a087ae64fd3d5835d79ddd42e28fdbfd8f4a981bfa080e99dcb144170
    role: bounded review input
  - path: .temp/oa-20261213/postigo2021-issue165-original-independent-v1/coverage.json
    sha256: e07829b9f131629b77751b11aadf1c6d86a6390543ec427c0119357c8b21ca88
    role: independent bounded assessment
  - path: .temp/oa-20261213/postigo2021-issue165-original-independent-v1/proof.json
    sha256: 7b2f31a0f6cdd0b4adcd46e9896cd8abc46eee16ef81591f979895e84f8efbc4
    role: independent bounded assessment
  - path: .temp/oa-20261213/postigo2021-issue165-original-independent-v1/finding-map.json
    sha256: ebf260cd6194e11e03025c7eeb314b140392ffaeb43540c9a55c7fd646db0d4e
    role: independent bounded assessment
  - path: .temp/oa-20261213/postigo2021-issue165-original-independent-v1/source-reading.json
    sha256: 985ff7e0aa552f808c4030e527c9a625f72d2639d31c7d5262a3c2f4cca1dcab
    role: independent bounded assessment
  - path: .temp/oa-20261213/postigo2021-issue165-original-independent-v1/controls.json
    sha256: 8d2fe071fcba649110bcd0d26aac8e242f85cb6908c4d87610b9ba23e02319bb
    role: independent bounded assessment
  - path: .temp/oa-20261213/postigo2021-issue165-original-independent-v1/issue-disposition.json
    sha256: 4b550ac4be3ab377d5e4201a44a99e40207d39a4754b9bbae63ea1da32849ae1
    role: independent bounded assessment
scope:
  description: Initial scientific classification assessment of sixteen Table 5 Q1/Q2
    positions across eight fixed targets, with eight Table 5 Qt and four Table 6 Qt
    controls and the G4 table/prose discrepancy.
  selection: Exact original target captures in issue165-review-request.json. The six
    affected targets contain twelve OBSERVED labels; G520 and S-04 supply four existing
    calculation controls.
  coverage: partial
  population_size: 8
  reviewed_target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context
  exclusions:
  - target: Other record fields, volatile-total resolution and full-study reassessment
    reason: Separate issue164 remains open; no new full eight-record pass or new source
      acquisition is claimed.
targets:
- target_id: ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context
  path: data/scale_transfers/saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context.yaml
  label: CLI70 Table 5 Q1/Q2
  kind: maintained
  ownership_note: Native records require supported history EDIT; G4 remains a private
    proposal. The root campaign owns a future bounded correction, and the retained
    shared Postigo builders explain the original classifications.
- target_id: ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context
  path: data/scale_transfers/saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context.yaml
  label: CLI275 Table 5 Q1/Q2
  kind: maintained
  ownership_note: Native records require supported history EDIT; G4 remains a private
    proposal. The root campaign owns a future bounded correction, and the retained
    shared Postigo builders explain the original classifications.
- target_id: ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context
  path: data/scale_transfers/saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context.yaml
  label: CLI1056 Table 5 Q1/Q2
  kind: maintained
  ownership_note: Native records require supported history EDIT; G4 remains a private
    proposal. The root campaign owns a future bounded correction, and the retained
    shared Postigo builders explain the original classifications.
- target_id: ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context
  path: data/scale_transfers/saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context.yaml
  label: CLI1109 Table 5 Q1/Q2
  kind: maintained
  ownership_note: Native records require supported history EDIT; G4 remains a private
    proposal. The root campaign owns a future bounded correction, and the retained
    shared Postigo builders explain the original classifications.
- target_id: ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context
  path: data/scale_transfers/saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context.yaml
  label: G354 Table 5 Q1/Q2
  kind: maintained
  ownership_note: Native records require supported history EDIT; G4 remains a private
    proposal. The root campaign owns a future bounded correction, and the retained
    shared Postigo builders explain the original classifications.
- target_id: ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer
  path: data/scale_transfers/saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer.yaml
  label: G520 Table 5 Q1/Q2
  kind: maintained
  ownership_note: Native records require supported history EDIT; G4 remains a private
    proposal. The root campaign owns a future bounded correction, and the retained
    shared Postigo builders explain the original classifications.
- target_id: ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer
  path: data/scale_transfers/saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer.yaml
  label: S04 Table 5 Q1/Q2
  kind: maintained
  ownership_note: Native records require supported history EDIT; G4 remains a private
    proposal. The root campaign owns a future bounded correction, and the retained
    shared Postigo builders explain the original classifications.
- target_id: ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context
  path: .temp/oa-20261213/g4-postigo2021-complete-root-v1/complete-candidate.json
  label: G4 Table 5 Q1/Q2
  kind: generated
  ownership_note: Native records require supported history EDIT; G4 remains a private
    proposal. The root campaign owns a future bounded correction, and the retained
    shared Postigo builders explain the original classifications.
checks:
- check_id: C1
  name: Maintained inspection
  status: passed
  required: true
  summary: All eight target captures and local inputs inspected; current canonical/index
    baseline includes the newly saved issue164 observation.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context
  command: scripts/record_review.py inspect --targets /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/postigo2021-issue165-original-independent-v1/targets.json
    with repository-relative input arguments
  exit_code: 0
  evidence_ids:
  - E10
- check_id: C2
  name: Source-sensitive scope audit
  status: passed
  required: true
  summary: All sixteen components and twelve Qt controls match source literals and
    groups. The twelve evidence classifications are the adverse finding.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context
  command: .venv/bin/python -B /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/postigo2021-issue165-original-independent-v1/audit.py
  exit_code: 0
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
- check_id: C3
  name: Fresh-process controls
  status: passed
  required: true
  summary: All 23 cases produced their designated exit and semantic result; no full
    mutant file was written.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context
  command: .venv/bin/python -B /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/postigo2021-issue165-original-independent-v1/controls.py
  exit_code: 0
  evidence_ids:
  - E8
- check_id: C4
  name: Current issue165 body and comments
  status: passed
  required: true
  summary: Fresh read-only query matches the complete frozen issue object; no provider
    mutation.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context
  command: gh issue view 165 --repo CultureBotAI/ScaleupMech --json number,title,body,comments,state,url,updatedAt
  exit_code: 0
  evidence_ids:
  - E7
- check_id: C5
  name: Native admission and broad gates
  status: not_applicable
  required: false
  summary: This bounded review does not edit or admit native records. Broad native
    gates and publication were not replayed.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context
  evidence_ids:
  - E10
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation7040290
  locator: Primary p. 4, complete §2.3.4
  accessed_at: '2026-12-29T14:56:17.394205Z'
  support: supports
  summary: The source separates measured e-BQC responses in micro-Coulombs from an
    explicitly calculated TEAC result. Q1 and Q2 have their own Trolox calibration
    curves; the reported table unit is mmol TE L−1. This supports REPORTED_CALCULATION
    for the represented table values.
  snapshot_sha256: 7603b4f9e5e7a9f963aeee139751678a88c7b10ffbc6d5bcf6d8768f0826d88c
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation7040290
  locator: 'Primary p. 11, Table 5: eight named strain rows, Q1/Q2/Qt columns and
    footnote'
  accessed_at: '2026-12-29T14:56:17.394205Z'
  support: supports
  summary: All sixteen Q1/Q2 values, SDs and letters match the current targets. The
    common unit and method apply across strains. Table 5 groups are column-wise, with
    three independent experiments.
  snapshot_sha256: 7603b4f9e5e7a9f963aeee139751678a88c7b10ffbc6d5bcf6d8768f0826d88c
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation7040290
  locator: Primary p. 11, G4 Qt cell and §3.5 prose below Table 5; p. 4 Qt definition
  accessed_at: '2026-12-29T14:56:17.394205Z'
  support: supports
  summary: Retain G4 9.20 ± 0.57 in the table and 9.50 in prose as an unresolved source
    discrepancy. Qt remains a reported calculation; source literals are not replaced
    by sums of rounded components.
  snapshot_sha256: 7603b4f9e5e7a9f963aeee139751678a88c7b10ffbc6d5bcf6d8768f0826d88c
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation7040290
  locator: 'Primary p. 15, Table 6 Qt row: G520/S-04, 1 L/100 L; footnote'
  accessed_at: '2026-12-29T14:56:17.394205Z'
  support: supports
  summary: Four separate Qt occurrences retain their own source groups and uncertainties.
    The laboratory repeats do not create independent cultures. No Table 6 Q1/Q2 component
    values are supplied in this row.
  snapshot_sha256: 7603b4f9e5e7a9f963aeee139751678a88c7b10ffbc6d5bcf6d8768f0826d88c
- evidence_id: E5
  kind: record_content
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/postigo2021-issue165-original-independent-v1/coverage.json
  locator: Sixteen components, eight Table 5 Qt controls, four Table 6 Qt controls
    and G4 conflict placements
  accessed_at: '2026-12-29T14:56:17.394205Z'
  support: supports
  summary: Twelve components use OBSERVED across five native records and G4; four
    G520/S-04 components already use REPORTED_CALCULATION. The source supports one
    convention at the represented calculated stage.
  snapshot_sha256: e07829b9f131629b77751b11aadf1c6d86a6390543ec427c0119357c8b21ca88
- evidence_id: E6
  kind: record_content
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/postigo2021-issue165-original-independent-v1/finding-map.json
  locator: Twelve target-qualified evidence_level pointers
  accessed_at: '2026-12-29T14:56:17.394205Z'
  support: supports
  summary: The required classification changes leave every whole quantity, local source
    claim, volume, comparison and existing history unchanged. Shared method evidence
    already distinguishes the Trolox-equivalent table output from raw charge.
  snapshot_sha256: ebf260cd6194e11e03025c7eeb314b140392ffaeb43540c9a55c7fd646db0d4e
- evidence_id: E7
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/165
  locator: Complete body and all comments, freshly read
  accessed_at: '2026-12-29T14:56:17.394205Z'
  support: supports
  summary: Issue 165 is open, has no comments and matches the frozen body. The independent
    source assessment confirms the unexplained strain-dependent split and supports
    the stated table-value convention.
  snapshot_sha256: 6e3a6c0c8a73d6c56c1d80b0583c85060cbbb1ed6a61f1b2a70823d5d56d0f8a
- evidence_id: E8
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/postigo2021-issue165-original-independent-v1/controls.json
  locator: 23 fresh-process cases
  accessed_at: '2026-12-29T14:56:17.394205Z'
  support: supports
  summary: The original cohort fails twelve source-stage checks. A transient classification-only
    model passes; all twelve individual reversions, four control alterations, a Qt
    alteration, raw-unit substitution, changed G4 Qt literal, changed Table 6 group
    and lost G4 discrepancy are rejected.
  snapshot_sha256: 8d2fe071fcba649110bcd0d26aac8e242f85cb6908c4d87610b9ba23e02319bb
- evidence_id: E9
  kind: prior_review
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/reviews/structured/20261229T144717Z-postigo2021-issue164-original-independent/review.yaml
  locator: Separate issue164 finding and fixed original snapshots
  accessed_at: '2026-12-29T14:56:17.394205Z'
  support: context_only
  summary: The volatile-total classification finding remains open. This new antioxidant-component
    finding is distinct and has no previous finding occurrence. Neither observation
    is rewritten.
  snapshot_sha256: b24f61197e7f557fa44be4893a6a6aca70d0e9b78a672971aed1cf8272115c8d
- evidence_id: E10
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/postigo2021-issue165-original-independent-v1/proof.json
  locator: Exact request bindings and reversible twelve-label model
  accessed_at: '2026-12-29T14:56:17.394205Z'
  support: supports
  summary: All eight target captures, canonical files, index and HEAD remain equal.
    All quantity objects and other scientific fields survive the simulated classification-only
    patch and exact inverse.
  snapshot_sha256: 7b2f31a0f6cdd0b4adcd46e9896cd8abc46eee16ef81591f979895e84f8efbc4
assessments:
- assessment_id: A-stage
  area: evidence
  topic: Calculated Trolox-equivalent stage in six affected targets
  outcome: concern
  summary: The twelve labels classify the Table 5 mmol TE L−1 output as OBSERVED even
    though §2.3.4 explicitly describes its calculated TEAC stage. Use REPORTED_CALCULATION
    consistently; keep the measured raw responses conceptually distinct.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
- assessment_id: A-controls
  area: evidence
  topic: G520 and S-04 classification controls
  outcome: supported
  summary: Their four Q1/Q2 components already describe the calculated Trolox-equivalent
    stage consistently with source Methods and table units.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer
  evidence_ids:
  - E1
  - E2
  - E5
- assessment_id: A-quantities
  area: quantity
  topic: Literal and statistical preservation
  outcome: supported
  summary: All sixteen means, SDs, units and groups match the primary. Eight Table
    5 Qt and four Table 6 Qt occurrences retain separate local groups; G4 9.20 versus
    9.50 remains unresolved. No new sum, conversion or uncertainty is calculated.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context
  evidence_ids:
  - E2
  - E3
  - E4
  - E10
- assessment_id: A-boundary
  area: scope
  topic: Bounded cohort and separate issue164
  outcome: supported
  summary: Eight distinct strain targets share this assay-stage question. Their identities
    and source occurrences remain separate. Issue164 is an independently retained
    volatile-total finding, not a predecessor of this new F1.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context
  evidence_ids:
  - E5
  - E9
findings:
- finding_id: F1
  issue_key: scaleupmech.postigo2021-table5-q1-q2-evidence-level
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Classify the represented Q1/Q2 Trolox-equivalent values consistently
  description: 'The records represent Table 5 values in mmol TE L−1, not raw e-BQC
    charges in micro-Coulombs. Section 2.3.4 explicitly describes the TEAC calculation
    using separate Q1/Q2 calibration curves. No strain-specific change in that analytical
    stage supports the current split. Change the twelve OBSERVED evidence_level fields
    to REPORTED_CALCULATION and document that the convention describes the reported
    calculated table value. Existing source claims already preserve Trolox calibration
    and do not require a new numerical conversion. This assay-specific conclusion
    is not a general rule that every calibrated concentration is a calculation. Field
    paths are qualified by target ID before #.'
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context
  field_paths:
  - ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context#/measurements/14/evidence_level
  - ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context#/measurements/15/evidence_level
  - ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context#/measurements/13/evidence_level
  - ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context#/measurements/14/evidence_level
  - ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context#/measurements/36/evidence_level
  - ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context#/measurements/37/evidence_level
  - ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context#/measurements/14/evidence_level
  - ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context#/measurements/15/evidence_level
  - ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context#/measurements/13/evidence_level
  - ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context#/measurements/14/evidence_level
  - ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context#/measurements/14/evidence_level
  - ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context#/measurements/15/evidence_level
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: .temp/oa-20261213/cli1056-postigo2021-complete-root-v1/build_candidate.py
    role: Historical producer or adapter; future maintained correction must encode
      the represented antioxidant calculation stage
  - repository: CultureBotAI/ScaleupMech
    path: .temp/oa-20261213/cli1109-postigo2021-complete-root-v1/build_candidate.py
    role: Historical producer or adapter; future maintained correction must encode
      the represented antioxidant calculation stage
  - repository: CultureBotAI/ScaleupMech
    path: .temp/oa-20261213/cli275-postigo2021-complete-root-v1/build_candidate.py
    role: Historical producer or adapter; future maintained correction must encode
      the represented antioxidant calculation stage
  - repository: CultureBotAI/ScaleupMech
    path: .temp/oa-20261213/cli70-postigo2021-complete-root-v1/build_candidate.py
    role: Historical producer or adapter; future maintained correction must encode
      the represented antioxidant calculation stage
  - repository: CultureBotAI/ScaleupMech
    path: .temp/oa-20261213/g354-postigo2021-complete-root-v1/build_candidate.py
    role: Historical producer or adapter; future maintained correction must encode
      the represented antioxidant calculation stage
  - repository: CultureBotAI/ScaleupMech
    path: .temp/oa-20261213/g4-postigo2021-complete-root-v1/build_candidate.py
    role: Historical producer or adapter; future maintained correction must encode
      the represented antioxidant calculation stage
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/165
  normalization_reason: Major because the unsupported strain-dependent classification
    affects scientific result selection across six targets. Numeric transcriptions
    remain correct.
actions:
- action_id: A-F1
  description: Apply a bounded maintained twelve-label correction for the represented
    Trolox-equivalent stage, retaining exact source quantities and the distinction
    from raw measured responses.
  finding_ids:
  - F1
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: .temp/oa-20261213/cli1056-postigo2021-complete-root-v1/build_candidate.py
    role: Historical producer or adapter; future maintained correction must encode
      the represented antioxidant calculation stage
  - repository: CultureBotAI/ScaleupMech
    path: .temp/oa-20261213/cli1109-postigo2021-complete-root-v1/build_candidate.py
    role: Historical producer or adapter; future maintained correction must encode
      the represented antioxidant calculation stage
  - repository: CultureBotAI/ScaleupMech
    path: .temp/oa-20261213/cli275-postigo2021-complete-root-v1/build_candidate.py
    role: Historical producer or adapter; future maintained correction must encode
      the represented antioxidant calculation stage
  - repository: CultureBotAI/ScaleupMech
    path: .temp/oa-20261213/cli70-postigo2021-complete-root-v1/build_candidate.py
    role: Historical producer or adapter; future maintained correction must encode
      the represented antioxidant calculation stage
  - repository: CultureBotAI/ScaleupMech
    path: .temp/oa-20261213/g354-postigo2021-complete-root-v1/build_candidate.py
    role: Historical producer or adapter; future maintained correction must encode
      the represented antioxidant calculation stage
  - repository: CultureBotAI/ScaleupMech
    path: .temp/oa-20261213/g4-postigo2021-complete-root-v1/build_candidate.py
    role: Historical producer or adapter; future maintained correction must encode
      the represented antioxidant calculation stage
  acceptance_checks:
  - Verify all sixteen Table 5 Q1/Q2 positions use the supported convention; each
    single-strain/component reversion must fail a source-sensitive guard.
  - Retain all complete quantity objects, local source claims, comparison definitions,
    cultivation volumes and append-only existing histories. An exact inverse must
    recover every original target.
  - Protect four existing Q1/Q2 calculation controls, eight Table 5 Qt, four Table
    6 Qt and their separate local groups. Preserve both G4 Qt statements without recomputation.
  - Fresh issue checks, supported native previews and independent resolving review
    of all six affected targets are required. The separate issue164 finding also remains
    to be resolved before publication.
boundary_decisions:
- action: retain
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-cli70-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli275-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1056-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-cli1109-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g354-postigo2021-screen-to-lab-ethanol-scale-context
  - ScaleupMech:saccharomyces-cerevisiae-g520-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-s04-postigo2021-matured-ethanol-scale-transfer
  - ScaleupMech:saccharomyces-cerevisiae-g4-postigo2021-screen-to-lab-ethanol-scale-context
  rationale: Retain eight distinct strain records in a coherent bounded assay-classification
    cohort. The common analytical method does not justify merging biological identities,
    scales or repeated source occurrences.
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
limitations:
- This is complete coverage of the requested antioxidant classification question,
  but partial coverage of each record. It does not renew full scientific approval
  of eight records.
- REPORTED_CALCULATION here describes the explicitly calculated TEAC/Trolox-equivalent
  stage. Raw responses are measured; neither their absent numerical charges nor a
  new calibration conversion is reconstructed. The convention is not generalized to
  unrelated calibrated assays.
- Table 5 and Table 6 retain different statistical scopes. Repeated laboratory Qt
  occurrences are not extra independent cultures. No sum of rounded components or
  uncertainty propagation replaces source literals.
- The original G4 review and the issue164 adverse review remain immutable. This new
  issue165 F1 has no prior canonical finding occurrence and does not close issue164.
- The reviewer freshly read issue165 body/comments and the broader inventory metadata/titles,
  not a new full-backlog triage. Root owns the full admission guard and publication.
- No new source acquisition, source redistribution, supplementary-rights determination,
  native gate replay or public mutation was performed. The request retains the root
  optional-reader failure and successful alternative; it is not a reviewer command
  failure.
notes:
- Owned state is /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/postigo2021-issue165-original-independent-v1;
  repository root is /Users/marcin/agent-work/ScaleupMech/researcher-20261213. No
  auxiliary clone, full source copy, full mutant file or retry packet.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261229T144717Z-postigo2021-issue164-original-independent
  relationship: Separate open volatile-total finding; context only, not issue165 ancestry.
- repository: CultureBotAI/ScaleupMech
  review_id: 20261229T143153Z-g4-postigo2021-complete-independent
  relationship: Earlier G4 full observation retained; this later bounded review identifies
    an additional classification oversight.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/165
tags:
- postigo2021
- antioxidant-components
- bounded-scientific-review
```
