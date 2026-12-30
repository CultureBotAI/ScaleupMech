# Chlorella sp. HS2 optimized batch biomass: independent canonical scientific review

- Review: 20261213T114934Z-hs2-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T11:47:40Z
- Finished UTC: 2026-12-13T11:49:34Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

No confirmed defect in this canonical record. Four volume quantities and two observed biomass endpoints are source-supported. The record separates prediction and later phosphate feeding, preserves the flask graphical timing and MgSO4 recipe discrepancies, and limits the directional comparison across changed controls and durations.

## Scope And Provenance

Complete retained scientific scope of this single canonical record, its two observed conditions, six quantities, one observed-transfer comparison, all evidence placements, limitations, gaps and native CREATE history.

Selection: Exact canonical record at held HEAD f9c9249f449fdc66baa516df4e6a51fccc4d7391, SHA256 ef8e5f238df13c9698ac6d82384d47f552b989d7df0b1060abeef549bd6671b8.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f9c9249f449fdc66baa516df4e6a51fccc4d7391.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer | data/scale_transfers/chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.yaml | maintained | Chlorella sp. HS2 optimized batch biomass scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary scientific assessment | passed | True | ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer | All retained claims, exact selected quantities, source calculations/model boundaries, precise anchors, actual Figure 3 and both S2 panels independently assessed in this session; current canonical equality and all evidence placements freshly checked. |
| Frozen canonical identity and authentic native CREATE | passed | True | ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer | Expected canonical hash, exact draft science equality, sole CREATE history and sidecar attribution verified. |
| Native 28-record validation | passed | True | ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer | Reviewer execution passed for 28 current records. |
| Required full native gate | passed | True | ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer | Root actual exit 0; reviewer inspected log reporting 28 records, 231 passed, 3 skipped, 7 subtests in 21.00 s. |
| Required governed-artifact gate | passed | True | ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer | Root actual exit 0; reviewer inspected log confirming all 22 governed artifacts match. |

## Scientific And Domain Assessments

### Identity and article-specific rights

identity: supported. Targets: ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.

The source identifies Chlorella sp. HS2; neither a species epithet nor accession/genotype is supplied by this draft. DOI 10.1038/s41598-019-55854-9, PMID 31852948, PMCID PMC6920485, Scientific Reports 9:19383 and publication on 18 December 2019 agree with primary metadata. Article-specific permissions credit The Author(s), 2019 and explicitly link CC BY 4.0 with the stated third-party-credit exception; the supplement identifies the same study.

### Four volume quantities and role boundaries

scope: supported. Targets: ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.

The source describes a 250 mL flask using 100 mL modified BG11 and a 5-L jar fermenter containing 3 L modified BG11. Vessel-size quantities are separated from medium amounts; no final broth or inferred inoculum addition is assigned. S1’s explicit 100-mL working-volume phrase applies to its separate phosphate-source experiment and is not imported into the selected validation.

### Observed flask result versus model prediction and control

evidence: supported. Targets: ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.

Sec6 explicitly gives observed 18.13 g/L after seven days, prediction 18.63 g/L and non-optimized 5.85 g/L as separate values. The selected structured 18.13 literal is observed, not modeled. Actual optimized S2b peaks before day 7, while the prose attributes its result to seven-day cultivation; the draft consistently preserves that unresolved representation and no numerical replacement is inferred.

### Observed reactor endpoint and excluded feeding arm

evidence: supported. Targets: ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.

The source reports a maximum batch DCW of 35.3 ± 0.6 g/L after ten days. Table 3 independently places 35.3 in the same-study Batch column, distinct from 43.0 in P feed. The separate eight-day phosphate-feeding outcome and its 42.95 ± 0.05 conclusion remain excluded. No rounded table value or feeding result is substituted for the selected batch literal.

### Media and control differences

scope: supported. Targets: ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.

Production at 37°C is distinct from 32°C seed maintenance. Flask 120 rpm and initially adjusted pH 7.0 differ from reactor 300 rpm, filtered air 1.67 vvm and maintained pH 7 using HCl. The source inoculum statement is a concentration, not an absolute volume. Methods gives MgSO4·7H2O at 0.075 g/L whereas earlier Results says increased to 1 g/L; the draft keeps both instead of reconstructing an identical complete recipe. The stated glucose, nitrate and hydrated phosphate entries match Methods.

### Biomass assay and evidence level

evidence: supported. Targets: ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.

Sec16 describes the 1-mL aliquot, centrifugation, two DI-water washes and drying at 90°C for 24 h for DCW. The selected culture biomass concentrations appropriately retain OBSERVED evidence. The OD680 calibration is presented in PhotoBiobox screening with its own flask calibration work and is not silently imposed on these validation endpoints. No lipid metric or source yield calculation is treated as measured biomass.

### Replication and uncertainty

evidence: supported. Targets: ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.

