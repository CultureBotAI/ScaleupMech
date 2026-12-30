# Independent source review of Daldinia IFB-TL01 TL1-1 production across scales

- Review: 20261213T090248Z-daldinia-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T09:01:21Z
- Finished UTC: 2026-12-13T09:02:48Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The four observed production conditions and four reported TL1-1 concentrations match the primary source. The initial and selected 50-L runs remain distinct, seed-stage volumes are not assigned to production, and exact unknown sampling instants are preserved. The source supports an observed scale-up sequence, while the record correctly declines a matched scale-effect claim. The HPLC calibration/dilution gap and other source-reporting limits remain explicit. No curation defect was confirmed.

## Scope And Provenance

All fields of one canonical Daldinia eschscholzii IFB-TL01 record: identity, four observed production conditions, four titer quantities, the selected scale-up comparison, evidence claims, source licence, limitations, research gaps and native CREATE history.

Selection: Exact newly applied record selected for independent adversarial primary-source review after a frozen-draft preflight.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 8bf50e3b313b4777c00ff59b71a3965b1f5a50d4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer | data/scale_transfers/daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer.yaml | maintained | Daldinia eschscholzii IFB-TL01 TL1-1 production in 5-, 50- and 500-L bioreactors |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary-source comparison | passed | True | ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer | Read the primary publisher article and PDF identity, cultivation and assay Methods, scale-specific Results, figure captions, abbreviations and licence. Every scientific canonical field matches the fully reviewed frozen draft; the appended history was inspected separately. |
| Native schema, references and append-only history validation | passed | True | ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer | The reviewer executed current native validation and observed exit code 0 for 7 scale-transfer records, including this canonical target. |

## Scientific And Domain Assessments

### Source-reported strain and product identity

identity: supported. Targets: ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer.

The reported organism, strain and collection string match the primary source. No independent collection/taxon resolution or unreported product identifier is asserted.

### Production volumes remain separate from secondary seed

representation: supported. Targets: ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer.

Nominal capacities, 5-L initial medium and inoculum, and secondary-seed components retain their correct roles. No sum, ratio-derived volume or seed-to-production reassignment is introduced.

### Four actual production conditions and source-qualified DO observations

evidence: supported. Targets: ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer.

Selected and initial 50-L runs remain distinct. Agitation, aeration, temperature, duration, sampling and DO qualifiers match the source without inventing 50-L production settings or oxygen-transfer coefficients.

### Exact concentrations and sampling limits

quantity: supported. Targets: ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer.

All four titer literals match primary Results and retain mg/L as a concentration basis. The two known 168-h observations stay distinct from cultivation duration, and unreported instants and numerical uncertainty are not invented.

### Observed development sequence with limited quantitative comparability

scope: supported. Targets: ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer.

OBSERVED_SCALE_TRANSFER is justified by actual same-strain cultivation and observed production endpoints across the source's scale-up sequence. NOT_ESTABLISHED correctly limits a matched scale-effect comparison; actual selected IDs are referenced and no equivalence or new ratio is claimed.

### Calibration-range discrepancy retained without an invalidity inference

evidence: supported. Targets: ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer.

The record preserves the reported 873.63-mg/L titer and the 750.0-mg/L upper calibration bound as a source-reporting limitation, while declining to claim either independent assay validation or demonstrated invalidity.

### Incomplete optimized-medium recipe and distinct reference contexts

scope: supported. Targets: ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer.

M5 with mannitol is the production strategy, PDB belongs to seeds, and missing recipe details remain explicit. Different flask-reference literals and the M1 improvement statement are not promoted to matched scale-only endpoints.

### Primary attribution, open licence and native history

provenance: supported. Targets: ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer.

