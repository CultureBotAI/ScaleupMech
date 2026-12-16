# IPPAS C-1: independent resolution of inoculum-volume and pilot-timing findings

- Review: 20261213T112804Z-ippas-c1-volume-timing-resolved
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T11:25:59Z
- Finished UTC: 2026-12-13T11:28:04Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Both issue-27 curation findings are resolved in the corrected canonical record. The 250-mL inoculum is explicitly general-protocol evidence, and both pilot timing accounts are retained without reconciliation. All six earlier quantity cores and measurement identities are unchanged; a seventh typed quantity is added. Source uncertainty remains explicit.

## Scope And Provenance

Bounded independent scientific re-review of both issue-27 findings across all seven F1 and 28 F2 prior field paths, the added quantity and native EDIT. This is not a new full-publication or whole-corpus assessment.

Selection: Corrected canonical SHA256 24af94b35dca11c842bba5a70fdb7413bae49b83a474e8a470c1fd64486c066c at held HEAD bb6ccf24ec7d31d406139261f260520f5ff016e1.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base bb6ccf24ec7d31d406139261f260520f5ff016e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context | data/scale_transfers/chlorella-sorokiniana-ippas-c1-batch-scale-context.yaml | maintained | Chlorella sorokiniana IPPAS C-1 batch biomass scale context |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary correction reassessment | passed | True | ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context | Source passages and previously inspected actual figures/Table S1 support both corrections and retained uncertainty; all prior finding field scopes assessed. |
| Current native 24-record validation | passed | True | ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context | Reviewer execution after corrected-state inspect passed for 24 records. |
| Required full native gate | passed | True | ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context | Root actual exit 0 on corrected 24 state; inspected log has 231 passed, 3 skipped, 7 subtests in 21.89 s. |
| Required governed-artifact gate | passed | True | ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context | Root actual exit 0 on corrected state; inspected log confirms 22 governed artifacts match. |
| Finding lineage, numeric preservation and native EDIT | passed | True | ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context | All prior finding targets and field paths retained; exact predecessor pairs unchanged; six original numeric cores and native correction history checked. |

## Scientific And Domain Assessments

### Scoped typed inoculum

completeness: supported. Targets: ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context.

New INOCULUM_VOLUME retains 250 mL as general second-stage protocol evidence, with explicit lack of individually reported selected-run measurement and no working-volume inference.

### Pilot timing conflict preserved

evidence: supported. Targets: ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context.

Both timing accounts are now explicit in condition, sampling, Pfin basis, repeated claims, comparisons, gaps and limitations; day9 remains an observation/table report rather than a reconciled end-of-run assertion.

### Original numerical and comparison boundaries

scope: supported. Targets: ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context.

All six original numerical cores and measurement identities remain unchanged; one distinct inoculum quantity is added. SCALE_CONTEXT and both CONTEXT_ONLY comparisons remain, with no inferred mass, ratio, timing convention or donor pair.

### Append-only correction and exact finding ancestry

provenance: supported. Targets: ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context.

AI-authored native EDIT is appended to the original CREATE. Initial issue-27 F1/F2 and earlier clean review pairs remain immutable. This report resolves the two exact initial occurrences and does not rewrite the earlier observations.

## Findings

### F1: General second-stage inoculum is present in prose but absent as a typed volume

minor / resolved / confirmed; issue key: ippas-c1-second-stage-inoculum-volume.

The original representation omitted the typed 250-mL general second-stage inoculum. The corrected record adds it with source literal, qualifier, unit, numeric transcription and protocol-scoped basis, and aligns the prior volume evidence, condition description and gap without inferring selected-run measurement or working volume.

Disposition: Independently checked Methods 2.3 and Results 3.4 against added conditions[0].volumes[1] and all seven original F1 paths. Exact 250 mL is typed INOCULUM_VOLUME with general-protocol basis; the selected-run measurement is explicitly unreported. Original quantity cores, nominal 5 L and working 70 L are preserved. Native 24 and corrected full/vendored gates passed.