The statistical paragraph states all experiments were duplicated and expresses results as means and SD between experiments. The reactor literal contains ±0.6; flask prose gives no numeric SD although actual S2b has bars. Screening t-tests and model ANOVA do not establish a test of the selected between-scale pair. The draft preserves the global statement without inventing numerical uncertainty or cross-scale significance.

### Comparison classification and causal limits

scope: supported. Targets: ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.

The source explicitly scales optimized flask cultivation to the 5-L fermenter and reports increased DCW, supporting OBSERVED_SCALE_TRANSFER and the directional SOURCE_REPORTED_DIFFERENT comparison. Unequal 7/10-day prose times, graphical timing ambiguity, pH/aeration/agitation changes and recipe discrepancy remain explicit. The source oxygen/pH explanation is attributed interpretation. The 1.57-times biomass-yield wording is not forced into a ratio of this selected concentration pair.

### Evidence placement, locators and complete retained field coverage

completeness: supported. Targets: ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.

Section IDs/headings and paragraph counts match primary JATS. The S2b image relationship and Table 3 Batch column assignments were independently verified. Each selected quantity has narrow source support; repeated comparisons, limitations and gaps preserve the same boundaries. No confirmed amendment was identified.

### Fresh canonical state, source versions and authentic CREATE

provenance: supported. Targets: ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.

