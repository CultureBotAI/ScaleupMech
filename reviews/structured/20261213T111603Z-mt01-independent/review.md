# Independent scientific review of Chlorella vulgaris MT01 heterotrophic scale transfer

- Review: 20261213T111603Z-mt01-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T11:13:58.296858Z
- Finished UTC: 2026-12-13T11:16:03.997471Z
- Reviewer: Codex discover_yeast_fungal review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

No confirmed curation defect in the named canonical record. All twelve quantities preserve their source roles and literals: reached 5-L culture versus unclassified 200-L label, separate unequal-time maximum/final biomass concentrations, and eight source-calculated Table 3 rate summaries. The mean-productivity comparison is explicitly attributed; graphical uncertainty, alternative dry-weight assay routes and contradictory statistical-footnote wording remain visible. Reviewer native validation and root full/vendored checks passed on the held 24-record working tree.

## Scope And Provenance

Entire named canonical record and sole CREATE sidecar; all twelve quantities, two observed conditions, one structured comparison, distinct repeated evidence claims, source calculations, graphical uncertainty, explicit conflicts and exclusions. Source coverage uses independently inspected primary materials from this same session.

Selection: Exact requested maintained target at held Git base bb6ccf24ec7d31d406139261f260520f5ff016e1, SHA256 b824bb679295caac304f716774c3031d2ff832e48ea138bbbc5b22ec059bfcc1; no sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base bb6ccf24ec7d31d406139261f260520f5ff016e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer | data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml | maintained | Chlorella vulgaris MT01 heterotrophic biomass scale transfer in 5-L and 200-L fermenters |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary-source support of retained claims | passed | True | ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer | The full canonical scientific content equals the independently source-reviewed prospective input, including all 12 quantities, source conflicts, assays, figures, limits and exclusions. |
| Exact scientific-content and CREATE comparison | passed | True | ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer | Requested target and source input hashes match; only the native CREATE event was added; sidecar and inline history are consistent. |
| Reviewer current-corpus native validation | passed | True | ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer | Actual reviewer exit 0;24 records validated. |
| Root full integration gate | passed | True | ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer | Actual root exit 0; lint,24 records,231 passed,3 skipped,7 subtests in 22.07s. |
| Root governed-artifact gate | passed | True | ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer | Actual root exit 0;22 governed artifacts match the pin. |

## Scientific And Domain Assessments

### Producer identity and excluded siblings

identity: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

The yellow mutant is explicitly Chlorella vulgaris MT01. Its unnamed WT parent comes from the Allmicroalgae collection; MT02 is a distinct white descendant. No AGF002 label or accession, exact genotype, or mechanism is established for MT01. The record correctly confines its culture results to MT01 and excludes WT, MT02 and unrelated published mutants.

### Scale volumes and seed boundary

quantity: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

The first sentence describes staged flask cultures used to reach a volume of 5 L in a bench-top fermenter and then inoculate a 200-L fermenter. ACTUAL_CULTURE_VOLUME for the reached 5 L preserves the explicit amount without declaring nominal, starting or final volume. REPORTED_VOLUME_UNSPECIFIED for the 200-L label is appropriately conservative. Upstream flask capacity and culture volumes are not added or treated as additional selected outcome arms.

### Observed fed-batch controls and medium

scope: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

Both actual fermenters have reported 30°C, pH 6.5 via ammonia solution 24% m m−1, HM medium, glucose maintained at 1–20 g L−1, approximately 1 vvm, and agitation 100–1,200 rpm to avoid oxygen limitation. These are shared Methods policies, not verified per-vessel trajectories or numeric DO setpoints. The HM citation and absent complete recipe are handled explicitly. Table 3 batch maxima wording does not override the fed-batch protocol.

### Two separate dry-weight outcomes

quantity: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

The prose assigns MT01 maximum 110.85 g L−1 approximately 60 h after inoculation at 5 L, and final 97.13 g L−1 after approximately 75 h at 200 L. Neighboring 100.94 and 99.39 belong to WT. The draft preserves maximum versus final, approximate unequal times and missing numerical prose uncertainty. Neither outcome participates in the structured mean-productivity comparison.

### Assay alternatives and observed status

representation: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

The source uses filtered dry biomass, washed with demineralized water and dried at 120°C to constant mass, and permits an in-house DW/OD calibration if that procedure cannot be performed. The record explicitly leaves point-level route and calibration coefficients unresolved. OBSERVED dry-weight concentration is supportable as an actual culture observation with this analytical-method caveat; it does not claim a direct gravimetric route for every point. No calibrated value is recomputed.

### Eight Table 3 calculations and exact literals

quantity: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

All eight selected literals and units match the source. Mean productivity is 41.03 ± 1.56 versus 30.07 ± 1.47 g L−1 d−1; maximum replicate-mean productivity 42.11 versus 31.73 in the same units. Mean specific growth rate is 2.98 ± 0.04 versus 2.46 ± 0.26 d−1; maximum replicate-mean growth rate 3.01 versus 2.64 d−1. The REPORTED_CALCULATION labels correctly follow the printed dry-weight-difference and logarithmic-ratio equations, without treating these as model predictions or deriving new rates.

### Replicate summaries and statistical conflict

evidence: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

