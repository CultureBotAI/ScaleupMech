# Independent scientific review of Pichia pastoris GS115-3.5K-P1-2 glycoside-hydrolase scale transfer

- Review: 20261213T123137Z-gs115-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T12:29:52.063139Z
- Finished UTC: 2026-12-13T12:31:37.799926Z
- Reviewer: Codex discover_yeast_fungal review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

No confirmed curation defect in this canonical record. Six observed analytical enzyme-activity results preserve Table 2 literals, original scaled units, uncertainty and unequal induction times; ten volume quantities preserve nominal, initial working/medium, inoculum and final-broth roles. Two source-attributed comparisons retain the three-scale scope without claiming every pair differs, statistical equivalence or volume-only causality. Source assay, uncertainty and timepoint ambiguities remain explicit. Reviewer native and attributed root integration gates passed on the held 33-record working tree.

## Scope And Provenance

Entire named maintained record and sole CREATE sidecar: 16 quantities, 3 conditions, 2 comparisons, all evidence placements, source restrictions and excluded arms. The canonical scope is complete; primary-source coverage is precisely bounded in the source evidence and limitations.

Selection: Exact requested target at held Git base 39cda4e9ba04f131ba4d15554410d7f64f7b1e64; canonical SHA256 b05a26b0acfd1189cc54f06a47224281f88a8662f91101dcf72a81ea712ee2ec; no sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 39cda4e9ba04f131ba4d15554410d7f64f7b1e64.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer | data/scale_transfers/pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.yaml | maintained | Pichia pastoris GS115-3.5K-P1-2 LXYL-P1-2 activity scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent retained-claim primary source assessment | passed | True | ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer | All 16 quantities and all retained scientific claims remain supported within the explicitly bounded independent primary-source coverage. |
| Canonical science and native CREATE continuity | passed | True | ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer | Requested canonical and input hashes match. Entire science is equal; sole authentic CREATE agrees with sidecar and native apply receipt. |
| Reviewer native corpus validation | passed | True | ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer | Reviewer actual exit 0; 33 records. |
| Root full integration gate | passed | True | ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer | Root actual exit 0; lint, 33 records, 231 passed, 3 skipped, 7 subtests in 20.25 s. |
| Root governed-artifact gate | passed | True | ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer | Root actual exit 0; 22 governed artifacts match the pin. |

## Scientific And Domain Assessments

### Producer identity and donor boundary

evidence: supported. Targets: ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.

The engineered GS115-3.5K-P1-2 derives from P. pastoris GS115 (Mut+) with pPIC3.5K-LXYL-P1-2 for intracellular expression. The longer activation/seed spelling is preserved as source variation. L. edodes is the gene donor, and prior taxane bioconversion volumes are not yeast production conditions.

### Volumes and production/seed boundaries

evidence: supported. Targets: ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.

All ten literals and roles are supported. Equipment sizes are explicit, only 10 L has an explicit 3.5-L initial working volume, larger 35/400-L medium amounts remain separate from 3.5/100-L seed doses, and ~55/~650-L final broths are separately typed. The 650-L quantity belongs to 136 h, not the selected 112-h assay. Seed-vessel capacities, percentages and initial amounts are not added into new volumes.

### Six exact activities and times

evidence: supported. Targets: ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.

The six table literals, numerical transcriptions and original scaled-unit headings match exactly. The first two cultures contribute peak observations at induction 176/168 h; the 1000-L entries are the selected 112-h point, explicitly excepted from the peak heading. Later 136-h activities are not substituted, and no total-fermentation duration is calculated.

### Endpoint and evidence classification

evidence: supported. Targets: ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.

OTHER denotes the source analytical enzyme activities per culture volume and dry-cell biomass, not cell biomass or protein mass. OBSERVED is acceptable for the experimentally assayed activity output with analytical normalization stated. The separate activity-to-protein-mass conversion and specific production calculations remain excluded. The source nM activity-unit definition and incomplete aliquot preparation are retained as unresolved assay limits.

### Medium and optimized control context

evidence: supported. Targets: ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.

FM22, glycerol and PTM4 descriptions, BMGY seed role, common optimized pressure/temperature/pH/DO/induction biomass and methanol policy, and scale-specific aeration/agitation ranges agree. Generic S3 5%/75-g/L defaults are explicitly overridden by optimized 1%/100-g/L settings. The dimensionally ambiguous v=V/m/t definition remains unresolved rather than corrected.

### Uncertainty and graphical scope

evidence: supported. Targets: ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.

The SD-versus-standard-error expansion conflict is preserved. Three parallel measurements or independent assays are not interpreted as three independent fermentation runs. The selected literal uncertainties come from Table 2; actual Figure 4/6 bars and Figure 5 absence of visible activity bars are described within their correct panels. No numerical interval was digitized.

### Observed transfer and comparisons

evidence: supported. Targets: ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.

