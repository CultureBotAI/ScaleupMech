# NCYC 4331 phosphoric-acid batch lipid scale transfer: independent canonical review

- Review: 20261213T103536Z-ncyc4331-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T10:33:06Z
- Finished UTC: 2026-12-13T10:35:36Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two phosphoric-acid batch arms, four volume quantities and six outcomes are supported. Table 1 biomass and lipid maxima remain separate from source-calculated lipid productivity and from its DCW-based time definition. Duplicate mean ± SE at 2 L is distinguished from the 50-L singlicate. The source supports a bounded same-strain scale comparison; timing, water and replication differences preclude a statistical-equivalence or isolated-scale-effect claim. No confirmed curation defect was found in this canonical record.

## Scope And Provenance

Complete scientific review of the named canonical record: identity, four volume quantities, six measurements, three comparisons, evidence placement, limitations and history. Primary coverage is limited to evidence supporting this selected phosphoric-acid batch pair.

Selection: Exact maintained NCYC 4331 record at frozen HEAD 14a3e1153372d9a05621ec2906f03c207fc4db06 and canonical SHA256 0296d31b1729765c63f3d5ac44c8484eef450f2e0f2265e470b1f280fa93299a
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 14a3e1153372d9a05621ec2906f03c207fc4db06.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml | maintained | Metschnikowia pulcherrima NCYC 4331 phosphoric-acid batch lipid scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary scientific assessment | passed | True | ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | Primary text, complete Table 1, selected actual figures, exact endpoint roles and all record claims were assessed with source limits preserved. |
| Canonical identity, equality and CREATE history | passed | True | ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | Exact canonical hash matches the frozen identity ledger; scientific content equals the reviewed draft and the single appended CREATE sidecar is valid and correctly attributed. |
| Native twenty-record validation | passed | True | ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | Reviewer execution passed for twenty current records. |
| Required full native checks | passed | True | ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | Root actual exit 0; completed log inspected: twenty records, 231 passed, 3 skipped, 7 subtests in 18.60 s. |
| Required governed-artifact checks | passed | True | ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | Root actual exit 0; completed log confirms 22 governed artifacts match. |

## Scientific And Domain Assessments

### Source strain and observed-culture classification

identity: supported. Targets: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.

NCYC 4331 and the source-reported Metschnikowia pulcherrima name are supported; no accession or taxonomic reassignment is inferred. Actual batch cultivation at both 2-L and 50-L working volumes, explicitly compared by the source, supports OBSERVED_SCALE_TRANSFER. The 250-L semi-continuous arm and nitric-acid control remain excluded.

### Four explicit volume quantities

scope: supported. Targets: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.

Methods explicitly reports total/working volumes 2/2 L and 70/50 L. The unusual equality at the smallest scale is accurately retained rather than corrected. Nominal reactor capacities remain separate from working volumes; seed percentages, analytical samples and the 350/250-L semi-continuous reactor are not substituted or summed.

### Medium, cultivation parameters and second inoculum

evidence: supported. Targets: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.

The selected batch medium is 24% (w/v) glucose syrup and 3 g L−1 yeast extract, with 4% (v/v) preculture and a further 4% (v/v) after five days. Temperature 20 °C, pH 4, DO 50%, 0.5 vvm and 100–500 rpm are source-supported. The record correctly keeps deionised water at 2 L versus tap water at 50 L and the micro-sparger versus ring sparger as process differences. The second-inoculum protocol does not imply that the 2-L Xmax at 4 d was measured after that addition.

### Correct Table 1 acid-row and endpoint bindings

evidence: supported. Targets: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.

All six exact outcome literals agree: Xmax 37.8 ± 0.2 and 46.3 g L−1; Lmax 14.0 ± 0.2 and 15.8 g L−1; PL 0.11 ± 0.00 and 0.10 g L−1 h−1. The 14.6 ± 0.6 nitric-acid Lmax and abstract's mixed summary are not imported. Numeric fields merely transcribe the central values; no new ratio or unit conversion is used.

### Maxima, sampling time and duration

scope: supported. Targets: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.

