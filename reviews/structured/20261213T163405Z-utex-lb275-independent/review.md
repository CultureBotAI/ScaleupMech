# Independent canonical review of UTEX LB275 day-14 biomass scale transfer

- Review: 20261213T163405Z-utex-lb275-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T16:32:23.380224Z
- Finished UTC: 2026-12-13T16:34:05.220876Z
- Reviewer: Codex discover_yeast_fungal review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The UTEX LB275 record supports three observed cultivation stages, seven reported quantities and two source-described higher day-14 biomass comparisons. The 20 L nominal carboy, 16 L medium amount, 80 L working bag and source-reported 400 L five-bag aggregate remain distinct. Final concentrations 0.95 ± 0.052, 1.25 ± 0.081 and 1.22 ± 0.049 g L−1 retain their calibrated empirical basis, SD and stage-specific sample hierarchy. Native science exactly equals the independently reviewed private input apart from its authenticated CREATE. No findings in this full retained-science scope.

## Scope And Provenance

Full retained native science: three observed cultivation stages, seven quantities, three empirical calibrated day-14 biomass endpoints, two descriptive higher comparisons, eleven distinct evidence objects/fifty-nine placements, limitations/gaps and sole authentic CREATE.

Selection: Exact canonical be0d457715c42c17be1fab715cdff55ea938d3eefd0557918702dcbb4f9b4bf0 at held HEAD b99748f56ce88a428a9925e728ab5f73925070b3; no sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base b99748f56ce88a428a9925e728ab5f73925070b3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer | data/scale_transfers/porphyridium-purpureum-utex-lb275-biomass-scale-transfer.yaml | maintained | Porphyridium purpureum UTEX LB275 day-14 biomass scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent retained primary and actual graphics assessment | passed | True | ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer | The UTEX LB275 record supports three observed cultivation stages, seven reported quantities and two source-described higher day-14 biomass comparisons. The 20 L nominal carboy, 16 L medium amount, 80 L working bag and source-reported 400 L five-bag aggregate remain distinct. Final concentrations 0.95 ± 0.052, 1.25 ± 0.081 and 1.22 ± 0.049 g L−1 retain their calibrated empirical basis, SD and stage-specific sample hierarchy. Native science exactly equals the independently reviewed private input apart from its authenticated CREATE. No findings in this full retained-science scope. |
| Fresh native equality, authentic CREATE and captured inputs | passed | True | ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer | All seven complete quantities, closed shape and semantic rules pass with actual history; entire private science equals native. 25 inputs were captured by successful helper inspection. |
| Reviewer installed native corpus validator | passed | True | ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer | This reviewer executed the command: actual exit 0, 61 records validate. |
| Root full 61-record integration gate | passed | True | ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer | Root actual exit 0: 61 records, 231 passed, 3 skipped, 7 subtests in 25.19 s. |
| Root governed-artifact gate | passed | True | ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer | Root actual exit 0; all 22 governed artifacts match. |

## Scientific And Domain Assessments

### Paper-reported strain identity

identity: supported. Targets: ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer.

Section 3.1 explicitly identifies Porphyridium purpureum UTEX LB275 from the UTEX Culture Collection of Algae. The reported label is preserved; no external catalogue verification, taxonomic crosswalk or equivalence with another Porphyridium strain is asserted.

### Nominal, medium, working and aggregate volume roles

evidence: supported. Targets: ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer.

Section 3.1 reports a 20 L polycarbonate carboy containing 16 L of culturing medium. That culture is transferred to inoculate a single hanging bag with 80 L working volume; the bag culture then inoculates five bags to obtain a reported final aggregate culture volume of 400 L. The paper explicitly describes expansion by increasing the number of 80 L units. The 400 L observation is source reported, not a curator sum or the nominal capacity of one reactor. The word final refers to the expanded system scale and does not separately measure end-of-run broth.

### Medium and operating-condition scope

evidence: supported. Targets: ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer.

The source describes growth at 20 °C under white light of 100 µmol m−2 s−1, an inoculum-medium ratio of 2:8 v/v and a modified f/2 recipe in Section 3.1. Air is filtered and supplied through aerating stones. The ratio is not converted to absolute inoculum or starting-fill quantities. Common stated settings do not establish identical realized light exposure, mixing or physiological state across the carboy and bags. The cited previous optimized culture and external recipe papers were not independently inspected.

### Cell-free kLa strategy and realized-transfer limits

evidence: supported. Targets: ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer.

The study selects kLa as its scaling parameter using cell-free dynamic oxygen absorption and a source calculation for CO2 transfer. Section 2.1 reports 0.0052 s−1 for the 16 L system and 0.0024 s−1 for the highest tested bag airflow, while describing the strategy as maintaining kLa. The 80 L min−1 airflow is stated for the 80 L and five-bag cultures. These distinct coefficients and cell-free tests do not establish identical realized mass transfer during cultivation; no coefficient, airflow sum or model prediction is imported as a selected growth measurement.

### Calibrated biomass evidence tier

evidence: supported. Targets: ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer.

Section 3.4.1 follows growth for 14 days using OD750nm correlated with a prior dry-weight standard curve. The described calibration preparation centrifuges and washes cells, filters suspensions through pre-weighed glass-fibre filters, and dries at 95 °C to constant weight before reweighing. The selected final concentrations are empirical calibrated biomass measurements. They are separate from the source-calculated net productivity, specific growth rate and doubling-time columns. The calibration equation, its uncertainty and the cited Perez et al. full method were not independently obtained.

### Day-14 16 L maximum qualifier

evidence: supported. Targets: ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer.

Table 2 reports final biomass concentration 0.95 ± 0.052 g L−1 for the 16 L culture, with SD and n = 3. Section 2.2 explicitly identifies day 14 and calls this the highest biomass content in that culture. Actual Figure 2 assigns the 16 L curve and its visible error bars to this endpoint. No plotted coordinates or earlier observations are digitized.

### Day-14 80 L concentration

evidence: supported. Targets: ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer.

Table 2 reports final biomass concentration 1.25 ± 0.081 g L−1 for the 80 L culture, with SD and n = 3. Section 2.2 and actual Figure 2 place this final growth observation at day 14. It is a culture concentration, not biomass yield, accumulated dry mass or a productivity rate.

### Day-14 five-bag aggregate concentration

evidence: supported. Targets: ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer.

Table 2 reports final biomass concentration 1.22 ± 0.049 g L−1 for the aggregate 400 L culture, with SD and n = 5. Section 2.2 and actual Figure 2 place the final observation at day 14. Section 3.4.1 says growth at this stage was determined in the five constituent bags, which are not five independent repetitions of a full 400 L system.

### Replication and uncertainty hierarchy

evidence: supported. Targets: ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer.

Figure 2 and Table 2 specify SD with n = 3 for 16 and 80 L and n = 5 for 400 L. Section 3.4.1 calls the first two growth determinations triplicate and the last determinations measurements in five bags; independence and the sample hierarchy of the first two are not established. Section 3.5 instead generically describes all experimental data as triplicate, which does not override the endpoint-specific n = 5. The separate three bags selected for biochemical composition are not the biomass-growth denominator.

