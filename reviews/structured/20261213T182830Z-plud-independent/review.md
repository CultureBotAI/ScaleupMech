# Independent canonical source review: Schizochytrium sp. PLU-D: shake-flask and fed-batch DHA scale context

- Review: 20261213T182830Z-plud-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T18:28:19.022907Z
- Finished UTC: 2026-12-13T18:28:30.742352Z
- Reviewer: Codex review_yanglinensis review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two actual PLU-D conditions retain five distinct volume observations and the source-reported 11.7/36.2 g/L DHA calculations. The 4 d/84 h clocks, separate 93 h harvest/94 h feed statements, assay-normalization and replication gaps remain explicit. SCALE_CONTEXT with no titer comparison is supported. No new canonical finding.

## Scope And Provenance

Complete retained science of one exact canonical record: two observed conditions, 7 quantities, two measurements, 0 comparison objects, ten distinct evidence objects and 36 placements, all limitations/gaps and sole CREATE.

Selection: Exact canonical SHA256 5b445b825eadbd2011ab388769663524cc40cf9b86b7aabfe69b2c48761bbeab at held Git base d40090aa4a495828dbee829b343ef288013d85be; independently reviewed private science with fresh native equality and source hash verification.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d40090aa4a495828dbee829b343ef288013d85be.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context | data/scale_transfers/schizochytrium-sp-plu-d-dha-scale-context.yaml | maintained | Schizochytrium sp. PLU-D: shake-flask and fed-batch DHA scale context |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent complete retained-source assessment with explicit reused scope | passed | True | ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context | The two actual PLU-D conditions retain five distinct volume observations and the source-reported 11.7/36.2 g/L DHA calculations. The 4 d/84 h clocks, separate 93 h harvest/94 h feed statements, assay-normalization and replication gaps remain explicit. SCALE_CONTEXT with no titer comparison is supported. |
| Fresh full native equality, CREATE and inspection capture | passed | True | ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context | All 7 complete quantities and all scientific fields equal the independently reviewed final private input; 42 exact inputs captured. |
| Reviewer native corpus validation | passed | True | ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context | Reviewer executed the native validator successfully on 76 records. |
| Root full integration gate | passed | True | ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context | Root terminal exit 0; 76 records, 231 passed, 3 skipped, 7 subtests in 24.49 s. |
| Root governed-artifact gate | passed | True | ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context | Root terminal exit 0; reviewer inspected the log confirming 22 governed artifacts. |

## Scientific And Domain Assessments

### Retained claim 1

identity: supported. Targets: ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context.

The authors identify the isolate as Schizochytrium sp. PLU-D from decaying mangrove material at Pulau Ubin, Singapore. Section 3.1 assigns OP763747.1 as its 18S rRNA sequence accession. The reported genus-level identity and isolate label are preserved; the sequence accession is not treated as a collection strain identifier or independently verified taxonomic mapping.

### Retained claim 2

evidence: supported. Targets: ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context.

Section 2.8 explicitly uses a 250 mL baffled flask with 50 mL of medium for glucose and yeast-extract optimization. The selected 22.5YE-90G arm follows the same flask culture conditions: 28 °C, 150 rpm, pH 6.0 and 4 d. Flask capacity and initial medium amount are distinct; no inoculum or final culture volume is supplied for this selected arm.

### Retained claim 3

evidence: supported. Targets: ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context.

Sections 2.9 and 3.5 identify a 2 L Biostat B bioreactor/fermenter. The method separately transfers 70 mL of preculture into 700 mL of fermentation medium. The 2 L designation is retained without claiming that it is the liquid working volume. Neither the two reported liquids nor earlier seed-culture volumes are added to create an unreported actual fill.

### Retained claim 4

evidence: supported. Targets: ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context.

The selected flask arm contains 22.5 g/L yeast extract, 90 g/L glucose and 20 g/L sea salts at pH 6.0. The reactor starts with 50 g/L yeast extract and 200 g/L glucose plus separately listed salts, trace elements and vitamins; its feed contains 100 g/L yeast extract and 400 g/L glucose. Reactor pH is controlled at 7.0, temperature at 28 °C and agitation at 700 rpm. Common source C-N ratio wording does not establish identical concentrations, nutrient histories or operating conditions.

### Retained claim 5

evidence: supported. Targets: ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context.

For the selected 22.5YE-90G flask arm, Section 3.4 reports 27.0 g/L extracted lipid and 43.5% DHA composition, then explicitly states the corresponding DHA titer as 11.7 g/L. The value is transcribed as a source-reported calculation based on lipid concentration and composition, without recomputing their product. Its 5.9-fold statement compares this flask medium with the separate GY flask medium, not with the reactor.

### Retained claim 6

evidence: supported. Targets: ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context.

Section 3.5 specifies fatty-acid composition analysis after 84 h and reports 38.7% DHA, corresponding to 36.2 g/L DHA in the 2 L fermenter. The paper’s own row in Table 1 lists 84 h and 36.2 g/L. This is the source-reported concentration calculation based on extracted lipid composition, not a new calculation or a model prediction. The separate harvest at 93 h and method statement about feed after 94 h are not its sampling clock.

### Retained claim 7

evidence: supported. Targets: ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context.

The method pellets cells from culture, enzymatically hydrolyses the pellet, repeatedly extracts lipids with hexane and weighs the extracted lipids. Extracted lipid is derivatized to fatty-acid methyl esters for GC-MS/FID analysis using FAME standards. The reported DHA concentrations are linked by the authors to the extracted lipid concentration and DHA composition. Complete recovery, response-factor and composition-to-culture normalization calculations are not independently reconstructed; the reported correspondences are retained without recalculation.

### Retained claim 8

evidence: supported. Targets: ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context.

Figure 4 plots flask biomass and lipid concentrations after 4 d; its visible error bars are not selected DHA-titer uncertainty. Figure 5 plots reactor biomass and lipid time series, not a DHA time series. The selected DHA statements provide no numerical dispersion or explicit biological replicate count. Supplementary Table S2 compares flask fatty-acid compositions; Table S3 compares reactor composition with two commercial algae oils, which are not additional cultivated PLU-D replicates.

### Retained claim 9

evidence: supported. Targets: ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context.

The source explicitly presents fed-batch fermentation as scale-up and describes its fatty-acid profile as similar to the selected shake-flask profile. It does not supply an explicit matched cross-scale test or comparison of the two selected DHA concentration endpoints. Distinct medium concentrations, feeding, pH, agitation and 4 d versus 84 h clocks remain visible. This record therefore retains two actual cultivation contexts with no DHA titer comparison object.

### Retained claim 10

evidence: supported. Targets: ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context.

The method states that 500 mL of feed solution was fed after 94 h, whereas Results describes harvest after 93 h and selects DHA analysis at 84 h. These statements are retained as separate source contexts, without reconciling the chronology, assigning a feed total at 84 h, or calculating final broth volume.

### Full retained source coverage with honest reuse

evidence: supported. Targets: ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context.

The two actual PLU-D conditions retain five distinct volume observations and the source-reported 11.7/36.2 g/L DHA calculations. The 4 d/84 h clocks, separate 93 h harvest/94 h feed statements, assay-normalization and replication gaps remain explicit. SCALE_CONTEXT with no titer comparison is supported.