Table 1 defines batch tf as the time at maximum DCW, yielding 4 and 7 d for the selected rows. The record does not force Lmax to those timestamps or equate tf with total duration. Actual Figure 1 extends beyond the Methods seven-day statement; Figure 2 identifies the second inoculation; Figure 6 separates batch and semi-continuous trajectories. Those timing and operation-mode limits are retained without graph-derived replacement values.

### Replication and uncertainty

evidence: supported. Targets: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.

2-L batch cultures are duplicates, with mean ± standard error; 50-L batch is a singlicate. Biological SE is correctly separated from characterization SD. The printed ±0.00 productivity is retained as display precision rather than a claim of exact zero uncertainty; no uncertainty is imputed to the 50-L results.

### Assay material and derived productivity

evidence: supported. Targets: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.

DCW uses centrifuged pellet from known broth volume followed by lyophilisation. Lipids are extracted from dried cells, so cell-associated lipid concentration is appropriately distinguished from extracellular concentration or biomass lipid percentage. The source calculates PL from total produced lipid concentration divided by its defined batch tf. REPORTED_CALCULATION and VOLUMETRIC_RATE preserve this derived status, distinct from maximum instantaneous rL and from the measured maxima. No rate is recomputed.

### Comparability and source scope

scope: supported. Targets: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.

The source explicitly describes common controlled parameters and constant vvm within each operation mode and similar scale performance. SOURCE_REPORTED_COMPARABLE is bounded in each comparison by differing water, replication, sampling and maximum times. The record does not claim tested equivalence or a causal scale-only effect. No unsupported PISCES or process-equivalence mapping is introduced.

### Primary identity, licence and native creation history

provenance: supported. Targets: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.

Primary bibliographic identity and article-specific rights agree with the record. The native CREATE preserves the reviewed scientific content and actual agent attribution.

### Bounded record coverage and unresolved source reporting

completeness: supported. Targets: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.