### Two source-described higher biomass comparisons

evidence: supported. Targets: ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer.

Section 2.2 explicitly states that the final biomass per litre in both the 80 and 400 L cultures is higher than in the 16 L culture. Table 2 and Figure 2 supply the corresponding day-14 concentrations from the same reported strain and cultivation sequence. The source proposes transfer of acclimated inoculum as a possible explanation; geometry, physical exposure and replication also differ. This supports two descriptive observed-transfer comparisons, without an isolated volume effect, new ratio or pair-specific significance claim.

### Separate 80-versus-400 L nonsignificance context

evidence: supported. Targets: ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer.

Section 2.2 separately reports no significant day-14 biomass difference between the 80 and 400 L cultures and interprets this as maintained production. Section 3.5 describes ANOVA and Tukey comparison at p &lt; 0.05. No exact pair-specific p value, equivalence margin or independently reconstructed test is supplied here. The nonsignificance statement is retained as author-reported context and does not create a third statistical-equivalence comparison.

### Independent full retained-source coverage and article rights

provenance: supported. Targets: ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer.

The primary source and actual Figure 2/Table 2/Figure 6 were independently inspected before CREATE. Complete target equality and original rehash bind that coverage to current science. The article licence, external-method limits and last-observed pending library status remain explicit.

### Authentic first native creation, independence and attributed gates

provenance: supported. Targets: ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer.