This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view.

### Immutable pre-CREATE assessment and correction boundaries

provenance: supported. Targets: ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context.

The preserved private PLU-D initial review passed with limitations and no findings before CREATE. It is context for this first canonical source assessment, not a canonical finding predecessor. No previous_occurrences relationship or issue closure is created.

### Authentic CREATE and unchanged source-scientific payload

provenance: supported. Targets: ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context.

Root authored the scientific input and operated the native CREATE writer. This reviewer authored neither the input nor its history; the retained-source assessment is my own earlier independent private review. Root source assessments and execution receipts are separately attributed context. My report artifacts require a separate independent artifact audit. The CREATE sidecar, inline event and actual --apply execution agree; no stale dry-run-only prose is present.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | https://doi.org/10.3390/biomass4030042; Sections 2.1 and 3.1, pp. 752–753 and 755 | supports | The authors identify the isolate as Schizochytrium sp. PLU-D from decaying mangrove material at Pulau Ubin, Singapore. Section 3.1 assigns OP763747.1 as its 18S rRNA sequence accession. The reported genus-level identity and isolate label are preserved; the sequence accession is not treated as a collection strain identifier or independently verified taxonomic mapping. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-2 | https://doi.org/10.3390/biomass4030042; Section 2.8, p. 754; Section 3.4 and actual Figure 4 caption, p. 759 | supports | Section 2.8 explicitly uses a 250 mL baffled flask with 50 mL of medium for glucose and yeast-extract optimization. The selected 22.5YE-90G arm follows the same flask culture conditions: 28 °C, 150 rpm, pH 6.0 and 4 d. Flask capacity and initial medium amount are distinct; no inoculum or final culture volume is supplied for this selected arm. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-3 | https://doi.org/10.3390/biomass4030042; Section 2.9, pp. 754–755; Section 3.5, p. 759; actual Figure 5 caption, p. 760 | supports | Sections 2.9 and 3.5 identify a 2 L Biostat B bioreactor/fermenter. The method separately transfers 70 mL of preculture into 700 mL of fermentation medium. The 2 L designation is retained without claiming that it is the liquid working volume. Neither the two reported liquids nor earlier seed-culture volumes are added to create an unreported actual fill. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-4 | https://doi.org/10.3390/biomass4030042; Sections 2.8–2.9, pp. 754–755; Sections 3.4–3.5, pp. 759–760 | supports | The selected flask arm contains 22.5 g/L yeast extract, 90 g/L glucose and 20 g/L sea salts at pH 6.0. The reactor starts with 50 g/L yeast extract and 200 g/L glucose plus separately listed salts, trace elements and vitamins; its feed contains 100 g/L yeast extract and 400 g/L glucose. Reactor pH is controlled at 7.0, temperature at 28 °C and agitation at 700 rpm. Common source C-N ratio wording does not establish identical concentrations, nutrient histories or operating conditions. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-5 | https://doi.org/10.3390/biomass4030042; Section 3.4 below Figure 4, p. 759; supplementary Table S2, supplement p. 8 | supports | For the selected 22.5YE-90G flask arm, Section 3.4 reports 27.0 g/L extracted lipid and 43.5% DHA composition, then explicitly states the corresponding DHA titer as 11.7 g/L. The value is transcribed as a source-reported calculation based on lipid concentration and composition, without recomputing their product. Its 5.9-fold statement compares this flask medium with the separate GY flask medium, not with the reactor. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-6 | https://doi.org/10.3390/biomass4030042; Section 3.5 after actual Figure 5, p. 760; actual Table 1, Schizochytrium sp. PLU-D / This study row, p. 761; supplementary Table S3, supplement p. 9 | supports | Section 3.5 specifies fatty-acid composition analysis after 84 h and reports 38.7% DHA, corresponding to 36.2 g/L DHA in the 2 L fermenter. The paper’s own row in Table 1 lists 84 h and 36.2 g/L. This is the source-reported concentration calculation based on extracted lipid composition, not a new calculation or a model prediction. The separate harvest at 93 h and method statement about feed after 94 h are not its sampling clock. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-7 | https://doi.org/10.3390/biomass4030042; Sections 2.6–2.7, p. 754; corresponding-titer statements in Sections 3.4–3.5, pp. 759–760 | supports | The method pellets cells from culture, enzymatically hydrolyses the pellet, repeatedly extracts lipids with hexane and weighs the extracted lipids. Extracted lipid is derivatized to fatty-acid methyl esters for GC-MS/FID analysis using FAME standards. The reported DHA concentrations are linked by the authors to the extracted lipid concentration and DHA composition. Complete recovery, response-factor and composition-to-culture normalization calculations are not independently reconstructed; the reported correspondences are retained without recalculation. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-8 | https://doi.org/10.3390/biomass4030042; Actual Figures 4–5 and captions, pp. 759–760; actual supplementary Tables S2–S3, supplement pp. 8–9 | supports | Figure 4 plots flask biomass and lipid concentrations after 4 d; its visible error bars are not selected DHA-titer uncertainty. Figure 5 plots reactor biomass and lipid time series, not a DHA time series. The selected DHA statements provide no numerical dispersion or explicit biological replicate count. Supplementary Table S2 compares flask fatty-acid compositions; Table S3 compares reactor composition with two commercial algae oils, which are not additional cultivated PLU-D replicates. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-9 | https://doi.org/10.3390/biomass4030042; Section 3.5, pp. 759–760; Methods Sections 2.8–2.9, pp. 754–755 | supports | The source explicitly presents fed-batch fermentation as scale-up and describes its fatty-acid profile as similar to the selected shake-flask profile. It does not supply an explicit matched cross-scale test or comparison of the two selected DHA concentration endpoints. Distinct medium concentrations, feeding, pH, agitation and 4 d versus 84 h clocks remain visible. This record therefore retains two actual cultivation contexts with no DHA titer comparison object. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-10 | https://doi.org/10.3390/biomass4030042; Section 2.9, p. 755; Section 3.5, p. 760 | supports | The method states that 500 mL of feed solution was fed after 94 h, whereas Results describes harvest after 93 h and selects DHA analysis at 84 h. These statements are retained as separate source contexts, without reconciling the chronology, assigning a feed total at 84 h, or calculating final broth volume. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| private-1 | .temp/oa-20261213/review-plud-draft-initial.json; Preserved private assessment, exact target, scope, limitations and findings | context_only | The preserved private PLU-D initial review passed with limitations and no findings before CREATE. It is context for this first canonical source assessment, not a canonical finding predecessor. No previous_occurrences relationship or issue closure is created. Original completion: 2026-12-13T17:48:31.265782Z |
| continuity | .temp/oa-20261213/plud-canonical-v2-continuity-proof.json; Exact native/private quantities, source/receipt rehash and CREATE identity | supports | Root authored the scientific input and operated the native CREATE writer. This reviewer authored neither the input nor its history; the retained-source assessment is my own earlier independent private review. Root source assessments and execution receipts are separately attributed context. My report artifacts require a separate independent artifact audit. The preserved private PLU-D initial review passed with limitations and no findings before CREATE. It is context for this first canonical source assessment, not a canonical finding predecessor. No previous_occurrences relationship or issue closure is created. |
| native | .temp/oa-20261213/plud-canonical-v2-native-check.json; Reviewer actual native validator receipt | supports | Actual reviewer exit 0, 76 native records validated. This deterministic scope is not a 76-paper assessment. |
| search | .temp/oa-20261213/plud-canonical-v2-prior-search.json; Exact target-ID search before first canonical save | supports | No earlier canonical occurrence found in the stated ignored-inclusive scope; private findings remain context. |
| gates | .temp/oa-20261213/seventy-six-gates-terminal-receipt.json; Root actual terminal receipts and inspected exact logs | supports | Root execution, reviewer inspects exact terminal receipts/logs; 76 records/102 histories/121 bundles at gate start, 231 passed, 3 skipped, 7 subtests, 24.49 s; 22 governed artifacts. |

