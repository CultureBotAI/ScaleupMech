# IPPAS C-1: new inoculum-volume and pilot-timing findings

- Review: 20261213T112445Z-ippas-c1-volume-timing-initial
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T11:20:01Z
- Finished UTC: 2026-12-13T11:24:45Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Two confirmed minor findings: type the source general-protocol 250-mL inoculum and preserve the same pilot run’s conflicting timing accounts. Existing six numerical quantity cores remain supported. The earlier clean canonical observation is unchanged; these are new initial findings under issue 27.

## Scope And Provenance

Bounded source reassessment of FPH-5 inoculum representation and FPV-70 timing, including every affected repeated field; not a new whole-publication review.

Selection: Exact original canonical SHA256 1f04ed75e6d2ec3716fb69ab6d085de5959fe3c2dcaca8d35add8fe8de1677e4 at held HEAD bb6ccf24ec7d31d406139261f260520f5ff016e1.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base bb6ccf24ec7d31d406139261f260520f5ff016e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context | data/scale_transfers/chlorella-sorokiniana-ippas-c1-batch-scale-context.yaml | maintained | Chlorella sorokiniana IPPAS C-1 batch biomass scale context |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary reassessment of both new findings | passed | True | ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context | Primary methods, dated pilot passages, captions, previously viewed actual plots and selected Table S1 row corroborate both findings. |
| Current native 24-record validation | passed | True | ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context | Reviewer execution after inspect passed for 24 records. |
| Required full native gate | passed | True | ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context | Root actual exit 0; inspected log reports 24 records, 231 passed, 3 skipped, 7 subtests in 22.07 s. |
| Required governed-artifact gate | passed | True | ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context | Root actual exit 0; inspected log confirms 22 governed artifacts match. |

## Scientific And Domain Assessments

### Typed protocol inoculum

completeness: concern. Targets: ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context.

The 250-mL protocol volume is source-supported but untyped; selected-run dose and working volume remain unreported.

### Pilot timing conflict

evidence: concern. Targets: ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context.

The source’s day-9 and 3-plus-10/13-day accounts concern the selected pilot dated run and must coexist without inferred reconciliation.

### Supported boundaries remain intact

scope: supported. Targets: ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context.

Nominal 5 L and working 70 L, selected day-9 concentration and table duration remain supported; no source evidence warrants replacing existing literals or promoting contextual comparisons.

### New findings after an earlier clean observation

provenance: supported. Targets: ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context.

Original clean review is an unchanged historical observation. Neither private preparatory review nor that clean bundle is a previous finding occurrence.

## Findings

### F1: General second-stage inoculum is present in prose but absent as a typed volume

minor / open / confirmed; issue key: ippas-c1-second-stage-inoculum-volume.

Add the source 250 mL as a distinct INOCULUM_VOLUME for the general FPH-5 second-stage protocol. Keep the basis explicitly protocol-scoped: an individually measured dose for selected 05/08/20 is not reported. Align existing volume prose and the volume gap, retaining nominal 5 L and unknown working/final volume. Do not add volumes or infer an actual selected-run dose.

### F2: Same-run pilot timing accounts need preservation and endpoint qualification

minor / open / confirmed; issue key: ippas-c1-pilot-duration-conflict.

Retain the day-9 observation and Table S1 9 d while explicitly preserving section 3.4/Figure 6 September chronology for the same 14/09/20 pilot run. The different selected FPH donor does not make that pilot chronology irrelevant. Qualify selected 9-day batch and unqualified end-of-run/harvest interpretations across sampling, Pfin basis, repeated evidence, comparisons, limitations and gaps. Keep Figure 6 masses/folds outside the quantitative pairs. Do not choose a day-count convention or recompute an endpoint.

## Recommended Actions And Acceptance Checks

### A1

Use the native writer to add the scoped protocol volume and align its supporting evidence and gaps.