The primary DOI, source-specific locators, CC-BY-4.0 attribution and AI-authored CREATE history are supported; current native validation passes.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| identity-rights | https://doi.org/10.1186/s40643-016-0134-4; Methods: Microorganism; Abbreviations; publisher Rights and permissions; PDF page 1 copyright and licence | supports | The source names Daldinia eschscholzii IFB-TL01 (CCTCCM 207198), supplied by Nanjing University from Tenodera aridifolia gut. Abbreviations defines TL1-1 as 2,3-dihydro-5-hydroxy-2-methylchromen-4-one. Publisher rights and PDF page 1 support CC-BY-4.0 and © The Author(s) 2017. |
| volumes-seed | https://doi.org/10.1186/s40643-016-0134-4; Methods: Optimization of agitation speed in 5-L bioreactor; Adjustment of aeration rate in 50-L bioreactor; Scale-up of the fermentation process; PDF pages 2–3 | supports | The production vessels are labelled 5, 50 and 500 L. The 5-L vessel contains 2.9 L medium before addition of 400 mL seed broth; no working-volume sum is stated. A separate 50-L secondary-seed vessel contains 40 L PDB and receives 4 L preliminary seed broth before supplying 14% (v/v) inoculation to the 500-L production vessel. No absolute production broth volume follows from those seed quantities. |
| culture-controls | https://doi.org/10.1186/s40643-016-0134-4; Methods: 5-L agitation, 50-L aeration and scale-up subsections; Results: 50-L aeration and 500-L scale-up; Figures 3–6 captions | supports | The selected 5-L condition is 230 rpm/1.2 VVM at 28 °C for the stated 120-h experiment, sampled every 12 h. The distinct 50-L runs use 130 rpm with 1.2 or 0.9 VVM and 24-h sampling; the initial run's DO is approximately 60–100% after 48 h, while the selected run is below 10% during 48–168 h. The 500-L run uses 70 rpm/0.9 VVM at 28 °C for 192 h, with DO 0–10% during 24–168 h and 24-h sampling. The 50-L production method does not independently restate temperature/pH, and seed-stage settings are not imported. |
| titers-timepoints | https://doi.org/10.1186/s40643-016-0134-4; Results: final 5-L agitation paragraph; initial and adjusted 50-L aeration paragraphs; 500-L scale-up paragraph; Figures 3c, 5b and 6 | supports | The 5-L selected value is 546.39 mg/L and the initial 50-L value is 510.13 mg/L; their prose literals are not independently assigned precise sampling instants. Selected 50 L reports 745.58 mg/L at 168 h, while 500 L reports 873.63 mg/L at 168 h within a 192-h experiment. These are concentration observations, not substrate-normalized yields or newly calculated rates. |
| medium-comparison | https://doi.org/10.1186/s40643-016-0134-4; Methods: Optimization of fermentation media in shake flask and 5-L agitation; Results: Effects of fermentation medium, 5-L/50-L development and 500-L scale-up; Conclusions | supports | The source selects M5 with mannitol 32 g/L and carries the optimized-medium strategy through actual bioreactor development. The screened medium compositions are described as data not shown in the main article. The source documents scale-up but changes controls, geometry and seed handling; it does not isolate a matched quantitative scale effect. Its approximately 15.4-fold claim refers to initial M1 at 53.27 mg/L. Shake-flask reference literals 763.49 and 763.24 mg/L differ and are not merged into the production comparison. |
| analytical-limits | https://doi.org/10.1186/s40643-016-0134-4; Methods: Measurement of fungus growth, residual sugar and TL1-1 production; final sentence of Investigation of fermentation conditions in shake flask | supports | HPLC quantifies TL1-1 after pretreatment of whole fermentation broth, with the pretreatment referred to earlier work. The stated standard calibration interval is 62.5–750.0 mg/L; the reported 873.63-mg/L culture titer exceeds it, while the main article does not separately explain dilution/extrapolation handling for that result. This does not prove the result invalid. The general replication sentence states triplicate means and SD error bars but supplies no numerical SDs for the selected prose titers or scale-specific biological/technical allocation. |
| native-check | .temp/oa-20261213/review-daldinia-native.log | supports | Actual reviewer-executed native validation completed with exit code 0 and reported 7 validated scale-transfer records. |
| record-history | history/records/daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer/2026-12-13T090052Z-codex-discover-yeast-fungal-5f96ff.yaml | supports | The canonical CREATE sidecar identifies the drafting AI agent and correct record target. Its bytes were read and included in the inspection inputs; canonical scientific content is identical to frozen draft SHA-256 484dda5de3d4ce4bf91973c0e962fe84b941f69e64fcf674a01b35c2074b865a. |