## Limits And Additional Notes

- The source-reported isolate label and genus-level identity are preserved. OP763747.1 is an 18S sequence accession, not a verified strain-collection identifier or species mapping.
- The flask capacity and initial medium are distinct; reactor designation, initial medium and inoculum are separate. No working or final broth volume is manufactured by addition or feed reconstruction.
- Both DHA titers are transcribed source-reported correspondences to lipid concentration/composition. No new product, unit conversion, yield, ratio or predicted value is calculated. Analytical recovery and full normalization are unresolved.
- The flask endpoint is after 4 d; reactor DHA analysis is after 84 h. Reactor harvest at 93 h and method feed statement after 94 h remain distinct and their chronology is not reconciled.
- Medium concentrations, nutrient feeding, pH and agitation differ. Similar fatty-acid profiles and a shared source C-N ratio do not establish matched DHA titer comparability; no comparison object is added.
- The 5.9-fold statement is a flask-medium contrast. Figures 4/5 show biomass and lipid, not selected DHA uncertainty or DHA time series. No biological replicate count or numeric selected DHA dispersion is established.
- Supplementary Table S3 includes commercial oil composition references, not extra PLU-D cultivation arms. Other strains and literature rows in Table 1 are not curated as evidence for PLU-D.
- Primary methods, selected Results and actual Figures 4/5, Table 1 own row and supplementary Tables S2/S3 were read. Full external protocols, raw chromatograms, recovery calculations, complete phylogeny and external taxonomy are not independently verified.
- Own primary PDF title/rights, Methods and identity pp. 751–755; retained optimization/scale-up Results and conclusion pp. 758–762. An oversized pp. 755–758 output was truncated; retained p. 758 was reopened separately. Earlier screening/morphology/phylogeny graphics, unselected source literature and complete references were not independently assessed. Personally viewed actual Figures 4/5 and Table 1 on full-page existing original renders pp. 759–761, and complete selected supplementary Tables S2/S3 on pp. 8–9.
- The lossless draft-read checkpoint is 17:40:30Z; source inspection continued later in this same session. Individual read/view times were not separately instrumented. Proof/completion timestamps are actual execution times.
- The preserved private PLU-D initial review passed with limitations and no findings before CREATE. It is context for this first canonical source assessment, not a canonical finding predecessor. No previous_occurrences relationship or issue closure is created.
- This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view.
- Source access and registration attempts remain preserved in captured private reports/receipts. Existing durable registration and pending publication are not reported as completed sharing. No new library operation was performed for this review.
- Full coverage denotes all retained record claims, not every source experiment or referenced work. No new numeric calculations, graphic digitization or independent taxonomy mapping.
- This reviewer authored the prior/current review artifacts but neither the scientific input nor its correction. Root or another agent must separately audit these report artifacts; this report does not self-certify artifact independence.
- Root executed completed full/vendored gates; reviewer executed native validation and inspect. Later helper validate/save/check outcomes are not pre-attested here.
- No existing scientific record, history, review or source was edited. This report is not claimed committed, pushed or hosted-validated.
- The first PLU-D helper inspect failed on an absolute builder input path before saving any report. The original builder and failed inspect/native receipts are preserved; this version uses a repository-relative builder capture and separate v2 output names. This is invocation provenance, not a source finding.
- Fresh bounded original-text spotchecks of III3 p.9 and PLU-D printed p.760 are preserved in the captured preparation attestation; earlier full retained-source and graphical coverage is reused.
- The preserved private PLU-D initial review passed with limitations and no findings before CREATE. It is context for this first canonical source assessment, not a canonical finding predecessor. No previous_occurrences relationship or issue closure is created.
- Native input differs from the reviewed final private input only in authentic CREATE history.
- Source view times before private completion were not individually instrumented; this report retains that limitation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T182830Z-plud-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: 'Independent canonical source review: Schizochytrium sp. PLU-D: shake-flask
  and fed-batch DHA scale context'
started_at: '2026-12-13T18:28:19.022907Z'
finished_at: '2026-12-13T18:28:30.742352Z'
reviewer:
  identity: Codex review_yanglinensis review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: Root authored the scientific input and operated the native CREATE
    writer. This reviewer authored neither the input nor its history; the retained-source
    assessment is my own earlier independent private review. Root source assessments
    and execution receipts are separately attributed context. My report artifacts
    require a separate independent artifact audit.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The two actual PLU-D conditions retain five distinct volume observations
  and the source-reported 11.7/36.2 g/L DHA calculations. The 4 d/84 h clocks, separate
  93 h harvest/94 h feed statements, assay-normalization and replication gaps remain
  explicit. SCALE_CONTEXT with no titer comparison is supported. No new canonical
  finding.