The canonical record retains all independently assessed scientific content and its exact primary source-version limits. Its native CREATE attribution and target references are consistent. The prior private pass is a same-session working assessment, not a canonical predecessor or finding disposition.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-1 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml; Title; front metadata/permissions; Methods Sec11 sole paragraph; supplement title/authors | supports | The source identifies Chlorella sp. HS2; neither a species epithet nor accession/genotype is supplied by this draft. DOI 10.1038/s41598-019-55854-9, PMID 31852948, PMCID PMC6920485, Scientific Reports 9:19383 and publication on 18 December 2019 agree with primary metadata. Article-specific permissions credit The Author(s), 2019 and explicitly link CC BY 4.0 with the stated third-party-credit exception; the supplement identifies the same study. |
| primary-2 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml; Methods Sec15 paragraphs 1 and 2; Supplementary Figure S1 caption | supports | The source describes a 250 mL flask using 100 mL modified BG11 and a 5-L jar fermenter containing 3 L modified BG11. Vessel-size quantities are separated from medium amounts; no final broth or inferred inoculum addition is assigned. S1’s explicit 100-mL working-volume phrase applies to its separate phosphate-source experiment and is not imported into the selected validation. |
| primary-3 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml; Results Sec6 paragraph 1; actual Figure S2a/b and caption | supports | Sec6 explicitly gives observed 18.13 g/L after seven days, prediction 18.63 g/L and non-optimized 5.85 g/L as separate values. The selected structured 18.13 literal is observed, not modeled. Actual optimized S2b peaks before day 7, while the prose attributes its result to seven-day cultivation; the draft consistently preserves that unresolved representation and no numerical replacement is inferred. |
| primary-4 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml; Results Sec7 paragraph 2 opening sentence; actual Figure 3a; Table 3 Batch column; Results Sec8; Conclusion Sec9; Methods Sec15 paragraph 2 | supports | The source reports a maximum batch DCW of 35.3 ± 0.6 g/L after ten days. Table 3 independently places 35.3 in the same-study Batch column, distinct from 43.0 in P feed. The separate eight-day phosphate-feeding outcome and its 42.95 ± 0.05 conclusion remain excluded. No rounded table value or feeding result is substituted for the selected batch literal. |
| primary-5 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml; Methods Sec11; Sec15 paragraphs 1–2; Results Sec4 sole paragraph, minor-nutrient passage | supports | Production at 37°C is distinct from 32°C seed maintenance. Flask 120 rpm and initially adjusted pH 7.0 differ from reactor 300 rpm, filtered air 1.67 vvm and maintained pH 7 using HCl. The source inoculum statement is a concentration, not an absolute volume. Methods gives MgSO4·7H2O at 0.075 g/L whereas earlier Results says increased to 1 g/L; the draft keeps both instead of reconstructing an identical complete recipe. The stated glucose, nitrate and hydrated phosphate entries match Methods. |
| primary-6 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml; Methods Sec16 paragraph 1; Sec12 paragraphs 1–2 | supports | Sec16 describes the 1-mL aliquot, centrifugation, two DI-water washes and drying at 90°C for 24 h for DCW. The selected culture biomass concentrations appropriately retain OBSERVED evidence. The OD680 calibration is presented in PhotoBiobox screening with its own flask calibration work and is not silently imposed on these validation endpoints. No lipid metric or source yield calculation is treated as measured biomass. |
| primary-7 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml; Methods Sec14 sole paragraph; actual Figure 3a and Figure S2b | supports | The statistical paragraph states all experiments were duplicated and expresses results as means and SD between experiments. The reactor literal contains ±0.6; flask prose gives no numeric SD although actual S2b has bars. Screening t-tests and model ANOVA do not establish a test of the selected between-scale pair. The draft preserves the global statement without inventing numerical uncertainty or cross-scale significance. |
| primary-8 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml; Results Sec7 paragraphs 1–3; Sec6 paragraph 1; Methods Sec15 | supports | The source explicitly scales optimized flask cultivation to the 5-L fermenter and reports increased DCW, supporting OBSERVED_SCALE_TRANSFER and the directional SOURCE_REPORTED_DIFFERENT comparison. Unequal 7/10-day prose times, graphical timing ambiguity, pH/aeration/agitation changes and recipe discrepancy remain explicit. The source oxygen/pH explanation is attributed interpretation. The 1.57-times biomass-yield wording is not forced into a ratio of this selected concentration pair. |
| primary-9 | data/scale_transfers/chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.yaml; All 12 distinct evidence objects and their 54 occurrences in the frozen draft | supports | Section IDs/headings and paragraph counts match primary JATS. The S2b image relationship and Table 3 Batch column assignments were independently verified. Each selected quantity has narrow source support; repeated comparisons, limitations and gaps preserve the same boundaries. No confirmed amendment was identified. |
| source-1 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml; Primary article XML | supports | Same-session independent primary inspection: 115431 bytes, SHA256 1b2f71d413b1033b323681a5f8ee5a498d82c0f47cd3fcecb63478d0e4608c40. Front metadata and permissions; abstract; scientific body Sec1–Sec17, with focused reread of Sec5–Sec7 after initial tool-output truncation; all figure captions; exact Table 3 row/column structure. Primary publisher browser opening failed; anonymous public NLM XML succeeded. No paywall conclusion follows from the browser failure. |
| source-2 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/41598_2019_55854_Fig3_HTML.jpg; Actual Figure 3 | supports | Same-session independent primary inspection: 121927 bytes, SHA256 035b64815d957017aaaf2a8be3cef69825004b6251b2df16b7c8b0119905ab4b. All three original panels viewed. Selected panel a shows DCW through day 10 with uncertainty bars. Other panels remain excluded from the selected quantitative outcomes. No numerical value, uncertainty or rate digitized. |
| source-3 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/41598_2019_55854_MOESM1_ESM.docx; Supplementary Tables and Figures DOCX | supports | Same-session independent primary inspection: 228878 bytes, SHA256 1cc5f4c540a1ccbc0045f4db9ca5ed7a06b0b0c5f9981fc5005d1ba44fb00f37. Title/authors, full extractable table and caption text, XML image relationships. Supplementary Figure S1 working-volume caption belongs to a different phosphate-source experiment. Figure S2 caption identifies non-optimized panel a and optimized panel b. No separate contrary licence notice was found in its text. |
| source-4 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/41598_2019_55854_MOESM1_ESM.docx; word/media/image3.TIF; relationship rId9 | supports | Same-session independent primary inspection: 72230 bytes, SHA256 730020a919c2da538c320b3bc62bd1d5d6b6a36a6560b61b23a8693d31cf58c7. Converted in memory to PNG for direct viewing. Confirms lower-growth non-optimized control panel and distinguishes it from retained optimized panel b; no numeric control value digitized. |
| source-5 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/41598_2019_55854_MOESM1_ESM.docx; word/media/image4.png; relationship rId10 | supports | Same-session independent primary inspection: 67418 bytes, SHA256 b95a2bef55119d059fda7ca7c84cd859b0cc2e4bcd4fcb6c1d6017a21c8b808d. Directly viewed optimized-flask DCW/glucose graph. DCW has capped error bars and its highest plotted point precedes day 7. This confirms the draft’s stated graphical/prose timing discrepancy without digitizing a substitute concentration or uncertainty. |
| canonical-content | data/scale_transfers/chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.yaml; All scientific fields, 12 distinct evidence objects across 54 placements, six quantities and sole CREATE history/sidecar | supports | Fresh canonical SHA256 ef8e5f238df13c9698ac6d82384d47f552b989d7df0b1060abeef549bd6671b8 matches frozen e0110f7e6af6e8ed6ced8a90adb06adba3503c054963832a7483a92260e765d7 draft in every scientific field. Native insertion adds one CREATE history item at 2026-12-13T11:42:56Z. Its referenced sidecar has SHA256 8f515ad54651a7531515f5cdbd7db98a7dc64425138997cfc4fa6d0589f367ee, the exact target path and codex-discover-yeast-fungal/GPT-Rosalind/Codex AI attribution. Equality establishes provenance only; support comes from the independent primary assessment. |
| native-check | .venv/bin/scaleupmech validate; Reviewer tool execution after fresh canonical inspect | supports | Reviewer directly executed the native validator after inspection. Actual exit 0 and output: Validated 28 scale-transfer records. No test outcome is inferred from an old review. |
| root-gates | .temp/oa-20261213/check-twenty-eight-initial.log; Full log and sibling check-vendored-twenty-eight-initial.log | supports | Root reported actual terminal exit 0 for just check and just check-vendored on the held 28-record science. Reviewer inspected both logs: 28 records validated; 231 passed, 3 skipped, 7 subtests in 21.00 s; all 22 governed artifacts match. Full-log SHA256 4d471177fee74a0a9af6f890edc347943bf5affe4b9366a45966abcaa662a49d; vendored-log SHA256 b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6. These are root executions, not reviewer executions. |