All retained record claims are assessed against the primary source. Missing lipid-maximum timestamps, differing replication and water, source duration discrepancy and absent PISCES mapping remain explicit limits, with no inferred replacements.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-1 | https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml; Materials and methods: Organism and media; Fermentation; Results: Scale comparison and productivity; Table 1 | supports | NCYC 4331 and the source-reported Metschnikowia pulcherrima name are supported; no accession or taxonomic reassignment is inferred. Actual batch cultivation at both 2-L and 50-L working volumes, explicitly compared by the source, supports OBSERVED_SCALE_TRANSFER. The 250-L semi-continuous arm and nitric-acid control remain excluded. |
| primary-2 | https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml; Fermentation, first paragraph; Table 1 Vw header and footnote | supports | Methods explicitly reports total/working volumes 2/2 L and 70/50 L. The unusual equality at the smallest scale is accurately retained rather than corrected. Nominal reactor capacities remain separate from working volumes; seed percentages, analytical samples and the 350/250-L semi-continuous reactor are not substituted or summed. |
| primary-3 | https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml; Organism and media, final paragraph; Fermentation, first four paragraphs | supports | The selected batch medium is 24% (w/v) glucose syrup and 3 g L−1 yeast extract, with 4% (v/v) preculture and a further 4% (v/v) after five days. Temperature 20 °C, pH 4, DO 50%, 0.5 vvm and 100–500 rpm are source-supported. The record correctly keeps deionised water at 2 L versus tap water at 50 L and the micro-sparger versus ring sparger as process differences. The second-inoculum protocol does not imply that the 2-L Xmax at 4 d was measured after that addition. |
| primary-4 | https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml; Table 1, Batch / Phosphoric acid rows Vw 2 and 50; excluded Nitric acid row | supports | All six exact outcome literals agree: Xmax 37.8 ± 0.2 and 46.3 g L−1; Lmax 14.0 ± 0.2 and 15.8 g L−1; PL 0.11 ± 0.00 and 0.10 g L−1 h−1. The 14.6 ± 0.6 nitric-acid Lmax and abstract's mixed summary are not imported. Numeric fields merely transcribe the central values; no new ratio or unit conversion is used. |
| primary-5 | https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml; Table 1 tf definitions and selected rows; Fermentation batch-duration paragraph; Figures 1, 2 and 6 | supports | Table 1 defines batch tf as the time at maximum DCW, yielding 4 and 7 d for the selected rows. The record does not force Lmax to those timestamps or equate tf with total duration. Actual Figure 1 extends beyond the Methods seven-day statement; Figure 2 identifies the second inoculation; Figure 6 separates batch and semi-continuous trajectories. Those timing and operation-mode limits are retained without graph-derived replacement values. |
| primary-6 | https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml; Replication; Table 1 footnote; Figures 1 and 2 captions | supports | 2-L batch cultures are duplicates, with mean ± standard error; 50-L batch is a singlicate. Biological SE is correctly separated from characterization SD. The printed ±0.00 productivity is retained as display precision rather than a claim of exact zero uncertainty; no uncertainty is imputed to the 50-L results. |
| primary-7 | https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml; Analytical methods, dry-weight/lipid-extraction paragraph and productivity equations; Table 1 symbol definitions | supports | DCW uses centrifuged pellet from known broth volume followed by lyophilisation. Lipids are extracted from dried cells, so cell-associated lipid concentration is appropriately distinguished from extracellular concentration or biomass lipid percentage. The source calculates PL from total produced lipid concentration divided by its defined batch tf. REPORTED_CALCULATION and VOLUMETRIC_RATE preserve this derived status, distinct from maximum instantaneous rL and from the measured maxima. No rate is recomputed. |
| primary-8 | https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml; Table 1 footnotes; Scale comparison and productivity; Figure 6 caption | supports | The source explicitly describes common controlled parameters and constant vvm within each operation mode and similar scale performance. SOURCE_REPORTED_COMPARABLE is bounded in each comparison by differing water, replication, sampling and maximum times. The record does not claim tested equivalence or a causal scale-only effect. No unsupported PISCES or process-equivalence mapping is introduced. |
| source-identity-rights | https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml; Article identifiers, title, copyright/permissions, Table 1 complete header and footnote, selected Methods/Results sections | supports | Fresh anonymous in-memory XML read has 119220 bytes and SHA256 360a1955004bdd2d45cfb52258d807a4177048a22fa2150ef32bd61cdcecbc46, identical to the independently inspected prospective-review source. It verifies DOI 10.1186/s13068-020-01756-2, PMCID PMC7367368, PMID 32695223 and article-specific CC BY 4.0 with the credited-third-party exception. The complete Table 1 confirms the phosphoric-acid batch rows and keeps nitric-acid and semi-continuous rows separate. No selected material carries an identified exception. |
| primary-graphics | https://link.springer.com/article/10.1186/s13068-020-01756-2; Actual publisher Figures 1, 2 and 6 and captions | supports | All three actual publisher graphics were revisited in memory. Figure 1 extends beyond seven days; Figure 2 marks the second inoculation; Figure 6 separates 2/50-L batch from 2/250-L semi-continuous trajectories. No value or uncertainty interval was digitized. Original image SHA256 values: Figure 1 a0fe835c1e0ec986f506ee6d30f98fdba8cb0fb29b8b416b3366344fa00118b7; Figure 2 0df27645fc3b52c1c7975b4a2b1345b38ca4e4e76fd3ded54a13063b690c00bc; Figure 6 2fe1c13a7593ccda3cb0a25d73ac83a27c0a7aeba77c8902299b52b46075482f. |
| canonical-content | data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml; Complete parsed canonical record, all ten quantities, three comparisons, unique repeated evidence, limitations/gaps and linked CREATE sidecar | supports | Canonical SHA256 0296d31b1729765c63f3d5ac44c8484eef450f2e0f2265e470b1f280fa93299a exactly matches the reviewed prospective scientific content; only one valid native CREATE event was added. Ten quantity literals and roles, all internal references, three shared measurement-name comparisons and all source limitations were rechecked. The CREATE sidecar names the actual AI agent. No canonical scientific content or history was edited by this reviewer. |
| native-check | .temp/oa-20261213/review-ncyc4331-canonical-native.log | supports | Reviewer directly executed .venv/bin/scaleupmech validate after fresh inspect. Actual exit 0, twenty current records validated. |
| root-gates | .temp/oa-20261213/check-next-six-20.log; Completed log and sibling check-vendored-next-six-20.log | supports | Root reported actual terminal exit 0 for just check and just check-vendored on the frozen twenty-record corpus. Reviewer inspected both completed logs: twenty records validated, 231 passed, 3 skipped, 7 subtests passed in 18.60 s; all 22 governed artifacts match. These are attributed root executions, not reviewer executions. |