The primary explicitly transfers the optimized culture policy across actual 10/100/1000-L cultivation and compares the two assay endpoints. Both OBSERVED_TRANSFER groupings and SOURCE_REPORTED_DIFFERENT are bounded to the three-scale set: 100 versus 10 L is nonsignificant, while the selected 1000-L result is reported higher. Different selected times are explicit; neither pairwise universal difference, equivalence nor scale-only causality is claimed.

### Exclusions and source conflicts

evidence: supported. Targets: ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.

The source 898 mg/L versus 898 g/L and figure-unit discrepancies are retained as context without adding protein-mass quantities. Other initial-biomass, DO, feeding and pressure arms; prior 10/30/200-L controls; flask fermentation; seed reactors; and downstream bioconversion are not mixed into the selected three-condition comparison.

### Evidence anchors and completeness

evidence: supported. Targets: ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.

The introduction paragraph, named Methods subsections, Results paragraph ordinals, Discussion paragraph 8, Table 2 footnotes, PDF page 7, and exact graphical references support the attached scope. Explicit gaps cover unreported working/final quantities, assay preparation, uncertainty/replication and causal comparability. No unverified strain accession, taxonomy mapping or PISCES resource is added.

### Article identity, licence and actual source coverage

provenance: supported. Targets: ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.

Article-specific CC BY 4.0 and source identity are verified. Explicit text/figure coverage supports retained claims; unavailable or uninspected material remains outside the verdict.

### Whole-record equality and authentic native CREATE

consistency: supported. Targets: ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.

All 16 complete quantity objects, every condition/comparison and all scientific context equal the independently source-reviewed input. The sole CREATE is authenticated by exact sidecar, inline metadata and root receipt.

### Fresh native and attributed root integration gates

schema: supported. Targets: ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.