source:
  git_revision: d40090aa4a495828dbee829b343ef288013d85be
  state: working_tree
  inputs:
  - path: .temp/oa-20261213/build_plud_private.py
    sha256: 08d9a5ac3e9e1f03e36c2f39cac1c09b8d2dec2e6aa89c89e6473a22cba37a7c
    role: context
  - path: .temp/oa-20261213/check-seventy-six.log
    sha256: 043cb080fc75f2720fb50fc6e213702a610d2dce58e170f026caf3f7f444f227
    role: context
  - path: .temp/oa-20261213/check-vendored-seventy-six.log
    sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
    role: context
  - path: .temp/oa-20261213/plud-author-handoff.json
    sha256: 7b5d72307c94ae1715905f13d45722910a590029c1486a1723d0db824c3809f8
    role: context
  - path: .temp/oa-20261213/plud-canonical-continuity-proof.json
    sha256: 7456c8fe02e42923e984f9baa4712d01f11ac3063e130b92a55b38f897267908
    role: context
  - path: .temp/oa-20261213/plud-canonical-inspect-result.json
    sha256: 1c80a4bb9bd3324950604c51559ad765b6a19bca089d7832bfd66b76fcb798f1
    role: context
  - path: .temp/oa-20261213/plud-canonical-native-check.json
    sha256: 0c2a31c51630ebcdf5e5519a9ec15691901f615703166fa7de96b0cc4ad63cde
    role: context
  - path: .temp/oa-20261213/plud-canonical-prior-search.json
    sha256: 3c9b158ffb94a97854c8d21c8321db5ec247626c1421b6a473bb26557dfaafab
    role: context
  - path: .temp/oa-20261213/plud-canonical-v2-continuity-proof.json
    sha256: 302693f99aee9699c35d4f556162a57b7d59f5fbc133b79b2ebbd858d9b09e36
    role: context
  - path: .temp/oa-20261213/plud-canonical-v2-native-check.json
    sha256: 1c2d117df6795699ddd89b640a1b0e8c04f2eade96c9ad916b46fd70649a8eac
    role: context
  - path: .temp/oa-20261213/plud-canonical-v2-prior-search.json
    sha256: 1a52e16c7ed965df9972f317585829d5c920a3a11719e11b191603ef68ff3051
    role: context
  - path: .temp/oa-20261213/plud-iii3-canonical-builder-preparation.json
    sha256: b49f85ac02af36eca83c7618697ff0a5ff6273f42fc1c34dbf7d469d85221bec
    role: context
  - path: .temp/oa-20261213/plud-iii3-canonical-builder-v2-preparation.json
    sha256: c7f732b21c49fb26d413b9e2b5b97c58cdf1fb540ec19bb55c82ae855f609680
    role: context
  - path: .temp/oa-20261213/plud-iii3-canonical-source-spotcheck.json
    sha256: 1b74cbb45aadea4d6b24e5c38b545fc3f1cf12ffd15dde007b787094d70534cb
    role: context
  - path: .temp/oa-20261213/plud-independent-lossless-input.json
    sha256: a49f68297e3ccc79745a04401a5187fe4b3e96ff5873d13339bd80f38d94a5c9
    role: context
  - path: .temp/oa-20261213/plud-library-catalog-v1.json
    sha256: da6d83131184125b630bbc24804000a3e813b87634ac1a7aba99e561ca346137
    role: context
  - path: .temp/oa-20261213/plud-library-pdf-get-v1.json
    sha256: 6aaf931e2bbea27b4a0aac47c2dfff02168deb76b6001081ae5d35b81ae9e822
    role: context
  - path: .temp/oa-20261213/plud-library-publication-readback.json
    sha256: 205ca0b8a173f0dfcdcd81f2018003e2aa6172bbb9655d8ee8717717d84fbf40
    role: context
  - path: .temp/oa-20261213/plud-library-supplement-get-v1.json
    sha256: 98ef8a2d746d19346d784e882feb00a3f78a2e1bfe148c365918fcbabdfce261
    role: context
  - path: .temp/oa-20261213/plud-native-apply-v2-receipt.json
    sha256: de8a2d4e79a7147d8525420cd8e1dc4d89de597892ee0c07504c8fca00091be6
    role: context
  - path: .temp/oa-20261213/plud-native-apply-v2.log
    sha256: 64ec9b6001684b9c9c2180f78a40bffe450b7c97b39a6fe0da6fbee162add864
    role: context
  - path: .temp/oa-20261213/plud-native-dryrun-v2-receipt.json
    sha256: 5319349eb16de9a80a1ecc1694a68f28f1314eab4e81ba86572a3f13be2b6d54
    role: context
  - path: .temp/oa-20261213/plud-native-dryrun-v2.log
    sha256: 5a283a1eac1846f76800777ae55fd53550e15ab5070a99a0081c1d68685156f1
    role: context
  - path: .temp/oa-20261213/plud-private-author-validation.json
    sha256: 6711611ac16c6857f8f0df6b941b3dd54d5e39407e1f3cfaf0a019c45c5632f6
    role: context
  - path: .temp/oa-20261213/plud-root-primary-checkpoint.json
    sha256: 09bc803a93fcc041a53d910bfed95d019bea6011304e5975c06d9e46842df667
    role: context
  - path: .temp/oa-20261213/plud-root-private-review-integration.json
    sha256: 619c08d5d9bfc5294a7bcb285abdebaa96aeb165d4c8a2ec29ba4548e8b09d61
    role: context
  - path: .temp/oa-20261213/plud-source-ledger.md
    sha256: c89455776d400f92ba3db687f681b033ec483a47bde39af496b3ff0447242ed3
    role: context
  - path: .temp/oa-20261213/plud_iii3_canonical_review.py
    sha256: 9804d325cfa4258db2bc54628f6a66c64d2885c65078685c12f731396322d868
    role: context
  - path: .temp/oa-20261213/plud_iii3_canonical_review_v2.py
    sha256: 0240511731ec6da001f4354312c4a4bb355c02523149d3de2c85823ef027a8e4
    role: context
  - path: .temp/oa-20261213/review-plud-draft-initial.json
    sha256: 95f25c575aaddd1d7ce27c5c0dd66c04e76f862bf540ff06a947c296de873b10
    role: context
  - path: .temp/oa-20261213/review-plud-draft-initial.md
    sha256: f3988d5aa87130913beb06e1d2ff07d26bd3740497bcbfdeee162ef1258ccc82
    role: context
  - path: .temp/oa-20261213/review-plud-independent-private-proof.json
    sha256: 9051e60ce2f5ef714cd15a74e97963690e2ce3306a7dbc2b15859b46acb9b493
    role: context
  - path: .temp/oa-20261213/schizochytrium-sp-plu-d-dha-scale-context.json
    sha256: 5339b48553831280bc644f68aa86e965d1413f6cc5ea9b88ddf393364f5d6705
    role: context
  - path: .temp/oa-20261213/seventy-six-gates-terminal-receipt.json
    sha256: c336bc02956c3e3c0f3973b792cc6e2c1e3c05545f2781103955f5f5e1e1965b
    role: context
  - path: .temp/oa-20261213/seventy-six-native-apply-v2-receipts.json
    sha256: c48e2f6d6cb49b784e65522c0aebfcc8922b25ab428e93a91191716b773b5c9b
    role: context
  - path: .temp/oa-20261213/seventy-six-native-dryrun-v2-receipts.json
    sha256: f9d9ce59999a4d367ee2123e0ec27de98d4ce54e29e864edfd9e7cc25c10d0a8
    role: context
  - path: .temp/oa-20261213/seventy-six-root-native-proof.json
    sha256: f47ac156f4f2dad8d58d081917171f2e4cedde347daded3379b5fde2703ac37d
    role: context
  - path: data/scale_transfers/schizochytrium-sp-plu-d-dha-scale-context.yaml
    sha256: 5b445b825eadbd2011ab388769663524cc40cf9b86b7aabfe69b2c48761bbeab
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: history/records/schizochytrium-sp-plu-d-dha-scale-context/2026-12-13T181641Z-codex-researcher-436849.yaml
    sha256: 8e4a13ed5f562f54712fd6d00b06a1279cd1a1c63838bfd832399f74f67960aa
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
targets:
- target_id: ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  path: data/scale_transfers/schizochytrium-sp-plu-d-dha-scale-context.yaml
  label: 'Schizochytrium sp. PLU-D: shake-flask and fed-batch DHA scale context'
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/schizochytrium-sp-plu-d-dha-scale-context.yaml
    role: Root authored the scientific input and operated the native CREATE writer.
      This reviewer authored neither the input nor its history; the retained-source
      assessment is my own earlier independent private review. Root source assessments
      and execution receipts are separately attributed context. My report artifacts
      require a separate independent artifact audit.