## Limits And Additional Notes

- This source-faithfulness assessment is not raw-data verification or experimental replication. Full named-record coverage does not approve all source results.
- The flask prose/graphic timing inconsistency, unresolved MgSO4 recipe discrepancy, changed physical controls and unequal durations remain source limitations. No missing quantity, uncertainty, ratio or causal effect is reconstructed.
- Figure 3 and both S2 panels were directly viewed. Other source figures were read through captions and text only; none supplies a retained selected numerical result. Full supplementary text and relationships were read, but S1 EMF and S3 graphics were not visually assessed.
- Primary article, DOCX and figure bytes were read anonymously in memory. This reviewer created no source file or library entry and makes no shared-availability claim.
- The full and vendored gate outcomes are root executions with reviewer log inspection. Git publication and hosted validation are owned by root and are not certified here.
- The private assessment .temp/oa-20261213/review-hs2-draft-initial.json, SHA256 4185eb35a7c95ef017f5aa5b255eaea6b3528fdea99884f4c75ab1296455ca4e, documents the earlier same-session primary inspection. It is not a saved canonical review or a previous_occurrence; this report makes no finding-disposition claim.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T114934Z-hs2-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: 'Chlorella sp. HS2 optimized batch biomass: independent canonical scientific
  review'
started_at: '2026-12-13T11:47:40Z'
finished_at: '2026-12-13T11:49:34Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The fungal agent authored the draft and root performed native
    insertion. This reviewer authored neither. It independently assessed the primary
    article, supplement and actual selected graphics in a same-session private review,
    then freshly inspected the canonical record and CREATE sidecar, proved all scientific
    fields equal, and reassessed all current evidence placements. Equality is only
    a provenance check; primary support is independently assessed.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: No confirmed defect in this canonical record. Four volume quantities and
  two observed biomass endpoints are source-supported. The record separates prediction
  and later phosphate feeding, preserves the flask graphical timing and MgSO4 recipe
  discrepancies, and limits the directional comparison across changed controls and
  durations.
source:
  git_revision: f9c9249f449fdc66baa516df4e6a51fccc4d7391
  state: working_tree
  inputs:
  - path: data/scale_transfers/chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.yaml
    sha256: ef8e5f238df13c9698ac6d82384d47f552b989d7df0b1060abeef549bd6671b8
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: history/records/chlorella-sp-hs2-optimized-batch-biomass-scale-transfer/2026-12-13T114256Z-codex-discover-yeast-fungal-86a1c4.yaml
    sha256: 8f515ad54651a7531515f5cdbd7db98a7dc64425138997cfc4fa6d0589f367ee
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Complete retained scientific scope of this single canonical record,
    its two observed conditions, six quantities, one observed-transfer comparison,
    all evidence placements, limitations, gaps and native CREATE history.
  selection: Exact canonical record at held HEAD f9c9249f449fdc66baa516df4e6a51fccc4d7391,
    SHA256 ef8e5f238df13c9698ac6d82384d47f552b989d7df0b1060abeef549bd6671b8.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer
  exclusions:
  - target: Other 27 scientific records
    reason: The 28-record native gate is deterministic and does not broaden this scientific
      verdict.
  - target: Unretained screening/model coefficients, phosphate-feed outcomes, lipid
      metrics, economics and raw data
    reason: Their role as distinct arms was assessed, but their numerical scientific
      validity is outside this selected record.
targets:
- target_id: ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer
  path: data/scale_transfers/chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.yaml
  label: Chlorella sp. HS2 optimized batch biomass scale transfer
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-review
  name: Independent primary scientific assessment
  status: passed
  required: true
  summary: All retained claims, exact selected quantities, source calculations/model
    boundaries, precise anchors, actual Figure 3 and both S2 panels independently
    assessed in this session; current canonical equality and all evidence placements
    freshly checked.
  target_ids:
  - ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer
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
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
- check_id: canonical-provenance
  name: Frozen canonical identity and authentic native CREATE
  status: passed
  required: true
  summary: Expected canonical hash, exact draft science equality, sole CREATE history
    and sidecar attribution verified.
  target_ids:
  - ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer
  evidence_ids:
  - canonical-content
- check_id: native-validation
  name: Native 28-record validation
  status: passed
  required: true
  command: .venv/bin/scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: Reviewer execution passed for 28 current records.
  target_ids:
  - ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer
  evidence_ids:
  - native-check