Root science/native authorship is separate from my scientific review. Whole-input equality, actual CREATE, seven quantities, reference/name rules and required gates are verified with truthful attempt attribution. No synthetic prior canonical findings or self-independent authorship is claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | https://doi.org/10.3390/md19060290; Section 3.1 Microalgal Strain and Culture Conditions, opening sentence, p. 8 | supports | Section 3.1 explicitly identifies Porphyridium purpureum UTEX LB275 from the UTEX Culture Collection of Algae. The reported label is preserved; no external catalogue verification, taxonomic crosswalk or equivalence with another Porphyridium strain is asserted. |
| source-2 | https://doi.org/10.3390/md19060290; Section 3.1, first paragraph, p. 8; actual Figure 6 and caption, p. 9 | supports | Section 3.1 reports a 20 L polycarbonate carboy containing 16 L of culturing medium. That culture is transferred to inoculate a single hanging bag with 80 L working volume; the bag culture then inoculates five bags to obtain a reported final aggregate culture volume of 400 L. The paper explicitly describes expansion by increasing the number of 80 L units. The 400 L observation is source reported, not a curator sum or the nominal capacity of one reactor. The word final refers to the expanded system scale and does not separately measure end-of-run broth. |
| source-3 | https://doi.org/10.3390/md19060290; Section 3.1, pp. 8–9; actual Figure 6, p. 9 | supports | The source describes growth at 20 °C under white light of 100 µmol m−2 s−1, an inoculum-medium ratio of 2:8 v/v and a modified f/2 recipe in Section 3.1. Air is filtered and supplied through aerating stones. The ratio is not converted to absolute inoculum or starting-fill quantities. Common stated settings do not establish identical realized light exposure, mixing or physiological state across the carboy and bags. The cited previous optimized culture and external recipe papers were not independently inspected. |
| source-4 | https://doi.org/10.3390/md19060290; Section 2.1, pp. 3–4; Section 3.3 Volumetric Mass Transfer Coefficients, pp. 9–10; Abstract and concluding strategy language | supports | The study selects kLa as its scaling parameter using cell-free dynamic oxygen absorption and a source calculation for CO2 transfer. Section 2.1 reports 0.0052 s−1 for the 16 L system and 0.0024 s−1 for the highest tested bag airflow, while describing the strategy as maintaining kLa. The 80 L min−1 airflow is stated for the 80 L and five-bag cultures. These distinct coefficients and cell-free tests do not establish identical realized mass transfer during cultivation; no coefficient, airflow sum or model prediction is imported as a selected growth measurement. |
| source-5 | https://doi.org/10.3390/md19060290; Section 3.4.1 Cell Growth, p. 10; actual Table 2 final biomass column, p. 5 | supports | Section 3.4.1 follows growth for 14 days using OD750nm correlated with a prior dry-weight standard curve. The described calibration preparation centrifuges and washes cells, filters suspensions through pre-weighed glass-fibre filters, and dries at 95 °C to constant weight before reweighing. The selected final concentrations are empirical calibrated biomass measurements. They are separate from the source-calculated net productivity, specific growth rate and doubling-time columns. The calibration equation, its uncertainty and the cited Perez et al. full method were not independently obtained. |
| source-6 | https://doi.org/10.3390/md19060290; Actual Table 2, 16 L row, final biomass concentration column and footnote, p. 5; Section 2.2 first paragraph and actual Figure 2, p. 4 | supports | Table 2 reports final biomass concentration 0.95 ± 0.052 g L−1 for the 16 L culture, with SD and n = 3. Section 2.2 explicitly identifies day 14 and calls this the highest biomass content in that culture. Actual Figure 2 assigns the 16 L curve and its visible error bars to this endpoint. No plotted coordinates or earlier observations are digitized. |
| source-7 | https://doi.org/10.3390/md19060290; Actual Table 2, 80 L row, final biomass concentration column and footnote, p. 5; Section 2.2 and actual Figure 2, p. 4 | supports | Table 2 reports final biomass concentration 1.25 ± 0.081 g L−1 for the 80 L culture, with SD and n = 3. Section 2.2 and actual Figure 2 place this final growth observation at day 14. It is a culture concentration, not biomass yield, accumulated dry mass or a productivity rate. |
| source-8 | https://doi.org/10.3390/md19060290; Actual Table 2, 400 L row, final biomass concentration column and footnote, p. 5; actual Figure 2 and Section 2.2, p. 4; Section 3.4.1, p. 10 | supports | Table 2 reports final biomass concentration 1.22 ± 0.049 g L−1 for the aggregate 400 L culture, with SD and n = 5. Section 2.2 and actual Figure 2 place the final observation at day 14. Section 3.4.1 says growth at this stage was determined in the five constituent bags, which are not five independent repetitions of a full 400 L system. |
| source-9 | https://doi.org/10.3390/md19060290; Actual Figure 2 caption, p. 4; Table 2 footnote and continuation of Section 2.2, p. 5; Sections 3.4.1 and 3.5, pp. 10 and 12 | supports | Figure 2 and Table 2 specify SD with n = 3 for 16 and 80 L and n = 5 for 400 L. Section 3.4.1 calls the first two growth determinations triplicate and the last determinations measurements in five bags; independence and the sample hierarchy of the first two are not established. Section 3.5 instead generically describes all experimental data as triplicate, which does not override the endpoint-specific n = 5. The separate three bags selected for biochemical composition are not the biomass-growth denominator. |
| source-10 | https://doi.org/10.3390/md19060290; Section 2.2 first paragraph and final biomass-per-litre sentence, p. 4; actual Figure 2 and Table 2, pp. 4–5; Section 3.1, p. 8 | supports | Section 2.2 explicitly states that the final biomass per litre in both the 80 and 400 L cultures is higher than in the 16 L culture. Table 2 and Figure 2 supply the corresponding day-14 concentrations from the same reported strain and cultivation sequence. The source proposes transfer of acclimated inoculum as a possible explanation; geometry, physical exposure and replication also differ. This supports two descriptive observed-transfer comparisons, without an isolated volume effect, new ratio or pair-specific significance claim. |
| source-11 | https://doi.org/10.3390/md19060290; Section 2.2 second paragraph, p. 4, continuing on p. 5; Section 3.5 Statistical Analysis, p. 12 | supports | Section 2.2 separately reports no significant day-14 biomass difference between the 80 and 400 L cultures and interprets this as maintained production. Section 3.5 describes ANOVA and Tukey comparison at p &lt; 0.05. No exact pair-specific p value, equivalence margin or independently reconstructed test is supplied here. The nonsignificance statement is retained as author-reported context and does not create a third statistical-equivalence comparison. |
| source-coverage | https://doi.org/10.3390/md19060290; Existing original PDF SHA-256 6ca4644cb3f16101b6adddf27acf16683fb90114d5ca1c5bc3ee46760fd97c9c; retained pp.1,3–5,8–10,12 and cited-method metadata p.15; actual Figure 2 p.4, Table 2 p.5 and Figure 6 p.9 | context_only | The captured private assessment documents my firsthand reading of every retained primary claim and personal viewing of the actual figures/table, with exact memory-render fingerprints. It recovered truncated/duplicated text through bounded reads and actual pages. Fresh canonical work reads current native fields, proves full input equality and rehashes the original; it does not claim a second complete source/graphic read. Individual earlier source-view times were not instrumented; primary evidence timestamps identify the documented private assessment completion, not reconstructed opening times. Excluded biochemical figures, external assay method and collection catalogue were not independently assessed. |
| rights-and-reuse | https://pmc-oa-opendata.s3.amazonaws.com/PMC8224092.1/PMC8224092.1.pdf; Original first-page title/DOI and article-specific CC BY 4.0 notice; captured utex-lb275-root-source-reuse.json and original SHA-256 | supports | The original article identity and CC BY 4.0 notice were directly read in the independent private assessment and its original bytes remain unchanged. Library record 2654f2a3573697853c43a748ec5390b96f319a4e2e29a26a64f27a8d04f77f96 has last-observed pending/publication-failed transport status in the captured receipt. This is not a fresh publication check or completed sharing claim; no duplicate acquisition/import was performed. The separate BioRender Figure 1 context is excluded. |
| private-assessment | .temp/oa-20261213/review-utex-lb275-draft-initial.json; SHA-256 b2cf5d3e2c7c1b694c856ae600d76a75394d3f7857bbda0ab809e211a49ef759; full retained-source private pass, zero findings | context_only | The independently authored private assessment supported all seven quantities, eleven unique source claims and fifty-nine placements before CREATE. Root authored the science. This first canonical assessment does not invent a canonical predecessor, finding resolution or external issue. The earlier private semantic fixture is superseded by validation with the current authentic history. |
| native-continuity | .temp/oa-20261213/utex-lb275-canonical-continuity.json; Whole-input equality, current canonical hash, seven complete quantities, eleven evidence objects/fifty-nine placements and authentic CREATE sidecar | supports | Native be0d457715c42c17be1fab715cdff55ea938d3eefd0557918702dcbb4f9b4bf0 equals private input 407807cf713443fae398c3b7afc54144c597ca8c1b6fb1cf018f4533ada1d786 after removing only its sole authenticated CREATE. Root authored and executed creation as codex-researcher, GPT-Rosalind, at 2026-12-13T16:18:32Z. This reviewer authored neither science nor history. Closed shape, quantities and semantic references pass with actual native history. |
| attempt-provenance | .temp/oa-20261213/utex-lb275-native-dryrun-v1-receipt.json; Captured root dry-run/apply receipts and exact logs; initial independent private validation attempts | context_only | Root native dry-run and CREATE both exited 0. The private independent review preserves its earlier system-Python import failure before any validation/output, followed by successful checks in the installed environment. These are accurately attributed execution histories; neither a hidden source defect nor an unexecuted successful gate is claimed. |
| native-validation | .temp/oa-20261213/utex-lb275-canonical-native-validation-receipt.json; Reviewer .venv/bin/scaleupmech validate receipt/log, actual exit 0, 61 records | supports | This reviewer executed the installed native validator successfully against the frozen 61-record corpus. Only UTEX LB275 receives the scientific assessment here; corpus validation is not scientific review of every record. |
| root-gates | .temp/oa-20261213/sixty-one-gates-terminal-receipt.json; .temp/oa-20261213/check-sixty-one.log SHA-256 f106e830fbf9d8967709fb67b3691e450a1a4e6ebe3eefe74eec100276456193; .temp/oa-20261213/check-vendored-sixty-one.log SHA-256 b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6 | supports | Root actual just check and just check-vendored processes both exited 0 after native creation: 61 records, 231 tests passed, 3 skipped and 7 subtests in 25.19 s; all 22 governed artifacts match. The gate began with 105 review bundles. I independently inspected terminal receipts and log hashes. These are root executions; later canonical helper bundles are checked separately. |

## Limits And Additional Notes