## Limits And Additional Notes

- This review assesses the full named record, not every experiment or claim in the publication. No raw-data reanalysis, external strain collection verification or complete supplementary-material review was performed.
- The source gives tf at maximum DCW, not an independently established Lmax time. Its seven-day Methods statement coexists with longer Figure 1 trajectories. No timing reconciliation is invented.
- The 2-L duplicate means use SE and the 50-L singlicate has no replicate uncertainty; printed ±0.00 is retained as reported display precision.
- The source itself reports total/working volumes 2/2 L; no implied headspace or inoculum correction is made.
- All source bytes were read in memory. No source file or library entry was created by this reviewer, and no shared-library publication claim is made.
- Hosted publication checks are root-owned and not part of this working-tree review. Full native and vendored executions are explicitly attributed to root.
- This is a fresh canonical review of a newly created record. The earlier private prospective assessment is retained at .temp/oa-20261213/review-ncyc4331-draft-initial.json; it is not a canonical review occurrence. No previous canonical finding is asserted or closed.
- An initial combined image-output attempt exceeded the tool output limit and could not be parsed. The images were subsequently retrieved and displayed successfully using in-memory JPEG previews; original byte hashes were retained separately from the previews.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T103536Z-ncyc4331-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: 'NCYC 4331 phosphoric-acid batch lipid scale transfer: independent canonical
  review'
started_at: '2026-12-13T10:33:06Z'
finished_at: '2026-12-13T10:35:36Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The fungal agent authored the scientific draft and root performed
    native insertion. This reviewer did not author or edit the record. It independently
    reviewed the private draft and now freshly inspects the canonical record, source
    XML, selected graphics and CREATE sidecar. Equality with the draft is a provenance
    check, not a substitute for source assessment.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The two phosphoric-acid batch arms, four volume quantities and six outcomes
  are supported. Table 1 biomass and lipid maxima remain separate from source-calculated
  lipid productivity and from its DCW-based time definition. Duplicate mean ± SE at
  2 L is distinguished from the 50-L singlicate. The source supports a bounded same-strain
  scale comparison; timing, water and replication differences preclude a statistical-equivalence
  or isolated-scale-effect claim. No confirmed curation defect was found in this canonical
  record.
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
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: 'Complete scientific review of the named canonical record: identity,
    four volume quantities, six measurements, three comparisons, evidence placement,
    limitations and history. Primary coverage is limited to evidence supporting this
    selected phosphoric-acid batch pair.'
  selection: Exact maintained NCYC 4331 record at frozen HEAD 14a3e1153372d9a05621ec2906f03c207fc4db06
    and canonical SHA256 0296d31b1729765c63f3d5ac44c8484eef450f2e0f2265e470b1f280fa93299a
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  exclusions:
  - target: Nitric-acid batch and all semi-continuous arms, including 250 L
    reason: These are intentionally excluded from the record and reviewed only to
      verify boundaries.
  - target: Other nineteen records, external collection registration, raw data and
      unrelated supplemental experiments
    reason: The twenty-record native gate is deterministic; this scientific verdict
      concerns only the named record.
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
- check_id: primary-review
  name: Independent primary scientific assessment
  status: passed
  required: true
  summary: Primary text, complete Table 1, selected actual figures, exact endpoint
    roles and all record claims were assessed with source limits preserved.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - primary-1
  - primary-2
  - primary-3
  - primary-4
  - primary-5
  - primary-6
  - primary-7
  - primary-8
  - source-identity-rights
  - primary-graphics