Mean ± SD and three biological replicates are explicitly given. The maximum columns are the maximum mean metric among three replicates, not instantaneous maxima. No numeric uncertainty accompanies those maxima. The first footnote literally pairs same letters, significant differences and p &gt; 0.05; the draft preserves that conflict with the 0.05 ANOVA/Tukey method and the explicit p &lt; 0.05 mean-productivity statement. Superscripts are transcribed but no test is reconstructed.

### Actual figure uncertainty, timing and excluded scopes

evidence: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

Figure 5 uses filled yellow downward triangles for MT01 at 5 L and open yellow triangles for MT01 at 200 L, with visible capped uncertainty bars. Its caption defines mean ± SD from three biological replicates. The plotted times are not an exact twice-daily grid, and terminal MT01 positions do not exactly coincide with prose approximate 60/75 h. The draft appropriately preserves the protocol and approximate prose without digitizing replacements. Other actual figures concern mutagen dose, light/dark flask performance, colours and chlorophyll; they do not create additional retained scale endpoints.

### Bounded scale comparison

scope: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

The source explicitly says average productivity was higher at 5 L than 200 L for both strains, with p &lt; 0.05 and a shorter lag phase. Selecting only the two MT01 mean-productivity measurements for OBSERVED_TRANSFER / SOURCE_REPORTED_DIFFERENT is supported even with the separate footnote conflict retained. Broader WT-versus-MT01 and maximum/growth statements are not recast as extra between-scale tests or causal scale effects.

### Primary identity, licence and bounded source coverage

provenance: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

The article-specific CC BY 4.0 attribution and stable publication identity are supported. The retained culture/endpoints have independently inspected primary text, Table 3 and graphical evidence; unrelated experimental and raw-data reproduction claims are excluded.

### Exact canonical continuity, identifiers and history

consistency: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

The whole parsed record matches the source-reviewed private input except for the sole native CREATE event. Both comparison measurements have the exact common name Mean biomass productivity, the VOLUMETRIC_RATE endpoint, known IDs and coverage of both actual conditions. No canonical defect is identified.

### Fresh reviewer native validation and attributed integration gates

schema: supported. Targets: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer.

