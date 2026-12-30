# Independent scientific review of Bacillus subtilis CW-S cultivation scale transfer

- Review: 20261213T092755Z-cw-s-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T09:25:35Z
- Finished UTC: 2026-12-13T09:27:55Z
- Reviewer: Codex independent review agent (/root/review_yanglinensis) (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

No confirmed curation defect. The three observed cultivation results, separate CCD prediction, source-labelled volumes and seed boundary are supported. Maximum-versus-mean aggregation, unresolved liquid volumes, non-CCD settings and numerical uncertainty remain explicit. Native validation passed ten records; completed root integration logs were inspected.

## Scope And Provenance

Complete CW-S canonical record: identity, three conditions, four measurements, one observed comparison, all evidence/limitations/gaps and CREATE history, with primary text and selected supplementary T2/T5/F9 evidence.

Selection: Exact newly created data/scale_transfers/bacillus-subtilis-cw-s-scale-transfer.yaml at held Git base 457b42b3f250f20b78114d6812b25f15382b8652.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 457b42b3f250f20b78114d6812b25f15382b8652.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:bacillus-subtilis-cw-s-scale-transfer | data/scale_transfers/bacillus-subtilis-cw-s-scale-transfer.yaml | maintained | Bacillus subtilis CW-S viable-cell production at laboratory, pilot and industrial scales |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary and selected supplement review | passed | True | ScaleupMech:bacillus-subtilis-cw-s-scale-transfer | Read the complete canonical record and all retained evidence claims; compare primary identity, validation, assay, medium, controls, volume wording, licence and selected supplement tables/caption. Initial draft review was performed independently before CREATE; the same source boundaries were rechecked for this canonical assessment. No confirmed defect. |
| Direct native schema, identity, references and history validation | passed | True | ScaleupMech:bacillus-subtilis-cw-s-scale-transfer | Reviewer observed exit 0 and ten validated scale-transfer records. |
| Completed root integration gate | passed | True | ScaleupMech:bacillus-subtilis-cw-s-scale-transfer | Root-observed terminal exit 0 and independently inspected complete log: ten records, 231 passed, three skipped, seven subtests passed in 18.78 s. |
| Completed root governed-artifact gate | passed | True | ScaleupMech:bacillus-subtilis-cw-s-scale-transfer | Root-observed terminal exit 0 and independently inspected complete log: 22 governed artifacts match the pin. |

## Scientific And Domain Assessments

### Source organism and strain

identity: supported. Targets: ScaleupMech:bacillus-subtilis-cw-s-scale-transfer.

The reported CW-S identity is preserved without inferred taxonomy or accession-to-strain mapping.

### Observed validation versus modeled response

quantity: supported. Targets: ScaleupMech:bacillus-subtilis-cw-s-scale-transfer.

All four exact quantity transcriptions and evidence levels match. Only the three observed results enter the scale comparison. The laboratory maximum is not relabelled as a mean.

### Production and seed boundaries

scope: supported. Targets: ScaleupMech:bacillus-subtilis-cw-s-scale-transfer.

The three source labels retain unspecified volume kind. The 30-L seed vessel is excluded as a production outcome and no working volume is manufactured.

### Basal medium and transferred control scope

evidence: supported. Targets: ScaleupMech:bacillus-subtilis-cw-s-scale-transfer.

BS10 and the reported optimum are retained with explicit unresolved final non-CCD settings; seed and formulation recipes are not substituted.

### Culturable-cell measurement and uncertainty

evidence: supported. Targets: ScaleupMech:bacillus-subtilis-cw-s-scale-transfer.

Spread-plate CFU/mL is the supported basis. No spore-specific or dry-mass claim is introduced; training or storage uncertainty is not assigned to validation literals.

### Source-supported transfer with limitations

scope: supported. Targets: ScaleupMech:bacillus-subtilis-cw-s-scale-transfer.

Actual condition/measurement IDs are referenced and prediction excluded. SOURCE_REPORTED_DIFFERENT reflects the direct source comparison while explicit aggregation/control limits prevent an isolated scale-effect or equivalence claim.

### Attribution, rights and native history

provenance: supported. Targets: ScaleupMech:bacillus-subtilis-cw-s-scale-transfer.

Primary citation/licence and selected supplement scope are verified. The CREATE sidecar is correctly attributed and the target is bound to actual inspected hashes.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| identity | https://www.nature.com/articles/s41598-022-15366-5; Title; Results: Morphological, biochemical, and molecular identification of CW-S; Methods: Isolation of Bacillus subtilis (Strain: CW-S) | supports | The primary paper identifies CW-S from wheat-field rhizospheric soil and uses that label in production validation. The record preserves the reported species/strain and adds no taxon mapping or collection identifier. |
| verification | https://www.nature.com/articles/s41598-022-15366-5; Results: Verification test, both paragraphs; Methods: Model validation; Abstract | supports | Experimental laboratory concentration is 9.84 × 10^8 CFU/mL; pilot and industrial three-run means are 2.05 × 10^9 and 2.01 × 10^9 CFU/mL. The separate CCD prediction is 9.78 × 10^8 CFU/mL. The stated optimum is 35 °C, 32 h, pH 7.5 and 250 rpm and is transferred to the larger runs. Laboratory maximum wording is distinct from the explicit larger-run means; numerical uncertainty is absent from those validation statements. |
| medium-controls | https://www.nature.com/articles/s41598-022-15366-5; Results: Medium selection for submerged culture in bioreactors; Methods: Culture media for growth in submerged bioreactors; Seed culture preparation; PBD and RSM subsections | supports | BS10 is selected for subsequent studies. The basal molasses/urea recipe and five common supplements match the record. PBD varies carbon/nitrogen percentages, aeration and inoculum; CCD selects four other factors. Final fixed non-CCD levels are not independently restated for each verification run. Seed LB and formulation additives remain separate. |
| volume-assay | https://www.nature.com/articles/s41598-022-15366-5; Methods: Bioreactors; Analytical techniques and quality control; Results: Verification test | supports | The source gives FUS-10 L, V1:300 L and V2:3000 L equipment/scale labels without explicit working-liquid classification in the inspected text. Production enumeration uses serial dilution and DM-agar spread plating, incubated at 35 °C for 48 h. This supports CFU/mL, not a dry-mass or explicitly heat-selected spore endpoint. |
| supplement-training | https://static-content.springer.com/esm/art:10.1038%2Fs41598-022-15366-5/MediaObjects/41598_2022_15366_MOESM1_ESM.pdf; Supplementary Table T2, printed page IV; Table T5, printed page VI; title/authorship page I | supports | T2 describes CCD responses with CFU ± SD (n=3), including a numerically matching 9.84 training response. T5 lists actual and predicted CCD values. Neither table independently identifies that training SD as uncertainty for the separately described validation result or supplies pilot/industrial replicate values. Public PDF bytes were read in memory and text extracted directly; no source snapshot was saved by this reviewer. |
| supplement-seed | https://static-content.springer.com/esm/art:10.1038%2Fs41598-022-15366-5/MediaObjects/41598_2022_15366_MOESM1_ESM.pdf; Supplementary Figure F9 caption, printed page 13, labels A–D | supports | The caption labels laboratory 10 L, seed-culture 30 L, pilot 300 L and industrial 3000 L equipment. The seed vessel is distinct from the three production outcomes. This is caption inspection; no working-volume inference or figure digitization was performed. |
| rights | https://www.nature.com/articles/s41598-022-15366-5; Rights and permissions; bibliographic citation; linked Supplementary Information title and selected T2/T5/F9 captions | supports | Publisher citation matches Abuhena et al. (2022), Scientific Reports 12, 11153 and DOI 10.1038/s41598-022-15366-5. CC BY 4.0 is explicit, with images/third-party material included unless credited otherwise. Matching supplement authorship and inspected sections show no separate exception. |
| canonical-history | data/scale_transfers/bacillus-subtilis-cw-s-scale-transfer.yaml; Entire canonical record and CREATE sidecar history/records/bacillus-subtilis-cw-s-scale-transfer/2026-12-13T092457Z-codex-discover-bacterial-188800.yaml | supports | Read the entire canonical record and sidecar. Scientific content exactly matches the independently pre-reviewed draft; CREATE is the only addition. The sidecar names the correct target and AI actor codex-discover-bacterial, GPT-Rosalind, Codex at 2026-12-13T09:24:57Z. Actual input hashes are captured by the canonical inspect helper. |
| native-log | .temp/oa-20261213/review-cws-native.log; Reviewer-run native validator output | supports | Direct uv run --locked scaleupmech validate with UV_CACHE_DIR=.temp/uv-cache exited 0 and validated ten records, including this target and its CREATE history. |
| full-log | .temp/oa-20261213/check-cw-s.log; Complete retained command output | supports | Root observed terminal exit 0; this reviewer read the complete log. Lint passed, ten records validated, 231 tests passed, three skipped and seven subtests passed in 18.78 s. |
| vendored-log | .temp/oa-20261213/check-vendored-cw-s.log; Complete retained command output | supports | Root observed terminal exit 0; this reviewer read the complete log. All 22 governed artifacts match the pinned claw revision. |

## Limits And Additional Notes

- Working, initial-medium, absolute inoculum and final-broth amounts are not established by the selected volume labels. Final fixed non-CCD settings and detailed run-specific sampling/controls remain unresolved.
- Laboratory maximum wording differs from the larger-scale three-run averages. No validation SD is borrowed from CCD training or storage data, and no ratios, unit conversions or numerical uncertainty are newly calculated.
- This reviewer read the public publisher page and original supplementary PDF bytes in memory. No locally retained source snapshot hash or successful shared-library publication is asserted; root owns serialized source acquisition/registration.
- Supplementary T2/T5 and F9 caption were inspected directly. The F4 schematic was not visually inspected by this reviewer; no retained claim relies on extracting its graphical content.
- The complete suite/vendored terminal exits were observed by root and their logs independently inspected here. Direct native validation covers ten records; this scientific verdict covers only CW-S. Three tests were skipped; future hosted checks and exact pushed-head review remain separate.
- No iModulonDB assessment applies to these cultivation claims. No verified PISCES resource is claimed; this is not an exhaustive absence finding.
- This review did not alter canonical scientific data, append curation history, mutate Git/GitHub or perform library transport.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T092755Z-cw-s-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent scientific review of Bacillus subtilis CW-S cultivation scale transfer
started_at: '2026-12-13T09:25:35Z'
finished_at: '2026-12-13T09:27:55Z'
reviewer:
  identity: Codex independent review agent (/root/review_yanglinensis)
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This reviewer did not author or edit the scientific draft, canonical
    record or history. It independently assessed the frozen draft before native application,
    then inspected the entire canonical record and CREATE sidecar, confirmed exact
    scientific-content preservation and re-read the primary publication and selected
    supplement. Root applied the bacterial-agent draft. The reviewer writes only this
    new review bundle and scratch review evidence.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: No confirmed curation defect. The three observed cultivation results, separate
  CCD prediction, source-labelled volumes and seed boundary are supported. Maximum-versus-mean
  aggregation, unresolved liquid volumes, non-CCD settings and numerical uncertainty
  remain explicit. Native validation passed ten records; completed root integration
  logs were inspected.
source:
  git_revision: 457b42b3f250f20b78114d6812b25f15382b8652
  state: working_tree
  inputs:
  - path: data/scale_transfers/bacillus-subtilis-cw-s-scale-transfer.yaml
    sha256: 202e6d6e62de05ab58be359b8a43aee2db59cc5e00c68c685bd9453e4f20531d
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/bacillus-subtilis-cw-s-scale-transfer/2026-12-13T092457Z-codex-discover-bacterial-188800.yaml
    sha256: 74f82f2e904c41723dd78216a6b9010406abbe2b5b9d351b0b929c876e0cd866
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: 'Complete CW-S canonical record: identity, three conditions, four measurements,
    one observed comparison, all evidence/limitations/gaps and CREATE history, with
    primary text and selected supplementary T2/T5/F9 evidence.'
  selection: Exact newly created data/scale_transfers/bacillus-subtilis-cw-s-scale-transfer.yaml
    at held Git base 457b42b3f250f20b78114d6812b25f15382b8652.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  exclusions:
  - target: Other records, prospective candidates and future Git heads
    reason: The native check covers ten current records; this scientific assessment
      covers only the selected CW-S target.
  - target: Formulation/storage outcomes, crop effects, economic conclusions, supplemental
      F4 schematic and unreported raw data
    reason: Outside the retained cultivation claims. Selected T2/T5 text and F9 caption
      are sufficient for their narrow statements; no numerical image extraction or
      raw-data/model reconstruction is claimed.
targets:
- target_id: ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  path: data/scale_transfers/bacillus-subtilis-cw-s-scale-transfer.yaml
  label: Bacillus subtilis CW-S viable-cell production at laboratory, pilot and industrial
    scales
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/bacillus-subtilis-cw-s-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-scientific
  name: Independent primary and selected supplement review
  status: passed
  required: true
  summary: Read the complete canonical record and all retained evidence claims; compare
    primary identity, validation, assay, medium, controls, volume wording, licence
    and selected supplement tables/caption. Initial draft review was performed independently
    before CREATE; the same source boundaries were rechecked for this canonical assessment.
    No confirmed defect.
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  evidence_ids:
  - identity
  - verification
  - medium-controls
  - volume-assay
  - supplement-training
  - supplement-seed
  - rights
  - canonical-history
- check_id: native
  name: Direct native schema, identity, references and history validation
  status: passed
  required: true
  command: UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: Reviewer observed exit 0 and ten validated scale-transfer records.
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  evidence_ids:
  - native-log
  scope_note: This structural check covers the current ten-record corpus; the scientific
    verdict covers CW-S only.
- check_id: full-suite
  name: Completed root integration gate
  status: passed
  required: true
  command: just check
  exit_code: 0
  expected_exit_code: 0
  summary: 'Root-observed terminal exit 0 and independently inspected complete log:
    ten records, 231 passed, three skipped, seven subtests passed in 18.78 s.'
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  evidence_ids:
  - full-log
  scope_note: Parent execution, not reviewer execution. Deterministic suite success
    does not establish source support.
- check_id: vendored
  name: Completed root governed-artifact gate
  status: passed
  required: true
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  summary: 'Root-observed terminal exit 0 and independently inspected complete log:
    22 governed artifacts match the pin.'
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  evidence_ids:
  - vendored-log
evidence:
- evidence_id: identity
  kind: primary_source
  reference: https://www.nature.com/articles/s41598-022-15366-5
  locator: 'Title; Results: Morphological, biochemical, and molecular identification
    of CW-S; Methods: Isolation of Bacillus subtilis (Strain: CW-S)'
  accessed_at: '2026-12-13T09:27:55Z'
  support: supports
  summary: The primary paper identifies CW-S from wheat-field rhizospheric soil and
    uses that label in production validation. The record preserves the reported species/strain
    and adds no taxon mapping or collection identifier.
- evidence_id: verification
  kind: primary_source
  reference: https://www.nature.com/articles/s41598-022-15366-5
  locator: 'Results: Verification test, both paragraphs; Methods: Model validation;
    Abstract'
  accessed_at: '2026-12-13T09:27:55Z'
  support: supports
  summary: Experimental laboratory concentration is 9.84 × 10^8 CFU/mL; pilot and
    industrial three-run means are 2.05 × 10^9 and 2.01 × 10^9 CFU/mL. The separate
    CCD prediction is 9.78 × 10^8 CFU/mL. The stated optimum is 35 °C, 32 h, pH 7.5
    and 250 rpm and is transferred to the larger runs. Laboratory maximum wording
    is distinct from the explicit larger-run means; numerical uncertainty is absent
    from those validation statements.
- evidence_id: medium-controls
  kind: primary_source
  reference: https://www.nature.com/articles/s41598-022-15366-5
  locator: 'Results: Medium selection for submerged culture in bioreactors; Methods:
    Culture media for growth in submerged bioreactors; Seed culture preparation; PBD
    and RSM subsections'
  accessed_at: '2026-12-13T09:27:55Z'
  support: supports
  summary: BS10 is selected for subsequent studies. The basal molasses/urea recipe
    and five common supplements match the record. PBD varies carbon/nitrogen percentages,
    aeration and inoculum; CCD selects four other factors. Final fixed non-CCD levels
    are not independently restated for each verification run. Seed LB and formulation
    additives remain separate.
- evidence_id: volume-assay
  kind: primary_source
  reference: https://www.nature.com/articles/s41598-022-15366-5
  locator: 'Methods: Bioreactors; Analytical techniques and quality control; Results:
    Verification test'
  accessed_at: '2026-12-13T09:27:55Z'
  support: supports
  summary: The source gives FUS-10 L, V1:300 L and V2:3000 L equipment/scale labels
    without explicit working-liquid classification in the inspected text. Production
    enumeration uses serial dilution and DM-agar spread plating, incubated at 35 °C
    for 48 h. This supports CFU/mL, not a dry-mass or explicitly heat-selected spore
    endpoint.
- evidence_id: supplement-training
  kind: primary_source
  reference: https://static-content.springer.com/esm/art:10.1038%2Fs41598-022-15366-5/MediaObjects/41598_2022_15366_MOESM1_ESM.pdf
  locator: Supplementary Table T2, printed page IV; Table T5, printed page VI; title/authorship
    page I
  accessed_at: '2026-12-13T09:27:55Z'
  support: supports
  summary: T2 describes CCD responses with CFU ± SD (n=3), including a numerically
    matching 9.84 training response. T5 lists actual and predicted CCD values. Neither
    table independently identifies that training SD as uncertainty for the separately
    described validation result or supplies pilot/industrial replicate values. Public
    PDF bytes were read in memory and text extracted directly; no source snapshot
    was saved by this reviewer.
- evidence_id: supplement-seed
  kind: primary_source
  reference: https://static-content.springer.com/esm/art:10.1038%2Fs41598-022-15366-5/MediaObjects/41598_2022_15366_MOESM1_ESM.pdf
  locator: Supplementary Figure F9 caption, printed page 13, labels A–D
  accessed_at: '2026-12-13T09:27:55Z'
  support: supports
  summary: The caption labels laboratory 10 L, seed-culture 30 L, pilot 300 L and
    industrial 3000 L equipment. The seed vessel is distinct from the three production
    outcomes. This is caption inspection; no working-volume inference or figure digitization
    was performed.
- evidence_id: rights
  kind: primary_source
  reference: https://www.nature.com/articles/s41598-022-15366-5
  locator: Rights and permissions; bibliographic citation; linked Supplementary Information
    title and selected T2/T5/F9 captions
  accessed_at: '2026-12-13T09:27:55Z'
  support: supports
  summary: Publisher citation matches Abuhena et al. (2022), Scientific Reports 12,
    11153 and DOI 10.1038/s41598-022-15366-5. CC BY 4.0 is explicit, with images/third-party
    material included unless credited otherwise. Matching supplement authorship and
    inspected sections show no separate exception.
- evidence_id: canonical-history
  kind: record_content
  reference: data/scale_transfers/bacillus-subtilis-cw-s-scale-transfer.yaml
  locator: Entire canonical record and CREATE sidecar history/records/bacillus-subtilis-cw-s-scale-transfer/2026-12-13T092457Z-codex-discover-bacterial-188800.yaml
  accessed_at: '2026-12-13T09:27:55Z'
  support: supports
  summary: Read the entire canonical record and sidecar. Scientific content exactly
    matches the independently pre-reviewed draft; CREATE is the only addition. The
    sidecar names the correct target and AI actor codex-discover-bacterial, GPT-Rosalind,
    Codex at 2026-12-13T09:24:57Z. Actual input hashes are captured by the canonical
    inspect helper.
- evidence_id: native-log
  kind: validation
  reference: .temp/oa-20261213/review-cws-native.log
  locator: Reviewer-run native validator output
  accessed_at: '2026-12-13T09:27:55Z'
  support: supports
  summary: Direct uv run --locked scaleupmech validate with UV_CACHE_DIR=.temp/uv-cache
    exited 0 and validated ten records, including this target and its CREATE history.
- evidence_id: full-log
  kind: validation
  reference: .temp/oa-20261213/check-cw-s.log
  locator: Complete retained command output
  accessed_at: '2026-12-13T09:27:55Z'
  support: supports
  summary: Root observed terminal exit 0; this reviewer read the complete log. Lint
    passed, ten records validated, 231 tests passed, three skipped and seven subtests
    passed in 18.78 s.
  snapshot_sha256: c49ac64f77328c346483943a582ffa05e0c6a332f05468e13cbd676118b68c8e
- evidence_id: vendored-log
  kind: validation
  reference: .temp/oa-20261213/check-vendored-cw-s.log
  locator: Complete retained command output
  accessed_at: '2026-12-13T09:27:55Z'
  support: supports
  summary: Root observed terminal exit 0; this reviewer read the complete log. All
    22 governed artifacts match the pinned claw revision.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
assessments:
- assessment_id: identity
  area: identity
  topic: Source organism and strain
  outcome: supported
  summary: The reported CW-S identity is preserved without inferred taxonomy or accession-to-strain
    mapping.
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  evidence_ids:
  - identity
- assessment_id: measurements
  area: quantity
  topic: Observed validation versus modeled response
  outcome: supported
  summary: All four exact quantity transcriptions and evidence levels match. Only
    the three observed results enter the scale comparison. The laboratory maximum
    is not relabelled as a mean.
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  evidence_ids:
  - verification
  - supplement-training
- assessment_id: volumes
  area: scope
  topic: Production and seed boundaries
  outcome: supported
  summary: The three source labels retain unspecified volume kind. The 30-L seed vessel
    is excluded as a production outcome and no working volume is manufactured.
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  evidence_ids:
  - volume-assay
  - supplement-seed
- assessment_id: medium
  area: evidence
  topic: Basal medium and transferred control scope
  outcome: supported
  summary: BS10 and the reported optimum are retained with explicit unresolved final
    non-CCD settings; seed and formulation recipes are not substituted.
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  evidence_ids:
  - medium-controls
  - verification
- assessment_id: assay
  area: evidence
  topic: Culturable-cell measurement and uncertainty
  outcome: supported
  summary: Spread-plate CFU/mL is the supported basis. No spore-specific or dry-mass
    claim is introduced; training or storage uncertainty is not assigned to validation
    literals.
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  evidence_ids:
  - volume-assay
  - supplement-training
  - verification
- assessment_id: comparison
  area: scope
  topic: Source-supported transfer with limitations
  outcome: supported
  summary: Actual condition/measurement IDs are referenced and prediction excluded.
    SOURCE_REPORTED_DIFFERENT reflects the direct source comparison while explicit
    aggregation/control limits prevent an isolated scale-effect or equivalence claim.
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  evidence_ids:
  - verification
  - medium-controls
  - volume-assay
- assessment_id: provenance
  area: provenance
  topic: Attribution, rights and native history
  outcome: supported
  summary: Primary citation/licence and selected supplement scope are verified. The
    CREATE sidecar is correctly attributed and the target is bound to actual inspected
    hashes.
  target_ids:
  - ScaleupMech:bacillus-subtilis-cw-s-scale-transfer
  evidence_ids:
  - rights
  - canonical-history
  - native-log
findings: []
actions: []
limitations:
- Working, initial-medium, absolute inoculum and final-broth amounts are not established
  by the selected volume labels. Final fixed non-CCD settings and detailed run-specific
  sampling/controls remain unresolved.
- Laboratory maximum wording differs from the larger-scale three-run averages. No
  validation SD is borrowed from CCD training or storage data, and no ratios, unit
  conversions or numerical uncertainty are newly calculated.
- This reviewer read the public publisher page and original supplementary PDF bytes
  in memory. No locally retained source snapshot hash or successful shared-library
  publication is asserted; root owns serialized source acquisition/registration.
- Supplementary T2/T5 and F9 caption were inspected directly. The F4 schematic was
  not visually inspected by this reviewer; no retained claim relies on extracting
  its graphical content.
- The complete suite/vendored terminal exits were observed by root and their logs
  independently inspected here. Direct native validation covers ten records; this
  scientific verdict covers only CW-S. Three tests were skipped; future hosted checks
  and exact pushed-head review remain separate.
- No iModulonDB assessment applies to these cultivation claims. No verified PISCES
  resource is claimed; this is not an exhaustive absence finding.
- This review did not alter canonical scientific data, append curation history, mutate
  Git/GitHub or perform library transport.
links:
- https://www.nature.com/articles/s41598-022-15366-5
- https://doi.org/10.1038/s41598-022-15366-5
- https://static-content.springer.com/esm/art:10.1038%2Fs41598-022-15366-5/MediaObjects/41598_2022_15366_MOESM1_ESM.pdf
- https://creativecommons.org/licenses/by/4.0/
tags:
- independent
- scientific-review
- observed-scale-transfer
- model-boundary
- supplement-inspected
```