- check_id: canonical-provenance
  name: Canonical identity, equality and CREATE history
  status: passed
  required: true
  summary: Exact canonical hash matches the frozen identity ledger; scientific content
    equals the reviewed draft and the single appended CREATE sidecar is valid and
    correctly attributed.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - canonical-content
- check_id: native-validation
  name: Native twenty-record validation
  status: passed
  required: true
  command: .venv/bin/scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: Reviewer execution passed for twenty current records.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - native-check
- check_id: full-gate
  name: Required full native checks
  status: passed
  required: true
  command: just check
  exit_code: 0
  expected_exit_code: 0
  summary: 'Root actual exit 0; completed log inspected: twenty records, 231 passed,
    3 skipped, 7 subtests in 18.60 s.'
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - root-gates
  scope_note: Root executed this gate; reviewer inspected its log.
- check_id: vendored-gate
  name: Required governed-artifact checks
  status: passed
  required: true
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit 0; completed log confirms 22 governed artifacts match.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - root-gates
  scope_note: Root executed this gate; reviewer inspected its log.
evidence:
- evidence_id: primary-1
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml
  locator: 'Materials and methods: Organism and media; Fermentation; Results: Scale
    comparison and productivity; Table 1'
  accessed_at: '2026-12-13T10:35:36Z'
  support: supports
  summary: NCYC 4331 and the source-reported Metschnikowia pulcherrima name are supported;
    no accession or taxonomic reassignment is inferred. Actual batch cultivation at
    both 2-L and 50-L working volumes, explicitly compared by the source, supports
    OBSERVED_SCALE_TRANSFER. The 250-L semi-continuous arm and nitric-acid control
    remain excluded.
- evidence_id: primary-2
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml
  locator: Fermentation, first paragraph; Table 1 Vw header and footnote
  accessed_at: '2026-12-13T10:35:36Z'
  support: supports
  summary: Methods explicitly reports total/working volumes 2/2 L and 70/50 L. The
    unusual equality at the smallest scale is accurately retained rather than corrected.
    Nominal reactor capacities remain separate from working volumes; seed percentages,
    analytical samples and the 350/250-L semi-continuous reactor are not substituted
    or summed.
- evidence_id: primary-3
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml
  locator: Organism and media, final paragraph; Fermentation, first four paragraphs
  accessed_at: '2026-12-13T10:35:36Z'
  support: supports
  summary: The selected batch medium is 24% (w/v) glucose syrup and 3 g L−1 yeast
    extract, with 4% (v/v) preculture and a further 4% (v/v) after five days. Temperature
    20 °C, pH 4, DO 50%, 0.5 vvm and 100–500 rpm are source-supported. The record
    correctly keeps deionised water at 2 L versus tap water at 50 L and the micro-sparger
    versus ring sparger as process differences. The second-inoculum protocol does
    not imply that the 2-L Xmax at 4 d was measured after that addition.
- evidence_id: primary-4
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml
  locator: Table 1, Batch / Phosphoric acid rows Vw 2 and 50; excluded Nitric acid
    row
  accessed_at: '2026-12-13T10:35:36Z'
  support: supports
  summary: 'All six exact outcome literals agree: Xmax 37.8 ± 0.2 and 46.3 g L−1;
    Lmax 14.0 ± 0.2 and 15.8 g L−1; PL 0.11 ± 0.00 and 0.10 g L−1 h−1. The 14.6 ±
    0.6 nitric-acid Lmax and abstract''s mixed summary are not imported. Numeric fields
    merely transcribe the central values; no new ratio or unit conversion is used.'
- evidence_id: primary-5
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml
  locator: Table 1 tf definitions and selected rows; Fermentation batch-duration paragraph;
    Figures 1, 2 and 6
  accessed_at: '2026-12-13T10:35:36Z'
  support: supports
  summary: Table 1 defines batch tf as the time at maximum DCW, yielding 4 and 7 d
    for the selected rows. The record does not force Lmax to those timestamps or equate
    tf with total duration. Actual Figure 1 extends beyond the Methods seven-day statement;
    Figure 2 identifies the second inoculation; Figure 6 separates batch and semi-continuous
    trajectories. Those timing and operation-mode limits are retained without graph-derived
    replacement values.