scope:
  description: 'Complete retained science of one exact canonical record: two observed
    conditions, 7 quantities, two measurements, 0 comparison objects, ten distinct
    evidence objects and 36 placements, all limitations/gaps and sole CREATE.'
  selection: Exact canonical SHA256 5b445b825eadbd2011ab388769663524cc40cf9b86b7aabfe69b2c48761bbeab
    at held Git base d40090aa4a495828dbee829b343ef288013d85be; independently reviewed
    private science with fresh native equality and source hash verification.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  exclusions:
  - target: Other 75 canonical scientific records and all other review artifacts
    reason: Covered only by deterministic native/full checks, not by this scientific
      assessment or an independent audit of my own review artifacts.
  - target: Unselected source experiments, external cited protocols, taxonomy and
      unavailable raw data
    reason: Own primary PDF title/rights, Methods and identity pp. 751–755; retained
      optimization/scale-up Results and conclusion pp. 758–762. An oversized pp. 755–758
      output was truncated; retained p. 758 was reopened separately. Earlier screening/morphology/phylogeny
      graphics, unselected source literature and complete references were not independently
      assessed. Personally viewed actual Figures 4/5 and Table 1 on full-page existing
      original renders pp. 759–761, and complete selected supplementary Tables S2/S3
      on pp. 8–9.
checks:
- check_id: science
  name: Independent complete retained-source assessment with explicit reused scope
  status: passed
  required: true
  summary: The two actual PLU-D conditions retain five distinct volume observations
    and the source-reported 11.7/36.2 g/L DHA calculations. The 4 d/84 h clocks, separate
    93 h harvest/94 h feed statements, assay-normalization and replication gaps remain
    explicit. SCALE_CONTEXT with no titer comparison is supported.
  scope_note: This evidence reuses my own earlier independent full retained-source
    assessment and, for III3-5C-1, its bounded four-string successor. Current source
    bytes and whole native equality were freshly checked. The access timestamp marks
    this canonical reuse/verification, not a second full-paper read or a claim of
    instrumented times for every earlier page view.
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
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
  - private-1
- check_id: continuity
  name: Fresh full native equality, CREATE and inspection capture
  status: passed
  required: true
  summary: All 7 complete quantities and all scientific fields equal the independently
    reviewed final private input; 42 exact inputs captured.
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  evidence_ids:
  - continuity
  - search
- check_id: native
  name: Reviewer native corpus validation
  command: uv run --locked scaleupmech validate
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Reviewer executed the native validator successfully on 76 records.
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  evidence_ids:
  - native
- check_id: full
  name: Root full integration gate
  command: just check
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Root terminal exit 0; 76 records, 231 passed, 3 skipped, 7 subtests in
    24.49 s.
  scope_note: Root executed; reviewer inspected receipts and exact logs. Gate began
    with 121 review bundles and does not attest this later bundle.
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  evidence_ids:
  - gates
- check_id: vendored
  name: Root governed-artifact gate
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Root terminal exit 0; reviewer inspected the log confirming 22 governed
    artifacts.
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  evidence_ids:
  - gates
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: https://doi.org/10.3390/biomass4030042
  locator: Sections 2.1 and 3.1, pp. 752–753 and 755
  accessed_at: '2026-12-13T18:28:30.742292Z'
  snapshot_sha256: 0899c8125573c556c03d22178ebce67774811f8825eed2b2d86cb50e335a4ef2
  support: supports
  summary: The authors identify the isolate as Schizochytrium sp. PLU-D from decaying
    mangrove material at Pulau Ubin, Singapore. Section 3.1 assigns OP763747.1 as
    its 18S rRNA sequence accession. The reported genus-level identity and isolate
    label are preserved; the sequence accession is not treated as a collection strain
    identifier or independently verified taxonomic mapping. This evidence reuses my
    own earlier independent full retained-source assessment and, for III3-5C-1, its
    bounded four-string successor. Current source bytes and whole native equality
    were freshly checked. The access timestamp marks this canonical reuse/verification,
    not a second full-paper read or a claim of instrumented times for every earlier
    page view.
- evidence_id: source-2
  kind: primary_source
  reference: https://doi.org/10.3390/biomass4030042
  locator: Section 2.8, p. 754; Section 3.4 and actual Figure 4 caption, p. 759
  accessed_at: '2026-12-13T18:28:30.742292Z'
  snapshot_sha256: 0899c8125573c556c03d22178ebce67774811f8825eed2b2d86cb50e335a4ef2
  support: supports
  summary: 'Section 2.8 explicitly uses a 250 mL baffled flask with 50 mL of medium
    for glucose and yeast-extract optimization. The selected 22.5YE-90G arm follows
    the same flask culture conditions: 28 °C, 150 rpm, pH 6.0 and 4 d. Flask capacity
    and initial medium amount are distinct; no inoculum or final culture volume is
    supplied for this selected arm. This evidence reuses my own earlier independent
    full retained-source assessment and, for III3-5C-1, its bounded four-string successor.
    Current source bytes and whole native equality were freshly checked. The access
    timestamp marks this canonical reuse/verification, not a second full-paper read
    or a claim of instrumented times for every earlier page view.'
- evidence_id: source-3
  kind: primary_source
  reference: https://doi.org/10.3390/biomass4030042
  locator: Section 2.9, pp. 754–755; Section 3.5, p. 759; actual Figure 5 caption,
    p. 760
  accessed_at: '2026-12-13T18:28:30.742292Z'
  snapshot_sha256: 0899c8125573c556c03d22178ebce67774811f8825eed2b2d86cb50e335a4ef2
  support: supports
  summary: Sections 2.9 and 3.5 identify a 2 L Biostat B bioreactor/fermenter. The
    method separately transfers 70 mL of preculture into 700 mL of fermentation medium.
    The 2 L designation is retained without claiming that it is the liquid working
    volume. Neither the two reported liquids nor earlier seed-culture volumes are
    added to create an unreported actual fill. This evidence reuses my own earlier
    independent full retained-source assessment and, for III3-5C-1, its bounded four-string
    successor. Current source bytes and whole native equality were freshly checked.
    The access timestamp marks this canonical reuse/verification, not a second full-paper
    read or a claim of instrumented times for every earlier page view.
- evidence_id: source-4
  kind: primary_source
  reference: https://doi.org/10.3390/biomass4030042
  locator: Sections 2.8–2.9, pp. 754–755; Sections 3.4–3.5, pp. 759–760
  accessed_at: '2026-12-13T18:28:30.742292Z'
  snapshot_sha256: 0899c8125573c556c03d22178ebce67774811f8825eed2b2d86cb50e335a4ef2
  support: supports
  summary: The selected flask arm contains 22.5 g/L yeast extract, 90 g/L glucose
    and 20 g/L sea salts at pH 6.0. The reactor starts with 50 g/L yeast extract and
    200 g/L glucose plus separately listed salts, trace elements and vitamins; its
    feed contains 100 g/L yeast extract and 400 g/L glucose. Reactor pH is controlled
    at 7.0, temperature at 28 °C and agitation at 700 rpm. Common source C-N ratio
    wording does not establish identical concentrations, nutrient histories or operating
    conditions. This evidence reuses my own earlier independent full retained-source
    assessment and, for III3-5C-1, its bounded four-string successor. Current source
    bytes and whole native equality were freshly checked. The access timestamp marks
    this canonical reuse/verification, not a second full-paper read or a claim of
    instrumented times for every earlier page view.