- The 20 L carboy designation is nominal capacity, 16 L is reported culturing medium, 80 L is working volume and 400 L is aggregate actual culture after expansion. No distinct inoculum amount, nominal bag capacity or end-of-run broth is inferred.
- The 400 L stage uses five established bag units. Its concentration mean is not a mass balance or evidence for a single larger vessel; reported aggregate volume is retained without calculation.
- Triplicate 16 and 80 L determinations do not establish independent cultivation replicates. The 400 L n = 5 corresponds to constituent bags; the generic all-triplicate statement and separate three-bag biochemical sampling remain distinct.
- OD750nm was calibrated to dry weight, but the calibration equation, uncertainty and sample hierarchy are not supplied for these selected endpoints. The cited external assay method was not independently read.
- The source uses constant-kLa strategy language despite reporting different cell-free coefficients for carboy and bag systems. Neither identical cultivation mass transfer nor an isolated volume effect is established.
- Sequential inoculum adaptation, geometry, airflow and realized light or mixing exposure can vary with stage. The authors’ acclimation explanation remains an interpretation.
- No exact pair-specific p value is provided for the two higher endpoint comparisons. The separate 80-versus-400 L nonsignificance statement does not establish equivalence or create a third comparison.
- Calculated growth rates, productivity and doubling time, biochemical composition, pigment recovery and food-grade assertions are outside this retained biomass cohort. No safety or product-quality certification is made.
- No external collection crosswalk, complete source-data reanalysis or cited-method audit was performed. Article Figure 1 has a separately stated BioRender template context and is not used as evidence for the retained observations.
- Full scope means all retained native claims, not every biochemical endpoint or graphical object in the source. Actual primary/graphic coverage is reused from my documented earlier independent private assessment, with fresh original hashing and exact native equality; no new full source read or exact uninstrumented opening time is claimed.
- The calibrated empirical concentration tier remains OBSERVED. Separately source-calculated productivity and growth-rate columns are excluded; no equation or calibration uncertainty is reconstructed.
- The earlier private pass has no findings and is prospective provenance only, not a canonical predecessor. This is the first canonical scientific assessment of these native bytes.
- Full/vendored gates were executed by root and independently inspected here. This reviewer executed native validation; deterministic checks are not scientific review of all 61 records.
- No scientific record, history, original source, earlier review, Git or library state was changed. Pending/publication-failed in the retained library receipt is last-observed status, not a fresh completed-transfer assertion. New working-tree review artifacts are not claimed already committed, published or remotely audited.
- The only change from the independently reviewed private input is the authentic CREATE event.
- The source-reported 400 L aggregate is not a computed sum or a single-vessel capacity; n=5 refers to constituent bags.
- Day-14 highest-content language is applied to the 16 L result only; two descriptive higher comparisons do not create an 80-versus-400 equivalence claim.
- Current actual target history supersedes the earlier unsaved private fixture for semantic validation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T163405Z-utex-lb275-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent canonical review of UTEX LB275 day-14 biomass scale transfer
started_at: '2026-12-13T16:32:23.380224Z'
finished_at: '2026-12-13T16:34:05.220876Z'
reviewer:
  identity: Codex discover_yeast_fungal review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: Root authored the scientific input and executed native CREATE
    as codex-researcher. I authored neither the record nor its history and did not
    edit them. I independently read all retained primary claims and personally inspected
    actual Figure 2, Table 2 and Figure 6 in the preserved private assessment. Fresh
    canonical work checks every current native field through exact full-science equality,
    authentic history and unchanged source/check fingerprints. My authoring of separate
    Ethanol Red, Tribonema and fungal targets is unrelated to this record.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The UTEX LB275 record supports three observed cultivation stages, seven reported
  quantities and two source-described higher day-14 biomass comparisons. The 20 L
  nominal carboy, 16 L medium amount, 80 L working bag and source-reported 400 L five-bag
  aggregate remain distinct. Final concentrations 0.95 ± 0.052, 1.25 ± 0.081 and 1.22
  ± 0.049 g L−1 retain their calibrated empirical basis, SD and stage-specific sample
  hierarchy. Native science exactly equals the independently reviewed private input
  apart from its authenticated CREATE. No findings in this full retained-science scope.
source:
  git_revision: b99748f56ce88a428a9925e728ab5f73925070b3
  state: working_tree
  inputs:
  - path: .temp/oa-20261213/build_utex_lb275_independent_review.py
    sha256: e78859f4ebc351155db0dc63508e1185302543b32263632cd583dc6ed2ed3698
    role: context
  - path: .temp/oa-20261213/check-sixty-one.log
    sha256: f106e830fbf9d8967709fb67b3691e450a1a4e6ebe3eefe74eec100276456193
    role: context
  - path: .temp/oa-20261213/check-vendored-sixty-one.log
    sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
    role: context
  - path: .temp/oa-20261213/porphyridium-purpureum-utex-lb275-biomass-scale-transfer.json
    sha256: 407807cf713443fae398c3b7afc54144c597ca8c1b6fb1cf018f4533ada1d786
    role: context
  - path: .temp/oa-20261213/prepare_utex_lb275_canonical_review.py
    sha256: 9396e27ef4b121baff7df68e50addf7c77688433962c049d548d56d1b38cf0e5
    role: context
  - path: .temp/oa-20261213/review-utex-lb275-draft-initial.json
    sha256: b2cf5d3e2c7c1b694c856ae600d76a75394d3f7857bbda0ab809e211a49ef759
    role: context
  - path: .temp/oa-20261213/review-utex-lb275-draft-initial.md
    sha256: d06b027e7e90461d3ce3f1ccba30324df787b8e32cfbfa5cc6bbadcb53325b2b
    role: context
  - path: .temp/oa-20261213/sixty-one-gates-terminal-receipt.json
    sha256: df80ba0112a527184bf82503b3d3fa8d4b4f54a40d45f1f686ef392c9c1cc78f
    role: context
  - path: .temp/oa-20261213/sixty-one-native-apply-receipts.json
    sha256: e60c53d721c8801035d88f84589896b0b7b08484975c8220b2b0b0b50b2cf28a
    role: context
  - path: .temp/oa-20261213/sixty-one-root-native-proof.json
    sha256: 628cd7dd05cebd7a1e1af6aa127a1dfc2fd168a21b1b0eb0b35d505651ae3801
    role: context
  - path: .temp/oa-20261213/utex-lb275-author-handoff.json
    sha256: a4e9aadb373692661e3bda376790d7585b3d5649e963dd51ee78e4e661c17777
    role: context
  - path: .temp/oa-20261213/utex-lb275-canonical-continuity.json
    sha256: 83eaece26fa2ee449c40f2473e411718df52ea6fa8319921ca13d23f62023e5b
    role: context
  - path: .temp/oa-20261213/utex-lb275-canonical-native-validation-receipt.json
    sha256: c22961fa7cf3d9789655a69da8ac8b315ec68c4719a9c953b639952eafcdbb16
    role: context
  - path: .temp/oa-20261213/utex-lb275-canonical-native-validation.log
    sha256: 1a2db2abe9f5f606cffb4b1edfa6eb9b483d519899ef97be8dc93c8293a67ec5
    role: context
  - path: .temp/oa-20261213/utex-lb275-native-apply-v1-receipt.json
    sha256: e7846126ab757e7e133342c0bd75140d1d8eea22b27ac1aed5a9ec0488b00c59
    role: context
  - path: .temp/oa-20261213/utex-lb275-native-apply-v1.log
    sha256: bd7c6efa1e2bca688faf7efb6a3166d75e1073a6499761b350f9fce4a57ecdf9
    role: context
  - path: .temp/oa-20261213/utex-lb275-native-dryrun-v1-receipt.json
    sha256: 9adccc18043477e6962e7fcaeff1f2b863bcd7ba0d32acdff6b539b0451b80dc
    role: context
  - path: .temp/oa-20261213/utex-lb275-native-dryrun-v1.log
    sha256: 3afb4f08fa63f366608c671af50bb96498653ed3b5460f554d34c4105dd4b5b0
    role: context
  - path: .temp/oa-20261213/utex-lb275-private-author-validation.json
    sha256: d7ff449a3b0476918fcf1d48b59c81c8ab7f7f8137ff73a0cbfba6175b075480
    role: context
  - path: .temp/oa-20261213/utex-lb275-root-source-reuse.json
    sha256: a9bab20bf069dd19c11287d678f62c597be856a478add78da283d251dae8b518
    role: context
  - path: .temp/oa-20261213/utex-lb275-source-ledger.md
    sha256: d1dd4f5affae8394942537b8dd23e2d4f9385d84ae62697f455c525b0e164384
    role: context
  - path: data/scale_transfers/porphyridium-purpureum-utex-lb275-biomass-scale-transfer.yaml
    sha256: be0d457715c42c17be1fab715cdff55ea938d3eefd0557918702dcbb4f9b4bf0
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/porphyridium-purpureum-utex-lb275-biomass-scale-transfer/2026-12-13T161832Z-codex-researcher-72fd50.yaml
    sha256: f364f63207bea4bf9942c45d0f22c5f203328fa525c247296610b4c4afbeb5f7
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
targets:
- target_id: ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  path: data/scale_transfers/porphyridium-purpureum-utex-lb275-biomass-scale-transfer.yaml
  label: Porphyridium purpureum UTEX LB275 day-14 biomass scale transfer
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/porphyridium-purpureum-utex-lb275-biomass-scale-transfer.yaml
    role: Native maintained scientific record through just new-history