- A distinct INOCULUM_VOLUME reports literal 250, value 250, unit mL, qualifier REPORTED and general second-stage protocol basis.
- Nonreporting of a selected-run measured dose is stated without asserting that no such measurement occurred; no working volume or volume sum is inferred.
- Existing six quantity cores remain unchanged; native history and validation pass; independent successor links this exact F1 occurrence.

### A2

Preserve both pilot timing accounts across repeated claims and retain the supported day-9 and Pfin literals.

- Section 3.2/Figure 4c day 9 and Table S1 9 d remain, alongside section 3.4 day-3 transfer, subsequent 10 days and 13-day cycle with the Figure 6 dated-run link.
- Condition, sampling, Pfin basis, repeated evidence, comparisons, limitations and gaps no longer treat day 9 as an independently reconciled full-run end.
- No timing convention, new endpoint, ratio or donor-recipient comparison is inferred; independent successor links this exact F2 occurrence and required native gates pass.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| protocol-inoculum | https://doi.org/10.3390/life12091309; Section 2.3 Flat-Panel 5 L Horizontal PBR (FPH-5), third prose paragraph, first sentence; section 3.4, sole prose paragraph, opening sentences | supports | Methods explicitly reports 250 mL of preceding-stage culture diluted for the second stage. Section 3.4 separately starts its two illustrated transfer cycles with 250 mL. This supports a general-protocol INOCULUM_VOLUME with literal 250, numeric transcription 250, unit mL and REPORTED qualifier. It does not establish an individually measured dose for selected 05/08/20 or a working volume. |
| pilot-timing | https://doi.org/10.3390/life12091309; Section 3.2 Batch Cultivation Mode, third prose paragraph; section 3.4 Accumulation of C. sorokiniana Biomass during the Cultivation Cycle: From the Laboratory to the Pilot Scale, sole prose paragraph; Figure 6 caption, orange date pair | supports | Section 3.2 reports 2.8 g dw L−1 in 9 days at the selected FPV-70 treatment. Section 3.4 separately describes the September transfer on day 3, subsequent accumulation over 10 days and a total 13-day cycle. Figure 6 explicitly identifies that FPV-70 run as 14/09/20, so its chronology cannot be discarded merely because the selected smaller batch is a different donor. The source does not reconcile the day-count accounts; the day-9 observation remains supported. |
| source-versions | https://pmc-oa-opendata.s3.amazonaws.com/PMC9506280.1/PMC9506280.1.xml; Fresh XML sections 2.3, 3.2, 3.4 and Figure 4/6 captions; actual Figures 4 and 6 and Table S1 read during the immediately preceding canonical source assessment | supports | Fresh targeted XML reread is 116229 bytes with SHA256 05232ca5aea73f4b92c4f66de961cd5d4caaa1672809124cdb9fc5092edfa53b. Actual Figure 4 SHA256 756387f00c89de6be14d1d3dce63b5ca0819f91f11d83e6bfe8973b19d96a673 and Figure 6 SHA256 e1cb22f1c5756e5196e8933b867e5410d2c8c94f00ab59123406a0a91f4eeb79 were directly viewed during this ongoing review work, before this new finding bundle. Table S1 was text-read and rendered from the 410683-byte selected PDF member, SHA256 528a5544770c6a35cc9747da9ece03f91be1ba5511c551c628e7e918601e80c0. No figure digitization or source-file write. |
| table-duration | https://pmc-oa-opendata.s3.amazonaws.com/PMC9506280.1/life-12-01309-s001.zip; TablesS1,S2,S3.pdf, page 1, Table S1 FPV-70 row 14/09/20, Pfin and ttotal columns; caption and headers | supports | The previously directly inspected selected row reports Pfin 2.53 g dw L−1 and total time 9 d. These literals must remain intact. Its final-concentration label does not independently resolve the different section 3.4/Figure 6 chronology. |
| current-record | data/scale_transfers/chlorella-sorokiniana-ippas-c1-batch-scale-context.yaml; Entire canonical record; specifically FPH-5 volumes, pilot condition and sampling, repeated source claims, comparisons, limitations and gaps | supports | Current canonical SHA256 1f04ed75e6d2ec3716fb69ab6d085de5959fe3c2dcaca8d35add8fe8de1677e4 is unchanged from CREATE. Its FPH-5 volume array has only nominal 5 L although prose mentions the 250-mL protocol. Its pilot condition says selected 9-day batch and its Figure 6 limitation excludes durations without retaining the relevant same-run conflict. The entire record was read in the preceding canonical review; all affected fields were reassessed here. Exact-array inspection establishes this bounded representation omission; no repository-wide absence is asserted. |
| earlier-observation | reviews/structured/20261213T111628Z-ippas-c1-independent/review.yaml; Authoritative YAML and unchanged rendered review.md sibling | context_only | The earlier canonical pass_with_limitations observation is retained unchanged. This new bounded assessment records two subsequently corroborated omissions, which that observation missed. It is not a finding successor and does not retroactively alter the earlier verdict. |
| native-check | .temp/oa-20261213/review-ippas-new-findings-native.log; Complete current native validator output | supports | Reviewer directly ran .venv/bin/scaleupmech validate after fresh inspect; actual exit 0 validates 24 records. Structural success does not establish scientific completeness. |
| root-gates | .temp/oa-20261213/check-twenty-four-initial.log; Completed full log and sibling check-vendored-twenty-four-initial.log | supports | Root reported terminal exit 0 for both gates on the unchanged 24-record state, and reviewer inspected completed logs: 24 records; 231 passed, 3 skipped, 7 subtests in 22.07 s; 22 governed artifacts match. These are root executions, not reviewer executions. |