Reviewer native validation passed24 records. Root full and vendored gates completed with exit 0 and their logs were independently read. These deterministic gates do not broaden this single-record scientific verdict.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-1 | https://doi.org/10.3389/fbioe.2020.00469; Wild Type Inoculum and Growth; Development of Mutants, first and second paragraphs; Table 3 MT01 rows; Figures 3 and 5 | supports | The yellow mutant is explicitly Chlorella vulgaris MT01. Its unnamed WT parent comes from the Allmicroalgae collection; MT02 is a distinct white descendant. No AGF002 label or accession, exact genotype, or mechanism is established for MT01. The record correctly confines its culture results to MT01 and excludes WT, MT02 and unrelated published mutants. |
| primary-2 | https://doi.org/10.3389/fbioe.2020.00469; Growth Comparison of Wild Type vs. Mutant in 5-L and 200-L Fermenters, sole paragraph opening | supports | The first sentence describes staged flask cultures used to reach a volume of 5 L in a bench-top fermenter and then inoculate a 200-L fermenter. ACTUAL_CULTURE_VOLUME for the reached 5 L preserves the explicit amount without declaring nominal, starting or final volume. REPORTED_VOLUME_UNSPECIFIED for the 200-L label is appropriately conservative. Upstream flask capacity and culture volumes are not added or treated as additional selected outcome arms. |
| primary-3 | https://doi.org/10.3389/fbioe.2020.00469; Growth Comparison of Wild Type vs. Mutant in 5-L and 200-L Fermenters, sole paragraph; Experimental Trials in Erlenmeyer Flasks | supports | Both actual fermenters have reported 30°C, pH 6.5 via ammonia solution 24% m m−1, HM medium, glucose maintained at 1–20 g L−1, approximately 1 vvm, and agitation 100–1,200 rpm to avoid oxygen limitation. These are shared Methods policies, not verified per-vessel trajectories or numeric DO setpoints. The HM citation and absent complete recipe are handled explicitly. Table 3 batch maxima wording does not override the fed-batch protocol. |
| primary-4 | https://doi.org/10.3389/fbioe.2020.00469; Scale-Up Case Study: MT01 Growth Validation in 5-L and 200-L Fermenters, paragraph beginning In the 5-L fermenters | supports | The prose assigns MT01 maximum 110.85 g L−1 approximately 60 h after inoculation at 5 L, and final 97.13 g L−1 after approximately 75 h at 200 L. Neighboring 100.94 and 99.39 belong to WT. The draft preserves maximum versus final, approximate unequal times and missing numerical prose uncertainty. Neither outcome participates in the structured mean-productivity comparison. |
| primary-5 | https://doi.org/10.3389/fbioe.2020.00469; Sampling and Growth Assessment, first and second paragraphs | supports | The source uses filtered dry biomass, washed with demineralized water and dried at 120°C to constant mass, and permits an in-house DW/OD calibration if that procedure cannot be performed. The record explicitly leaves point-level route and calibration coefficients unresolved. OBSERVED dry-weight concentration is supportable as an actual culture observation with this analytical-method caveat; it does not claim a direct gravimetric route for every point. No calibrated value is recomputed. |
| primary-6 | https://doi.org/10.3389/fbioe.2020.00469; Table 3, MT01 5-L Ferm and MT01 200-L Ferm rows, four metric columns; Equations 1 and 2 | supports | All eight selected literals and units match the source. Mean productivity is 41.03 ± 1.56 versus 30.07 ± 1.47 g L−1 d−1; maximum replicate-mean productivity 42.11 versus 31.73 in the same units. Mean specific growth rate is 2.98 ± 0.04 versus 2.46 ± 0.26 d−1; maximum replicate-mean growth rate 3.01 versus 2.64 d−1. The REPORTED_CALCULATION labels correctly follow the printed dry-weight-difference and logarithmic-ratio equations, without treating these as model predictions or deriving new rates. |
| primary-7 | https://doi.org/10.3389/fbioe.2020.00469; Table 3 first footnote and starred footnote; Statistical Analysis; Scale-Up Case Study paragraph beginning Concurrently | supports | Mean ± SD and three biological replicates are explicitly given. The maximum columns are the maximum mean metric among three replicates, not instantaneous maxima. No numeric uncertainty accompanies those maxima. The first footnote literally pairs same letters, significant differences and p &gt; 0.05; the draft preserves that conflict with the 0.05 ANOVA/Tukey method and the explicit p &lt; 0.05 mean-productivity statement. Superscripts are transcribed but no test is reconstructed. |
| primary-8 | https://doi.org/10.3389/fbioe.2020.00469; Actual Figure 5 and caption; actual Figures 1–4 and captions | supports | Figure 5 uses filled yellow downward triangles for MT01 at 5 L and open yellow triangles for MT01 at 200 L, with visible capped uncertainty bars. Its caption defines mean ± SD from three biological replicates. The plotted times are not an exact twice-daily grid, and terminal MT01 positions do not exactly coincide with prose approximate 60/75 h. The draft appropriately preserves the protocol and approximate prose without digitizing replacements. Other actual figures concern mutagen dose, light/dark flask performance, colours and chlorophyll; they do not create additional retained scale endpoints. |
| primary-9 | https://doi.org/10.3389/fbioe.2020.00469; Scale-Up Case Study paragraph beginning Concurrently; Table 3 MT01 Mean productivity cells | supports | The source explicitly says average productivity was higher at 5 L than 200 L for both strains, with p &lt; 0.05 and a shorter lag phase. Selecting only the two MT01 mean-productivity measurements for OBSERVED_TRANSFER / SOURCE_REPORTED_DIFFERENT is supported even with the separate footnote conflict retained. Broader WT-versus-MT01 and maximum/growth statements are not recast as extra between-scale tests or causal scale effects. |
| rights-source-extent | https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2020.00469/full; Article metadata and permissions; independently inspected primary JATS, Table 3, equations and actual Figures 1–5 | supports | The primary identifies DOI 10.3389/fbioe.2020.00469, PMID 32509750 and PMC7248561 and explicitly credits Schüler et al. under CC BY 4.0. Independent same-session primary NLM JATS was 102930 bytes, SHA256 bfe520e9f7591dfc3f64673d9e4e388a39d6d9bbf844a2ec2317b41e706c598c; metadata 1289 bytes, SHA256 4e002fa3d20f4fd0ad4fe0a1eb8a51a78b74ed35c525ebadf4c106d839d9e450. Actual Figures 1–5 were directly viewed, including Figure 5 WEBP 24202 bytes, SHA256 c149127c9bddaf3003478b127367af273b68b68ab41be1d582b11b5fc6c1e924. All retained-claim Methods/Results, Table 3 cells and footnotes, equations and captions were read. Those source bytes stayed in memory; this canonical pass does not claim reacquisition or a shared-library snapshot. |
| canonical-continuity | data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml; Complete canonical file and sole CREATE sidecar history/records/chlorella-vulgaris-mt01-heterotrophic-scale-transfer/2026-12-13T111249Z-codex-discover-bacterial-a929bf.yaml | supports | Canonical SHA256 b824bb679295caac304f716774c3031d2ff832e48ea138bbbc5b22ec059bfcc1 matches the requested frozen bytes. Every scientific field equals independently reviewed prospective input SHA256 8c298369333ba67405595ac51a2843c78fd8a8f35cfeb1f118e6a7c6c96416b3. Native CREATE is the only content addition. The inline event and sidecar agree on target, timestamp, CREATE action and bacterial author attribution; all twelve quantity literals, roles, units, bases, condition IDs and comparison references remain unchanged. |
| private-review-context | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-mt01-draft-initial.json; Entire frozen private initial assessment, source fingerprints and twelve-quantity audit | context_only | The private report SHA256 42d623bf5227e20d42529bc349b2d6c4fafb85dfb39e3dd36935ab84f5ccfa10 found no confirmed defect in the exact prospective input. This first canonical review retains that independent source coverage and rechecks applied bytes and history. There is no private finding to resolve and no synthetic canonical predecessor occurrence. |
| native-validation | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-mt01-canonical-native.log | supports | Reviewer directly ran .venv/bin/scaleupmech validate after successful fresh inspect. Actual exit 0,24 records validated, including quantity semantics, condition/measurement references, identical comparison endpoint names and native history links. |
| full-suite | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-twenty-four-initial.log | supports | Root confirmed actual completed process exit 0. Reviewer independently read the complete log: lint passed,24 records validated,231 tests passed,3 skipped and 7 subtests passed in 22.07s. This is root execution on the held 24-record working tree, not a reviewer-run full suite. |
| vendored | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-vendored-twenty-four-initial.log | supports | Root confirmed actual completed process exit 0. Reviewer independently read the log confirming 22 governed artifacts match the pinned revision. |