- evidence_id: primary-6
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml
  locator: Replication; Table 1 footnote; Figures 1 and 2 captions
  accessed_at: '2026-12-13T10:35:36Z'
  support: supports
  summary: 2-L batch cultures are duplicates, with mean ± standard error; 50-L batch
    is a singlicate. Biological SE is correctly separated from characterization SD.
    The printed ±0.00 productivity is retained as display precision rather than a
    claim of exact zero uncertainty; no uncertainty is imputed to the 50-L results.
- evidence_id: primary-7
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml
  locator: Analytical methods, dry-weight/lipid-extraction paragraph and productivity
    equations; Table 1 symbol definitions
  accessed_at: '2026-12-13T10:35:36Z'
  support: supports
  summary: DCW uses centrifuged pellet from known broth volume followed by lyophilisation.
    Lipids are extracted from dried cells, so cell-associated lipid concentration
    is appropriately distinguished from extracellular concentration or biomass lipid
    percentage. The source calculates PL from total produced lipid concentration divided
    by its defined batch tf. REPORTED_CALCULATION and VOLUMETRIC_RATE preserve this
    derived status, distinct from maximum instantaneous rL and from the measured maxima.
    No rate is recomputed.
- evidence_id: primary-8
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml
  locator: Table 1 footnotes; Scale comparison and productivity; Figure 6 caption
  accessed_at: '2026-12-13T10:35:36Z'
  support: supports
  summary: The source explicitly describes common controlled parameters and constant
    vvm within each operation mode and similar scale performance. SOURCE_REPORTED_COMPARABLE
    is bounded in each comparison by differing water, replication, sampling and maximum
    times. The record does not claim tested equivalence or a causal scale-only effect.
    No unsupported PISCES or process-equivalence mapping is introduced.
- evidence_id: source-identity-rights
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7367368.1/PMC7367368.1.xml
  locator: Article identifiers, title, copyright/permissions, Table 1 complete header
    and footnote, selected Methods/Results sections
  accessed_at: '2026-12-13T10:35:36Z'
  support: supports
  summary: Fresh anonymous in-memory XML read has 119220 bytes and SHA256 360a1955004bdd2d45cfb52258d807a4177048a22fa2150ef32bd61cdcecbc46,
    identical to the independently inspected prospective-review source. It verifies
    DOI 10.1186/s13068-020-01756-2, PMCID PMC7367368, PMID 32695223 and article-specific
    CC BY 4.0 with the credited-third-party exception. The complete Table 1 confirms
    the phosphoric-acid batch rows and keeps nitric-acid and semi-continuous rows
    separate. No selected material carries an identified exception.
- evidence_id: primary-graphics
  kind: primary_source
  reference: https://link.springer.com/article/10.1186/s13068-020-01756-2
  locator: Actual publisher Figures 1, 2 and 6 and captions
  accessed_at: '2026-12-13T10:35:36Z'
  support: supports
  summary: 'All three actual publisher graphics were revisited in memory. Figure 1
    extends beyond seven days; Figure 2 marks the second inoculation; Figure 6 separates
    2/50-L batch from 2/250-L semi-continuous trajectories. No value or uncertainty
    interval was digitized. Original image SHA256 values: Figure 1 a0fe835c1e0ec986f506ee6d30f98fdba8cb0fb29b8b416b3366344fa00118b7;
    Figure 2 0df27645fc3b52c1c7975b4a2b1345b38ca4e4e76fd3ded54a13063b690c00bc; Figure
    6 2fe1c13a7593ccda3cb0a25d73ac83a27c0a7aeba77c8902299b52b46075482f.'
- evidence_id: canonical-content
  kind: record_content
  reference: data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml
  locator: Complete parsed canonical record, all ten quantities, three comparisons,
    unique repeated evidence, limitations/gaps and linked CREATE sidecar
  accessed_at: '2026-12-13T10:35:36Z'
  support: supports
  summary: Canonical SHA256 0296d31b1729765c63f3d5ac44c8484eef450f2e0f2265e470b1f280fa93299a
    exactly matches the reviewed prospective scientific content; only one valid native
    CREATE event was added. Ten quantity literals and roles, all internal references,
    three shared measurement-name comparisons and all source limitations were rechecked.
    The CREATE sidecar names the actual AI agent. No canonical scientific content
    or history was edited by this reviewer.