### F2: Same-run pilot timing accounts need preservation and endpoint qualification

minor / resolved / confirmed; issue key: ippas-c1-pilot-duration-conflict.

The original record omitted the same pilot run’s conflicting timing account when excluding Figure 6 durations. The corrected record preserves day 9/Table S1 9 d and the September day 3 transfer/subsequent 10 days/13-day cycle, qualifies final-run interpretations and leaves underlying timing unreconciled.

Disposition: Independently reread Results 3.2/3.4 and dated Figure 6 caption against all 28 original F2 paths and the added limitation. The correction preserves both accounts without choosing a duration, changing endpoint literals or excluding relevant same-run chronology. Resolution concerns the curation omission, not the underlying publication conflict. Native 24 and corrected full/vendored gates passed.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| protocol-inoculum | https://doi.org/10.3390/life12091309; Section 2.3 Flat-Panel 5 L Horizontal PBR (FPH-5), third prose paragraph, first sentence; section 3.4, sole prose paragraph, opening sentences | supports | Methods explicitly reports 250 mL of preceding-stage culture diluted for the second stage. Section 3.4 separately starts its two illustrated transfer cycles with 250 mL. This supports a general-protocol INOCULUM_VOLUME with literal 250, numeric transcription 250, unit mL and REPORTED qualifier. It does not establish an individually measured dose for selected 05/08/20 or a working volume. |
| pilot-timing | https://doi.org/10.3390/life12091309; Section 3.2 Batch Cultivation Mode, third prose paragraph; section 3.4 Accumulation of C. sorokiniana Biomass during the Cultivation Cycle: From the Laboratory to the Pilot Scale, sole prose paragraph; Figure 6 caption, orange date pair | supports | Section 3.2 reports 2.8 g dw L−1 in 9 days at the selected FPV-70 treatment. Section 3.4 separately describes the September transfer on day 3, subsequent accumulation over 10 days and a total 13-day cycle. Figure 6 explicitly identifies that FPV-70 run as 14/09/20, so its chronology cannot be discarded merely because the selected smaller batch is a different donor. The source does not reconcile the day-count accounts; the day-9 observation remains supported. |
| source-versions | https://pmc-oa-opendata.s3.amazonaws.com/PMC9506280.1/PMC9506280.1.xml; Fresh XML sections 2.3, 3.2, 3.4 and Figure 4/6 captions; actual Figures 4 and 6 and Table S1 read during the immediately preceding canonical source assessment | supports | Fresh targeted primary XML reread after inspect matches SHA256 05232ca5aea73f4b92c4f66de961cd5d4caaa1672809124cdb9fc5092edfa53b. Methods 2.3 paragraph 3, Results 3.2 paragraph 3 and Results 3.4 sole paragraph independently support the correction. The actual Figures 4/6 and selected Table S1 page already inspected during this continuous review work retain the hashes and bounded access scope documented in the initial finding report; no new plot digitization or source-file write. |
| table-duration | https://pmc-oa-opendata.s3.amazonaws.com/PMC9506280.1/life-12-01309-s001.zip; TablesS1,S2,S3.pdf, page 1, Table S1 FPV-70 row 14/09/20, Pfin and ttotal columns; caption and headers | supports | The previously directly inspected selected row reports Pfin 2.53 g dw L−1 and total time 9 d. These literals must remain intact. Its final-concentration label does not independently resolve the different section 3.4/Figure 6 chronology. |
| current-record | data/scale_transfers/chlorella-sorokiniana-ippas-c1-batch-scale-context.yaml; All prior F1/F2 fields, added conditions[0].volumes[1], source evidence, all seven quantities and native EDIT sidecar | supports | Corrected canonical SHA256 24af94b35dca11c842bba5a70fdb7413bae49b83a474e8a470c1fd64486c066c now types the general-protocol 250 mL and retains the September chronology beside the day-9 observation/Table S1 duration. All seven F1 and 28 F2 prior field paths were inspected. Six original numerical cores and measurement IDs, names, endpoints and evidence levels remain unchanged. The only new quantity is the inoculum; the appended 2026-12-13T11:25:34Z native EDIT names codex-researcher as AI agent. New inoculum evidence and the added timing limitation are also source-supported. |
| earlier-observation | reviews/structured/20261213T112445Z-ippas-c1-volume-timing-initial/review.yaml; Initial F1/F2 finding objects and unchanged rendered Markdown sibling; original clean review retained separately | supports | Initial issue-27 bundle remains byte-identical: YAML 295bae8d630bac82cc1fe70ec5de947b114eb09e916872aa7e65588889fd50bd and Markdown b84f7e8832744af11b21e483961efcf782508970e563c13b490b7770e50431a3. Each successor finding preserves its stable key, all target and field scopes, issue 27 and exact repository/review/finding predecessor. The earlier 20261213T111628Z clean pair is also unchanged and is not a finding predecessor. |
| native-check | .temp/oa-20261213/review-ippas-resolved-native.log; Complete current native validator output | supports | Reviewer directly ran .venv/bin/scaleupmech validate after fresh corrected-state inspect; actual exit 0 validates 24 current records. |
| root-gates | .temp/oa-20261213/check-twenty-four-corrected.log; Completed corrected full log and sibling check-vendored-twenty-four-corrected.log | supports | Root reported terminal exit 0 for corrected-state sessions 63745 and 10676. Reviewer inspected both complete logs: 24 records; 231 passed, 3 skipped, 7 subtests in 21.89 s; 22 governed artifacts match. Root executed both gates; reviewer did not. |