## Limits And Additional Notes

- The full M5 formulation and production working volumes are not supplied by the inspected main article. No source-derived sum or inoculum-percentage conversion was performed.
- The exact sampling instants for the 5-L and initial 50-L prose titers, numerical SDs and scale-specific replication allocation remain unresolved. The source's general triplicate statement is retained without stronger inference.
- The reported 500-L titer exceeds the stated standard calibration interval, and the main article does not explain the corresponding sample dilution/extrapolation handling. This review does not independently validate or invalidate the assay result.
- The earlier cited broth-pretreatment article and supplementary files were not independently reviewed; missing-information assessments are limited to the inspected main article.
- The scale-up sequence changes controls, seed handling and potentially other conditions; it does not establish a causal scale-only effect or quantitative equivalence among selected titers.
- No figure values were digitized and no new biological quantities calculated. The source's mismatched shake-flask reference values and medium-changing fold comparison remain outside the paired production endpoints.
- Primary publisher HTML and PDF were read through public web access. No raw snapshot hash was available to this reviewer; acquisition, shared-library registration and publication are root-owned and are not certified here.
- This review includes current native validation. Root owns final just check, just check-vendored and hosted batch gates; no previous corpus-wide result is represented as covering this target.
- No regulatory or transcriptomic mechanism requires an iModulonDB cross-check, and no PISCES process-equivalence claim is made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T090248Z-daldinia-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent source review of Daldinia IFB-TL01 TL1-1 production across scales
started_at: '2026-12-13T09:01:21Z'
finished_at: '2026-12-13T09:02:48Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The discover_yeast_fungal agent drafted this record and root
    applied it. This reviewer did not author or edit it, independently read the primary
    publisher article and PDF, and checked every scientific field of the frozen draft
    before reassessing identical canonical scientific content and the new CREATE history.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The four observed production conditions and four reported TL1-1 concentrations
  match the primary source. The initial and selected 50-L runs remain distinct, seed-stage
  volumes are not assigned to production, and exact unknown sampling instants are
  preserved. The source supports an observed scale-up sequence, while the record correctly
  declines a matched scale-effect claim. The HPLC calibration/dilution gap and other
  source-reporting limits remain explicit. No curation defect was confirmed.
source:
  git_revision: 8bf50e3b313b4777c00ff59b71a3965b1f5a50d4
  state: working_tree
  inputs:
  - path: data/scale_transfers/daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer.yaml
    sha256: 150541db853c0a41dca6b79e869c28ce2952b8e943cb06cef826a6cecc40e277
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer/2026-12-13T090052Z-codex-discover-yeast-fungal-5f96ff.yaml
    sha256: ec62256e41ee251e0a1c85f0ff49c35d7e8cf44a537334347cf2fa871d0dca46
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: 'All fields of one canonical Daldinia eschscholzii IFB-TL01 record:
    identity, four observed production conditions, four titer quantities, the selected
    scale-up comparison, evidence claims, source licence, limitations, research gaps
    and native CREATE history.'
  selection: Exact newly applied record selected for independent adversarial primary-source
    review after a frozen-draft preflight.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer
  exclusions:
  - target: Other ScaleupMech records
    reason: Outside this single-record scientific verdict; the native validator also
      checked the current corpus.
  - target: Other shake-flask optimization arms, 0.6-VVM production and inferred relative
      improvements
    reason: Read as necessary to verify boundaries; they are not additional selected
      paired endpoints in this record.
  - target: Supplementary files and earlier cited pretreatment publication
    reason: Not independently acquired or reviewed; assertions about missing details
      are restricted to the inspected main article.
targets:
- target_id: ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer
  path: data/scale_transfers/daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer.yaml
  label: Daldinia eschscholzii IFB-TL01 TL1-1 production in 5-, 50- and 500-L bioreactors
  record_class: ScaleTransferRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer.yaml
    role: Native record maintained through just new-history