Reviewer native validation passed 33 records. Root full/vendored executions completed actual exit 0 and their captured logs and fingerprints were independently inspected. These checks do not broaden the scientific scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-1 | https://doi.org/10.1038/srep18439; Introduction paragraph 3; Methods: Strain, Media and Fermenters; Shaking flask cultivation | supports | The engineered GS115-3.5K-P1-2 derives from P. pastoris GS115 (Mut+) with pPIC3.5K-LXYL-P1-2 for intracellular expression. The longer activation/seed spelling is preserved as source variation. L. edodes is the gene donor, and prior taxane bioconversion volumes are not yeast production conditions. |
| primary-2 | https://doi.org/10.1038/srep18439; Methods equipment list; Glycerol batch fermentation (S1); scale-up Results paragraph 1 | supports | All ten literals and roles are supported. Equipment sizes are explicit, only 10 L has an explicit 3.5-L initial working volume, larger 35/400-L medium amounts remain separate from 3.5/100-L seed doses, and ~55/~650-L final broths are separately typed. The 650-L quantity belongs to 136 h, not the selected 112-h assay. Seed-vessel capacities, percentages and initial amounts are not added into new volumes. |
| primary-3 | https://doi.org/10.1038/srep18439; Table 2 cells and footnotes b-c; PDF p.7; Results optimization and scale-up paragraphs | supports | The six table literals, numerical transcriptions and original scaled-unit headings match exactly. The first two cultures contribute peak observations at induction 176/168 h; the 1000-L entries are the selected 112-h point, explicitly excepted from the peak heading. Later 136-h activities are not substituted, and no total-fermentation duration is calculated. |
| primary-4 | https://doi.org/10.1038/srep18439; Methods: Biomass Measurement and Enzyme Assay; Other Calculations and Statistical Analysis | supports | OTHER denotes the source analytical enzyme activities per culture volume and dry-cell biomass, not cell biomass or protein mass. OBSERVED is acceptable for the experimentally assayed activity output with analytical normalization stated. The separate activity-to-protein-mass conversion and specific production calculations remain excluded. The source nM activity-unit definition and incomplete aliquot preparation are retained as unresolved assay limits. |
| primary-5 | https://doi.org/10.1038/srep18439; Methods: Strain, Media and Fermenters; S1-S3; HCDF Optimization and Scaling Up paragraph 2 | supports | FM22, glycerol and PTM4 descriptions, BMGY seed role, common optimized pressure/temperature/pH/DO/induction biomass and methanol policy, and scale-specific aeration/agitation ranges agree. Generic S3 5%/75-g/L defaults are explicitly overridden by optimized 1%/100-g/L settings. The dimensionally ambiguous v=V/m/t definition remains unresolved rather than corrected. |
| primary-6 | https://doi.org/10.1038/srep18439; Table 2 footnote b; Figures 4-6 and captions; statistical Methods final sentences | supports | The SD-versus-standard-error expansion conflict is preserved. Three parallel measurements or independent assays are not interpreted as three independent fermentation runs. The selected literal uncertainties come from Table 2; actual Figure 4/6 bars and Figure 5 absence of visible activity bars are described within their correct panels. No numerical interval was digitized. |
| primary-7 | https://doi.org/10.1038/srep18439; Scale-up Results paragraph 1; Methods optimized scale-up paragraph; Figure 6c caption | supports | The primary explicitly transfers the optimized culture policy across actual 10/100/1000-L cultivation and compares the two assay endpoints. Both OBSERVED_TRANSFER groupings and SOURCE_REPORTED_DIFFERENT are bounded to the three-scale set: 100 versus 10 L is nonsignificant, while the selected 1000-L result is reported higher. Different selected times are explicit; neither pairwise universal difference, equivalence nor scale-only causality is claimed. |
| primary-8 | https://doi.org/10.1038/srep18439; Discussion paragraph 8; Results scale-up paragraph; Figure 5f caption/axis; earlier optimization and historical controls | supports | The source 898 mg/L versus 898 g/L and figure-unit discrepancies are retained as context without adding protein-mass quantities. Other initial-biomass, DO, feeding and pressure arms; prior 10/30/200-L controls; flask fermentation; seed reactors; and downstream bioconversion are not mixed into the selected three-condition comparison. |
| primary-9 | https://doi.org/10.1038/srep18439; All 15 distinct evidence objects and repeated attachments | supports | The introduction paragraph, named Methods subsections, Results paragraph ordinals, Discussion paragraph 8, Table 2 footnotes, PDF page 7, and exact graphical references support the attached scope. Explicit gaps cover unreported working/final quantities, assay preparation, uncertainty/replication and causal comparability. No unverified strain accession, taxonomy mapping or PISCES resource is added. |
| rights-source | https://pmc-oa-opendata.s3.amazonaws.com/PMC4726300.1/PMC4726300.1.xml; Primary JATS full main scientific body, Tables 1–2 and metadata/permissions; original Figures 4–6; original PDF page 7 text | supports | Article identity and CC BY 4.0 were independently verified in NLM metadata and permissions. Primary JATS was 119062 bytes, SHA256 ed2f3a0c9131a6b09824ba13494e8ec990ced10138697fa1437914d7ca85ccac. All main scientific text, both complete tables and all six captions were independently read. Actual Figures 4, 5 and 6 were directly viewed: SHA256 3eb3e746c19284658536141a70c460604e8f2be0bebb422b3f66572120a95726; d0b20206cf00052901f17bb5c4654903b1b6edd9417ca125d413dc6c0728b0ad; 01ee2b6060bb85320f06ebe3c1a4acca041aae5fb082e9dd44795043bc353fde. Original PDF SHA256 dcd06185d53101460c9b467927186169f070c911fbf9d77c81921d75f2c03da6 was independently text-read only on page 7 for Table 2; no full-PDF or PDF visual coverage is claimed. These are earlier same-session independent readings documented in the captured private review, not newly acquired sources or library-publication attestations. |
| canonical-continuity | data/scale_transfers/pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.yaml; Entire record and sole CREATE sidecar history/records/pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer/2026-12-13T122506Z-codex-review-yanglinensis-bda1f6.yaml | supports | Exact canonical SHA256 b05a26b0acfd1189cc54f06a47224281f88a8662f91101dcf72a81ea712ee2ec matches the request. Every scientific field equals independently reviewed input SHA256 c35649d04c8d63477ba5df74f20f671edfed3eee1672e296fadb5e2a05a0da8e; only authentic CREATE history was added. All 16 complete quantities, 3 conditions, 2 comparisons and every evidence placement are unchanged. Inline and sidecar target, timestamp, CREATE type, summary and Yang author identity agree; root native apply receipt records actual exit 0. |
| private-context | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-gs115-draft-initial.json; Complete independent private assessment, quantity audit, source fingerprints and evidence-placement audit | context_only | Captured private review SHA256 df66e65bafb96b6b2608111c4fa3164eb1a3f30add44639b0069cda08e165c5e was a pass with limitations and no findings. It documents the independent primary-source reading supporting unchanged canonical science. This is the first canonical observation for the target; private prospective checks are not manufactured canonical predecessors or resolutions. |
| native-validation | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-gs115-sc-lager2-canonical-native.log | supports | Reviewer directly ran .venv/bin/scaleupmech validate during this two-record canonical review session after GS115 helper inspection. Actual exit 0; all 33 records validated, including native quantities, reference/name semantics and history. The same unchanged-corpus execution supports both sequential reviews. |
| full-suite | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-thirty-three-initial.log | supports | Root directly executed just check after all three CREATEs and observed process exit 0 in session 69266. Reviewer independently read the log and verified its SHA256 against the captured terminal receipt: lint passed; 33 records validated; 231 tests passed, 3 skipped and 7 subtests passed in 20.25 s. This is attributed root execution, not a reviewer-run full suite. |
| vendored | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-vendored-thirty-three-initial.log | supports | Root directly executed just check-vendored and observed process exit 0 in session 26112. Reviewer independently read the complete log and verified its SHA256 against the terminal receipt: all 22 governed artifacts match the pinned revision. |

## Limits And Additional Notes