## Limits And Additional Notes

- This is a bounded correction re-review, not a new complete scientific assessment of the entire publication or corpus.
- The source’s day-count accounts remain unreconciled. No preferred duration, endpoint replacement or timing convention is inferred.
- The 250-mL quantity is general-protocol evidence. The selected 05/08/20 dose and FPH-5 working/final volume remain unreported.
- Actual plots and the selected supplement were directly inspected earlier in this ongoing review; the new targeted XML reread is documented. No raw-data reanalysis, digitization, source-file or library write.
- Native validation was reviewer-executed; full/vendored corrected gates were root-executed with reviewer log inspection. Git publication and hosted checks are outside this saved observation.
- This is the canonical successor to the two open findings in 20261213T112445Z-ippas-c1-volume-timing-initial. It is not a first canonical occurrence and asserts no ancestry to private prospective reviews.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T112804Z-ippas-c1-volume-timing-resolved
kind: record
repository: CultureBotAI/ScaleupMech
title: 'IPPAS C-1: independent resolution of inoculum-volume and pilot-timing findings'
started_at: '2026-12-13T11:25:59Z'
finished_at: '2026-12-13T11:28:04Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The fungal agent authored the original record and root performed
    the correction. This reviewer did not edit canonical science/history. It independently
    checked the corrected input after fresh inspect, reread the relevant primary passages,
    checked all 35 prior finding field paths and native EDIT provenance, and retains
    its own original clean and initial-finding reports unchanged.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Both issue-27 curation findings are resolved in the corrected canonical record.
  The 250-mL inoculum is explicitly general-protocol evidence, and both pilot timing
  accounts are retained without reconciliation. All six earlier quantity cores and
  measurement identities are unchanged; a seventh typed quantity is added. Source
  uncertainty remains explicit.