checks:
- check_id: primary-source-review
  name: Independent primary-source comparison
  status: passed
  required: true
  summary: Read the primary publisher article and PDF identity, cultivation and assay
    Methods, scale-specific Results, figure captions, abbreviations and licence. Every
    scientific canonical field matches the fully reviewed frozen draft; the appended
    history was inspected separately.
  target_ids:
  - ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer
  evidence_ids:
  - identity-rights
  - volumes-seed
  - culture-controls
  - titers-timepoints
  - medium-comparison
  - analytical-limits
- check_id: native-validation
  name: Native schema, references and append-only history validation
  status: passed
  required: true
  command: .venv/bin/scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: The reviewer executed current native validation and observed exit code
    0 for 7 scale-transfer records, including this canonical target.
  target_ids:
  - ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer
  evidence_ids:
  - native-check
  scope_note: This is deterministic structural/history validation. Root owns the final
    full native, vendored and hosted integration checks for the growing batch; no
    earlier six-record result is claimed to cover this new target.
evidence:
- evidence_id: identity-rights
  kind: primary_source
  reference: https://doi.org/10.1186/s40643-016-0134-4
  locator: 'Methods: Microorganism; Abbreviations; publisher Rights and permissions;
    PDF page 1 copyright and licence'
  accessed_at: '2026-12-13T08:59:32Z'
  support: supports
  summary: The source names Daldinia eschscholzii IFB-TL01 (CCTCCM 207198), supplied
    by Nanjing University from Tenodera aridifolia gut. Abbreviations defines TL1-1
    as 2,3-dihydro-5-hydroxy-2-methylchromen-4-one. Publisher rights and PDF page
    1 support CC-BY-4.0 and © The Author(s) 2017.
- evidence_id: volumes-seed
  kind: primary_source
  reference: https://doi.org/10.1186/s40643-016-0134-4
  locator: 'Methods: Optimization of agitation speed in 5-L bioreactor; Adjustment
    of aeration rate in 50-L bioreactor; Scale-up of the fermentation process; PDF
    pages 2–3'
  accessed_at: '2026-12-13T08:59:32Z'
  support: supports
  summary: The production vessels are labelled 5, 50 and 500 L. The 5-L vessel contains
    2.9 L medium before addition of 400 mL seed broth; no working-volume sum is stated.
    A separate 50-L secondary-seed vessel contains 40 L PDB and receives 4 L preliminary
    seed broth before supplying 14% (v/v) inoculation to the 500-L production vessel.
    No absolute production broth volume follows from those seed quantities.
- evidence_id: culture-controls
  kind: primary_source
  reference: https://doi.org/10.1186/s40643-016-0134-4
  locator: 'Methods: 5-L agitation, 50-L aeration and scale-up subsections; Results:
    50-L aeration and 500-L scale-up; Figures 3–6 captions'
  accessed_at: '2026-12-13T08:59:32Z'
  support: supports
  summary: The selected 5-L condition is 230 rpm/1.2 VVM at 28 °C for the stated 120-h
    experiment, sampled every 12 h. The distinct 50-L runs use 130 rpm with 1.2 or
    0.9 VVM and 24-h sampling; the initial run's DO is approximately 60–100% after
    48 h, while the selected run is below 10% during 48–168 h. The 500-L run uses
    70 rpm/0.9 VVM at 28 °C for 192 h, with DO 0–10% during 24–168 h and 24-h sampling.
    The 50-L production method does not independently restate temperature/pH, and
    seed-stage settings are not imported.
- evidence_id: titers-timepoints
  kind: primary_source
  reference: https://doi.org/10.1186/s40643-016-0134-4
  locator: 'Results: final 5-L agitation paragraph; initial and adjusted 50-L aeration
    paragraphs; 500-L scale-up paragraph; Figures 3c, 5b and 6'
  accessed_at: '2026-12-13T08:59:32Z'
  support: supports
  summary: The 5-L selected value is 546.39 mg/L and the initial 50-L value is 510.13
    mg/L; their prose literals are not independently assigned precise sampling instants.
    Selected 50 L reports 745.58 mg/L at 168 h, while 500 L reports 873.63 mg/L at
    168 h within a 192-h experiment. These are concentration observations, not substrate-normalized
    yields or newly calculated rates.