- Source SD/standard-error wording, assay preparation, nM unit notation and methanol-rate dimensional ambiguity remain unresolved.
- Different induction times, seed arrangements and physical control ranges limit causal comparison; analytical replicates do not establish independent culture reproducibility.
- All main scientific text and both tables were read via primary JATS. Figures 4-6 were actually viewed; Figures 1-3 artwork was not viewed and supplies no selected endpoint. PDF reading was limited to text on page 7, not full-PDF visual inspection.
- No external earlier-method reference, raw dataset or supplemental file was independently acquired. No recalculation, unit conversion, point digitization or model fitting occurred.
- The selected culture activities remain analytical outcomes, distinct from separately calculated protein masses. Source nM activity-unit notation and SD/standard-error wording are preserved without repair.
- Source fingerprints and source-reading times come from this reviewer’s earlier independent same-session assessment; present work freshly verifies canonical science and CREATE. No new source files, source-library calls, Git changes or scientific-record edits were performed.
- The review covers these exact held working-tree bytes. Root full/vendored executions are explicitly attributed and do not establish other-record scientific support, hosted checks, future publication or merge.
- This is the first canonical scientific observation for this target. The earlier independent private pass is context only; there is no canonical previous_occurrence or resolved finding.
- An ignored-inclusive search of reviews/structured for both exact GS115 and SC-Lager2 target slugs found no earlier canonical bundle before these saves. Scientific records, histories, source files, Git and library state were not changed by this reviewer.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T123137Z-gs115-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent scientific review of Pichia pastoris GS115-3.5K-P1-2 glycoside-hydrolase
  scale transfer
started_at: '2026-12-13T12:29:52.063139Z'
finished_at: '2026-12-13T12:31:37.799926Z'
reviewer:
  identity: Codex discover_yeast_fungal review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: Yang (/root/review_yanglinensis) authored the prospective scientific
    input; root executed native CREATE with that author attribution. This reviewer
    authored neither science nor history. It independently read the primary sources
    and relevant actual graphics, assessed the frozen input, and now freshly inspects
    exact canonical science and CREATE provenance.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: No confirmed curation defect in this canonical record. Six observed analytical
  enzyme-activity results preserve Table 2 literals, original scaled units, uncertainty
  and unequal induction times; ten volume quantities preserve nominal, initial working/medium,
  inoculum and final-broth roles. Two source-attributed comparisons retain the three-scale
  scope without claiming every pair differs, statistical equivalence or volume-only
  causality. Source assay, uncertainty and timepoint ambiguities remain explicit.
  Reviewer native and attributed root integration gates passed on the held 33-record
  working tree.
source:
  git_revision: 39cda4e9ba04f131ba4d15554410d7f64f7b1e64
  state: working_tree
  inputs:
  - path: .temp/oa-20261213/check-thirty-three-initial.log
    sha256: c75738d331e6ab47be6a3a8ba7cf30db37f8ff91ba7dd657bea82f1795ada641
    role: context
  - path: .temp/oa-20261213/check-vendored-thirty-three-initial.log
    sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
    role: context
  - path: .temp/oa-20261213/pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.json
    sha256: c35649d04c8d63477ba5df74f20f671edfed3eee1672e296fadb5e2a05a0da8e
    role: context
  - path: .temp/oa-20261213/review-gs115-draft-initial.json
    sha256: df66e65bafb96b6b2608111c4fa3164eb1a3f30add44639b0069cda08e165c5e
    role: context
  - path: .temp/oa-20261213/thirty-three-gates-terminal-receipt.json
    sha256: b3964d83c95b40f610d8ded315196c2b32b4d58f7f682d8f0df29f0629d2c54c
    role: context
  - path: .temp/oa-20261213/thirty-three-native-apply-receipts.json
    sha256: 28fed32beb160b07fd788749cc4bbfab738b714bea7cd4401984d872cb1fd2a8
    role: context
  - path: data/scale_transfers/pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.yaml
    sha256: b05a26b0acfd1189cc54f06a47224281f88a8662f91101dcf72a81ea712ee2ec
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer/2026-12-13T122506Z-codex-review-yanglinensis-bda1f6.yaml
    sha256: ed05263629c08d925b676ca4c1c7008f6fb691a7a6dc1b705a4f0563ed5bdc6f
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: 'Entire named maintained record and sole CREATE sidecar: 16 quantities,
    3 conditions, 2 comparisons, all evidence placements, source restrictions and
    excluded arms. The canonical scope is complete; primary-source coverage is precisely
    bounded in the source evidence and limitations.'
  selection: Exact requested target at held Git base 39cda4e9ba04f131ba4d15554410d7f64f7b1e64;
    canonical SHA256 b05a26b0acfd1189cc54f06a47224281f88a8662f91101dcf72a81ea712ee2ec;
    no sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  exclusions:
  - target: Other 32 records and future versions
    reason: Corpus validation does not confer scientific support on other records
      or later bytes.
  - target: Unselected optimization/historical controls, seed cultures as comparison
      arms, prior bioconversion and calculated protein mass/rates
    reason: They do not supply the selected six activity outcomes. Figures 1–3 artwork,
      external earlier-method papers and supplemental files were not independently
      inspected.