## Limits And Additional Notes

- The 5-L reached culture volume does not establish nominal, starting or final broth roles; 200 L remains an unclassified fermenter label. Seed culture amounts are excluded and no volume sum is calculated.
- Biomass 110.85 g L−1 is a maximum near 60 h; 97.13 g L−1 is final near 75 h. They are unequal-time, differently summarized outcomes and do not participate in the structured mean-productivity comparison.
- The source permits a DW/OD fallback without specifying coefficients or the route for each value. OBSERVED concentration does not imply every endpoint was directly weighed. All eight rate summaries are source-reported calculations, not new curator calculations.
- Table 3 means and maxima are different summaries. Means retain SD from three biological replicates; maximum replicate means have no numerical uncertainty. Figure 5 bars and approximate plotted/prose timing differences are preserved without digitization.
- Table 3 same-letter significance wording with p &gt; 0.05 conflicts with the explicit p &lt; 0.05 mean-productivity comparison. The review verifies preservation and attribution rather than resolving or recalculating that test.
- Complete HM formulation, per-run feed/agitation trajectories, DO setpoints and raw observations are not established here. The record supports source-reported differences without proving scale-only causality or equivalence.
- Source hashes identify this reviewer’s earlier same-session in-memory reading, not newly acquired files or a shared-library publication. No new source/library operation occurred in the canonical pass.
- The scientific verdict applies to the held working-tree bytes. Future Git publication, hosted checks and merge decisions are outside this save. Deterministic validation is distinct from scientific source support.
- This is the first canonical scientific observation for this target. The earlier private clean assessment is context only, with no fabricated canonical finding lineage.
- Native TITER for the two explicitly named Biomass dry-weight concentration measurements remains scientifically intelligible and valid under the current schema. A more specific BIOMASS vocabulary choice is optional, not a confirmed defect.
- An initial inspect invocation contained an incorrect sidecar filename and exited1 before inspection. The successful fresh inspect used the exact filename read from the canonical inline CREATE event; that verified inspection alone supplies source hashes.
- Ignored-inclusive search covered reviews/structured for the exact target ID before asserting no earlier canonical review. Session repository root is /Users/marcin/agent-work/ScaleupMech/researcher-20261213; private state is .temp/oa-20261213. No auxiliary checkout, canonical record edit, Git mutation, licensed access or library transport was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T111603Z-mt01-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent scientific review of Chlorella vulgaris MT01 heterotrophic scale
  transfer
started_at: '2026-12-13T11:13:58.296858Z'
finished_at: '2026-12-13T11:16:03.997471Z'
reviewer:
  identity: Codex discover_yeast_fungal review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The bacterial agent authored the prospective record and root
    performed native CREATE. This reviewer authored neither input nor canonical record/history.
    It independently read the primary Methods/Results, table cells, equations, rights
    and actual Figures 1–5 and assessed the original frozen draft without findings;
    this first canonical assessment verifies exact applied equality and native history.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: 'No confirmed curation defect in the named canonical record. All twelve quantities
  preserve their source roles and literals: reached 5-L culture versus unclassified
  200-L label, separate unequal-time maximum/final biomass concentrations, and eight
  source-calculated Table 3 rate summaries. The mean-productivity comparison is explicitly
  attributed; graphical uncertainty, alternative dry-weight assay routes and contradictory
  statistical-footnote wording remain visible. Reviewer native validation and root
  full/vendored checks passed on the held 24-record working tree.'
source:
  git_revision: bb6ccf24ec7d31d406139261f260520f5ff016e1
  state: working_tree
  inputs:
  - path: data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml
    sha256: b824bb679295caac304f716774c3031d2ff832e48ea138bbbc5b22ec059bfcc1
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: history/records/chlorella-vulgaris-mt01-heterotrophic-scale-transfer/2026-12-13T111249Z-codex-discover-bacterial-a929bf.yaml
    sha256: 8ecc9fa3f5b567612d87e7cedc0a9bc4c199727e11471a37d4403cd511a92f89
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Entire named canonical record and sole CREATE sidecar; all twelve quantities,
    two observed conditions, one structured comparison, distinct repeated evidence
    claims, source calculations, graphical uncertainty, explicit conflicts and exclusions.
    Source coverage uses independently inspected primary materials from this same
    session.
  selection: Exact requested maintained target at held Git base bb6ccf24ec7d31d406139261f260520f5ff016e1,
    SHA256 b824bb679295caac304f716774c3031d2ff832e48ea138bbbc5b22ec059bfcc1; no sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  exclusions:
  - target: Other 23 scientific records and later revisions
    reason: Native validation covers the corpus; this source verdict covers only the
      named target.
  - target: Unselected mutation/flask/biochemical arms, causal genetics, raw-data
      reproduction, detailed media reconstruction and food/economic applications
    reason: The task is faithful representation of the selected observed cultivation
      evidence, not reproduction or extension of the study.