- evidence_id: medium-comparison
  kind: primary_source
  reference: https://doi.org/10.1186/s40643-016-0134-4
  locator: 'Methods: Optimization of fermentation media in shake flask and 5-L agitation;
    Results: Effects of fermentation medium, 5-L/50-L development and 500-L scale-up;
    Conclusions'
  accessed_at: '2026-12-13T08:59:32Z'
  support: supports
  summary: The source selects M5 with mannitol 32 g/L and carries the optimized-medium
    strategy through actual bioreactor development. The screened medium compositions
    are described as data not shown in the main article. The source documents scale-up
    but changes controls, geometry and seed handling; it does not isolate a matched
    quantitative scale effect. Its approximately 15.4-fold claim refers to initial
    M1 at 53.27 mg/L. Shake-flask reference literals 763.49 and 763.24 mg/L differ
    and are not merged into the production comparison.
- evidence_id: analytical-limits
  kind: primary_source
  reference: https://doi.org/10.1186/s40643-016-0134-4
  locator: 'Methods: Measurement of fungus growth, residual sugar and TL1-1 production;
    final sentence of Investigation of fermentation conditions in shake flask'
  accessed_at: '2026-12-13T08:59:32Z'
  support: supports
  summary: HPLC quantifies TL1-1 after pretreatment of whole fermentation broth, with
    the pretreatment referred to earlier work. The stated standard calibration interval
    is 62.5–750.0 mg/L; the reported 873.63-mg/L culture titer exceeds it, while the
    main article does not separately explain dilution/extrapolation handling for that
    result. This does not prove the result invalid. The general replication sentence
    states triplicate means and SD error bars but supplies no numerical SDs for the
    selected prose titers or scale-specific biological/technical allocation.
- evidence_id: native-check
  kind: validation
  reference: .temp/oa-20261213/review-daldinia-native.log
  accessed_at: '2026-12-13T09:02:48Z'
  support: supports
  summary: Actual reviewer-executed native validation completed with exit code 0 and
    reported 7 validated scale-transfer records.
- evidence_id: record-history
  kind: record_content
  reference: history/records/daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer/2026-12-13T090052Z-codex-discover-yeast-fungal-5f96ff.yaml
  accessed_at: '2026-12-13T09:02:48Z'
  support: supports
  summary: The canonical CREATE sidecar identifies the drafting AI agent and correct
    record target. Its bytes were read and included in the inspection inputs; canonical
    scientific content is identical to frozen draft SHA-256 484dda5de3d4ce4bf91973c0e962fe84b941f69e64fcf674a01b35c2074b865a.
assessments:
- assessment_id: identity
  area: identity
  topic: Source-reported strain and product identity
  outcome: supported
  summary: The reported organism, strain and collection string match the primary source.
    No independent collection/taxon resolution or unreported product identifier is
    asserted.
  target_ids:
  - ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer
  evidence_ids:
  - identity-rights
- assessment_id: volumes
  area: representation
  topic: Production volumes remain separate from secondary seed
  outcome: supported
  summary: Nominal capacities, 5-L initial medium and inoculum, and secondary-seed
    components retain their correct roles. No sum, ratio-derived volume or seed-to-production
    reassignment is introduced.
  target_ids:
  - ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer
  evidence_ids:
  - volumes-seed
- assessment_id: conditions
  area: evidence
  topic: Four actual production conditions and source-qualified DO observations
  outcome: supported
  summary: Selected and initial 50-L runs remain distinct. Agitation, aeration, temperature,
    duration, sampling and DO qualifiers match the source without inventing 50-L production
    settings or oxygen-transfer coefficients.
  target_ids:
  - ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer
  evidence_ids:
  - culture-controls