targets:
- target_id: ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  path: data/scale_transfers/pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.yaml
  label: Pichia pastoris GS115-3.5K-P1-2 LXYL-P1-2 activity scale transfer
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-support
  name: Independent retained-claim primary source assessment
  status: passed
  required: true
  summary: All 16 quantities and all retained scientific claims remain supported within
    the explicitly bounded independent primary-source coverage.
  target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  evidence_ids:
  - primary-1
  - primary-2
  - primary-3
  - primary-4
  - primary-5
  - primary-6
  - primary-7
  - primary-8
  - primary-9
  - rights-source
- check_id: application
  name: Canonical science and native CREATE continuity
  status: passed
  required: true
  summary: Requested canonical and input hashes match. Entire science is equal; sole
    authentic CREATE agrees with sidecar and native apply receipt.
  target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  evidence_ids:
  - canonical-continuity
  - private-context
- check_id: native-validation
  name: Reviewer native corpus validation
  command: .venv/bin/scaleupmech validate
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Reviewer actual exit 0; 33 records.
  target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  evidence_ids:
  - native-validation
  scope_note: Reviewer native and root integration executions are separately attributed.
    The common native execution is reused across these sequential reviews of unchanged
    corpus bytes; no hosted or other-record scientific verdict is asserted.
- check_id: full-suite
  name: Root full integration gate
  command: just check
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit 0; lint, 33 records, 231 passed, 3 skipped, 7 subtests
    in 20.25 s.
  target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  evidence_ids:
  - full-suite
  scope_note: Reviewer native and root integration executions are separately attributed.
    The common native execution is reused across these sequential reviews of unchanged
    corpus bytes; no hosted or other-record scientific verdict is asserted.
- check_id: vendored
  name: Root governed-artifact gate
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit 0; 22 governed artifacts match the pin.
  target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  evidence_ids:
  - vendored
  scope_note: Reviewer native and root integration executions are separately attributed.
    The common native execution is reused across these sequential reviews of unchanged
    corpus bytes; no hosted or other-record scientific verdict is asserted.
evidence:
- evidence_id: primary-1
  kind: primary_source
  reference: https://doi.org/10.1038/srep18439
  locator: 'Introduction paragraph 3; Methods: Strain, Media and Fermenters; Shaking
    flask cultivation'
  accessed_at: '2026-12-13T12:13:45.047487Z'
  support: supports
  summary: The engineered GS115-3.5K-P1-2 derives from P. pastoris GS115 (Mut+) with
    pPIC3.5K-LXYL-P1-2 for intracellular expression. The longer activation/seed spelling
    is preserved as source variation. L. edodes is the gene donor, and prior taxane
    bioconversion volumes are not yeast production conditions.
- evidence_id: primary-2
  kind: primary_source
  reference: https://doi.org/10.1038/srep18439
  locator: Methods equipment list; Glycerol batch fermentation (S1); scale-up Results
    paragraph 1
  accessed_at: '2026-12-13T12:13:45.047487Z'
  support: supports
  summary: All ten literals and roles are supported. Equipment sizes are explicit,
    only 10 L has an explicit 3.5-L initial working volume, larger 35/400-L medium
    amounts remain separate from 3.5/100-L seed doses, and ~55/~650-L final broths
    are separately typed. The 650-L quantity belongs to 136 h, not the selected 112-h
    assay. Seed-vessel capacities, percentages and initial amounts are not added into
    new volumes.
- evidence_id: primary-3
  kind: primary_source
  reference: https://doi.org/10.1038/srep18439
  locator: Table 2 cells and footnotes b-c; PDF p.7; Results optimization and scale-up
    paragraphs
  accessed_at: '2026-12-13T12:13:45.047487Z'
  support: supports
  summary: The six table literals, numerical transcriptions and original scaled-unit
    headings match exactly. The first two cultures contribute peak observations at
    induction 176/168 h; the 1000-L entries are the selected 112-h point, explicitly
    excepted from the peak heading. Later 136-h activities are not substituted, and
    no total-fermentation duration is calculated.
- evidence_id: primary-4
  kind: primary_source
  reference: https://doi.org/10.1038/srep18439
  locator: 'Methods: Biomass Measurement and Enzyme Assay; Other Calculations and
    Statistical Analysis'
  accessed_at: '2026-12-13T12:13:45.047487Z'
  support: supports
  summary: OTHER denotes the source analytical enzyme activities per culture volume
    and dry-cell biomass, not cell biomass or protein mass. OBSERVED is acceptable
    for the experimentally assayed activity output with analytical normalization stated.
    The separate activity-to-protein-mass conversion and specific production calculations
    remain excluded. The source nM activity-unit definition and incomplete aliquot
    preparation are retained as unresolved assay limits.
- evidence_id: primary-5
  kind: primary_source
  reference: https://doi.org/10.1038/srep18439
  locator: 'Methods: Strain, Media and Fermenters; S1-S3; HCDF Optimization and Scaling
    Up paragraph 2'
  accessed_at: '2026-12-13T12:13:45.047487Z'
  support: supports
  summary: FM22, glycerol and PTM4 descriptions, BMGY seed role, common optimized
    pressure/temperature/pH/DO/induction biomass and methanol policy, and scale-specific
    aeration/agitation ranges agree. Generic S3 5%/75-g/L defaults are explicitly
    overridden by optimized 1%/100-g/L settings. The dimensionally ambiguous v=V/m/t
    definition remains unresolved rather than corrected.