- evidence_id: source-5
  kind: primary_source
  reference: https://doi.org/10.3390/biomass4030042
  locator: Section 3.4 below Figure 4, p. 759; supplementary Table S2, supplement
    p. 8
  accessed_at: '2026-12-13T18:28:30.742292Z'
  snapshot_sha256: 0899c8125573c556c03d22178ebce67774811f8825eed2b2d86cb50e335a4ef2
  support: supports
  summary: For the selected 22.5YE-90G flask arm, Section 3.4 reports 27.0 g/L extracted
    lipid and 43.5% DHA composition, then explicitly states the corresponding DHA
    titer as 11.7 g/L. The value is transcribed as a source-reported calculation based
    on lipid concentration and composition, without recomputing their product. Its
    5.9-fold statement compares this flask medium with the separate GY flask medium,
    not with the reactor. This evidence reuses my own earlier independent full retained-source
    assessment and, for III3-5C-1, its bounded four-string successor. Current source
    bytes and whole native equality were freshly checked. The access timestamp marks
    this canonical reuse/verification, not a second full-paper read or a claim of
    instrumented times for every earlier page view.
- evidence_id: source-6
  kind: primary_source
  reference: https://doi.org/10.3390/biomass4030042
  locator: Section 3.5 after actual Figure 5, p. 760; actual Table 1, Schizochytrium
    sp. PLU-D / This study row, p. 761; supplementary Table S3, supplement p. 9
  accessed_at: '2026-12-13T18:28:30.742292Z'
  snapshot_sha256: 0899c8125573c556c03d22178ebce67774811f8825eed2b2d86cb50e335a4ef2
  support: supports
  summary: Section 3.5 specifies fatty-acid composition analysis after 84 h and reports
    38.7% DHA, corresponding to 36.2 g/L DHA in the 2 L fermenter. The paper’s own
    row in Table 1 lists 84 h and 36.2 g/L. This is the source-reported concentration
    calculation based on extracted lipid composition, not a new calculation or a model
    prediction. The separate harvest at 93 h and method statement about feed after
    94 h are not its sampling clock. This evidence reuses my own earlier independent
    full retained-source assessment and, for III3-5C-1, its bounded four-string successor.
    Current source bytes and whole native equality were freshly checked. The access
    timestamp marks this canonical reuse/verification, not a second full-paper read
    or a claim of instrumented times for every earlier page view.
- evidence_id: source-7
  kind: primary_source
  reference: https://doi.org/10.3390/biomass4030042
  locator: Sections 2.6–2.7, p. 754; corresponding-titer statements in Sections 3.4–3.5,
    pp. 759–760
  accessed_at: '2026-12-13T18:28:30.742292Z'
  snapshot_sha256: 0899c8125573c556c03d22178ebce67774811f8825eed2b2d86cb50e335a4ef2
  support: supports
  summary: The method pellets cells from culture, enzymatically hydrolyses the pellet,
    repeatedly extracts lipids with hexane and weighs the extracted lipids. Extracted
    lipid is derivatized to fatty-acid methyl esters for GC-MS/FID analysis using
    FAME standards. The reported DHA concentrations are linked by the authors to the
    extracted lipid concentration and DHA composition. Complete recovery, response-factor
    and composition-to-culture normalization calculations are not independently reconstructed;
    the reported correspondences are retained without recalculation. This evidence
    reuses my own earlier independent full retained-source assessment and, for III3-5C-1,
    its bounded four-string successor. Current source bytes and whole native equality
    were freshly checked. The access timestamp marks this canonical reuse/verification,
    not a second full-paper read or a claim of instrumented times for every earlier
    page view.
- evidence_id: source-8
  kind: primary_source
  reference: https://doi.org/10.3390/biomass4030042
  locator: Actual Figures 4–5 and captions, pp. 759–760; actual supplementary Tables
    S2–S3, supplement pp. 8–9
  accessed_at: '2026-12-13T18:28:30.742292Z'
  snapshot_sha256: 0899c8125573c556c03d22178ebce67774811f8825eed2b2d86cb50e335a4ef2
  support: supports
  summary: Figure 4 plots flask biomass and lipid concentrations after 4 d; its visible
    error bars are not selected DHA-titer uncertainty. Figure 5 plots reactor biomass
    and lipid time series, not a DHA time series. The selected DHA statements provide
    no numerical dispersion or explicit biological replicate count. Supplementary
    Table S2 compares flask fatty-acid compositions; Table S3 compares reactor composition
    with two commercial algae oils, which are not additional cultivated PLU-D replicates.
    This evidence reuses my own earlier independent full retained-source assessment
    and, for III3-5C-1, its bounded four-string successor. Current source bytes and
    whole native equality were freshly checked. The access timestamp marks this canonical
    reuse/verification, not a second full-paper read or a claim of instrumented times
    for every earlier page view.
- evidence_id: source-9
  kind: primary_source
  reference: https://doi.org/10.3390/biomass4030042
  locator: Section 3.5, pp. 759–760; Methods Sections 2.8–2.9, pp. 754–755
  accessed_at: '2026-12-13T18:28:30.742292Z'
  snapshot_sha256: 0899c8125573c556c03d22178ebce67774811f8825eed2b2d86cb50e335a4ef2
  support: supports
  summary: The source explicitly presents fed-batch fermentation as scale-up and describes
    its fatty-acid profile as similar to the selected shake-flask profile. It does
    not supply an explicit matched cross-scale test or comparison of the two selected
    DHA concentration endpoints. Distinct medium concentrations, feeding, pH, agitation
    and 4 d versus 84 h clocks remain visible. This record therefore retains two actual
    cultivation contexts with no DHA titer comparison object. This evidence reuses
    my own earlier independent full retained-source assessment and, for III3-5C-1,
    its bounded four-string successor. Current source bytes and whole native equality
    were freshly checked. The access timestamp marks this canonical reuse/verification,
    not a second full-paper read or a claim of instrumented times for every earlier
    page view.
- evidence_id: source-10
  kind: primary_source
  reference: https://doi.org/10.3390/biomass4030042
  locator: Section 2.9, p. 755; Section 3.5, p. 760
  accessed_at: '2026-12-13T18:28:30.742292Z'
  snapshot_sha256: 0899c8125573c556c03d22178ebce67774811f8825eed2b2d86cb50e335a4ef2
  support: supports
  summary: The method states that 500 mL of feed solution was fed after 94 h, whereas
    Results describes harvest after 93 h and selects DHA analysis at 84 h. These statements
    are retained as separate source contexts, without reconciling the chronology,
    assigning a feed total at 84 h, or calculating final broth volume. This evidence
    reuses my own earlier independent full retained-source assessment and, for III3-5C-1,
    its bounded four-string successor. Current source bytes and whole native equality
    were freshly checked. The access timestamp marks this canonical reuse/verification,
    not a second full-paper read or a claim of instrumented times for every earlier
    page view.
- evidence_id: private-1
  kind: prior_review
  reference: .temp/oa-20261213/review-plud-draft-initial.json
  locator: Preserved private assessment, exact target, scope, limitations and findings
  accessed_at: '2026-12-13T18:28:30.742292Z'
  snapshot_sha256: 95f25c575aaddd1d7ce27c5c0dd66c04e76f862bf540ff06a947c296de873b10
  support: context_only
  summary: 'The preserved private PLU-D initial review passed with limitations and
    no findings before CREATE. It is context for this first canonical source assessment,
    not a canonical finding predecessor. No previous_occurrences relationship or issue
    closure is created. Original completion: 2026-12-13T17:48:31.265782Z'