scope:
  description: 'Full retained native science: three observed cultivation stages, seven
    quantities, three empirical calibrated day-14 biomass endpoints, two descriptive
    higher comparisons, eleven distinct evidence objects/fifty-nine placements, limitations/gaps
    and sole authentic CREATE.'
  selection: Exact canonical be0d457715c42c17be1fab715cdff55ea938d3eefd0557918702dcbb4f9b4bf0
    at held HEAD b99748f56ce88a428a9925e728ab5f73925070b3; no sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  exclusions:
  - target: Unselected productivity/growth-rate/doubling-time columns, biochemical/pigment/food-grade
      outcomes, BioRender Figure 1, other biochemical graphics, external cited methods
      and collection crosswalks, PISCES and other corpus records.
    reason: Outside the retained biomass cohort; no numerical digitization, inferred
      inoculum fills or volume sums, isolated scale-causality claim, replication inflation
      or equivalence inference.
checks:
- check_id: science
  name: Independent retained primary and actual graphics assessment
  status: passed
  required: true
  summary: The UTEX LB275 record supports three observed cultivation stages, seven
    reported quantities and two source-described higher day-14 biomass comparisons.
    The 20 L nominal carboy, 16 L medium amount, 80 L working bag and source-reported
    400 L five-bag aggregate remain distinct. Final concentrations 0.95 ± 0.052, 1.25
    ± 0.081 and 1.22 ± 0.049 g L−1 retain their calibrated empirical basis, SD and
    stage-specific sample hierarchy. Native science exactly equals the independently
    reviewed private input apart from its authenticated CREATE. No findings in this
    full retained-science scope.
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-coverage
  - rights-and-reuse
  - private-assessment
  scope_note: Prior firsthand retained-source assessment remains exact and bound to
    current science. No second full-publication or graphical reading is asserted.
- check_id: continuity
  name: Fresh native equality, authentic CREATE and captured inputs
  command: .venv/bin/python .temp/oa-20261213/prepare_utex_lb275_canonical_review.py
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: All seven complete quantities, closed shape and semantic rules pass with
    actual history; entire private science equals native. 25 inputs were captured
    by successful helper inspection.
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - native-continuity
  - source-coverage
  - attempt-provenance
- check_id: native
  name: Reviewer installed native corpus validator
  command: .venv/bin/scaleupmech validate
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: 'This reviewer executed the command: actual exit 0, 61 records validate.'
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - native-validation
- check_id: full-suite
  name: Root full 61-record integration gate
  command: just check
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: 'Root actual exit 0: 61 records, 231 passed, 3 skipped, 7 subtests in 25.19
    s.'
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - root-gates
  scope_note: Exact root terminal receipt/logs independently checked. Gate began with
    105 bundles; later helper saves receive separate aggregate checks.
- check_id: vendored
  name: Root governed-artifact gate
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit 0; all 22 governed artifacts match.
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - root-gates
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: https://doi.org/10.3390/md19060290
  locator: Section 3.1 Microalgal Strain and Culture Conditions, opening sentence,
    p. 8
  accessed_at: '2026-12-13T16:04:22.095462Z'
  support: supports
  summary: Section 3.1 explicitly identifies Porphyridium purpureum UTEX LB275 from
    the UTEX Culture Collection of Algae. The reported label is preserved; no external
    catalogue verification, taxonomic crosswalk or equivalence with another Porphyridium
    strain is asserted.
- evidence_id: source-2
  kind: primary_source
  reference: https://doi.org/10.3390/md19060290
  locator: Section 3.1, first paragraph, p. 8; actual Figure 6 and caption, p. 9
  accessed_at: '2026-12-13T16:04:22.095462Z'
  support: supports
  summary: Section 3.1 reports a 20 L polycarbonate carboy containing 16 L of culturing
    medium. That culture is transferred to inoculate a single hanging bag with 80
    L working volume; the bag culture then inoculates five bags to obtain a reported
    final aggregate culture volume of 400 L. The paper explicitly describes expansion
    by increasing the number of 80 L units. The 400 L observation is source reported,
    not a curator sum or the nominal capacity of one reactor. The word final refers
    to the expanded system scale and does not separately measure end-of-run broth.
- evidence_id: source-3
  kind: primary_source
  reference: https://doi.org/10.3390/md19060290
  locator: Section 3.1, pp. 8–9; actual Figure 6, p. 9
  accessed_at: '2026-12-13T16:04:22.095462Z'
  support: supports
  summary: The source describes growth at 20 °C under white light of 100 µmol m−2
    s−1, an inoculum-medium ratio of 2:8 v/v and a modified f/2 recipe in Section
    3.1. Air is filtered and supplied through aerating stones. The ratio is not converted
    to absolute inoculum or starting-fill quantities. Common stated settings do not
    establish identical realized light exposure, mixing or physiological state across
    the carboy and bags. The cited previous optimized culture and external recipe
    papers were not independently inspected.
- evidence_id: source-4
  kind: primary_source
  reference: https://doi.org/10.3390/md19060290
  locator: Section 2.1, pp. 3–4; Section 3.3 Volumetric Mass Transfer Coefficients,
    pp. 9–10; Abstract and concluding strategy language
  accessed_at: '2026-12-13T16:04:22.095462Z'
  support: supports
  summary: The study selects kLa as its scaling parameter using cell-free dynamic
    oxygen absorption and a source calculation for CO2 transfer. Section 2.1 reports
    0.0052 s−1 for the 16 L system and 0.0024 s−1 for the highest tested bag airflow,
    while describing the strategy as maintaining kLa. The 80 L min−1 airflow is stated
    for the 80 L and five-bag cultures. These distinct coefficients and cell-free
    tests do not establish identical realized mass transfer during cultivation; no
    coefficient, airflow sum or model prediction is imported as a selected growth
    measurement.