targets:
- target_id: ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  path: data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml
  label: Chlorella vulgaris MT01 heterotrophic biomass scale transfer in 5-L and 200-L
    fermenters
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-support
  name: Independent primary-source support of retained claims
  status: passed
  required: true
  summary: The full canonical scientific content equals the independently source-reviewed
    prospective input, including all 12 quantities, source conflicts, assays, figures,
    limits and exclusions.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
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
  - rights-source-extent
- check_id: application
  name: Exact scientific-content and CREATE comparison
  status: passed
  required: true
  summary: Requested target and source input hashes match; only the native CREATE
    event was added; sidecar and inline history are consistent.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - canonical-continuity
  - private-review-context
- check_id: native-validation
  name: Reviewer current-corpus native validation
  command: .venv/bin/scaleupmech validate
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Actual reviewer exit 0;24 records validated.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - native-validation
  scope_note: Reviewer native execution and root integration executions are separately
    attributed; no hosted result or other-record scientific verdict is asserted.
- check_id: full-suite
  name: Root full integration gate
  command: just check
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Actual root exit 0; lint,24 records,231 passed,3 skipped,7 subtests in
    22.07s.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - full-suite
  scope_note: Reviewer native execution and root integration executions are separately
    attributed; no hosted result or other-record scientific verdict is asserted.
- check_id: vendored
  name: Root governed-artifact gate
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Actual root exit 0;22 governed artifacts match the pin.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - vendored
  scope_note: Reviewer native execution and root integration executions are separately
    attributed; no hosted result or other-record scientific verdict is asserted.
evidence:
- evidence_id: primary-1
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00469
  locator: Wild Type Inoculum and Growth; Development of Mutants, first and second
    paragraphs; Table 3 MT01 rows; Figures 3 and 5
  accessed_at: '2026-12-13T10:55:50.191843Z'
  support: supports
  summary: The yellow mutant is explicitly Chlorella vulgaris MT01. Its unnamed WT
    parent comes from the Allmicroalgae collection; MT02 is a distinct white descendant.
    No AGF002 label or accession, exact genotype, or mechanism is established for
    MT01. The record correctly confines its culture results to MT01 and excludes WT,
    MT02 and unrelated published mutants.
- evidence_id: primary-2
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00469
  locator: Growth Comparison of Wild Type vs. Mutant in 5-L and 200-L Fermenters,
    sole paragraph opening
  accessed_at: '2026-12-13T10:55:50.191843Z'
  support: supports
  summary: The first sentence describes staged flask cultures used to reach a volume
    of 5 L in a bench-top fermenter and then inoculate a 200-L fermenter. ACTUAL_CULTURE_VOLUME
    for the reached 5 L preserves the explicit amount without declaring nominal, starting
    or final volume. REPORTED_VOLUME_UNSPECIFIED for the 200-L label is appropriately
    conservative. Upstream flask capacity and culture volumes are not added or treated
    as additional selected outcome arms.
- evidence_id: primary-3
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00469
  locator: Growth Comparison of Wild Type vs. Mutant in 5-L and 200-L Fermenters,
    sole paragraph; Experimental Trials in Erlenmeyer Flasks
  accessed_at: '2026-12-13T10:55:50.191843Z'
  support: supports
  summary: Both actual fermenters have reported 30°C, pH 6.5 via ammonia solution
    24% m m−1, HM medium, glucose maintained at 1–20 g L−1, approximately 1 vvm, and
    agitation 100–1,200 rpm to avoid oxygen limitation. These are shared Methods policies,
    not verified per-vessel trajectories or numeric DO setpoints. The HM citation
    and absent complete recipe are handled explicitly. Table 3 batch maxima wording
    does not override the fed-batch protocol.
- evidence_id: primary-4
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00469
  locator: 'Scale-Up Case Study: MT01 Growth Validation in 5-L and 200-L Fermenters,
    paragraph beginning In the 5-L fermenters'
  accessed_at: '2026-12-13T10:55:50.191843Z'
  support: supports
  summary: The prose assigns MT01 maximum 110.85 g L−1 approximately 60 h after inoculation
    at 5 L, and final 97.13 g L−1 after approximately 75 h at 200 L. Neighboring 100.94
    and 99.39 belong to WT. The draft preserves maximum versus final, approximate
    unequal times and missing numerical prose uncertainty. Neither outcome participates
    in the structured mean-productivity comparison.
- evidence_id: primary-5
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00469
  locator: Sampling and Growth Assessment, first and second paragraphs
  accessed_at: '2026-12-13T10:55:50.191843Z'
  support: supports
  summary: The source uses filtered dry biomass, washed with demineralized water and
    dried at 120°C to constant mass, and permits an in-house DW/OD calibration if
    that procedure cannot be performed. The record explicitly leaves point-level route
    and calibration coefficients unresolved. OBSERVED dry-weight concentration is
    supportable as an actual culture observation with this analytical-method caveat;
    it does not claim a direct gravimetric route for every point. No calibrated value
    is recomputed.