source:
  git_revision: bb6ccf24ec7d31d406139261f260520f5ff016e1
  state: working_tree
  inputs:
  - path: data/scale_transfers/chlorella-sorokiniana-ippas-c1-batch-scale-context.yaml
    sha256: 24af94b35dca11c842bba5a70fdb7413bae49b83a474e8a470c1fd64486c066c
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
  - path: history/records/chlorella-sorokiniana-ippas-c1-batch-scale-context/2026-12-13T112534Z-codex-researcher-57b9e7.yaml
    sha256: ef1377fb06ad244c753a0c2b0934830f8e8c68e3193765c6a6255c6c40471625
    role: context
  - path: reviews/structured/20261213T111628Z-ippas-c1-independent/review.md
    sha256: 21e3d0b6b2b3cb9a5a7358a373feaea198f05a4d73bf9fb8be7be30afca2811e
    role: context
  - path: reviews/structured/20261213T111628Z-ippas-c1-independent/review.yaml
    sha256: ff0e8371423b4b76137439bd90affbd1ed985075167738a07ecd78589b06108f
    role: context
  - path: reviews/structured/20261213T112445Z-ippas-c1-volume-timing-initial/review.md
    sha256: b84f7e8832744af11b21e483961efcf782508970e563c13b490b7770e50431a3
    role: context
  - path: reviews/structured/20261213T112445Z-ippas-c1-volume-timing-initial/review.yaml
    sha256: 295bae8d630bac82cc1fe70ec5de947b114eb09e916872aa7e65588889fd50bd
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Bounded independent scientific re-review of both issue-27 findings
    across all seven F1 and 28 F2 prior field paths, the added quantity and native
    EDIT. This is not a new full-publication or whole-corpus assessment.
  selection: Corrected canonical SHA256 24af94b35dca11c842bba5a70fdb7413bae49b83a474e8a470c1fd64486c066c
    at held HEAD bb6ccf24ec7d31d406139261f260520f5ff016e1.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  exclusions:
  - target: Other 23 records and unrelated IPPAS topics
    reason: No new scientific disposition beyond the two scoped findings; 24-record
      gates are deterministic.
  - target: Underlying source discrepancy resolution
    reason: The publication does not reconcile day-count accounts or establish the
      selected-run inoculum dose; the curation now preserves these limits.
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
  name: Independent primary correction reassessment
  status: passed
  required: true
  summary: Source passages and previously inspected actual figures/Table S1 support
    both corrections and retained uncertainty; all prior finding field scopes assessed.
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
  summary: Reviewer execution after corrected-state inspect passed for 24 records.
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
  summary: Root actual exit 0 on corrected 24 state; inspected log has 231 passed,
    3 skipped, 7 subtests in 21.89 s.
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
  summary: Root actual exit 0 on corrected state; inspected log confirms 22 governed
    artifacts match.
  scope_note: Root executed; reviewer inspected the completed log.
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  evidence_ids:
  - root-gates
- check_id: lineage-and-core
  name: Finding lineage, numeric preservation and native EDIT
  status: passed
  required: true
  summary: All prior finding targets and field paths retained; exact predecessor pairs
    unchanged; six original numeric cores and native correction history checked.
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  evidence_ids:
  - current-record
  - earlier-observation
evidence:
- evidence_id: protocol-inoculum
  kind: primary_source
  reference: https://doi.org/10.3390/life12091309
  locator: Section 2.3 Flat-Panel 5 L Horizontal PBR (FPH-5), third prose paragraph,
    first sentence; section 3.4, sole prose paragraph, opening sentences
  accessed_at: '2026-12-13T11:28:04Z'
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
  accessed_at: '2026-12-13T11:28:04Z'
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
  accessed_at: '2026-12-13T11:28:04Z'
  support: supports
  summary: Fresh targeted primary XML reread after inspect matches SHA256 05232ca5aea73f4b92c4f66de961cd5d4caaa1672809124cdb9fc5092edfa53b.
    Methods 2.3 paragraph 3, Results 3.2 paragraph 3 and Results 3.4 sole paragraph
    independently support the correction. The actual Figures 4/6 and selected Table
    S1 page already inspected during this continuous review work retain the hashes
    and bounded access scope documented in the initial finding report; no new plot
    digitization or source-file write.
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
  locator: All prior F1/F2 fields, added conditions[0].volumes[1], source evidence,
    all seven quantities and native EDIT sidecar
  accessed_at: '2026-12-13T11:28:04Z'
  support: supports
  summary: Corrected canonical SHA256 24af94b35dca11c842bba5a70fdb7413bae49b83a474e8a470c1fd64486c066c
    now types the general-protocol 250 mL and retains the September chronology beside
    the day-9 observation/Table S1 duration. All seven F1 and 28 F2 prior field paths
    were inspected. Six original numerical cores and measurement IDs, names, endpoints
    and evidence levels remain unchanged. The only new quantity is the inoculum; the
    appended 2026-12-13T11:25:34Z native EDIT names codex-researcher as AI agent.
    New inoculum evidence and the added timing limitation are also source-supported.