- evidence_id: source-5
  kind: primary_source
  reference: https://doi.org/10.3390/md19060290
  locator: Section 3.4.1 Cell Growth, p. 10; actual Table 2 final biomass column,
    p. 5
  accessed_at: '2026-12-13T16:04:22.095462Z'
  support: supports
  summary: Section 3.4.1 follows growth for 14 days using OD750nm correlated with
    a prior dry-weight standard curve. The described calibration preparation centrifuges
    and washes cells, filters suspensions through pre-weighed glass-fibre filters,
    and dries at 95 °C to constant weight before reweighing. The selected final concentrations
    are empirical calibrated biomass measurements. They are separate from the source-calculated
    net productivity, specific growth rate and doubling-time columns. The calibration
    equation, its uncertainty and the cited Perez et al. full method were not independently
    obtained.
- evidence_id: source-6
  kind: primary_source
  reference: https://doi.org/10.3390/md19060290
  locator: Actual Table 2, 16 L row, final biomass concentration column and footnote,
    p. 5; Section 2.2 first paragraph and actual Figure 2, p. 4
  accessed_at: '2026-12-13T16:04:22.095462Z'
  support: supports
  summary: Table 2 reports final biomass concentration 0.95 ± 0.052 g L−1 for the
    16 L culture, with SD and n = 3. Section 2.2 explicitly identifies day 14 and
    calls this the highest biomass content in that culture. Actual Figure 2 assigns
    the 16 L curve and its visible error bars to this endpoint. No plotted coordinates
    or earlier observations are digitized.
- evidence_id: source-7
  kind: primary_source
  reference: https://doi.org/10.3390/md19060290
  locator: Actual Table 2, 80 L row, final biomass concentration column and footnote,
    p. 5; Section 2.2 and actual Figure 2, p. 4
  accessed_at: '2026-12-13T16:04:22.095462Z'
  support: supports
  summary: Table 2 reports final biomass concentration 1.25 ± 0.081 g L−1 for the
    80 L culture, with SD and n = 3. Section 2.2 and actual Figure 2 place this final
    growth observation at day 14. It is a culture concentration, not biomass yield,
    accumulated dry mass or a productivity rate.
- evidence_id: source-8
  kind: primary_source
  reference: https://doi.org/10.3390/md19060290
  locator: Actual Table 2, 400 L row, final biomass concentration column and footnote,
    p. 5; actual Figure 2 and Section 2.2, p. 4; Section 3.4.1, p. 10
  accessed_at: '2026-12-13T16:04:22.095462Z'
  support: supports
  summary: Table 2 reports final biomass concentration 1.22 ± 0.049 g L−1 for the
    aggregate 400 L culture, with SD and n = 5. Section 2.2 and actual Figure 2 place
    the final observation at day 14. Section 3.4.1 says growth at this stage was determined
    in the five constituent bags, which are not five independent repetitions of a
    full 400 L system.
- evidence_id: source-9
  kind: primary_source
  reference: https://doi.org/10.3390/md19060290
  locator: Actual Figure 2 caption, p. 4; Table 2 footnote and continuation of Section
    2.2, p. 5; Sections 3.4.1 and 3.5, pp. 10 and 12
  accessed_at: '2026-12-13T16:04:22.095462Z'
  support: supports
  summary: Figure 2 and Table 2 specify SD with n = 3 for 16 and 80 L and n = 5 for
    400 L. Section 3.4.1 calls the first two growth determinations triplicate and
    the last determinations measurements in five bags; independence and the sample
    hierarchy of the first two are not established. Section 3.5 instead generically
    describes all experimental data as triplicate, which does not override the endpoint-specific
    n = 5. The separate three bags selected for biochemical composition are not the
    biomass-growth denominator.
- evidence_id: source-10
  kind: primary_source
  reference: https://doi.org/10.3390/md19060290
  locator: Section 2.2 first paragraph and final biomass-per-litre sentence, p. 4;
    actual Figure 2 and Table 2, pp. 4–5; Section 3.1, p. 8
  accessed_at: '2026-12-13T16:04:22.095462Z'
  support: supports
  summary: Section 2.2 explicitly states that the final biomass per litre in both
    the 80 and 400 L cultures is higher than in the 16 L culture. Table 2 and Figure
    2 supply the corresponding day-14 concentrations from the same reported strain
    and cultivation sequence. The source proposes transfer of acclimated inoculum
    as a possible explanation; geometry, physical exposure and replication also differ.
    This supports two descriptive observed-transfer comparisons, without an isolated
    volume effect, new ratio or pair-specific significance claim.
- evidence_id: source-11
  kind: primary_source
  reference: https://doi.org/10.3390/md19060290
  locator: Section 2.2 second paragraph, p. 4, continuing on p. 5; Section 3.5 Statistical
    Analysis, p. 12
  accessed_at: '2026-12-13T16:04:22.095462Z'
  support: supports
  summary: Section 2.2 separately reports no significant day-14 biomass difference
    between the 80 and 400 L cultures and interprets this as maintained production.
    Section 3.5 describes ANOVA and Tukey comparison at p < 0.05. No exact pair-specific
    p value, equivalence margin or independently reconstructed test is supplied here.
    The nonsignificance statement is retained as author-reported context and does
    not create a third statistical-equivalence comparison.
- evidence_id: source-coverage
  kind: primary_source
  reference: https://doi.org/10.3390/md19060290
  locator: Existing original PDF SHA-256 6ca4644cb3f16101b6adddf27acf16683fb90114d5ca1c5bc3ee46760fd97c9c;
    retained pp.1,3–5,8–10,12 and cited-method metadata p.15; actual Figure 2 p.4,
    Table 2 p.5 and Figure 6 p.9
  accessed_at: '2026-12-13T16:32:25.467008Z'
  support: context_only
  summary: The captured private assessment documents my firsthand reading of every
    retained primary claim and personal viewing of the actual figures/table, with
    exact memory-render fingerprints. It recovered truncated/duplicated text through
    bounded reads and actual pages. Fresh canonical work reads current native fields,
    proves full input equality and rehashes the original; it does not claim a second
    complete source/graphic read. Individual earlier source-view times were not instrumented;
    primary evidence timestamps identify the documented private assessment completion,
    not reconstructed opening times. Excluded biochemical figures, external assay
    method and collection catalogue were not independently assessed.
- evidence_id: rights-and-reuse
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC8224092.1/PMC8224092.1.pdf
  locator: Original first-page title/DOI and article-specific CC BY 4.0 notice; captured
    utex-lb275-root-source-reuse.json and original SHA-256
  accessed_at: '2026-12-13T16:32:25.467008Z'
  support: supports
  summary: The original article identity and CC BY 4.0 notice were directly read in
    the independent private assessment and its original bytes remain unchanged. Library
    record 2654f2a3573697853c43a748ec5390b96f319a4e2e29a26a64f27a8d04f77f96 has last-observed
    pending/publication-failed transport status in the captured receipt. This is not
    a fresh publication check or completed sharing claim; no duplicate acquisition/import
    was performed. The separate BioRender Figure 1 context is excluded.