- evidence_id: continuity
  kind: validation
  reference: .temp/oa-20261213/plud-canonical-v2-continuity-proof.json
  locator: Exact native/private quantities, source/receipt rehash and CREATE identity
  accessed_at: '2026-12-13T18:28:30.742292Z'
  snapshot_sha256: 302693f99aee9699c35d4f556162a57b7d59f5fbc133b79b2ebbd858d9b09e36
  support: supports
  summary: Root authored the scientific input and operated the native CREATE writer.
    This reviewer authored neither the input nor its history; the retained-source
    assessment is my own earlier independent private review. Root source assessments
    and execution receipts are separately attributed context. My report artifacts
    require a separate independent artifact audit. The preserved private PLU-D initial
    review passed with limitations and no findings before CREATE. It is context for
    this first canonical source assessment, not a canonical finding predecessor. No
    previous_occurrences relationship or issue closure is created.
- evidence_id: native
  kind: validation
  reference: .temp/oa-20261213/plud-canonical-v2-native-check.json
  locator: Reviewer actual native validator receipt
  accessed_at: '2026-12-13T18:28:30.742292Z'
  snapshot_sha256: 1c2d117df6795699ddd89b640a1b0e8c04f2eade96c9ad916b46fd70649a8eac
  support: supports
  summary: Actual reviewer exit 0, 76 native records validated. This deterministic
    scope is not a 76-paper assessment.
- evidence_id: search
  kind: search
  reference: .temp/oa-20261213/plud-canonical-v2-prior-search.json
  locator: Exact target-ID search before first canonical save
  accessed_at: '2026-12-13T18:28:30.742292Z'
  snapshot_sha256: 1a52e16c7ed965df9972f317585829d5c920a3a11719e11b191603ef68ff3051
  support: supports
  summary: No earlier canonical occurrence found in the stated ignored-inclusive scope;
    private findings remain context.
  search_scope: Current reviews/structured tree, including hidden and ignored files;
    excludes private reports and other worktrees.
- evidence_id: gates
  kind: validation
  reference: .temp/oa-20261213/seventy-six-gates-terminal-receipt.json
  locator: Root actual terminal receipts and inspected exact logs
  accessed_at: '2026-12-13T18:28:30.742292Z'
  snapshot_sha256: c336bc02956c3e3c0f3973b792cc6e2c1e3c05545f2781103955f5f5e1e1965b
  support: supports
  summary: Root execution, reviewer inspects exact terminal receipts/logs; 76 records/102
    histories/121 bundles at gate start, 231 passed, 3 skipped, 7 subtests, 24.49
    s; 22 governed artifacts.
assessments:
- assessment_id: claim-1
  area: identity
  topic: Retained claim 1
  outcome: supported
  summary: The authors identify the isolate as Schizochytrium sp. PLU-D from decaying
    mangrove material at Pulau Ubin, Singapore. Section 3.1 assigns OP763747.1 as
    its 18S rRNA sequence accession. The reported genus-level identity and isolate
    label are preserved; the sequence accession is not treated as a collection strain
    identifier or independently verified taxonomic mapping.
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  evidence_ids:
  - source-1
- assessment_id: claim-2
  area: evidence
  topic: Retained claim 2
  outcome: supported
  summary: 'Section 2.8 explicitly uses a 250 mL baffled flask with 50 mL of medium
    for glucose and yeast-extract optimization. The selected 22.5YE-90G arm follows
    the same flask culture conditions: 28 °C, 150 rpm, pH 6.0 and 4 d. Flask capacity
    and initial medium amount are distinct; no inoculum or final culture volume is
    supplied for this selected arm.'
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  evidence_ids:
  - source-2
- assessment_id: claim-3
  area: evidence
  topic: Retained claim 3
  outcome: supported
  summary: Sections 2.9 and 3.5 identify a 2 L Biostat B bioreactor/fermenter. The
    method separately transfers 70 mL of preculture into 700 mL of fermentation medium.
    The 2 L designation is retained without claiming that it is the liquid working
    volume. Neither the two reported liquids nor earlier seed-culture volumes are
    added to create an unreported actual fill.
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  evidence_ids:
  - source-3
- assessment_id: claim-4
  area: evidence
  topic: Retained claim 4
  outcome: supported
  summary: The selected flask arm contains 22.5 g/L yeast extract, 90 g/L glucose
    and 20 g/L sea salts at pH 6.0. The reactor starts with 50 g/L yeast extract and
    200 g/L glucose plus separately listed salts, trace elements and vitamins; its
    feed contains 100 g/L yeast extract and 400 g/L glucose. Reactor pH is controlled
    at 7.0, temperature at 28 °C and agitation at 700 rpm. Common source C-N ratio
    wording does not establish identical concentrations, nutrient histories or operating
    conditions.
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  evidence_ids:
  - source-4
- assessment_id: claim-5
  area: evidence
  topic: Retained claim 5
  outcome: supported
  summary: For the selected 22.5YE-90G flask arm, Section 3.4 reports 27.0 g/L extracted
    lipid and 43.5% DHA composition, then explicitly states the corresponding DHA
    titer as 11.7 g/L. The value is transcribed as a source-reported calculation based
    on lipid concentration and composition, without recomputing their product. Its
    5.9-fold statement compares this flask medium with the separate GY flask medium,
    not with the reactor.
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  evidence_ids:
  - source-5
- assessment_id: claim-6
  area: evidence
  topic: Retained claim 6
  outcome: supported
  summary: Section 3.5 specifies fatty-acid composition analysis after 84 h and reports
    38.7% DHA, corresponding to 36.2 g/L DHA in the 2 L fermenter. The paper’s own
    row in Table 1 lists 84 h and 36.2 g/L. This is the source-reported concentration
    calculation based on extracted lipid composition, not a new calculation or a model
    prediction. The separate harvest at 93 h and method statement about feed after
    94 h are not its sampling clock.
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  evidence_ids:
  - source-6
- assessment_id: claim-7
  area: evidence
  topic: Retained claim 7
  outcome: supported
  summary: The method pellets cells from culture, enzymatically hydrolyses the pellet,
    repeatedly extracts lipids with hexane and weighs the extracted lipids. Extracted
    lipid is derivatized to fatty-acid methyl esters for GC-MS/FID analysis using
    FAME standards. The reported DHA concentrations are linked by the authors to the
    extracted lipid concentration and DHA composition. Complete recovery, response-factor
    and composition-to-culture normalization calculations are not independently reconstructed;
    the reported correspondences are retained without recalculation.
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  evidence_ids:
  - source-7
- assessment_id: claim-8
  area: evidence
  topic: Retained claim 8
  outcome: supported
  summary: Figure 4 plots flask biomass and lipid concentrations after 4 d; its visible
    error bars are not selected DHA-titer uncertainty. Figure 5 plots reactor biomass
    and lipid time series, not a DHA time series. The selected DHA statements provide
    no numerical dispersion or explicit biological replicate count. Supplementary
    Table S2 compares flask fatty-acid compositions; Table S3 compares reactor composition
    with two commercial algae oils, which are not additional cultivated PLU-D replicates.
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  evidence_ids:
  - source-8