- evidence_id: earlier-observation
  kind: record_content
  reference: reviews/structured/20261213T112445Z-ippas-c1-volume-timing-initial/review.yaml
  locator: Initial F1/F2 finding objects and unchanged rendered Markdown sibling;
    original clean review retained separately
  accessed_at: '2026-12-13T11:28:04Z'
  support: supports
  summary: 'Initial issue-27 bundle remains byte-identical: YAML 295bae8d630bac82cc1fe70ec5de947b114eb09e916872aa7e65588889fd50bd
    and Markdown b84f7e8832744af11b21e483961efcf782508970e563c13b490b7770e50431a3.
    Each successor finding preserves its stable key, all target and field scopes,
    issue 27 and exact repository/review/finding predecessor. The earlier 20261213T111628Z
    clean pair is also unchanged and is not a finding predecessor.'
- evidence_id: native-check
  kind: validation
  reference: .temp/oa-20261213/review-ippas-resolved-native.log
  locator: Complete current native validator output
  accessed_at: '2026-12-13T11:28:04Z'
  support: supports
  summary: Reviewer directly ran .venv/bin/scaleupmech validate after fresh corrected-state
    inspect; actual exit 0 validates 24 current records.
- evidence_id: root-gates
  kind: validation
  reference: .temp/oa-20261213/check-twenty-four-corrected.log
  locator: Completed corrected full log and sibling check-vendored-twenty-four-corrected.log
  accessed_at: '2026-12-13T11:28:04Z'
  support: supports
  summary: 'Root reported terminal exit 0 for corrected-state sessions 63745 and 10676.
    Reviewer inspected both complete logs: 24 records; 231 passed, 3 skipped, 7 subtests
    in 21.89 s; 22 governed artifacts match. Root executed both gates; reviewer did
    not.'
assessments:
- assessment_id: inoculum
  area: completeness
  topic: Scoped typed inoculum
  outcome: supported
  summary: New INOCULUM_VOLUME retains 250 mL as general second-stage protocol evidence,
    with explicit lack of individually reported selected-run measurement and no working-volume
    inference.
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  evidence_ids:
  - protocol-inoculum
  - current-record
- assessment_id: timing
  area: evidence
  topic: Pilot timing conflict preserved
  outcome: supported
  summary: Both timing accounts are now explicit in condition, sampling, Pfin basis,
    repeated claims, comparisons, gaps and limitations; day9 remains an observation/table
    report rather than a reconciled end-of-run assertion.
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  evidence_ids:
  - pilot-timing
  - table-duration
  - source-versions
  - current-record
- assessment_id: preserved-core
  area: scope
  topic: Original numerical and comparison boundaries
  outcome: supported
  summary: All six original numerical cores and measurement identities remain unchanged;
    one distinct inoculum quantity is added. SCALE_CONTEXT and both CONTEXT_ONLY comparisons
    remain, with no inferred mass, ratio, timing convention or donor pair.
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  evidence_ids:
  - current-record
  - protocol-inoculum
  - pilot-timing
  - table-duration