- check_id: full-gate
  name: Required full native gate
  status: passed
  required: true
  command: just check
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit 0; reviewer inspected log reporting 28 records, 231 passed,
    3 skipped, 7 subtests in 21.00 s.
  scope_note: Root execution with reviewer log inspection.
  target_ids:
  - ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer
  evidence_ids:
  - root-gates
- check_id: vendored-gate
  name: Required governed-artifact gate
  status: passed
  required: true
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit 0; reviewer inspected log confirming all 22 governed artifacts
    match.
  scope_note: Root execution with reviewer log inspection.
  target_ids:
  - ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer
  evidence_ids:
  - root-gates
evidence:
- evidence_id: primary-1
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml
  locator: Title; front metadata/permissions; Methods Sec11 sole paragraph; supplement
    title/authors
  accessed_at: '2026-12-13T11:38:08Z'
  support: supports
  summary: The source identifies Chlorella sp. HS2; neither a species epithet nor
    accession/genotype is supplied by this draft. DOI 10.1038/s41598-019-55854-9,
    PMID 31852948, PMCID PMC6920485, Scientific Reports 9:19383 and publication on
    18 December 2019 agree with primary metadata. Article-specific permissions credit
    The Author(s), 2019 and explicitly link CC BY 4.0 with the stated third-party-credit
    exception; the supplement identifies the same study.
- evidence_id: primary-2
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml
  locator: Methods Sec15 paragraphs 1 and 2; Supplementary Figure S1 caption
  accessed_at: '2026-12-13T11:38:08Z'
  support: supports
  summary: The source describes a 250 mL flask using 100 mL modified BG11 and a 5-L
    jar fermenter containing 3 L modified BG11. Vessel-size quantities are separated
    from medium amounts; no final broth or inferred inoculum addition is assigned.
    S1’s explicit 100-mL working-volume phrase applies to its separate phosphate-source
    experiment and is not imported into the selected validation.
- evidence_id: primary-3
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml
  locator: Results Sec6 paragraph 1; actual Figure S2a/b and caption
  accessed_at: '2026-12-13T11:38:08Z'
  support: supports
  summary: Sec6 explicitly gives observed 18.13 g/L after seven days, prediction 18.63
    g/L and non-optimized 5.85 g/L as separate values. The selected structured 18.13
    literal is observed, not modeled. Actual optimized S2b peaks before day 7, while
    the prose attributes its result to seven-day cultivation; the draft consistently
    preserves that unresolved representation and no numerical replacement is inferred.
- evidence_id: primary-4
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml
  locator: Results Sec7 paragraph 2 opening sentence; actual Figure 3a; Table 3 Batch
    column; Results Sec8; Conclusion Sec9; Methods Sec15 paragraph 2
  accessed_at: '2026-12-13T11:38:08Z'
  support: supports
  summary: The source reports a maximum batch DCW of 35.3 ± 0.6 g/L after ten days.
    Table 3 independently places 35.3 in the same-study Batch column, distinct from
    43.0 in P feed. The separate eight-day phosphate-feeding outcome and its 42.95
    ± 0.05 conclusion remain excluded. No rounded table value or feeding result is
    substituted for the selected batch literal.
- evidence_id: primary-5
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml
  locator: Methods Sec11; Sec15 paragraphs 1–2; Results Sec4 sole paragraph, minor-nutrient
    passage
  accessed_at: '2026-12-13T11:38:08Z'
  support: supports
  summary: Production at 37°C is distinct from 32°C seed maintenance. Flask 120 rpm
    and initially adjusted pH 7.0 differ from reactor 300 rpm, filtered air 1.67 vvm
    and maintained pH 7 using HCl. The source inoculum statement is a concentration,
    not an absolute volume. Methods gives MgSO4·7H2O at 0.075 g/L whereas earlier
    Results says increased to 1 g/L; the draft keeps both instead of reconstructing
    an identical complete recipe. The stated glucose, nitrate and hydrated phosphate
    entries match Methods.
- evidence_id: primary-6
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml
  locator: Methods Sec16 paragraph 1; Sec12 paragraphs 1–2
  accessed_at: '2026-12-13T11:38:08Z'
  support: supports
  summary: Sec16 describes the 1-mL aliquot, centrifugation, two DI-water washes and
    drying at 90°C for 24 h for DCW. The selected culture biomass concentrations appropriately
    retain OBSERVED evidence. The OD680 calibration is presented in PhotoBiobox screening
    with its own flask calibration work and is not silently imposed on these validation
    endpoints. No lipid metric or source yield calculation is treated as measured
    biomass.
