# Independent scientific review of Bacillus subtilis BS20 antifungal scale transfer

- Review: 20261213T094526Z-bs20-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T09:43:24Z
- Finished UTC: 2026-12-13T09:45:26Z
- Reviewer: Codex independent review agent (/root/review_yanglinensis) (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

No confirmed curation defect. Four observed activity values and explicit nominal/working volumes are supported. The source assay-unit/processing conflicts, biomass discrepancies and unusual calculated engineering values remain explicit without new calculations or normalization. Actual CREATE history is valid; direct native validation passes twelve records and completed root integration logs were inspected.

## Scope And Provenance

Complete BS20 scientific record: four observed conditions, eight volume quantities, four activity measurements, one comparison, all evidence/limitations/gaps and CREATE history. Primary Methods, relevant Results, Tables 5–6, Figure 3 presentation and rights were assessed.

Selection: Exact newly created BS20 target at held Git base 464f3792a8bffd0f208e81fd0694888dafc028a1, with canonical science identical to independently reviewed draft SHA256 b7f4683c470d3203fb5d20883262dde966f247cff038a25b6115fd8c5e5af285.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 464f3792a8bffd0f208e81fd0694888dafc028a1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer | data/scale_transfers/bacillus-subtilis-bs20-antifungal-scale-transfer.yaml | maintained | Bacillus subtilis BS20 antifungal activity across 1-L and 10-L working-volume cultures |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary-source and PDF-table review | passed | True | ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer | Compared every scientific claim and exclusion with primary source Methods/Results, exact Table 5/6 rows and PDF page locations. Canonical content matches the reviewed draft. Direct in-memory rendering verified Table 6 and Figure 3 without extracting plot-derived numerical values. No confirmed defect. |
| Direct native schema, references and history validation | passed | True | ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer | Reviewer directly observed exit 0 and twelve validated scale-transfer records, including BS20 and its CREATE history. |
| Completed root native integration gate | passed | True | ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer | Root observed terminal exit 0; reviewer inspected the completed log: twelve records, 231 passed, three skipped and seven subtests passed in 17.92 s. |
| Completed root governed-artifact gate | passed | True | ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer | Root observed terminal exit 0; reviewer inspected the completed log showing 22 matching governed artifacts. |

## Scientific And Domain Assessments

### Reported producer and cultivation identity

identity: supported. Targets: ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer.

The source BS20 label, organism and institutional origin are supported without collection-identifier or taxonomy inference.

### Vessel/working volumes and culture settings

quantity: supported. Targets: ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer.

The eight volume transcriptions and criterion-specific settings are supported. Equal larger nominal/working volume and anaerobic wording are retained as reported, with no fill-fraction or oxygen-management inference.

### Four observed activity literals

quantity: supported. Targets: ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer.

All four Table 6 activities and their ordering match the source. Evidence level remains observed and the precise cultivation-versus-assay timing limits are explicit.

### Assayed material and unresolved normalization

evidence: supported. Targets: ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer.

Supernatant activity is retained with the source mm/percent, geometric/sign and processing discrepancies. No compound mass, purified dose or normalized potency is inferred.

### Biomass and computed engineering limits

scope: supported. Targets: ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer.

Incompatible biomass summaries remain contextual and unnormalized. Source-calculated engineering quantities are not silently repaired; optimization/nanoparticle arms stay separate.

### Source-reported observed transfer

scope: supported. Targets: ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer.

Condition/measurement IDs bind the actual four cultures and author-reported differences. Common assay context is retained with explicit geometry, timing and normalization limits; no statistical equivalence or isolated scale-effect claim is introduced.

### Licence, source placement and native history

provenance: supported. Targets: ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer.

Primary attribution and source anchors are supported, and actual canonical/CREATE inputs pass native validation. Direct PDF inspection confirms the selected table presentation.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| identity-volume-medium | https://link.springer.com/article/10.1007/s00449-025-03205-6; Materials and methods: Microorganisms and inoculum preparation; Fermentation conditions; Table 5 agitation row; PDF pp. 1709–1710 and 1714 | supports | The source identifies BS20 and its institution, a 2-L vessel with 1-L working volume and 10-L vessel with 10-L working volume, LB/glucose recipe, 10% v/v seed, 41 °C and 24-h culture under source-described anaerobic conditions. Table 5 supplies separate control/Vtip/P/V/Re agitation settings. The record does not infer liquid volume, oxygen protocol or absolute inoculum. |
| activities | https://link.springer.com/content/pdf/10.1007/s00449-025-03205-6.pdf; Table 6, Antifungal activity (mm) row, p. 1715/PDF page 9; Results: Effects of scaling up on process performance and criterion subsections | supports | Direct table text and visual inspection confirm 57, 65, 55 and 47 mm in control/Vtip/P/V/Re order. The prose repeats these results. The table supplies no attached numerical uncertainty, replicate allocation or specific sampling instant. The 24-h cultivation and subsequent fungal assay duration remain distinct. |
| assay | https://link.springer.com/article/10.1007/s00449-025-03205-6; Modeling and optimization; Fermentation conditions; Analytical methods: Antifungal activity and Equation 2 | supports | The source uses centrifuged fermentation supernatant in PDA for the fungal assay, with Rhizoctonia solani identified in the study method. The outcome unit mm conflicts with Equation 2 defining ZI percent; its test/control labels, sign and denominator are not repaired. Two centrifugation descriptions remain unresolved, while both explicitly yield supernatant. The record preserves an assay response, not purified compound mass or crop efficacy. |
| engineering | https://link.springer.com/content/pdf/10.1007/s00449-025-03205-6.pdf; Table 5, p. 1714/PDF page 8; Scale up parameter determination; criterion-specific Results pp. 1715–1716 | supports | All retained contextual Table 5 rows and column order were checked: agitation, tip speed, Re, power, power/volume, circulation time, turbulence scale and shear values. The source calculates these parameters. Unusual units/values, inconsistent criterion constancy and the prose/table attribution of 11.8 remain explicit rather than corrected or treated as direct biological measurements. |
| biomass-figure | https://link.springer.com/content/pdf/10.1007/s00449-025-03205-6.pdf; Table 6 and Figure 3 on p. 1715/PDF page 9; preceding scale-up Results on p. 1714 | supports | Table 6 biomass values are 1.5/3.097/4.129/0.477 g/L in control/Vtip/P/V/Re order; nearby prose instead gives 1.48/1.35/1.49/0.65 g/L. Figure 3 was visually inspected in memory and is a cell-dry-weight time course. The conflicting summaries are excluded from structured transfer outcomes and activity normalization. No numerical graph value or uncertainty was derived. |
| excluded-arms | https://link.springer.com/article/10.1007/s00449-025-03205-6; Modeling and optimization; Nanoparticle supplementation set up; Process validation; Effect of nanoparticle supplementation; Figure 2 caption | supports | The 50-mL optimization and nanoparticle stages are separate. Predicted 67 mm, observed 68 mm, the 60-mm optimization control and its stated 18-h maximum are not substituted into the 1-L/10-L comparison. No nanoparticle dose or effect is inferred for those scale-up cultures. |
| rights | https://link.springer.com/article/10.1007/s00449-025-03205-6; Article citation/copyright; Rights and permissions; selected main-table and Figure 3 captions | supports | The article attribution, DOI 10.1007/s00449-025-03205-6, authors and year match. It explicitly uses CC BY 4.0, with covered images/third-party material unless credited otherwise. No separate exception appears in the selected main table/figure presentation. |
| canonical-history | data/scale_transfers/bacillus-subtilis-bs20-antifungal-scale-transfer.yaml; Entire canonical content and history/records/bacillus-subtilis-bs20-antifungal-scale-transfer/2026-12-13T094236Z-codex-discover-bacterial-6bf0a2.yaml | supports | All scientific content matches the independently read draft exactly; only CREATE history was added. The sidecar names the correct target and AI actor codex-discover-bacterial, GPT-Rosalind, Codex at 2026-12-13T09:42:36Z. Inspect captured actual canonical/history/schema/profile hashes. |
| native-log | .temp/oa-20261213/review-bs20-native.log; Complete direct validator output | supports | Reviewer-run native validation exited 0 and reported twelve validated scale-transfer records. |
| full-log | .temp/oa-20261213/check-bs20-acp1.log; Complete retained execution log | supports | Root observed terminal exit 0 and this reviewer inspected the complete log: lint passed, twelve records validated, 231 tests passed, three skipped and seven subtests passed in 17.92 s. |
| vendored-log | .temp/oa-20261213/check-vendored-bs20-acp1.log; Complete retained execution log | supports | Root observed terminal exit 0 and this reviewer inspected the complete log: all 22 governed artifacts match the pinned revision. |

## Limits And Additional Notes

- This review establishes faithful source-bounded representation, not biological reproducibility or independently validated assay normalization and engineering calculations. The primary paper itself contains substantial internal inconsistencies.
- The mm-versus-percent equation, processing descriptions, exact activity sampling instants, replicate allocation and numerical uncertainty remain unresolved. No new ratio, unit conversion or uncertainty estimate is introduced.
- Conflicting biomass values are not harmonized or used for normalization. Criterion names remain source labels rather than proof of conserved physical parameters.
- Original public PDF bytes were rendered in memory for direct Table 6/Figure 3 inspection. No raw source file, source snapshot hash or successful library publication is claimed; root owns queued acquisition/registration. The preliminary screenshot-interface limitation was resolved by this in-memory render.
- Excluded supplementary DOCX geometry and nanoparticle material was not read. No retained quantitative claim depends on it, and no graph value was digitized.
- Native validation covers twelve records. The full native/vendored exits were observed by root and logs independently read here; they are not presented as reviewer-run full integration. Three tests were skipped. Scientific coverage is BS20 only, with future Git-head/hosted review separate.
- No applicable gene/module assertion calls for iModulonDB cross-checking. No verified PISCES mapping or exhaustive source/resource absence is asserted.
- No scientific record, history, Git/GitHub or source-library mutation was performed by this reviewer.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T094526Z-bs20-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent scientific review of Bacillus subtilis BS20 antifungal scale transfer
started_at: '2026-12-13T09:43:24Z'
finished_at: '2026-12-13T09:45:26Z'
reviewer:
  identity: Codex independent review agent (/root/review_yanglinensis)
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This reviewer did not author or edit the scientific draft, canonical
    record or CREATE history. It independently reviewed all prospective scientific
    content and every evidence object against primary HTML/PDF, verified exact canonical
    preservation except added history, inspected the actual CREATE sidecar and read
    canonical input bytes. During canonical review it also rendered the original public
    PDF page containing Table 6 and Figure 3 in memory for direct visual inspection.
    Root applied the bacterial-agent draft; the reviewer writes only its review and
    scratch evidence.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: No confirmed curation defect. Four observed activity values and explicit
  nominal/working volumes are supported. The source assay-unit/processing conflicts,
  biomass discrepancies and unusual calculated engineering values remain explicit
  without new calculations or normalization. Actual CREATE history is valid; direct
  native validation passes twelve records and completed root integration logs were
  inspected.
source:
  git_revision: 464f3792a8bffd0f208e81fd0694888dafc028a1
  state: working_tree
  inputs:
  - path: data/scale_transfers/bacillus-subtilis-bs20-antifungal-scale-transfer.yaml
    sha256: 62264ea22f3cb1cdc74a99d6e3c0bd68fd611fc8ac8c78e77da14629636513b0
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/bacillus-subtilis-bs20-antifungal-scale-transfer/2026-12-13T094236Z-codex-discover-bacterial-6bf0a2.yaml
    sha256: 6836bf20b969cee195d7147202c6549c1122cdf7d190e4a3070987169f2254f1
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: 'Complete BS20 scientific record: four observed conditions, eight volume
    quantities, four activity measurements, one comparison, all evidence/limitations/gaps
    and CREATE history. Primary Methods, relevant Results, Tables 5–6, Figure 3 presentation
    and rights were assessed.'
  selection: Exact newly created BS20 target at held Git base 464f3792a8bffd0f208e81fd0694888dafc028a1,
    with canonical science identical to independently reviewed draft SHA256 b7f4683c470d3203fb5d20883262dde966f247cff038a25b6115fd8c5e5af285.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer
  exclusions:
  - target: Other canonical records, future heads and prospective candidates
    reason: The native validator covers twelve current records; this scientific verdict
      covers only BS20.
  - target: Supplementary DOCX geometry/nanoparticle material, raw biological measurements
      and independent hydrodynamic computation
    reason: These do not supply retained main-text activity or volume quantities.
      Excluded arms remain context only; no geometry reconstruction, figure digitization
      or independent engineering validation is claimed.
targets:
- target_id: ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer
  path: data/scale_transfers/bacillus-subtilis-bs20-antifungal-scale-transfer.yaml
  label: Bacillus subtilis BS20 antifungal activity across 1-L and 10-L working-volume
    cultures
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/bacillus-subtilis-bs20-antifungal-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-science
  name: Independent primary-source and PDF-table review
  status: passed
  required: true
  summary: Compared every scientific claim and exclusion with primary source Methods/Results,
    exact Table 5/6 rows and PDF page locations. Canonical content matches the reviewed
    draft. Direct in-memory rendering verified Table 6 and Figure 3 without extracting
    plot-derived numerical values. No confirmed defect.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer
  evidence_ids:
  - identity-volume-medium
  - activities
  - assay
  - engineering
  - biomass-figure
  - excluded-arms
  - rights
  - canonical-history
- check_id: native
  name: Direct native schema, references and history validation
  status: passed
  required: true
  command: UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: Reviewer directly observed exit 0 and twelve validated scale-transfer records,
    including BS20 and its CREATE history.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer
  evidence_ids:
  - native-log
  scope_note: Full-corpus structural validation is distinct from this one-record source
    assessment.
- check_id: full-suite
  name: Completed root native integration gate
  status: passed
  required: true
  command: just check
  exit_code: 0
  expected_exit_code: 0
  summary: 'Root observed terminal exit 0; reviewer inspected the completed log: twelve
    records, 231 passed, three skipped and seven subtests passed in 17.92 s.'
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer
  evidence_ids:
  - full-log
  scope_note: Parent execution, not reviewer-run full suite. Three skipped tests remain
    explicit.
- check_id: vendored
  name: Completed root governed-artifact gate
  status: passed
  required: true
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  summary: Root observed terminal exit 0; reviewer inspected the completed log showing
    22 matching governed artifacts.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer
  evidence_ids:
  - vendored-log
evidence:
- evidence_id: identity-volume-medium
  kind: primary_source
  reference: https://link.springer.com/article/10.1007/s00449-025-03205-6
  locator: 'Materials and methods: Microorganisms and inoculum preparation; Fermentation
    conditions; Table 5 agitation row; PDF pp. 1709–1710 and 1714'
  accessed_at: '2026-12-13T09:45:26Z'
  support: supports
  summary: The source identifies BS20 and its institution, a 2-L vessel with 1-L working
    volume and 10-L vessel with 10-L working volume, LB/glucose recipe, 10% v/v seed,
    41 °C and 24-h culture under source-described anaerobic conditions. Table 5 supplies
    separate control/Vtip/P/V/Re agitation settings. The record does not infer liquid
    volume, oxygen protocol or absolute inoculum.
- evidence_id: activities
  kind: primary_source
  reference: https://link.springer.com/content/pdf/10.1007/s00449-025-03205-6.pdf
  locator: 'Table 6, Antifungal activity (mm) row, p. 1715/PDF page 9; Results: Effects
    of scaling up on process performance and criterion subsections'
  accessed_at: '2026-12-13T09:45:26Z'
  support: supports
  summary: Direct table text and visual inspection confirm 57, 65, 55 and 47 mm in
    control/Vtip/P/V/Re order. The prose repeats these results. The table supplies
    no attached numerical uncertainty, replicate allocation or specific sampling instant.
    The 24-h cultivation and subsequent fungal assay duration remain distinct.
- evidence_id: assay
  kind: primary_source
  reference: https://link.springer.com/article/10.1007/s00449-025-03205-6
  locator: 'Modeling and optimization; Fermentation conditions; Analytical methods:
    Antifungal activity and Equation 2'
  accessed_at: '2026-12-13T09:45:26Z'
  support: supports
  summary: The source uses centrifuged fermentation supernatant in PDA for the fungal
    assay, with Rhizoctonia solani identified in the study method. The outcome unit
    mm conflicts with Equation 2 defining ZI percent; its test/control labels, sign
    and denominator are not repaired. Two centrifugation descriptions remain unresolved,
    while both explicitly yield supernatant. The record preserves an assay response,
    not purified compound mass or crop efficacy.
- evidence_id: engineering
  kind: primary_source
  reference: https://link.springer.com/content/pdf/10.1007/s00449-025-03205-6.pdf
  locator: Table 5, p. 1714/PDF page 8; Scale up parameter determination; criterion-specific
    Results pp. 1715–1716
  accessed_at: '2026-12-13T09:45:26Z'
  support: supports
  summary: 'All retained contextual Table 5 rows and column order were checked: agitation,
    tip speed, Re, power, power/volume, circulation time, turbulence scale and shear
    values. The source calculates these parameters. Unusual units/values, inconsistent
    criterion constancy and the prose/table attribution of 11.8 remain explicit rather
    than corrected or treated as direct biological measurements.'
- evidence_id: biomass-figure
  kind: primary_source
  reference: https://link.springer.com/content/pdf/10.1007/s00449-025-03205-6.pdf
  locator: Table 6 and Figure 3 on p. 1715/PDF page 9; preceding scale-up Results
    on p. 1714
  accessed_at: '2026-12-13T09:45:26Z'
  support: supports
  summary: Table 6 biomass values are 1.5/3.097/4.129/0.477 g/L in control/Vtip/P/V/Re
    order; nearby prose instead gives 1.48/1.35/1.49/0.65 g/L. Figure 3 was visually
    inspected in memory and is a cell-dry-weight time course. The conflicting summaries
    are excluded from structured transfer outcomes and activity normalization. No
    numerical graph value or uncertainty was derived.
- evidence_id: excluded-arms
  kind: primary_source
  reference: https://link.springer.com/article/10.1007/s00449-025-03205-6
  locator: Modeling and optimization; Nanoparticle supplementation set up; Process
    validation; Effect of nanoparticle supplementation; Figure 2 caption
  accessed_at: '2026-12-13T09:45:26Z'
  support: supports
  summary: The 50-mL optimization and nanoparticle stages are separate. Predicted
    67 mm, observed 68 mm, the 60-mm optimization control and its stated 18-h maximum
    are not substituted into the 1-L/10-L comparison. No nanoparticle dose or effect
    is inferred for those scale-up cultures.
- evidence_id: rights
  kind: primary_source
  reference: https://link.springer.com/article/10.1007/s00449-025-03205-6
  locator: Article citation/copyright; Rights and permissions; selected main-table
    and Figure 3 captions
  accessed_at: '2026-12-13T09:45:26Z'
  support: supports
  summary: The article attribution, DOI 10.1007/s00449-025-03205-6, authors and year
    match. It explicitly uses CC BY 4.0, with covered images/third-party material
    unless credited otherwise. No separate exception appears in the selected main
    table/figure presentation.
- evidence_id: canonical-history
  kind: record_content
  reference: data/scale_transfers/bacillus-subtilis-bs20-antifungal-scale-transfer.yaml
  locator: Entire canonical content and history/records/bacillus-subtilis-bs20-antifungal-scale-transfer/2026-12-13T094236Z-codex-discover-bacterial-6bf0a2.yaml
  accessed_at: '2026-12-13T09:45:26Z'
  support: supports
  summary: All scientific content matches the independently read draft exactly; only
    CREATE history was added. The sidecar names the correct target and AI actor codex-discover-bacterial,
    GPT-Rosalind, Codex at 2026-12-13T09:42:36Z. Inspect captured actual canonical/history/schema/profile
    hashes.
- evidence_id: native-log
  kind: validation
  reference: .temp/oa-20261213/review-bs20-native.log
  locator: Complete direct validator output
  accessed_at: '2026-12-13T09:45:26Z'
  support: supports
  summary: Reviewer-run native validation exited 0 and reported twelve validated scale-transfer
    records.
- evidence_id: full-log
  kind: validation
  reference: .temp/oa-20261213/check-bs20-acp1.log
  locator: Complete retained execution log
  accessed_at: '2026-12-13T09:45:26Z'
  support: supports
  summary: 'Root observed terminal exit 0 and this reviewer inspected the complete
    log: lint passed, twelve records validated, 231 tests passed, three skipped and
    seven subtests passed in 17.92 s.'
  snapshot_sha256: 380743355c72a80d2c4a7ccbce41e153383e3eba554f4784025b4d2f4ccdd47b
- evidence_id: vendored-log
  kind: validation
  reference: .temp/oa-20261213/check-vendored-bs20-acp1.log
  locator: Complete retained execution log
  accessed_at: '2026-12-13T09:45:26Z'
  support: supports
  summary: 'Root observed terminal exit 0 and this reviewer inspected the complete
    log: all 22 governed artifacts match the pinned revision.'
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
assessments:
- assessment_id: identity
  area: identity
  topic: Reported producer and cultivation identity
  outcome: supported
  summary: The source BS20 label, organism and institutional origin are supported
    without collection-identifier or taxonomy inference.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer
  evidence_ids:
  - identity-volume-medium
- assessment_id: volumes-conditions
  area: quantity
  topic: Vessel/working volumes and culture settings
  outcome: supported
  summary: The eight volume transcriptions and criterion-specific settings are supported.
    Equal larger nominal/working volume and anaerobic wording are retained as reported,
    with no fill-fraction or oxygen-management inference.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer
  evidence_ids:
  - identity-volume-medium
  - engineering
- assessment_id: activity
  area: quantity
  topic: Four observed activity literals
  outcome: supported
  summary: All four Table 6 activities and their ordering match the source. Evidence
    level remains observed and the precise cultivation-versus-assay timing limits
    are explicit.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer
  evidence_ids:
  - activities
- assessment_id: assay-scope
  area: evidence
  topic: Assayed material and unresolved normalization
  outcome: supported
  summary: Supernatant activity is retained with the source mm/percent, geometric/sign
    and processing discrepancies. No compound mass, purified dose or normalized potency
    is inferred.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer
  evidence_ids:
  - assay
- assessment_id: context-exclusions
  area: scope
  topic: Biomass and computed engineering limits
  outcome: supported
  summary: Incompatible biomass summaries remain contextual and unnormalized. Source-calculated
    engineering quantities are not silently repaired; optimization/nanoparticle arms
    stay separate.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer
  evidence_ids:
  - biomass-figure
  - engineering
  - excluded-arms
- assessment_id: comparison
  area: scope
  topic: Source-reported observed transfer
  outcome: supported
  summary: Condition/measurement IDs bind the actual four cultures and author-reported
    differences. Common assay context is retained with explicit geometry, timing and
    normalization limits; no statistical equivalence or isolated scale-effect claim
    is introduced.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer
  evidence_ids:
  - activities
  - assay
  - identity-volume-medium
  - engineering
- assessment_id: provenance
  area: provenance
  topic: Licence, source placement and native history
  outcome: supported
  summary: Primary attribution and source anchors are supported, and actual canonical/CREATE
    inputs pass native validation. Direct PDF inspection confirms the selected table
    presentation.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs20-antifungal-scale-transfer
  evidence_ids:
  - rights
  - canonical-history
  - native-log
  - activities
findings: []
actions: []
limitations:
- This review establishes faithful source-bounded representation, not biological reproducibility
  or independently validated assay normalization and engineering calculations. The
  primary paper itself contains substantial internal inconsistencies.
- The mm-versus-percent equation, processing descriptions, exact activity sampling
  instants, replicate allocation and numerical uncertainty remain unresolved. No new
  ratio, unit conversion or uncertainty estimate is introduced.
- Conflicting biomass values are not harmonized or used for normalization. Criterion
  names remain source labels rather than proof of conserved physical parameters.
- Original public PDF bytes were rendered in memory for direct Table 6/Figure 3 inspection.
  No raw source file, source snapshot hash or successful library publication is claimed;
  root owns queued acquisition/registration. The preliminary screenshot-interface
  limitation was resolved by this in-memory render.
- Excluded supplementary DOCX geometry and nanoparticle material was not read. No
  retained quantitative claim depends on it, and no graph value was digitized.
- Native validation covers twelve records. The full native/vendored exits were observed
  by root and logs independently read here; they are not presented as reviewer-run
  full integration. Three tests were skipped. Scientific coverage is BS20 only, with
  future Git-head/hosted review separate.
- No applicable gene/module assertion calls for iModulonDB cross-checking. No verified
  PISCES mapping or exhaustive source/resource absence is asserted.
- No scientific record, history, Git/GitHub or source-library mutation was performed
  by this reviewer.
links:
- https://link.springer.com/article/10.1007/s00449-025-03205-6
- https://link.springer.com/content/pdf/10.1007/s00449-025-03205-6.pdf
- https://doi.org/10.1007/s00449-025-03205-6
- https://creativecommons.org/licenses/by/4.0/
tags:
- independent
- scientific-review
- observed-scale-transfer
- assay-basis
- source-inconsistency
```