- assessment_id: lineage
  area: provenance
  topic: Append-only correction and exact finding ancestry
  outcome: supported
  summary: AI-authored native EDIT is appended to the original CREATE. Initial issue-27
    F1/F2 and earlier clean review pairs remain immutable. This report resolves the
    two exact initial occurrences and does not rewrite the earlier observations.
  target_ids:
  - ScaleupMech:chlorella-sorokiniana-ippas-c1-batch-scale-context
  evidence_ids:
  - current-record
  - earlier-observation
findings:
- finding_id: F1
  issue_key: ippas-c1-second-stage-inoculum-volume
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: General second-stage inoculum is present in prose but absent as a typed volume
  description: The original representation omitted the typed 250-mL general second-stage
    inoculum. The corrected record adds it with source literal, qualifier, unit, numeric
    transcription and protocol-scoped basis, and aligns the prior volume evidence,
    condition description and gap without inferring selected-run measurement or working
    volume.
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
  - earlier-observation
  - native-check
  - root-gates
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
  disposition_reason: Independently checked Methods 2.3 and Results 3.4 against added
    conditions[0].volumes[1] and all seven original F1 paths. Exact 250 mL is typed
    INOCULUM_VOLUME with general-protocol basis; the selected-run measurement is explicitly
    unreported. Original quantity cores, nominal 5 L and working 70 L are preserved.
    Native 24 and corrected full/vendored gates passed.
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T112445Z-ippas-c1-volume-timing-initial
    finding_id: F1
- finding_id: F2
  issue_key: ippas-c1-pilot-duration-conflict
  category: evidence
  severity: minor
  status: resolved
  certainty: confirmed
  title: Same-run pilot timing accounts need preservation and endpoint qualification
  description: The original record omitted the same pilot run’s conflicting timing
    account when excluding Figure 6 durations. The corrected record preserves day
    9/Table S1 9 d and the September day 3 transfer/subsequent 10 days/13-day cycle,
    qualifies final-run interpretations and leaves underlying timing unreconciled.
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
  - earlier-observation
  - native-check
  - root-gates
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
  disposition_reason: Independently reread Results 3.2/3.4 and dated Figure 6 caption
    against all 28 original F2 paths and the added limitation. The correction preserves
    both accounts without choosing a duration, changing endpoint literals or excluding
    relevant same-run chronology. Resolution concerns the curation omission, not the
    underlying publication conflict. Native 24 and corrected full/vendored gates passed.
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T112445Z-ippas-c1-volume-timing-initial
    finding_id: F2
actions: []
limitations:
- This is a bounded correction re-review, not a new complete scientific assessment
  of the entire publication or corpus.
- The source’s day-count accounts remain unreconciled. No preferred duration, endpoint
  replacement or timing convention is inferred.
- The 250-mL quantity is general-protocol evidence. The selected 05/08/20 dose and
  FPH-5 working/final volume remain unreported.
- Actual plots and the selected supplement were directly inspected earlier in this
  ongoing review; the new targeted XML reread is documented. No raw-data reanalysis,
  digitization, source-file or library write.
- Native validation was reviewer-executed; full/vendored corrected gates were root-executed
  with reviewer log inspection. Git publication and hosted checks are outside this
  saved observation.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T112445Z-ippas-c1-volume-timing-initial
  relationship: Independent corrected-record successor explicitly resolves exact initial
    F1 and F2 while retaining the predecessor files unchanged.
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T111628Z-ippas-c1-independent
  relationship: Earlier clean canonical observation is preserved unchanged as historical
    context; it is not a finding predecessor.
notes:
- This is the canonical successor to the two open findings in 20261213T112445Z-ippas-c1-volume-timing-initial.
  It is not a first canonical occurrence and asserts no ancestry to private prospective
  reviews.
links:
- https://doi.org/10.3390/life12091309
- https://github.com/CultureBotAI/ScaleupMech/issues/27
tags:
- independent
- scientific-review
- resolved-findings
- inoculum-volume
- timing-conflict
```