- evidence_id: primary-7
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml
  locator: Methods Sec14 sole paragraph; actual Figure 3a and Figure S2b
  accessed_at: '2026-12-13T11:38:08Z'
  support: supports
  summary: The statistical paragraph states all experiments were duplicated and expresses
    results as means and SD between experiments. The reactor literal contains ±0.6;
    flask prose gives no numeric SD although actual S2b has bars. Screening t-tests
    and model ANOVA do not establish a test of the selected between-scale pair. The
    draft preserves the global statement without inventing numerical uncertainty or
    cross-scale significance.
- evidence_id: primary-8
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml
  locator: Results Sec7 paragraphs 1–3; Sec6 paragraph 1; Methods Sec15
  accessed_at: '2026-12-13T11:38:08Z'
  support: supports
  summary: The source explicitly scales optimized flask cultivation to the 5-L fermenter
    and reports increased DCW, supporting OBSERVED_SCALE_TRANSFER and the directional
    SOURCE_REPORTED_DIFFERENT comparison. Unequal 7/10-day prose times, graphical
    timing ambiguity, pH/aeration/agitation changes and recipe discrepancy remain
    explicit. The source oxygen/pH explanation is attributed interpretation. The 1.57-times
    biomass-yield wording is not forced into a ratio of this selected concentration
    pair.
- evidence_id: primary-9
  kind: record_content
  reference: data/scale_transfers/chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.yaml
  locator: All 12 distinct evidence objects and their 54 occurrences in the frozen
    draft
  accessed_at: '2026-12-13T11:49:34Z'
  support: supports
  summary: Section IDs/headings and paragraph counts match primary JATS. The S2b image
    relationship and Table 3 Batch column assignments were independently verified.
    Each selected quantity has narrow source support; repeated comparisons, limitations
    and gaps preserve the same boundaries. No confirmed amendment was identified.
- evidence_id: source-1
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml
  locator: Primary article XML
  accessed_at: '2026-12-13T11:38:08Z'
  support: supports
  summary: 'Same-session independent primary inspection: 115431 bytes, SHA256 1b2f71d413b1033b323681a5f8ee5a498d82c0f47cd3fcecb63478d0e4608c40.
    Front metadata and permissions; abstract; scientific body Sec1–Sec17, with focused
    reread of Sec5–Sec7 after initial tool-output truncation; all figure captions;
    exact Table 3 row/column structure. Primary publisher browser opening failed;
    anonymous public NLM XML succeeded. No paywall conclusion follows from the browser
    failure.'
- evidence_id: source-2
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/41598_2019_55854_Fig3_HTML.jpg
  locator: Actual Figure 3
  accessed_at: '2026-12-13T11:38:07Z'
  support: supports
  summary: 'Same-session independent primary inspection: 121927 bytes, SHA256 035b64815d957017aaaf2a8be3cef69825004b6251b2df16b7c8b0119905ab4b.
    All three original panels viewed. Selected panel a shows DCW through day 10 with
    uncertainty bars. Other panels remain excluded from the selected quantitative
    outcomes. No numerical value, uncertainty or rate digitized.'
- evidence_id: source-3
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/41598_2019_55854_MOESM1_ESM.docx
  locator: Supplementary Tables and Figures DOCX
  accessed_at: '2026-12-13T11:37:57Z'
  support: supports
  summary: 'Same-session independent primary inspection: 228878 bytes, SHA256 1cc5f4c540a1ccbc0045f4db9ca5ed7a06b0b0c5f9981fc5005d1ba44fb00f37.
    Title/authors, full extractable table and caption text, XML image relationships.
    Supplementary Figure S1 working-volume caption belongs to a different phosphate-source
    experiment. Figure S2 caption identifies non-optimized panel a and optimized panel
    b. No separate contrary licence notice was found in its text.'
- evidence_id: source-4
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/41598_2019_55854_MOESM1_ESM.docx
  locator: word/media/image3.TIF; relationship rId9
  accessed_at: '2026-12-13T11:38:41Z'
  support: supports
  summary: 'Same-session independent primary inspection: 72230 bytes, SHA256 730020a919c2da538c320b3bc62bd1d5d6b6a36a6560b61b23a8693d31cf58c7.
    Converted in memory to PNG for direct viewing. Confirms lower-growth non-optimized
    control panel and distinguishes it from retained optimized panel b; no numeric
    control value digitized.'
- evidence_id: source-5
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/41598_2019_55854_MOESM1_ESM.docx
  locator: word/media/image4.png; relationship rId10
  accessed_at: '2026-12-13T11:37:57Z'
  support: supports
  summary: 'Same-session independent primary inspection: 67418 bytes, SHA256 b95a2bef55119d059fda7ca7c84cd859b0cc2e4bcd4fcb6c1d6017a21c8b808d.
    Directly viewed optimized-flask DCW/glucose graph. DCW has capped error bars and
    its highest plotted point precedes day 7. This confirms the draft’s stated graphical/prose
    timing discrepancy without digitizing a substitute concentration or uncertainty.'