- evidence_id: primary-6
  kind: primary_source
  reference: https://doi.org/10.1038/srep18439
  locator: Table 2 footnote b; Figures 4-6 and captions; statistical Methods final
    sentences
  accessed_at: '2026-12-13T12:13:45.047487Z'
  support: supports
  summary: The SD-versus-standard-error expansion conflict is preserved. Three parallel
    measurements or independent assays are not interpreted as three independent fermentation
    runs. The selected literal uncertainties come from Table 2; actual Figure 4/6
    bars and Figure 5 absence of visible activity bars are described within their
    correct panels. No numerical interval was digitized.
- evidence_id: primary-7
  kind: primary_source
  reference: https://doi.org/10.1038/srep18439
  locator: Scale-up Results paragraph 1; Methods optimized scale-up paragraph; Figure
    6c caption
  accessed_at: '2026-12-13T12:13:45.047487Z'
  support: supports
  summary: 'The primary explicitly transfers the optimized culture policy across actual
    10/100/1000-L cultivation and compares the two assay endpoints. Both OBSERVED_TRANSFER
    groupings and SOURCE_REPORTED_DIFFERENT are bounded to the three-scale set: 100
    versus 10 L is nonsignificant, while the selected 1000-L result is reported higher.
    Different selected times are explicit; neither pairwise universal difference,
    equivalence nor scale-only causality is claimed.'
- evidence_id: primary-8
  kind: primary_source
  reference: https://doi.org/10.1038/srep18439
  locator: Discussion paragraph 8; Results scale-up paragraph; Figure 5f caption/axis;
    earlier optimization and historical controls
  accessed_at: '2026-12-13T12:13:45.047487Z'
  support: supports
  summary: The source 898 mg/L versus 898 g/L and figure-unit discrepancies are retained
    as context without adding protein-mass quantities. Other initial-biomass, DO,
    feeding and pressure arms; prior 10/30/200-L controls; flask fermentation; seed
    reactors; and downstream bioconversion are not mixed into the selected three-condition
    comparison.
- evidence_id: primary-9
  kind: primary_source
  reference: https://doi.org/10.1038/srep18439
  locator: All 15 distinct evidence objects and repeated attachments
  accessed_at: '2026-12-13T12:13:45.047487Z'
  support: supports
  summary: The introduction paragraph, named Methods subsections, Results paragraph
    ordinals, Discussion paragraph 8, Table 2 footnotes, PDF page 7, and exact graphical
    references support the attached scope. Explicit gaps cover unreported working/final
    quantities, assay preparation, uncertainty/replication and causal comparability.
    No unverified strain accession, taxonomy mapping or PISCES resource is added.
- evidence_id: rights-source
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC4726300.1/PMC4726300.1.xml
  locator: Primary JATS full main scientific body, Tables 1–2 and metadata/permissions;
    original Figures 4–6; original PDF page 7 text
  accessed_at: '2026-12-13T12:13:45.047487Z'
  support: supports
  summary: 'Article identity and CC BY 4.0 were independently verified in NLM metadata
    and permissions. Primary JATS was 119062 bytes, SHA256 ed2f3a0c9131a6b09824ba13494e8ec990ced10138697fa1437914d7ca85ccac.
    All main scientific text, both complete tables and all six captions were independently
    read. Actual Figures 4, 5 and 6 were directly viewed: SHA256 3eb3e746c19284658536141a70c460604e8f2be0bebb422b3f66572120a95726;
    d0b20206cf00052901f17bb5c4654903b1b6edd9417ca125d413dc6c0728b0ad; 01ee2b6060bb85320f06ebe3c1a4acca041aae5fb082e9dd44795043bc353fde.
    Original PDF SHA256 dcd06185d53101460c9b467927186169f070c911fbf9d77c81921d75f2c03da6
    was independently text-read only on page 7 for Table 2; no full-PDF or PDF visual
    coverage is claimed. These are earlier same-session independent readings documented
    in the captured private review, not newly acquired sources or library-publication
    attestations.'
- evidence_id: canonical-continuity
  kind: record_content
  reference: data/scale_transfers/pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer.yaml
  locator: Entire record and sole CREATE sidecar history/records/pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer/2026-12-13T122506Z-codex-review-yanglinensis-bda1f6.yaml
  accessed_at: '2026-12-13T12:31:37.799926Z'
  support: supports
  summary: Exact canonical SHA256 b05a26b0acfd1189cc54f06a47224281f88a8662f91101dcf72a81ea712ee2ec
    matches the request. Every scientific field equals independently reviewed input
    SHA256 c35649d04c8d63477ba5df74f20f671edfed3eee1672e296fadb5e2a05a0da8e; only
    authentic CREATE history was added. All 16 complete quantities, 3 conditions,
    2 comparisons and every evidence placement are unchanged. Inline and sidecar target,
    timestamp, CREATE type, summary and Yang author identity agree; root native apply
    receipt records actual exit 0.