- evidence_id: primary-6
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00469
  locator: Table 3, MT01 5-L Ferm and MT01 200-L Ferm rows, four metric columns; Equations
    1 and 2
  accessed_at: '2026-12-13T10:55:50.191843Z'
  support: supports
  summary: All eight selected literals and units match the source. Mean productivity
    is 41.03 ± 1.56 versus 30.07 ± 1.47 g L−1 d−1; maximum replicate-mean productivity
    42.11 versus 31.73 in the same units. Mean specific growth rate is 2.98 ± 0.04
    versus 2.46 ± 0.26 d−1; maximum replicate-mean growth rate 3.01 versus 2.64 d−1.
    The REPORTED_CALCULATION labels correctly follow the printed dry-weight-difference
    and logarithmic-ratio equations, without treating these as model predictions or
    deriving new rates.
- evidence_id: primary-7
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00469
  locator: Table 3 first footnote and starred footnote; Statistical Analysis; Scale-Up
    Case Study paragraph beginning Concurrently
  accessed_at: '2026-12-13T10:55:50.191843Z'
  support: supports
  summary: Mean ± SD and three biological replicates are explicitly given. The maximum
    columns are the maximum mean metric among three replicates, not instantaneous
    maxima. No numeric uncertainty accompanies those maxima. The first footnote literally
    pairs same letters, significant differences and p > 0.05; the draft preserves
    that conflict with the 0.05 ANOVA/Tukey method and the explicit p < 0.05 mean-productivity
    statement. Superscripts are transcribed but no test is reconstructed.
- evidence_id: primary-8
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00469
  locator: Actual Figure 5 and caption; actual Figures 1–4 and captions
  accessed_at: '2026-12-13T10:55:50.191843Z'
  support: supports
  summary: Figure 5 uses filled yellow downward triangles for MT01 at 5 L and open
    yellow triangles for MT01 at 200 L, with visible capped uncertainty bars. Its
    caption defines mean ± SD from three biological replicates. The plotted times
    are not an exact twice-daily grid, and terminal MT01 positions do not exactly
    coincide with prose approximate 60/75 h. The draft appropriately preserves the
    protocol and approximate prose without digitizing replacements. Other actual figures
    concern mutagen dose, light/dark flask performance, colours and chlorophyll; they
    do not create additional retained scale endpoints.
- evidence_id: primary-9
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00469
  locator: Scale-Up Case Study paragraph beginning Concurrently; Table 3 MT01 Mean
    productivity cells
  accessed_at: '2026-12-13T10:55:50.191843Z'
  support: supports
  summary: The source explicitly says average productivity was higher at 5 L than
    200 L for both strains, with p < 0.05 and a shorter lag phase. Selecting only
    the two MT01 mean-productivity measurements for OBSERVED_TRANSFER / SOURCE_REPORTED_DIFFERENT
    is supported even with the separate footnote conflict retained. Broader WT-versus-MT01
    and maximum/growth statements are not recast as extra between-scale tests or causal
    scale effects.
- evidence_id: rights-source-extent
  kind: primary_source
  reference: https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2020.00469/full
  locator: Article metadata and permissions; independently inspected primary JATS,
    Table 3, equations and actual Figures 1–5
  accessed_at: '2026-12-13T10:55:50.191843Z'
  support: supports
  summary: The primary identifies DOI 10.3389/fbioe.2020.00469, PMID 32509750 and
    PMC7248561 and explicitly credits Schüler et al. under CC BY 4.0. Independent
    same-session primary NLM JATS was 102930 bytes, SHA256 bfe520e9f7591dfc3f64673d9e4e388a39d6d9bbf844a2ec2317b41e706c598c;
    metadata 1289 bytes, SHA256 4e002fa3d20f4fd0ad4fe0a1eb8a51a78b74ed35c525ebadf4c106d839d9e450.
    Actual Figures 1–5 were directly viewed, including Figure 5 WEBP 24202 bytes,
    SHA256 c149127c9bddaf3003478b127367af273b68b68ab41be1d582b11b5fc6c1e924. All retained-claim
    Methods/Results, Table 3 cells and footnotes, equations and captions were read.
    Those source bytes stayed in memory; this canonical pass does not claim reacquisition
    or a shared-library snapshot.
- evidence_id: canonical-continuity
  kind: record_content
  reference: data/scale_transfers/chlorella-vulgaris-mt01-heterotrophic-scale-transfer.yaml
  locator: Complete canonical file and sole CREATE sidecar history/records/chlorella-vulgaris-mt01-heterotrophic-scale-transfer/2026-12-13T111249Z-codex-discover-bacterial-a929bf.yaml
  accessed_at: '2026-12-13T11:16:03.997471Z'
  support: supports
  summary: Canonical SHA256 b824bb679295caac304f716774c3031d2ff832e48ea138bbbc5b22ec059bfcc1
    matches the requested frozen bytes. Every scientific field equals independently
    reviewed prospective input SHA256 8c298369333ba67405595ac51a2843c78fd8a8f35cfeb1f118e6a7c6c96416b3.
    Native CREATE is the only content addition. The inline event and sidecar agree
    on target, timestamp, CREATE action and bacterial author attribution; all twelve
    quantity literals, roles, units, bases, condition IDs and comparison references
    remain unchanged.
- evidence_id: private-review-context
  kind: prior_review
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-mt01-draft-initial.json
  locator: Entire frozen private initial assessment, source fingerprints and twelve-quantity
    audit
  accessed_at: '2026-12-13T11:16:03.997471Z'
  support: context_only
  summary: The private report SHA256 42d623bf5227e20d42529bc349b2d6c4fafb85dfb39e3dd36935ab84f5ccfa10
    found no confirmed defect in the exact prospective input. This first canonical
    review retains that independent source coverage and rechecks applied bytes and
    history. There is no private finding to resolve and no synthetic canonical predecessor
    occurrence.