- evidence_id: canonical-content
  kind: record_content
  reference: data/scale_transfers/chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.yaml
  locator: All scientific fields, 12 distinct evidence objects across 54 placements,
    six quantities and sole CREATE history/sidecar
  accessed_at: '2026-12-13T11:49:34Z'
  support: supports
  summary: Fresh canonical SHA256 ef8e5f238df13c9698ac6d82384d47f552b989d7df0b1060abeef549bd6671b8
    matches frozen e0110f7e6af6e8ed6ced8a90adb06adba3503c054963832a7483a92260e765d7
    draft in every scientific field. Native insertion adds one CREATE history item
    at 2026-12-13T11:42:56Z. Its referenced sidecar has SHA256 8f515ad54651a7531515f5cdbd7db98a7dc64425138997cfc4fa6d0589f367ee,
    the exact target path and codex-discover-yeast-fungal/GPT-Rosalind/Codex AI attribution.
    Equality establishes provenance only; support comes from the independent primary
    assessment.
- evidence_id: native-check
  kind: validation
  reference: .venv/bin/scaleupmech validate
  locator: Reviewer tool execution after fresh canonical inspect
  accessed_at: '2026-12-13T11:49:34Z'
  support: supports
  summary: 'Reviewer directly executed the native validator after inspection. Actual
    exit 0 and output: Validated 28 scale-transfer records. No test outcome is inferred
    from an old review.'
- evidence_id: root-gates
  kind: validation
  reference: .temp/oa-20261213/check-twenty-eight-initial.log
  locator: Full log and sibling check-vendored-twenty-eight-initial.log
  accessed_at: '2026-12-13T11:49:34Z'
  support: supports
  summary: 'Root reported actual terminal exit 0 for just check and just check-vendored
    on the held 28-record science. Reviewer inspected both logs: 28 records validated;
    231 passed, 3 skipped, 7 subtests in 21.00 s; all 22 governed artifacts match.
    Full-log SHA256 4d471177fee74a0a9af6f890edc347943bf5affe4b9366a45966abcaa662a49d;
    vendored-log SHA256 b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6.
    These are root executions, not reviewer executions.'
assessments:
- assessment_id: assessment-1
  area: identity
  topic: Identity and article-specific rights
  outcome: supported
  summary: The source identifies Chlorella sp. HS2; neither a species epithet nor
    accession/genotype is supplied by this draft. DOI 10.1038/s41598-019-55854-9,
    PMID 31852948, PMCID PMC6920485, Scientific Reports 9:19383 and publication on
    18 December 2019 agree with primary metadata. Article-specific permissions credit
    The Author(s), 2019 and explicitly link CC BY 4.0 with the stated third-party-credit
    exception; the supplement identifies the same study.
  target_ids:
  - ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer
  evidence_ids:
  - primary-1
- assessment_id: assessment-2
  area: scope
  topic: Four volume quantities and role boundaries
  outcome: supported
  summary: The source describes a 250 mL flask using 100 mL modified BG11 and a 5-L
    jar fermenter containing 3 L modified BG11. Vessel-size quantities are separated
    from medium amounts; no final broth or inferred inoculum addition is assigned.
    S1’s explicit 100-mL working-volume phrase applies to its separate phosphate-source
    experiment and is not imported into the selected validation.
  target_ids:
  - ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer
  evidence_ids:
  - primary-2
  - source-3
  - source-4
  - source-5
- assessment_id: assessment-3
  area: evidence
  topic: Observed flask result versus model prediction and control
  outcome: supported
  summary: Sec6 explicitly gives observed 18.13 g/L after seven days, prediction 18.63
    g/L and non-optimized 5.85 g/L as separate values. The selected structured 18.13
    literal is observed, not modeled. Actual optimized S2b peaks before day 7, while
    the prose attributes its result to seven-day cultivation; the draft consistently
    preserves that unresolved representation and no numerical replacement is inferred.
  target_ids:
  - ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer
  evidence_ids:
  - primary-3
  - source-3
  - source-4
  - source-5
- assessment_id: assessment-4
  area: evidence
  topic: Observed reactor endpoint and excluded feeding arm
  outcome: supported
  summary: The source reports a maximum batch DCW of 35.3 ± 0.6 g/L after ten days.
    Table 3 independently places 35.3 in the same-study Batch column, distinct from
    43.0 in P feed. The separate eight-day phosphate-feeding outcome and its 42.95
    ± 0.05 conclusion remain excluded. No rounded table value or feeding result is
    substituted for the selected batch literal.
  target_ids:
  - ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer
  evidence_ids:
  - primary-4
  - source-2