## Limits And Additional Notes

- This is a bounded reassessment of two topics after a prior clean assessment missed them; it does not claim a new full scientific review.
- The source does not resolve the differing day-count accounts or establish an individually reported 250-mL dose for selected 05/08/20. These are retained limits, not permission to infer.
- Actual plots and selected supplement were inspected during the immediately preceding canonical review; this new bundle freshly reread the targeted XML passages/captions and reassessed the affected record fields. No full ZIP, raw-data reanalysis or graphical digitization.
- No record/history, source cache, shared-library or Git mutation by this reviewer. Root owns corrective application and publication.
- F1 and F2 are first canonical finding occurrences for their respective stable keys. No previous_occurrences are assigned.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T112445Z-ippas-c1-volume-timing-initial
kind: record
repository: CultureBotAI/ScaleupMech
title: 'IPPAS C-1: new inoculum-volume and pilot-timing findings'
started_at: '2026-12-13T11:20:01Z'
finished_at: '2026-12-13T11:24:45Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The fungal agent authored this record and root applied it. This
    reviewer did not author or edit its science. After the earlier clean canonical
    assessment, new lead notes prompted independent targeted primary rereading that
    confirmed these two previously missed gaps. Root prepared a private correction;
    this finding bundle still assesses only the unchanged original canonical state.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: 'Two confirmed minor findings: type the source general-protocol 250-mL inoculum
  and preserve the same pilot run’s conflicting timing accounts. Existing six numerical
  quantity cores remain supported. The earlier clean canonical observation is unchanged;
  these are new initial findings under issue 27.'