- evidence_id: native-check
  kind: validation
  reference: .temp/oa-20261213/review-ncyc4331-canonical-native.log
  accessed_at: '2026-12-13T10:35:36Z'
  support: supports
  summary: Reviewer directly executed .venv/bin/scaleupmech validate after fresh inspect.
    Actual exit 0, twenty current records validated.
- evidence_id: root-gates
  kind: validation
  reference: .temp/oa-20261213/check-next-six-20.log
  locator: Completed log and sibling check-vendored-next-six-20.log
  accessed_at: '2026-12-13T10:35:36Z'
  support: supports
  summary: 'Root reported actual terminal exit 0 for just check and just check-vendored
    on the frozen twenty-record corpus. Reviewer inspected both completed logs: twenty
    records validated, 231 passed, 3 skipped, 7 subtests passed in 18.60 s; all 22
    governed artifacts match. These are attributed root executions, not reviewer executions.'
assessments:
- assessment_id: assessment-1
  area: identity
  topic: Source strain and observed-culture classification
  outcome: supported
  summary: NCYC 4331 and the source-reported Metschnikowia pulcherrima name are supported;
    no accession or taxonomic reassignment is inferred. Actual batch cultivation at
    both 2-L and 50-L working volumes, explicitly compared by the source, supports
    OBSERVED_SCALE_TRANSFER. The 250-L semi-continuous arm and nitric-acid control
    remain excluded.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - primary-1
- assessment_id: assessment-2
  area: scope
  topic: Four explicit volume quantities
  outcome: supported
  summary: Methods explicitly reports total/working volumes 2/2 L and 70/50 L. The
    unusual equality at the smallest scale is accurately retained rather than corrected.
    Nominal reactor capacities remain separate from working volumes; seed percentages,
    analytical samples and the 350/250-L semi-continuous reactor are not substituted
    or summed.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - primary-2
- assessment_id: assessment-3
  area: evidence
  topic: Medium, cultivation parameters and second inoculum
  outcome: supported
  summary: The selected batch medium is 24% (w/v) glucose syrup and 3 g L−1 yeast
    extract, with 4% (v/v) preculture and a further 4% (v/v) after five days. Temperature
    20 °C, pH 4, DO 50%, 0.5 vvm and 100–500 rpm are source-supported. The record
    correctly keeps deionised water at 2 L versus tap water at 50 L and the micro-sparger
    versus ring sparger as process differences. The second-inoculum protocol does
    not imply that the 2-L Xmax at 4 d was measured after that addition.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - primary-3
- assessment_id: assessment-4
  area: evidence
  topic: Correct Table 1 acid-row and endpoint bindings
  outcome: supported
  summary: 'All six exact outcome literals agree: Xmax 37.8 ± 0.2 and 46.3 g L−1;
    Lmax 14.0 ± 0.2 and 15.8 g L−1; PL 0.11 ± 0.00 and 0.10 g L−1 h−1. The 14.6 ±
    0.6 nitric-acid Lmax and abstract''s mixed summary are not imported. Numeric fields
    merely transcribe the central values; no new ratio or unit conversion is used.'
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - primary-4
- assessment_id: assessment-5
  area: scope
  topic: Maxima, sampling time and duration
  outcome: supported
  summary: Table 1 defines batch tf as the time at maximum DCW, yielding 4 and 7 d
    for the selected rows. The record does not force Lmax to those timestamps or equate
    tf with total duration. Actual Figure 1 extends beyond the Methods seven-day statement;
    Figure 2 identifies the second inoculation; Figure 6 separates batch and semi-continuous
    trajectories. Those timing and operation-mode limits are retained without graph-derived
    replacement values.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - primary-5