- assessment_id: assessment-5
  area: scope
  topic: Media and control differences
  outcome: supported
  summary: Production at 37°C is distinct from 32°C seed maintenance. Flask 120 rpm
    and initially adjusted pH 7.0 differ from reactor 300 rpm, filtered air 1.67 vvm
    and maintained pH 7 using HCl. The source inoculum statement is a concentration,
    not an absolute volume. Methods gives MgSO4·7H2O at 0.075 g/L whereas earlier
    Results says increased to 1 g/L; the draft keeps both instead of reconstructing
    an identical complete recipe. The stated glucose, nitrate and hydrated phosphate
    entries match Methods.
  target_ids:
  - ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer
  evidence_ids:
  - primary-5
- assessment_id: assessment-6
  area: evidence
  topic: Biomass assay and evidence level
  outcome: supported
  summary: Sec16 describes the 1-mL aliquot, centrifugation, two DI-water washes and
    drying at 90°C for 24 h for DCW. The selected culture biomass concentrations appropriately
    retain OBSERVED evidence. The OD680 calibration is presented in PhotoBiobox screening
    with its own flask calibration work and is not silently imposed on these validation
    endpoints. No lipid metric or source yield calculation is treated as measured
    biomass.
  target_ids:
  - ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer
  evidence_ids:
  - primary-6
- assessment_id: assessment-7
  area: evidence
  topic: Replication and uncertainty
  outcome: supported
  summary: The statistical paragraph states all experiments were duplicated and expresses
    results as means and SD between experiments. The reactor literal contains ±0.6;
    flask prose gives no numeric SD although actual S2b has bars. Screening t-tests
    and model ANOVA do not establish a test of the selected between-scale pair. The
    draft preserves the global statement without inventing numerical uncertainty or
    cross-scale significance.
  target_ids:
  - ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer
  evidence_ids:
  - primary-7
  - source-3
  - source-4
  - source-5
  - source-2
- assessment_id: assessment-8
  area: scope
  topic: Comparison classification and causal limits
  outcome: supported
  summary: The source explicitly scales optimized flask cultivation to the 5-L fermenter
    and reports increased DCW, supporting OBSERVED_SCALE_TRANSFER and the directional
    SOURCE_REPORTED_DIFFERENT comparison. Unequal 7/10-day prose times, graphical
    timing ambiguity, pH/aeration/agitation changes and recipe discrepancy remain
    explicit. The source oxygen/pH explanation is attributed interpretation. The 1.57-times
    biomass-yield wording is not forced into a ratio of this selected concentration
    pair.
  target_ids:
  - ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer
  evidence_ids:
  - primary-8
- assessment_id: assessment-9
  area: completeness
  topic: Evidence placement, locators and complete retained field coverage
  outcome: supported
  summary: Section IDs/headings and paragraph counts match primary JATS. The S2b image
    relationship and Table 3 Batch column assignments were independently verified.
    Each selected quantity has narrow source support; repeated comparisons, limitations
    and gaps preserve the same boundaries. No confirmed amendment was identified.
  target_ids:
  - ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer
  evidence_ids:
  - primary-9
- assessment_id: provenance
  area: provenance
  topic: Fresh canonical state, source versions and authentic CREATE
  outcome: supported
  summary: The canonical record retains all independently assessed scientific content
    and its exact primary source-version limits. Its native CREATE attribution and
    target references are consistent. The prior private pass is a same-session working
    assessment, not a canonical predecessor or finding disposition.
  target_ids:
  - ScaleupMech:chlorella-sp-hs2-optimized-batch-biomass-scale-transfer
  evidence_ids:
  - canonical-content
  - source-1
  - source-3
findings: []
actions: []
limitations:
- This source-faithfulness assessment is not raw-data verification or experimental
  replication. Full named-record coverage does not approve all source results.
- The flask prose/graphic timing inconsistency, unresolved MgSO4 recipe discrepancy,
  changed physical controls and unequal durations remain source limitations. No missing
  quantity, uncertainty, ratio or causal effect is reconstructed.
- Figure 3 and both S2 panels were directly viewed. Other source figures were read
  through captions and text only; none supplies a retained selected numerical result.
  Full supplementary text and relationships were read, but S1 EMF and S3 graphics
  were not visually assessed.
- Primary article, DOCX and figure bytes were read anonymously in memory. This reviewer
  created no source file or library entry and makes no shared-availability claim.
- The full and vendored gate outcomes are root executions with reviewer log inspection.
  Git publication and hosted validation are owned by root and are not certified here.
notes:
- The private assessment .temp/oa-20261213/review-hs2-draft-initial.json, SHA256 4185eb35a7c95ef017f5aa5b255eaea6b3528fdea99884f4c75ab1296455ca4e,
  documents the earlier same-session primary inspection. It is not a saved canonical
  review or a previous_occurrence; this report makes no finding-disposition claim.
links:
- https://doi.org/10.1038/s41598-019-55854-9
- https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/PMC6920485.1.xml
- https://pmc-oa-opendata.s3.amazonaws.com/PMC6920485.1/41598_2019_55854_MOESM1_ESM.docx
tags:
- independent
- scientific-review
- observed-scale-transfer
- biomass
- canonical-record
```