source:
  git_revision: bb6ccf24ec7d31d406139261f260520f5ff016e1
  state: working_tree
  inputs:
  - path: data/scale_transfers/chlorella-sorokiniana-ippas-c1-batch-scale-context.yaml
    sha256: 1f04ed75e6d2ec3716fb69ab6d085de5959fe3c2dcaca8d35add8fe8de1677e4
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: history/records/chlorella-sorokiniana-ippas-c1-batch-scale-context/2026-12-13T111250Z-codex-discover-yeast-fungal-7c1bce.yaml
    sha256: afec438bcc1019899d845492a83f9f8364af17af31f260e1c616ba3be6095dba
    role: context
  - path: reviews/structured/20261213T111628Z-ippas-c1-independent/review.md
    sha256: 21e3d0b6b2b3cb9a5a7358a373feaea198f05a4d73bf9fb8be7be30afca2811e
    role: context
  - path: reviews/structured/20261213T111628Z-ippas-c1-independent/review.yaml
    sha256: ff0e8371423b4b76137439bd90affbd1ed985075167738a07ecd78589b06108f
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Bounded source reassessment of FPH-5 inoculum representation and FPV-70
    timing, including every affected repeated field; not a new whole-publication review.
  selection: Exact original canonical SHA256 1f04ed75e6d2ec3716fb69ab6d085de5959fe3c2dcaca8d35add8fe8de1677e4
    at held HEAD bb6ccf24ec7d31d406139261f260520f5ff016e1.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  exclusions:
  - target: Other scientific topics and other 23 records
    reason: No new scientific disposition beyond the two identified topics; full-corpus
      gates are deterministic.
  - target: Private proposed corrected input
    reason: Not the assessed canonical state and not cleared for insertion by this
      initial finding report.
targets:
- target_id: ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  path: data/scale_transfers/chlorella-sorokiniana-ippas-c1-batch-scale-context.yaml
  label: Chlorella sorokiniana IPPAS C-1 batch biomass scale context
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/chlorella-sorokiniana-ippas-c1-batch-scale-context.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: targeted-primary
  name: Independent primary reassessment of both new findings
  status: passed
  required: true
  summary: Primary methods, dated pilot passages, captions, previously viewed actual
    plots and selected Table S1 row corroborate both findings.
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  evidence_ids:
  - protocol-inoculum
  - pilot-timing
  - table-duration
  - source-versions
- check_id: native-validation
  name: Current native 24-record validation
  status: passed
  required: true
  command: .venv/bin/scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: Reviewer execution after inspect passed for 24 records.
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  evidence_ids:
  - native-check
- check_id: full-gate
  name: Required full native gate
  status: passed
  required: true
  command: just check
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit 0; inspected log reports 24 records, 231 passed, 3 skipped,
    7 subtests in 22.07 s.
  scope_note: Root executed; reviewer inspected the completed log.
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  evidence_ids:
  - root-gates
- check_id: vendored-gate
  name: Required governed-artifact gate
  status: passed
  required: true
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit 0; inspected log confirms 22 governed artifacts match.
  scope_note: Root executed; reviewer inspected the completed log.
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  evidence_ids:
  - root-gates
evidence:
- evidence_id: protocol-inoculum
  kind: primary_source
  reference: https://doi.org/10.3390/life12091309
  locator: Section 2.3 Flat-Panel 5 L Horizontal PBR (FPH-5), third prose paragraph,
    first sentence; section 3.4, sole prose paragraph, opening sentences
  accessed_at: '2026-12-13T11:24:45Z'
  support: supports
  summary: Methods explicitly reports 250 mL of preceding-stage culture diluted for
    the second stage. Section 3.4 separately starts its two illustrated transfer cycles
    with 250 mL. This supports a general-protocol INOCULUM_VOLUME with literal 250,
    numeric transcription 250, unit mL and REPORTED qualifier. It does not establish
    an individually measured dose for selected 05/08/20 or a working volume.
- evidence_id: pilot-timing
  kind: primary_source
  reference: https://doi.org/10.3390/life12091309
  locator: 'Section 3.2 Batch Cultivation Mode, third prose paragraph; section 3.4
    Accumulation of C. sorokiniana Biomass during the Cultivation Cycle: From the
    Laboratory to the Pilot Scale, sole prose paragraph; Figure 6 caption, orange
    date pair'
  accessed_at: '2026-12-13T11:24:45Z'
  support: supports
  summary: Section 3.2 reports 2.8 g dw L−1 in 9 days at the selected FPV-70 treatment.
    Section 3.4 separately describes the September transfer on day 3, subsequent accumulation
    over 10 days and a total 13-day cycle. Figure 6 explicitly identifies that FPV-70
    run as 14/09/20, so its chronology cannot be discarded merely because the selected
    smaller batch is a different donor. The source does not reconcile the day-count
    accounts; the day-9 observation remains supported.