- assessment_id: assessment-6
  area: evidence
  topic: Replication and uncertainty
  outcome: supported
  summary: 2-L batch cultures are duplicates, with mean ± standard error; 50-L batch
    is a singlicate. Biological SE is correctly separated from characterization SD.
    The printed ±0.00 productivity is retained as display precision rather than a
    claim of exact zero uncertainty; no uncertainty is imputed to the 50-L results.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - primary-6
- assessment_id: assessment-7
  area: evidence
  topic: Assay material and derived productivity
  outcome: supported
  summary: DCW uses centrifuged pellet from known broth volume followed by lyophilisation.
    Lipids are extracted from dried cells, so cell-associated lipid concentration
    is appropriately distinguished from extracellular concentration or biomass lipid
    percentage. The source calculates PL from total produced lipid concentration divided
    by its defined batch tf. REPORTED_CALCULATION and VOLUMETRIC_RATE preserve this
    derived status, distinct from maximum instantaneous rL and from the measured maxima.
    No rate is recomputed.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - primary-7
- assessment_id: assessment-8
  area: scope
  topic: Comparability and source scope
  outcome: supported
  summary: The source explicitly describes common controlled parameters and constant
    vvm within each operation mode and similar scale performance. SOURCE_REPORTED_COMPARABLE
    is bounded in each comparison by differing water, replication, sampling and maximum
    times. The record does not claim tested equivalence or a causal scale-only effect.
    No unsupported PISCES or process-equivalence mapping is introduced.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - primary-8
- assessment_id: provenance
  area: provenance
  topic: Primary identity, licence and native creation history
  outcome: supported
  summary: Primary bibliographic identity and article-specific rights agree with the
    record. The native CREATE preserves the reviewed scientific content and actual
    agent attribution.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - source-identity-rights
  - canonical-content
- assessment_id: coverage
  area: completeness
  topic: Bounded record coverage and unresolved source reporting
  outcome: supported
  summary: All retained record claims are assessed against the primary source. Missing
    lipid-maximum timestamps, differing replication and water, source duration discrepancy
    and absent PISCES mapping remain explicit limits, with no inferred replacements.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - canonical-content
  - primary-graphics
  - primary-5
  - primary-6
  - primary-8
findings: []
actions: []
limitations:
- This review assesses the full named record, not every experiment or claim in the
  publication. No raw-data reanalysis, external strain collection verification or
  complete supplementary-material review was performed.
- The source gives tf at maximum DCW, not an independently established Lmax time.
  Its seven-day Methods statement coexists with longer Figure 1 trajectories. No timing
  reconciliation is invented.
- The 2-L duplicate means use SE and the 50-L singlicate has no replicate uncertainty;
  printed ±0.00 is retained as reported display precision.
- The source itself reports total/working volumes 2/2 L; no implied headspace or inoculum
  correction is made.
- All source bytes were read in memory. No source file or library entry was created
  by this reviewer, and no shared-library publication claim is made.
- Hosted publication checks are root-owned and not part of this working-tree review.
  Full native and vendored executions are explicitly attributed to root.
notes:
- This is a fresh canonical review of a newly created record. The earlier private
  prospective assessment is retained at .temp/oa-20261213/review-ncyc4331-draft-initial.json;
  it is not a canonical review occurrence. No previous canonical finding is asserted
  or closed.
- An initial combined image-output attempt exceeded the tool output limit and could
  not be parsed. The images were subsequently retrieved and displayed successfully
  using in-memory JPEG previews; original byte hashes were retained separately from
  the previews.
links:
- https://doi.org/10.1186/s13068-020-01756-2
- https://link.springer.com/article/10.1186/s13068-020-01756-2
- https://media.springernature.com/lw685/springer-static/image/art%3A10.1186%2Fs13068-020-01756-2/MediaObjects/13068_2020_1756_Fig1_HTML.png
- https://media.springernature.com/lw685/springer-static/image/art%3A10.1186%2Fs13068-020-01756-2/MediaObjects/13068_2020_1756_Fig2_HTML.png
- https://media.springernature.com/lw685/springer-static/image/art%3A10.1186%2Fs13068-020-01756-2/MediaObjects/13068_2020_1756_Fig6_HTML.png
tags:
- independent
- scientific-review
- observed-transfer
- source-calculated-productivity
- new-canonical-record
```