- evidence_id: private-assessment
  kind: prior_review
  reference: .temp/oa-20261213/review-utex-lb275-draft-initial.json
  locator: SHA-256 b2cf5d3e2c7c1b694c856ae600d76a75394d3f7857bbda0ab809e211a49ef759;
    full retained-source private pass, zero findings
  accessed_at: '2026-12-13T16:32:25.467008Z'
  support: context_only
  summary: The independently authored private assessment supported all seven quantities,
    eleven unique source claims and fifty-nine placements before CREATE. Root authored
    the science. This first canonical assessment does not invent a canonical predecessor,
    finding resolution or external issue. The earlier private semantic fixture is
    superseded by validation with the current authentic history.
- evidence_id: native-continuity
  kind: validation
  reference: .temp/oa-20261213/utex-lb275-canonical-continuity.json
  locator: Whole-input equality, current canonical hash, seven complete quantities,
    eleven evidence objects/fifty-nine placements and authentic CREATE sidecar
  accessed_at: '2026-12-13T16:32:25.467008Z'
  support: supports
  summary: Native be0d457715c42c17be1fab715cdff55ea938d3eefd0557918702dcbb4f9b4bf0
    equals private input 407807cf713443fae398c3b7afc54144c597ca8c1b6fb1cf018f4533ada1d786
    after removing only its sole authenticated CREATE. Root authored and executed
    creation as codex-researcher, GPT-Rosalind, at 2026-12-13T16:18:32Z. This reviewer
    authored neither science nor history. Closed shape, quantities and semantic references
    pass with actual native history.
- evidence_id: attempt-provenance
  kind: validation
  reference: .temp/oa-20261213/utex-lb275-native-dryrun-v1-receipt.json
  locator: Captured root dry-run/apply receipts and exact logs; initial independent
    private validation attempts
  accessed_at: '2026-12-13T16:32:25.467008Z'
  support: context_only
  summary: Root native dry-run and CREATE both exited 0. The private independent review
    preserves its earlier system-Python import failure before any validation/output,
    followed by successful checks in the installed environment. These are accurately
    attributed execution histories; neither a hidden source defect nor an unexecuted
    successful gate is claimed.
- evidence_id: native-validation
  kind: validation
  reference: .temp/oa-20261213/utex-lb275-canonical-native-validation-receipt.json
  locator: Reviewer .venv/bin/scaleupmech validate receipt/log, actual exit 0, 61
    records
  accessed_at: '2026-12-13T16:32:25.467008Z'
  support: supports
  summary: This reviewer executed the installed native validator successfully against
    the frozen 61-record corpus. Only UTEX LB275 receives the scientific assessment
    here; corpus validation is not scientific review of every record.
- evidence_id: root-gates
  kind: validation
  reference: .temp/oa-20261213/sixty-one-gates-terminal-receipt.json
  locator: .temp/oa-20261213/check-sixty-one.log SHA-256 f106e830fbf9d8967709fb67b3691e450a1a4e6ebe3eefe74eec100276456193;
    .temp/oa-20261213/check-vendored-sixty-one.log SHA-256 b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
  accessed_at: '2026-12-13T16:32:25.467008Z'
  support: supports
  summary: 'Root actual just check and just check-vendored processes both exited 0
    after native creation: 61 records, 231 tests passed, 3 skipped and 7 subtests
    in 25.19 s; all 22 governed artifacts match. The gate began with 105 review bundles.
    I independently inspected terminal receipts and log hashes. These are root executions;
    later canonical helper bundles are checked separately.'
assessments:
- assessment_id: claim-1
  area: identity
  topic: Paper-reported strain identity
  outcome: supported
  summary: Section 3.1 explicitly identifies Porphyridium purpureum UTEX LB275 from
    the UTEX Culture Collection of Algae. The reported label is preserved; no external
    catalogue verification, taxonomic crosswalk or equivalence with another Porphyridium
    strain is asserted.
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - source-1
- assessment_id: claim-2
  area: evidence
  topic: Nominal, medium, working and aggregate volume roles
  outcome: supported
  summary: Section 3.1 reports a 20 L polycarbonate carboy containing 16 L of culturing
    medium. That culture is transferred to inoculate a single hanging bag with 80
    L working volume; the bag culture then inoculates five bags to obtain a reported
    final aggregate culture volume of 400 L. The paper explicitly describes expansion
    by increasing the number of 80 L units. The 400 L observation is source reported,
    not a curator sum or the nominal capacity of one reactor. The word final refers
    to the expanded system scale and does not separately measure end-of-run broth.
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - source-2
- assessment_id: claim-3
  area: evidence
  topic: Medium and operating-condition scope
  outcome: supported
  summary: The source describes growth at 20 °C under white light of 100 µmol m−2
    s−1, an inoculum-medium ratio of 2:8 v/v and a modified f/2 recipe in Section
    3.1. Air is filtered and supplied through aerating stones. The ratio is not converted
    to absolute inoculum or starting-fill quantities. Common stated settings do not
    establish identical realized light exposure, mixing or physiological state across
    the carboy and bags. The cited previous optimized culture and external recipe
    papers were not independently inspected.
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - source-3
- assessment_id: claim-4
  area: evidence
  topic: Cell-free kLa strategy and realized-transfer limits
  outcome: supported
  summary: The study selects kLa as its scaling parameter using cell-free dynamic
    oxygen absorption and a source calculation for CO2 transfer. Section 2.1 reports
    0.0052 s−1 for the 16 L system and 0.0024 s−1 for the highest tested bag airflow,
    while describing the strategy as maintaining kLa. The 80 L min−1 airflow is stated
    for the 80 L and five-bag cultures. These distinct coefficients and cell-free
    tests do not establish identical realized mass transfer during cultivation; no
    coefficient, airflow sum or model prediction is imported as a selected growth
    measurement.
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - source-4
- assessment_id: claim-5
  area: evidence
  topic: Calibrated biomass evidence tier
  outcome: supported
  summary: Section 3.4.1 follows growth for 14 days using OD750nm correlated with
    a prior dry-weight standard curve. The described calibration preparation centrifuges
    and washes cells, filters suspensions through pre-weighed glass-fibre filters,
    and dries at 95 °C to constant weight before reweighing. The selected final concentrations
    are empirical calibrated biomass measurements. They are separate from the source-calculated
    net productivity, specific growth rate and doubling-time columns. The calibration
    equation, its uncertainty and the cited Perez et al. full method were not independently
    obtained.
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - source-5
- assessment_id: claim-6
  area: evidence
  topic: Day-14 16 L maximum qualifier
  outcome: supported
  summary: Table 2 reports final biomass concentration 0.95 ± 0.052 g L−1 for the
    16 L culture, with SD and n = 3. Section 2.2 explicitly identifies day 14 and
    calls this the highest biomass content in that culture. Actual Figure 2 assigns
    the 16 L curve and its visible error bars to this endpoint. No plotted coordinates
    or earlier observations are digitized.
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - source-6
- assessment_id: claim-7
  area: evidence
  topic: Day-14 80 L concentration
  outcome: supported
  summary: Table 2 reports final biomass concentration 1.25 ± 0.081 g L−1 for the
    80 L culture, with SD and n = 3. Section 2.2 and actual Figure 2 place this final
    growth observation at day 14. It is a culture concentration, not biomass yield,
    accumulated dry mass or a productivity rate.
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - source-7
- assessment_id: claim-8
  area: evidence
  topic: Day-14 five-bag aggregate concentration
  outcome: supported
  summary: Table 2 reports final biomass concentration 1.22 ± 0.049 g L−1 for the
    aggregate 400 L culture, with SD and n = 5. Section 2.2 and actual Figure 2 place
    the final observation at day 14. Section 3.4.1 says growth at this stage was determined
    in the five constituent bags, which are not five independent repetitions of a
    full 400 L system.
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - source-8
- assessment_id: claim-9
  area: evidence
  topic: Replication and uncertainty hierarchy
  outcome: supported
  summary: Figure 2 and Table 2 specify SD with n = 3 for 16 and 80 L and n = 5 for
    400 L. Section 3.4.1 calls the first two growth determinations triplicate and
    the last determinations measurements in five bags; independence and the sample
    hierarchy of the first two are not established. Section 3.5 instead generically
    describes all experimental data as triplicate, which does not override the endpoint-specific
    n = 5. The separate three bags selected for biochemical composition are not the
    biomass-growth denominator.
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - source-9
- assessment_id: claim-10
  area: evidence
  topic: Two source-described higher biomass comparisons
  outcome: supported
  summary: Section 2.2 explicitly states that the final biomass per litre in both
    the 80 and 400 L cultures is higher than in the 16 L culture. Table 2 and Figure
    2 supply the corresponding day-14 concentrations from the same reported strain
    and cultivation sequence. The source proposes transfer of acclimated inoculum
    as a possible explanation; geometry, physical exposure and replication also differ.
    This supports two descriptive observed-transfer comparisons, without an isolated
    volume effect, new ratio or pair-specific significance claim.
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - source-10
- assessment_id: claim-11
  area: evidence
  topic: Separate 80-versus-400 L nonsignificance context
  outcome: supported
  summary: Section 2.2 separately reports no significant day-14 biomass difference
    between the 80 and 400 L cultures and interprets this as maintained production.
    Section 3.5 describes ANOVA and Tukey comparison at p < 0.05. No exact pair-specific
    p value, equivalence margin or independently reconstructed test is supplied here.
    The nonsignificance statement is retained as author-reported context and does
    not create a third statistical-equivalence comparison.
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - source-11
- assessment_id: coverage
  area: provenance
  topic: Independent full retained-source coverage and article rights
  outcome: supported
  summary: The primary source and actual Figure 2/Table 2/Figure 6 were independently
    inspected before CREATE. Complete target equality and original rehash bind that
    coverage to current science. The article licence, external-method limits and last-observed
    pending library status remain explicit.
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - source-coverage
  - rights-and-reuse
  - private-assessment