- evidence_id: source-versions
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC9506280.1/PMC9506280.1.xml
  locator: Fresh XML sections 2.3, 3.2, 3.4 and Figure 4/6 captions; actual Figures
    4 and 6 and Table S1 read during the immediately preceding canonical source assessment
  accessed_at: '2026-12-13T11:24:45Z'
  support: supports
  summary: Fresh targeted XML reread is 116229 bytes with SHA256 05232ca5aea73f4b92c4f66de961cd5d4caaa1672809124cdb9fc5092edfa53b.
    Actual Figure 4 SHA256 756387f00c89de6be14d1d3dce63b5ca0819f91f11d83e6bfe8973b19d96a673
    and Figure 6 SHA256 e1cb22f1c5756e5196e8933b867e5410d2c8c94f00ab59123406a0a91f4eeb79
    were directly viewed during this ongoing review work, before this new finding
    bundle. Table S1 was text-read and rendered from the 410683-byte selected PDF
    member, SHA256 528a5544770c6a35cc9747da9ece03f91be1ba5511c551c628e7e918601e80c0.
    No figure digitization or source-file write.
- evidence_id: table-duration
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC9506280.1/life-12-01309-s001.zip
  locator: TablesS1,S2,S3.pdf, page 1, Table S1 FPV-70 row 14/09/20, Pfin and ttotal
    columns; caption and headers
  accessed_at: '2026-12-13T11:24:45Z'
  support: supports
  summary: The previously directly inspected selected row reports Pfin 2.53 g dw L−1
    and total time 9 d. These literals must remain intact. Its final-concentration
    label does not independently resolve the different section 3.4/Figure 6 chronology.
- evidence_id: current-record
  kind: record_content
  reference: data/scale_transfers/chlorella-sorokiniana-ippas-c1-batch-scale-context.yaml
  locator: Entire canonical record; specifically FPH-5 volumes, pilot condition and
    sampling, repeated source claims, comparisons, limitations and gaps
  accessed_at: '2026-12-13T11:24:45Z'
  support: supports
  summary: Current canonical SHA256 1f04ed75e6d2ec3716fb69ab6d085de5959fe3c2dcaca8d35add8fe8de1677e4
    is unchanged from CREATE. Its FPH-5 volume array has only nominal 5 L although
    prose mentions the 250-mL protocol. Its pilot condition says selected 9-day batch
    and its Figure 6 limitation excludes durations without retaining the relevant
    same-run conflict. The entire record was read in the preceding canonical review;
    all affected fields were reassessed here. Exact-array inspection establishes this
    bounded representation omission; no repository-wide absence is asserted.
- evidence_id: earlier-observation
  kind: record_content
  reference: reviews/structured/20261213T111628Z-ippas-c1-independent/review.yaml
  locator: Authoritative YAML and unchanged rendered review.md sibling
  accessed_at: '2026-12-13T11:24:45Z'
  support: context_only
  summary: The earlier canonical pass_with_limitations observation is retained unchanged.
    This new bounded assessment records two subsequently corroborated omissions, which
    that observation missed. It is not a finding successor and does not retroactively
    alter the earlier verdict.
- evidence_id: native-check
  kind: validation
  reference: .temp/oa-20261213/review-ippas-new-findings-native.log
  locator: Complete current native validator output
  accessed_at: '2026-12-13T11:24:45Z'
  support: supports
  summary: Reviewer directly ran .venv/bin/scaleupmech validate after fresh inspect;
    actual exit 0 validates 24 records. Structural success does not establish scientific
    completeness.