- evidence_id: private-context
  kind: prior_review
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-gs115-draft-initial.json
  locator: Complete independent private assessment, quantity audit, source fingerprints
    and evidence-placement audit
  accessed_at: '2026-12-13T12:31:37.799926Z'
  support: context_only
  summary: Captured private review SHA256 df66e65bafb96b6b2608111c4fa3164eb1a3f30add44639b0069cda08e165c5e
    was a pass with limitations and no findings. It documents the independent primary-source
    reading supporting unchanged canonical science. This is the first canonical observation
    for the target; private prospective checks are not manufactured canonical predecessors
    or resolutions.
- evidence_id: native-validation
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-gs115-sc-lager2-canonical-native.log
  accessed_at: '2026-12-13T12:31:37.799926Z'
  support: supports
  summary: Reviewer directly ran .venv/bin/scaleupmech validate during this two-record
    canonical review session after GS115 helper inspection. Actual exit 0; all 33
    records validated, including native quantities, reference/name semantics and history.
    The same unchanged-corpus execution supports both sequential reviews.
- evidence_id: full-suite
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-thirty-three-initial.log
  accessed_at: '2026-12-13T12:31:37.799926Z'
  support: supports
  summary: 'Root directly executed just check after all three CREATEs and observed
    process exit 0 in session 69266. Reviewer independently read the log and verified
    its SHA256 against the captured terminal receipt: lint passed; 33 records validated;
    231 tests passed, 3 skipped and 7 subtests passed in 20.25 s. This is attributed
    root execution, not a reviewer-run full suite.'
- evidence_id: vendored
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-vendored-thirty-three-initial.log
  accessed_at: '2026-12-13T12:31:37.799926Z'
  support: supports
  summary: 'Root directly executed just check-vendored and observed process exit 0
    in session 26112. Reviewer independently read the complete log and verified its
    SHA256 against the terminal receipt: all 22 governed artifacts match the pinned
    revision.'
assessments:
- assessment_id: primary-1
  area: evidence
  topic: Producer identity and donor boundary
  outcome: supported
  summary: The engineered GS115-3.5K-P1-2 derives from P. pastoris GS115 (Mut+) with
    pPIC3.5K-LXYL-P1-2 for intracellular expression. The longer activation/seed spelling
    is preserved as source variation. L. edodes is the gene donor, and prior taxane
    bioconversion volumes are not yeast production conditions.
  target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  evidence_ids:
  - primary-1
- assessment_id: primary-2
  area: evidence
  topic: Volumes and production/seed boundaries
  outcome: supported
  summary: All ten literals and roles are supported. Equipment sizes are explicit,
    only 10 L has an explicit 3.5-L initial working volume, larger 35/400-L medium
    amounts remain separate from 3.5/100-L seed doses, and ~55/~650-L final broths
    are separately typed. The 650-L quantity belongs to 136 h, not the selected 112-h
    assay. Seed-vessel capacities, percentages and initial amounts are not added into
    new volumes.
  target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  evidence_ids:
  - primary-2
- assessment_id: primary-3
  area: evidence
  topic: Six exact activities and times
  outcome: supported
  summary: The six table literals, numerical transcriptions and original scaled-unit
    headings match exactly. The first two cultures contribute peak observations at
    induction 176/168 h; the 1000-L entries are the selected 112-h point, explicitly
    excepted from the peak heading. Later 136-h activities are not substituted, and
    no total-fermentation duration is calculated.
  target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  evidence_ids:
  - primary-3
- assessment_id: primary-4
  area: evidence
  topic: Endpoint and evidence classification
  outcome: supported
  summary: OTHER denotes the source analytical enzyme activities per culture volume
    and dry-cell biomass, not cell biomass or protein mass. OBSERVED is acceptable
    for the experimentally assayed activity output with analytical normalization stated.
    The separate activity-to-protein-mass conversion and specific production calculations
    remain excluded. The source nM activity-unit definition and incomplete aliquot
    preparation are retained as unresolved assay limits.
  target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  evidence_ids:
  - primary-4
- assessment_id: primary-5
  area: evidence
  topic: Medium and optimized control context
  outcome: supported
  summary: FM22, glycerol and PTM4 descriptions, BMGY seed role, common optimized
    pressure/temperature/pH/DO/induction biomass and methanol policy, and scale-specific
    aeration/agitation ranges agree. Generic S3 5%/75-g/L defaults are explicitly
    overridden by optimized 1%/100-g/L settings. The dimensionally ambiguous v=V/m/t
    definition remains unresolved rather than corrected.
  target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  evidence_ids:
  - primary-5