- evidence_id: native-validation
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-mt01-canonical-native.log
  accessed_at: '2026-12-13T11:16:03.997471Z'
  support: supports
  summary: Reviewer directly ran .venv/bin/scaleupmech validate after successful fresh
    inspect. Actual exit 0,24 records validated, including quantity semantics, condition/measurement
    references, identical comparison endpoint names and native history links.
- evidence_id: full-suite
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-twenty-four-initial.log
  accessed_at: '2026-12-13T11:16:03.997471Z'
  support: supports
  summary: 'Root confirmed actual completed process exit 0. Reviewer independently
    read the complete log: lint passed,24 records validated,231 tests passed,3 skipped
    and 7 subtests passed in 22.07s. This is root execution on the held 24-record
    working tree, not a reviewer-run full suite.'
- evidence_id: vendored
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-vendored-twenty-four-initial.log
  accessed_at: '2026-12-13T11:16:03.997471Z'
  support: supports
  summary: Root confirmed actual completed process exit 0. Reviewer independently
    read the log confirming 22 governed artifacts match the pinned revision.
assessments:
- assessment_id: primary-1
  area: identity
  topic: Producer identity and excluded siblings
  outcome: supported
  summary: The yellow mutant is explicitly Chlorella vulgaris MT01. Its unnamed WT
    parent comes from the Allmicroalgae collection; MT02 is a distinct white descendant.
    No AGF002 label or accession, exact genotype, or mechanism is established for
    MT01. The record correctly confines its culture results to MT01 and excludes WT,
    MT02 and unrelated published mutants.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - primary-1
- assessment_id: primary-2
  area: quantity
  topic: Scale volumes and seed boundary
  outcome: supported
  summary: The first sentence describes staged flask cultures used to reach a volume
    of 5 L in a bench-top fermenter and then inoculate a 200-L fermenter. ACTUAL_CULTURE_VOLUME
    for the reached 5 L preserves the explicit amount without declaring nominal, starting
    or final volume. REPORTED_VOLUME_UNSPECIFIED for the 200-L label is appropriately
    conservative. Upstream flask capacity and culture volumes are not added or treated
    as additional selected outcome arms.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - primary-2
- assessment_id: primary-3
  area: scope
  topic: Observed fed-batch controls and medium
  outcome: supported
  summary: Both actual fermenters have reported 30°C, pH 6.5 via ammonia solution
    24% m m−1, HM medium, glucose maintained at 1–20 g L−1, approximately 1 vvm, and
    agitation 100–1,200 rpm to avoid oxygen limitation. These are shared Methods policies,
    not verified per-vessel trajectories or numeric DO setpoints. The HM citation
    and absent complete recipe are handled explicitly. Table 3 batch maxima wording
    does not override the fed-batch protocol.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - primary-3
- assessment_id: primary-4
  area: quantity
  topic: Two separate dry-weight outcomes
  outcome: supported
  summary: The prose assigns MT01 maximum 110.85 g L−1 approximately 60 h after inoculation
    at 5 L, and final 97.13 g L−1 after approximately 75 h at 200 L. Neighboring 100.94
    and 99.39 belong to WT. The draft preserves maximum versus final, approximate
    unequal times and missing numerical prose uncertainty. Neither outcome participates
    in the structured mean-productivity comparison.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - primary-4
- assessment_id: primary-5
  area: representation
  topic: Assay alternatives and observed status
  outcome: supported
  summary: The source uses filtered dry biomass, washed with demineralized water and
    dried at 120°C to constant mass, and permits an in-house DW/OD calibration if
    that procedure cannot be performed. The record explicitly leaves point-level route
    and calibration coefficients unresolved. OBSERVED dry-weight concentration is
    supportable as an actual culture observation with this analytical-method caveat;
    it does not claim a direct gravimetric route for every point. No calibrated value
    is recomputed.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - primary-5
- assessment_id: primary-6
  area: quantity
  topic: Eight Table 3 calculations and exact literals
  outcome: supported
  summary: All eight selected literals and units match the source. Mean productivity
    is 41.03 ± 1.56 versus 30.07 ± 1.47 g L−1 d−1; maximum replicate-mean productivity
    42.11 versus 31.73 in the same units. Mean specific growth rate is 2.98 ± 0.04
    versus 2.46 ± 0.26 d−1; maximum replicate-mean growth rate 3.01 versus 2.64 d−1.
    The REPORTED_CALCULATION labels correctly follow the printed dry-weight-difference
    and logarithmic-ratio equations, without treating these as model predictions or
    deriving new rates.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - primary-6
- assessment_id: primary-7
  area: evidence
  topic: Replicate summaries and statistical conflict
  outcome: supported
  summary: Mean ± SD and three biological replicates are explicitly given. The maximum
    columns are the maximum mean metric among three replicates, not instantaneous
    maxima. No numeric uncertainty accompanies those maxima. The first footnote literally
    pairs same letters, significant differences and p > 0.05; the draft preserves
    that conflict with the 0.05 ANOVA/Tukey method and the explicit p < 0.05 mean-productivity
    statement. Superscripts are transcribed but no test is reconstructed.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - primary-7