- evidence_id: root-gates
  kind: validation
  reference: .temp/oa-20261213/check-twenty-four-initial.log
  locator: Completed full log and sibling check-vendored-twenty-four-initial.log
  accessed_at: '2026-12-13T11:24:45Z'
  support: supports
  summary: 'Root reported terminal exit 0 for both gates on the unchanged 24-record
    state, and reviewer inspected completed logs: 24 records; 231 passed, 3 skipped,
    7 subtests in 22.07 s; 22 governed artifacts match. These are root executions,
    not reviewer executions.'
assessments:
- assessment_id: inoculum
  area: completeness
  topic: Typed protocol inoculum
  outcome: concern
  summary: The 250-mL protocol volume is source-supported but untyped; selected-run
    dose and working volume remain unreported.
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  evidence_ids:
  - protocol-inoculum
  - current-record
- assessment_id: timing
  area: evidence
  topic: Pilot timing conflict
  outcome: concern
  summary: The source’s day-9 and 3-plus-10/13-day accounts concern the selected pilot
    dated run and must coexist without inferred reconciliation.
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  evidence_ids:
  - pilot-timing
  - table-duration
  - source-versions
  - current-record
- assessment_id: preserved-core
  area: scope
  topic: Supported boundaries remain intact
  outcome: supported
  summary: Nominal 5 L and working 70 L, selected day-9 concentration and table duration
    remain supported; no source evidence warrants replacing existing literals or promoting
    contextual comparisons.
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  evidence_ids:
  - protocol-inoculum
  - pilot-timing
  - table-duration
- assessment_id: lineage
  area: provenance
  topic: New findings after an earlier clean observation
  outcome: supported
  summary: Original clean review is an unchanged historical observation. Neither private
    preparatory review nor that clean bundle is a previous finding occurrence.
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  evidence_ids:
  - earlier-observation
findings:
- finding_id: F1
  issue_key: ippas-c1-second-stage-inoculum-volume
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: General second-stage inoculum is present in prose but absent as a typed volume
  description: 'Add the source 250 mL as a distinct INOCULUM_VOLUME for the general
    FPH-5 second-stage protocol. Keep the basis explicitly protocol-scoped: an individually
    measured dose for selected 05/08/20 is not reported. Align existing volume prose
    and the volume gap, retaining nominal 5 L and unknown working/final volume. Do
    not add volumes or infer an actual selected-run dose.'
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  field_paths:
  - conditions[0].volumes
  - conditions[0].description
  - conditions[0].volumes[0].quantity.evidence[0]
  - conditions[0].evidence[0]
  - evidence[1]
  - limitations[0]
  - research_gaps[0]
  evidence_ids:
  - protocol-inoculum
  - current-record
  - source-versions
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/chlorella-sorokiniana-ippas-c1-batch-scale-context.yaml
    role: Native scientific record maintained through just new-history
  rule_id: 'docs/record-review-profile.md: preserve volume roles, sampling context
    and unresolved source conflicts'
  native_severity: minor
  normalization_reason: Bounded non-blocking completeness omission. The existing volume
    is correctly typed, the inoculum is already acknowledged in prose, and identity,
    six existing quantity cores and SCALE_CONTEXT remain supported.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/27