- assessment_id: primary-6
  area: evidence
  topic: Uncertainty and graphical scope
  outcome: supported
  summary: The SD-versus-standard-error expansion conflict is preserved. Three parallel
    measurements or independent assays are not interpreted as three independent fermentation
    runs. The selected literal uncertainties come from Table 2; actual Figure 4/6
    bars and Figure 5 absence of visible activity bars are described within their
    correct panels. No numerical interval was digitized.
  target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  evidence_ids:
  - primary-6
- assessment_id: primary-7
  area: evidence
  topic: Observed transfer and comparisons
  outcome: supported
  summary: 'The primary explicitly transfers the optimized culture policy across actual
    10/100/1000-L cultivation and compares the two assay endpoints. Both OBSERVED_TRANSFER
    groupings and SOURCE_REPORTED_DIFFERENT are bounded to the three-scale set: 100
    versus 10 L is nonsignificant, while the selected 1000-L result is reported higher.
    Different selected times are explicit; neither pairwise universal difference,
    equivalence nor scale-only causality is claimed.'
  target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  evidence_ids:
  - primary-7
- assessment_id: primary-8
  area: evidence
  topic: Exclusions and source conflicts
  outcome: supported
  summary: The source 898 mg/L versus 898 g/L and figure-unit discrepancies are retained
    as context without adding protein-mass quantities. Other initial-biomass, DO,
    feeding and pressure arms; prior 10/30/200-L controls; flask fermentation; seed
    reactors; and downstream bioconversion are not mixed into the selected three-condition
    comparison.
  target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  evidence_ids:
  - primary-8
- assessment_id: primary-9
  area: evidence
  topic: Evidence anchors and completeness
  outcome: supported
  summary: The introduction paragraph, named Methods subsections, Results paragraph
    ordinals, Discussion paragraph 8, Table 2 footnotes, PDF page 7, and exact graphical
    references support the attached scope. Explicit gaps cover unreported working/final
    quantities, assay preparation, uncertainty/replication and causal comparability.
    No unverified strain accession, taxonomy mapping or PISCES resource is added.
  target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  evidence_ids:
  - primary-9
- assessment_id: rights
  area: provenance
  topic: Article identity, licence and actual source coverage
  outcome: supported
  summary: Article-specific CC BY 4.0 and source identity are verified. Explicit text/figure
    coverage supports retained claims; unavailable or uninspected material remains
    outside the verdict.
  target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  evidence_ids:
  - rights-source
- assessment_id: canonical
  area: consistency
  topic: Whole-record equality and authentic native CREATE
  outcome: supported
  summary: All 16 complete quantity objects, every condition/comparison and all scientific
    context equal the independently source-reviewed input. The sole CREATE is authenticated
    by exact sidecar, inline metadata and root receipt.
  target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  evidence_ids:
  - canonical-continuity
  - private-context
  - native-validation
- assessment_id: gates
  area: schema
  topic: Fresh native and attributed root integration gates
  outcome: supported
  summary: Reviewer native validation passed 33 records. Root full/vendored executions
    completed actual exit 0 and their captured logs and fingerprints were independently
    inspected. These checks do not broaden the scientific scope.
  target_ids:
  - ScaleupMech:pichia-pastoris-gs115-3-5k-p1-2-glycoside-hydrolase-scale-transfer
  evidence_ids:
  - native-validation
  - full-suite
  - vendored
findings: []
actions: []
limitations:
- Source SD/standard-error wording, assay preparation, nM unit notation and methanol-rate
  dimensional ambiguity remain unresolved.
- Different induction times, seed arrangements and physical control ranges limit causal
  comparison; analytical replicates do not establish independent culture reproducibility.
- All main scientific text and both tables were read via primary JATS. Figures 4-6
  were actually viewed; Figures 1-3 artwork was not viewed and supplies no selected
  endpoint. PDF reading was limited to text on page 7, not full-PDF visual inspection.
- No external earlier-method reference, raw dataset or supplemental file was independently
  acquired. No recalculation, unit conversion, point digitization or model fitting
  occurred.
- The selected culture activities remain analytical outcomes, distinct from separately
  calculated protein masses. Source nM activity-unit notation and SD/standard-error
  wording are preserved without repair.
- Source fingerprints and source-reading times come from this reviewer’s earlier independent
  same-session assessment; present work freshly verifies canonical science and CREATE.
  No new source files, source-library calls, Git changes or scientific-record edits
  were performed.
- The review covers these exact held working-tree bytes. Root full/vendored executions
  are explicitly attributed and do not establish other-record scientific support,
  hosted checks, future publication or merge.
notes:
- This is the first canonical scientific observation for this target. The earlier
  independent private pass is context only; there is no canonical previous_occurrence
  or resolved finding.
- An ignored-inclusive search of reviews/structured for both exact GS115 and SC-Lager2
  target slugs found no earlier canonical bundle before these saves. Scientific records,
  histories, source files, Git and library state were not changed by this reviewer.
links:
- https://doi.org/10.1038/srep18439
- https://pmc-oa-opendata.s3.amazonaws.com/PMC4726300.1/PMC4726300.1.xml
tags:
- independent
- scientific-review
- first-canonical-review
- graphics-inspected
```