- assessment_id: primary-8
  area: evidence
  topic: Actual figure uncertainty, timing and excluded scopes
  outcome: supported
  summary: Figure 5 uses filled yellow downward triangles for MT01 at 5 L and open
    yellow triangles for MT01 at 200 L, with visible capped uncertainty bars. Its
    caption defines mean ± SD from three biological replicates. The plotted times
    are not an exact twice-daily grid, and terminal MT01 positions do not exactly
    coincide with prose approximate 60/75 h. The draft appropriately preserves the
    protocol and approximate prose without digitizing replacements. Other actual figures
    concern mutagen dose, light/dark flask performance, colours and chlorophyll; they
    do not create additional retained scale endpoints.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - primary-8
- assessment_id: primary-9
  area: scope
  topic: Bounded scale comparison
  outcome: supported
  summary: The source explicitly says average productivity was higher at 5 L than
    200 L for both strains, with p < 0.05 and a shorter lag phase. Selecting only
    the two MT01 mean-productivity measurements for OBSERVED_TRANSFER / SOURCE_REPORTED_DIFFERENT
    is supported even with the separate footnote conflict retained. Broader WT-versus-MT01
    and maximum/growth statements are not recast as extra between-scale tests or causal
    scale effects.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - primary-9
- assessment_id: rights
  area: provenance
  topic: Primary identity, licence and bounded source coverage
  outcome: supported
  summary: The article-specific CC BY 4.0 attribution and stable publication identity
    are supported. The retained culture/endpoints have independently inspected primary
    text, Table 3 and graphical evidence; unrelated experimental and raw-data reproduction
    claims are excluded.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - rights-source-extent
- assessment_id: canonical
  area: consistency
  topic: Exact canonical continuity, identifiers and history
  outcome: supported
  summary: The whole parsed record matches the source-reviewed private input except
    for the sole native CREATE event. Both comparison measurements have the exact
    common name Mean biomass productivity, the VOLUMETRIC_RATE endpoint, known IDs
    and coverage of both actual conditions. No canonical defect is identified.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - canonical-continuity
  - private-review-context
  - native-validation
- assessment_id: gates
  area: schema
  topic: Fresh reviewer native validation and attributed integration gates
  outcome: supported
  summary: Reviewer native validation passed24 records. Root full and vendored gates
    completed with exit 0 and their logs were independently read. These deterministic
    gates do not broaden this single-record scientific verdict.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-mt01-heterotrophic-scale-transfer
  evidence_ids:
  - native-validation
  - full-suite
  - vendored
findings: []
actions: []
limitations:
- The 5-L reached culture volume does not establish nominal, starting or final broth
  roles; 200 L remains an unclassified fermenter label. Seed culture amounts are excluded
  and no volume sum is calculated.
- Biomass 110.85 g L−1 is a maximum near 60 h; 97.13 g L−1 is final near 75 h. They
  are unequal-time, differently summarized outcomes and do not participate in the
  structured mean-productivity comparison.
- The source permits a DW/OD fallback without specifying coefficients or the route
  for each value. OBSERVED concentration does not imply every endpoint was directly
  weighed. All eight rate summaries are source-reported calculations, not new curator
  calculations.
- Table 3 means and maxima are different summaries. Means retain SD from three biological
  replicates; maximum replicate means have no numerical uncertainty. Figure 5 bars
  and approximate plotted/prose timing differences are preserved without digitization.
- Table 3 same-letter significance wording with p > 0.05 conflicts with the explicit
  p < 0.05 mean-productivity comparison. The review verifies preservation and attribution
  rather than resolving or recalculating that test.
- Complete HM formulation, per-run feed/agitation trajectories, DO setpoints and raw
  observations are not established here. The record supports source-reported differences
  without proving scale-only causality or equivalence.
- Source hashes identify this reviewer’s earlier same-session in-memory reading, not
  newly acquired files or a shared-library publication. No new source/library operation
  occurred in the canonical pass.
- The scientific verdict applies to the held working-tree bytes. Future Git publication,
  hosted checks and merge decisions are outside this save. Deterministic validation
  is distinct from scientific source support.
notes:
- This is the first canonical scientific observation for this target. The earlier
  private clean assessment is context only, with no fabricated canonical finding lineage.
- Native TITER for the two explicitly named Biomass dry-weight concentration measurements
  remains scientifically intelligible and valid under the current schema. A more specific
  BIOMASS vocabulary choice is optional, not a confirmed defect.
- An initial inspect invocation contained an incorrect sidecar filename and exited1
  before inspection. The successful fresh inspect used the exact filename read from
  the canonical inline CREATE event; that verified inspection alone supplies source
  hashes.
- Ignored-inclusive search covered reviews/structured for the exact target ID before
  asserting no earlier canonical review. Session repository root is /Users/marcin/agent-work/ScaleupMech/researcher-20261213;
  private state is .temp/oa-20261213. No auxiliary checkout, canonical record edit,
  Git mutation, licensed access or library transport was performed.
links:
- https://doi.org/10.3389/fbioe.2020.00469
- https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2020.00469/full
tags:
- independent
- scientific-review
- first-canonical-review
- observed-scale-transfer
- graphics-inspected
```