- finding_id: F2
  issue_key: ippas-c1-pilot-duration-conflict
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Same-run pilot timing accounts need preservation and endpoint qualification
  description: Retain the day-9 observation and Table S1 9 d while explicitly preserving
    section 3.4/Figure 6 September chronology for the same 14/09/20 pilot run. The
    different selected FPH donor does not make that pilot chronology irrelevant. Qualify
    selected 9-day batch and unqualified end-of-run/harvest interpretations across
    sampling, Pfin basis, repeated evidence, comparisons, limitations and gaps. Keep
    Figure 6 masses/folds outside the quantitative pairs. Do not choose a day-count
    convention or recompute an endpoint.
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  field_paths:
  - conditions[1].description
  - measurements[1].sampling_context
  - measurements[3].sampling_context
  - measurements[3].quantity.basis
  - comparisons[0].comparability_basis
  - comparisons[1].comparability_basis
  - limitations[8]
  - research_gaps[2]
  - research_gaps[3]
  - conditions[1].evidence[2]
  - measurements[1].quantity.evidence[0]
  - comparisons[0].evidence[3]
  - comparisons[1].evidence[3]
  - evidence[9]
  - conditions[1].evidence[3]
  - measurements[3].quantity.evidence[0]
  - comparisons[0].evidence[5]
  - comparisons[1].evidence[5]
  - evidence[11]
  - process_context.evidence[1]
  - conditions[1].evidence[5]
  - comparisons[0].evidence[1]
  - comparisons[1].evidence[1]
  - evidence[12]
  - process_context.evidence[0]
  - comparisons[0].evidence[0]
  - comparisons[1].evidence[0]
  - evidence[13]
  evidence_ids:
  - pilot-timing
  - table-duration
  - source-versions
  - current-record
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/chlorella-sorokiniana-ippas-c1-batch-scale-context.yaml
    role: Native scientific record maintained through just new-history
  rule_id: 'docs/record-review-profile.md: preserve volume roles, sampling context
    and unresolved source conflicts'
  native_severity: minor
  normalization_reason: Bounded contextual timing and provenance gap. The retained
    day-9 observation, table duration and biomass literals are source-supported; the
    needed correction preserves an additional conflicting account without replacing
    quantities or asserting comparability.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/27
actions:
- action_id: A1
  description: Use the native writer to add the scoped protocol volume and align its
    supporting evidence and gaps.
  finding_ids:
  - F1
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/chlorella-sorokiniana-ippas-c1-batch-scale-context.yaml
    role: Native scientific record maintained through just new-history
  acceptance_checks:
  - A distinct INOCULUM_VOLUME reports literal 250, value 250, unit mL, qualifier
    REPORTED and general second-stage protocol basis.
  - Nonreporting of a selected-run measured dose is stated without asserting that
    no such measurement occurred; no working volume or volume sum is inferred.
  - Existing six quantity cores remain unchanged; native history and validation pass;
    independent successor links this exact F1 occurrence.
- action_id: A2
  description: Preserve both pilot timing accounts across repeated claims and retain
    the supported day-9 and Pfin literals.
  finding_ids:
  - F2
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/chlorella-sorokiniana-ippas-c1-batch-scale-context.yaml
    role: Native scientific record maintained through just new-history
  acceptance_checks:
  - Section 3.2/Figure 4c day 9 and Table S1 9 d remain, alongside section 3.4 day-3
    transfer, subsequent 10 days and 13-day cycle with the Figure 6 dated-run link.
  - Condition, sampling, Pfin basis, repeated evidence, comparisons, limitations and
    gaps no longer treat day 9 as an independently reconciled full-run end.
  - No timing convention, new endpoint, ratio or donor-recipient comparison is inferred;
    independent successor links this exact F2 occurrence and required native gates
    pass.
limitations:
- This is a bounded reassessment of two topics after a prior clean assessment missed
  them; it does not claim a new full scientific review.
- The source does not resolve the differing day-count accounts or establish an individually
  reported 250-mL dose for selected 05/08/20. These are retained limits, not permission
  to infer.
- Actual plots and selected supplement were inspected during the immediately preceding
  canonical review; this new bundle freshly reread the targeted XML passages/captions
  and reassessed the affected record fields. No full ZIP, raw-data reanalysis or graphical
  digitization.
- No record/history, source cache, shared-library or Git mutation by this reviewer.
  Root owns corrective application and publication.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T111628Z-ippas-c1-independent
  relationship: Earlier clean canonical observation retained unchanged; this new initial-finding
    assessment corroborates two omissions missed there. No finding predecessor or
    resolution is asserted.
notes:
- F1 and F2 are first canonical finding occurrences for their respective stable keys.
  No previous_occurrences are assigned.
links:
- https://doi.org/10.3390/life12091309
- https://github.com/CultureBotAI/ScaleupMech/issues/27
tags:
- independent
- scientific-review
- initial-findings
- inoculum-volume
- timing-conflict
```