- assessment_id: titers
  area: quantity
  topic: Exact concentrations and sampling limits
  outcome: supported
  summary: All four titer literals match primary Results and retain mg/L as a concentration
    basis. The two known 168-h observations stay distinct from cultivation duration,
    and unreported instants and numerical uncertainty are not invented.
  target_ids:
  - ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer
  evidence_ids:
  - titers-timepoints
  - analytical-limits
- assessment_id: classification
  area: scope
  topic: Observed development sequence with limited quantitative comparability
  outcome: supported
  summary: OBSERVED_SCALE_TRANSFER is justified by actual same-strain cultivation
    and observed production endpoints across the source's scale-up sequence. NOT_ESTABLISHED
    correctly limits a matched scale-effect comparison; actual selected IDs are referenced
    and no equivalence or new ratio is claimed.
  target_ids:
  - ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer
  evidence_ids:
  - medium-comparison
  - titers-timepoints
  - culture-controls
- assessment_id: analytical-limit
  area: evidence
  topic: Calibration-range discrepancy retained without an invalidity inference
  outcome: supported
  summary: The record preserves the reported 873.63-mg/L titer and the 750.0-mg/L
    upper calibration bound as a source-reporting limitation, while declining to claim
    either independent assay validation or demonstrated invalidity.
  target_ids:
  - ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer
  evidence_ids:
  - analytical-limits
- assessment_id: medium-boundary
  area: scope
  topic: Incomplete optimized-medium recipe and distinct reference contexts
  outcome: supported
  summary: M5 with mannitol is the production strategy, PDB belongs to seeds, and
    missing recipe details remain explicit. Different flask-reference literals and
    the M1 improvement statement are not promoted to matched scale-only endpoints.
  target_ids:
  - ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer
  evidence_ids:
  - medium-comparison
  - volumes-seed
- assessment_id: provenance
  area: provenance
  topic: Primary attribution, open licence and native history
  outcome: supported
  summary: The primary DOI, source-specific locators, CC-BY-4.0 attribution and AI-authored
    CREATE history are supported; current native validation passes.
  target_ids:
  - ScaleupMech:daldinia-eschscholzii-ifb-tl01-tl1-1-scale-transfer
  evidence_ids:
  - identity-rights
  - record-history
  - native-check
findings: []
actions: []
limitations:
- The full M5 formulation and production working volumes are not supplied by the inspected
  main article. No source-derived sum or inoculum-percentage conversion was performed.
- The exact sampling instants for the 5-L and initial 50-L prose titers, numerical
  SDs and scale-specific replication allocation remain unresolved. The source's general
  triplicate statement is retained without stronger inference.
- The reported 500-L titer exceeds the stated standard calibration interval, and the
  main article does not explain the corresponding sample dilution/extrapolation handling.
  This review does not independently validate or invalidate the assay result.
- The earlier cited broth-pretreatment article and supplementary files were not independently
  reviewed; missing-information assessments are limited to the inspected main article.
- The scale-up sequence changes controls, seed handling and potentially other conditions;
  it does not establish a causal scale-only effect or quantitative equivalence among
  selected titers.
- No figure values were digitized and no new biological quantities calculated. The
  source's mismatched shake-flask reference values and medium-changing fold comparison
  remain outside the paired production endpoints.
- Primary publisher HTML and PDF were read through public web access. No raw snapshot
  hash was available to this reviewer; acquisition, shared-library registration and
  publication are root-owned and are not certified here.
- This review includes current native validation. Root owns final just check, just
  check-vendored and hosted batch gates; no previous corpus-wide result is represented
  as covering this target.
- No regulatory or transcriptomic mechanism requires an iModulonDB cross-check, and
  no PISCES process-equivalence claim is made.
links:
- https://doi.org/10.1186/s40643-016-0134-4
- https://link.springer.com/article/10.1186/s40643-016-0134-4
- https://link.springer.com/content/pdf/10.1186/s40643-016-0134-4.pdf
tags:
- independent
- open-access
- fungal
- scale-transfer
```