- assessment_id: claim-9
  area: evidence
  topic: Retained claim 9
  outcome: supported
  summary: The source explicitly presents fed-batch fermentation as scale-up and describes
    its fatty-acid profile as similar to the selected shake-flask profile. It does
    not supply an explicit matched cross-scale test or comparison of the two selected
    DHA concentration endpoints. Distinct medium concentrations, feeding, pH, agitation
    and 4 d versus 84 h clocks remain visible. This record therefore retains two actual
    cultivation contexts with no DHA titer comparison object.
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  evidence_ids:
  - source-9
- assessment_id: claim-10
  area: evidence
  topic: Retained claim 10
  outcome: supported
  summary: The method states that 500 mL of feed solution was fed after 94 h, whereas
    Results describes harvest after 93 h and selects DHA analysis at 84 h. These statements
    are retained as separate source contexts, without reconciling the chronology,
    assigning a feed total at 84 h, or calculating final broth volume.
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  evidence_ids:
  - source-10
- assessment_id: full-retained-source
  area: evidence
  topic: Full retained source coverage with honest reuse
  outcome: supported
  summary: The two actual PLU-D conditions retain five distinct volume observations
    and the source-reported 11.7/36.2 g/L DHA calculations. The 4 d/84 h clocks, separate
    93 h harvest/94 h feed statements, assay-normalization and replication gaps remain
    explicit. SCALE_CONTEXT with no titer comparison is supported.
  details: This evidence reuses my own earlier independent full retained-source assessment
    and, for III3-5C-1, its bounded four-string successor. Current source bytes and
    whole native equality were freshly checked. The access timestamp marks this canonical
    reuse/verification, not a second full-paper read or a claim of instrumented times
    for every earlier page view.
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  evidence_ids:
  - private-1
  - continuity
- assessment_id: private-lineage
  area: provenance
  topic: Immutable pre-CREATE assessment and correction boundaries
  outcome: supported
  summary: The preserved private PLU-D initial review passed with limitations and
    no findings before CREATE. It is context for this first canonical source assessment,
    not a canonical finding predecessor. No previous_occurrences relationship or issue
    closure is created.
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  evidence_ids:
  - private-1
  - continuity
  - search
- assessment_id: native-provenance
  area: provenance
  topic: Authentic CREATE and unchanged source-scientific payload
  outcome: supported
  summary: Root authored the scientific input and operated the native CREATE writer.
    This reviewer authored neither the input nor its history; the retained-source
    assessment is my own earlier independent private review. Root source assessments
    and execution receipts are separately attributed context. My report artifacts
    require a separate independent artifact audit. The CREATE sidecar, inline event
    and actual --apply execution agree; no stale dry-run-only prose is present.
  target_ids:
  - ScaleupMech:schizochytrium-sp-plu-d-dha-scale-context
  evidence_ids:
  - continuity
  - native
  - gates
findings: []
actions: []
limitations:
- The source-reported isolate label and genus-level identity are preserved. OP763747.1
  is an 18S sequence accession, not a verified strain-collection identifier or species
  mapping.
- The flask capacity and initial medium are distinct; reactor designation, initial
  medium and inoculum are separate. No working or final broth volume is manufactured
  by addition or feed reconstruction.
- Both DHA titers are transcribed source-reported correspondences to lipid concentration/composition.
  No new product, unit conversion, yield, ratio or predicted value is calculated.
  Analytical recovery and full normalization are unresolved.
- The flask endpoint is after 4 d; reactor DHA analysis is after 84 h. Reactor harvest
  at 93 h and method feed statement after 94 h remain distinct and their chronology
  is not reconciled.
- Medium concentrations, nutrient feeding, pH and agitation differ. Similar fatty-acid
  profiles and a shared source C-N ratio do not establish matched DHA titer comparability;
  no comparison object is added.
- The 5.9-fold statement is a flask-medium contrast. Figures 4/5 show biomass and
  lipid, not selected DHA uncertainty or DHA time series. No biological replicate
  count or numeric selected DHA dispersion is established.
- Supplementary Table S3 includes commercial oil composition references, not extra
  PLU-D cultivation arms. Other strains and literature rows in Table 1 are not curated
  as evidence for PLU-D.
- Primary methods, selected Results and actual Figures 4/5, Table 1 own row and supplementary
  Tables S2/S3 were read. Full external protocols, raw chromatograms, recovery calculations,
  complete phylogeny and external taxonomy are not independently verified.
- Own primary PDF title/rights, Methods and identity pp. 751–755; retained optimization/scale-up
  Results and conclusion pp. 758–762. An oversized pp. 755–758 output was truncated;
  retained p. 758 was reopened separately. Earlier screening/morphology/phylogeny
  graphics, unselected source literature and complete references were not independently
  assessed. Personally viewed actual Figures 4/5 and Table 1 on full-page existing
  original renders pp. 759–761, and complete selected supplementary Tables S2/S3 on
  pp. 8–9.
- The lossless draft-read checkpoint is 17:40:30Z; source inspection continued later
  in this same session. Individual read/view times were not separately instrumented.
  Proof/completion timestamps are actual execution times.
- The preserved private PLU-D initial review passed with limitations and no findings
  before CREATE. It is context for this first canonical source assessment, not a canonical
  finding predecessor. No previous_occurrences relationship or issue closure is created.
- This evidence reuses my own earlier independent full retained-source assessment
  and, for III3-5C-1, its bounded four-string successor. Current source bytes and
  whole native equality were freshly checked. The access timestamp marks this canonical
  reuse/verification, not a second full-paper read or a claim of instrumented times
  for every earlier page view.
- Source access and registration attempts remain preserved in captured private reports/receipts.
  Existing durable registration and pending publication are not reported as completed
  sharing. No new library operation was performed for this review.
- Full coverage denotes all retained record claims, not every source experiment or
  referenced work. No new numeric calculations, graphic digitization or independent
  taxonomy mapping.
- This reviewer authored the prior/current review artifacts but neither the scientific
  input nor its correction. Root or another agent must separately audit these report
  artifacts; this report does not self-certify artifact independence.
- Root executed completed full/vendored gates; reviewer executed native validation
  and inspect. Later helper validate/save/check outcomes are not pre-attested here.
- No existing scientific record, history, review or source was edited. This report
  is not claimed committed, pushed or hosted-validated.
notes:
- The first PLU-D helper inspect failed on an absolute builder input path before saving
  any report. The original builder and failed inspect/native receipts are preserved;
  this version uses a repository-relative builder capture and separate v2 output names.
  This is invocation provenance, not a source finding.
- Fresh bounded original-text spotchecks of III3 p.9 and PLU-D printed p.760 are preserved
  in the captured preparation attestation; earlier full retained-source and graphical
  coverage is reused.
- The preserved private PLU-D initial review passed with limitations and no findings
  before CREATE. It is context for this first canonical source assessment, not a canonical
  finding predecessor. No previous_occurrences relationship or issue closure is created.
- Native input differs from the reviewed final private input only in authentic CREATE
  history.
- Source view times before private completion were not individually instrumented;
  this report retains that limitation.
links:
- https://doi.org/10.3390/biomass4030042
```