- assessment_id: native
  area: provenance
  topic: Authentic first native creation, independence and attributed gates
  outcome: supported
  summary: Root science/native authorship is separate from my scientific review. Whole-input
    equality, actual CREATE, seven quantities, reference/name rules and required gates
    are verified with truthful attempt attribution. No synthetic prior canonical findings
    or self-independent authorship is claimed.
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utex-lb275-biomass-scale-transfer
  evidence_ids:
  - native-continuity
  - attempt-provenance
  - native-validation
  - root-gates
findings: []
actions: []
limitations:
- The 20 L carboy designation is nominal capacity, 16 L is reported culturing medium,
  80 L is working volume and 400 L is aggregate actual culture after expansion. No
  distinct inoculum amount, nominal bag capacity or end-of-run broth is inferred.
- The 400 L stage uses five established bag units. Its concentration mean is not a
  mass balance or evidence for a single larger vessel; reported aggregate volume is
  retained without calculation.
- Triplicate 16 and 80 L determinations do not establish independent cultivation replicates.
  The 400 L n = 5 corresponds to constituent bags; the generic all-triplicate statement
  and separate three-bag biochemical sampling remain distinct.
- OD750nm was calibrated to dry weight, but the calibration equation, uncertainty
  and sample hierarchy are not supplied for these selected endpoints. The cited external
  assay method was not independently read.
- The source uses constant-kLa strategy language despite reporting different cell-free
  coefficients for carboy and bag systems. Neither identical cultivation mass transfer
  nor an isolated volume effect is established.
- Sequential inoculum adaptation, geometry, airflow and realized light or mixing exposure
  can vary with stage. The authors’ acclimation explanation remains an interpretation.
- No exact pair-specific p value is provided for the two higher endpoint comparisons.
  The separate 80-versus-400 L nonsignificance statement does not establish equivalence
  or create a third comparison.
- Calculated growth rates, productivity and doubling time, biochemical composition,
  pigment recovery and food-grade assertions are outside this retained biomass cohort.
  No safety or product-quality certification is made.
- No external collection crosswalk, complete source-data reanalysis or cited-method
  audit was performed. Article Figure 1 has a separately stated BioRender template
  context and is not used as evidence for the retained observations.
- Full scope means all retained native claims, not every biochemical endpoint or graphical
  object in the source. Actual primary/graphic coverage is reused from my documented
  earlier independent private assessment, with fresh original hashing and exact native
  equality; no new full source read or exact uninstrumented opening time is claimed.
- The calibrated empirical concentration tier remains OBSERVED. Separately source-calculated
  productivity and growth-rate columns are excluded; no equation or calibration uncertainty
  is reconstructed.
- The earlier private pass has no findings and is prospective provenance only, not
  a canonical predecessor. This is the first canonical scientific assessment of these
  native bytes.
- Full/vendored gates were executed by root and independently inspected here. This
  reviewer executed native validation; deterministic checks are not scientific review
  of all 61 records.
- No scientific record, history, original source, earlier review, Git or library state
  was changed. Pending/publication-failed in the retained library receipt is last-observed
  status, not a fresh completed-transfer assertion. New working-tree review artifacts
  are not claimed already committed, published or remotely audited.
notes:
- The only change from the independently reviewed private input is the authentic CREATE
  event.
- The source-reported 400 L aggregate is not a computed sum or a single-vessel capacity;
  n=5 refers to constituent bags.
- Day-14 highest-content language is applied to the 16 L result only; two descriptive
  higher comparisons do not create an 80-versus-400 equivalence claim.
- Current actual target history supersedes the earlier unsaved private fixture for
  semantic validation.
tags:
- independent
- canonical
- utex-lb275
- observed-scale-transfer
- biomass
```
