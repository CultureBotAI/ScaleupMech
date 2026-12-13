# Independent canonical review of WUT240 biphasic 2-phenylethanol cultivation

- Review: 20261213T140237Z-wut240-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T13:59:01.842690Z
- Finished UTC: 2026-12-13T14:02:37.185262Z
- Reviewer: Codex discover_yeast_fungal review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All fifteen quantities and the two explicit comparison pairs remain source-supported. Six phase concentrations are observed and three totals are source-reported calculations; phase denominators, uncertainty and the source equation-definition conflict are retained. Reactor assay attribution is narrow, and the same-scale agitation comparison remains context-only. No new findings.

## Scope And Provenance

Full maintained record: three actual rice-oil cultures, fifteen quantities (six nominal/initial-medium volumes and nine 48-hour phase/total concentrations), two explicitly source-scoped comparisons, all thirteen distinct source claims and their84 placements, exclusions and authentic CREATE.

Selection: Exact requested maintained record SHA256 9d6ddf7570aa22e30fa93f48b8fd7c7e500be87a71edd69e920e45ea3d975de1 at held Git base 9e45af66c92457a4054a908bbda186e662d58d1c; no sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 9e45af66c92457a4054a908bbda186e662d58d1c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer | data/scale_transfers/kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.yaml | maintained | Kluyveromyces marxianus WUT240 biphasic 2-PE scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary retained-claim assessment | passed | True | ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer | All fifteen quantities and the two explicit comparison pairs remain source-supported. Six phase concentrations are observed and three totals are source-reported calculations; phase denominators, uncertainty and the source equation-definition conflict are retained. Reactor assay attribution is narrow, and the same-scale agitation comparison remains context-only. No new findings. |
| Exact reviewed-input equality and native history | passed | True | ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer | All current science equals the final independently reviewed input; authentic inline history and sidecars agree. Private findings are not represented as canonical occurrences. |
| Reviewer native corpus validation | passed | True | ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer | Reviewer actual exit 0; 42 records validated. |
| Root full integration gate | passed | True | ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer | Root actual exit 0; 42 records, 231 passed, 3 skipped, 7 subtests in 21.06 s. |
| Root governed-artifact gate | passed | True | ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer | Root actual exit 0; all 22 governed artifacts match. |

## Scientific And Domain Assessments

### Retained source claim 1

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.

The source identifies Kluyveromyces marxianus WUT240 and states that it is deposited in the Warsaw University of Technology Yeast Collection (WUT YC). This record preserves that source-reported organism and strain. The collection deposit is article-attributed; no independently verified collection record, taxonomy crosswalk or synonym is asserted.

### Retained source claim 2

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.

For Bioprocess I, an overnight SAB culture is diluted into 125 mL of WP25 medium in a 300 mL Erlenmeyer flask at a reported 2% inoculum concentration. The flask cultures run for 48 h at 30 °C with shaking at 240 rpm, in triplicate. Rice oil is one tested second phase, added at a reported 20% (v/v) when OD600 is approximately 0.8–1.0. The 300 mL label is the vessel size and 125 mL is the initial WP25 medium amount. No absolute inoculum, oil amount, working or final culture volume is calculated. The earlier 100 mL SAB seed flask is not a production condition.

### Retained source claim 3

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.

Bioprocess I uses 2.4 L of WP25 medium inoculated from an overnight SAB culture in a 4.8-L Applikon EZ-control bioreactor. The two reported settings are 250 and 500 rpm; cultures run for 48 h at 30 °C and 0.80 vvm airflow. Rice oil at 20% (v/v) is added at OD600 approximately 0.8–1.0. The source reports pH, temperature and dissolved-oxygen control hardware, but the selected Methods paragraph gives no operating pH or DO setpoint. The 4.8-L vessel size and 2.4 L initial medium amount are distinct; no final Bioprocess I culture volume is stated here. Duplicate 1 mL samples are described separately from the two stirring settings.

### Retained source claim 4

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.

Table 4 defines WP25 as 25 g/L whey permeate, 5 g/L L-phe and tap water at pH 5.4. The SAB seed medium contains 5 g/L meat peptone, 5 g/L casein peptone and 20 g/L glucose at pH 5.6. These formulation pH values do not establish maintained culture pH. All three selected production cultures use WP25 and rice oil; the WP200 medium and separate ethanol-production cultures are outside this record.

### Retained source claim 5

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.

At 48 h, the rice-oil column in Table 1 reports 2-PEaq 1.82 ± 0.07 g/L, 2-PEorg 4.36 ± 0.01 g/L and 2-PEtot 2.33 ± 0.04 g/L. Its caption identifies analyses in triplicate and mean ± SD. The aqueous and organic concentrations remain separate phase-specific assays; the total is the source calculation defined by Equation 1. The control, linseed-oil and rapeseed-oil columns are not substituted for this selected rice-oil culture.

### Retained source claim 6

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.

For the 48 h rice-oil cultures, Table 2 reports at 250 rpm: 2-PEaq 1.02 ± 0.17 g/L, 2-PEorg 2.84 ± 0.13 g/L and 2-PEtot 1.38 ± 0.03 g/L. At 500 rpm it reports 1.44 ± 0.07, 3.73 ± 0.01 and 1.90 ± 0.04 g/L, respectively. The caption identifies duplicate analyses and mean ± SD. The source does not establish two independent replicate reactor cultures for each setting. Phase-specific assays and source-calculated totals retain different evidence levels.

### Retained source claim 7

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.

For flask cultures summarized in Table 1, Section 2.1 describes HPLC determination after 48 h, endpoint phase separation by centrifugation and extraction of 2-PE from the oils with acetonitrile. For the reactor experiments, Sections 2.2 and 4.3.2 establish HPLC determination and Table 2 reports phase-specific concentrations, but those passages do not describe reactor-specific phase-separation or extraction preparation. Section 4.5 describes HPLC-DAD at 256 nm with a C18 column; its acetonitrile mobile phase does not establish the reactor sample-preparation procedure. Phase-specific measured concentrations remain distinct from the Equation 1 total calculation. Flask extraction volumes/recovery and the inspected HPLC calibration details remain unresolved.

### Retained source claim 8

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.

Equation 1 defines total 2-PE concentration as (2PEaq × Vaq + 2PEorg × Vorg) / Vtot in g/L. Its definitions identify aqueous and oil phase concentrations and Vtot as total culture volume, but call both Vaq and Vorg the volume of the water phase. This internal volume-definition discrepancy is retained. Tables 1 and 2 supply the reported totals; no phase volume, total or weighted result is reconstructed. The Results phrase total yield refers here to a concentration in g/L, not a newly inferred substrate-normalized yield.

### Retained source claim 9

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.

Section 2.2 explicitly compares the first reactor setting with the flask result: total 2-PE concentration is 1.38 ± 0.03 versus 2.33 ± 0.04 g/L. Table 2 identifies that first setting as 250 rpm. Both selected endpoints concern rice oil, WP25 and 48 h at 30 °C, but the flask and reactor differ in vessel geometry, shaking versus stirring, aeration, sampled replication and unspecified operating pH/DO. The source reports a directional reduction; no selected-pair significance test or volume-only causal effect is established. Its stated scale multiplier and percentage are not recalculated or used to infer missing volumes.

### Retained source claim 10

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.

The subsequent comparison in Section 2.2 is between the 250 and 500 rpm reactor settings at the same reported reactor size, medium, temperature, airflow and duration. The authors report an increase in 2PEtot from 1.38 ± 0.03 to 1.90 ± 0.04 g/L. This is a same-scale process adjustment, retained as context rather than another scale transfer. It is not a directly reported flask-to-500 rpm pair. No pair-specific significance or causal conclusion beyond the described intervention is added.

### Retained source claim 11

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.

Section 4.6 gives a general two-to-four analytical-repetition statement, mean ± SD and Student unpaired t-tests with p &lt; 0.05 as the significance criterion. Table 1 more specifically gives triplicate analyses and Table 2 duplicate analyses. Section 4.3.1 separately reports triplicate flask cultures; Section 4.3.2 reports duplicate samples. The selected total-concentration comparisons have no separately assigned p value in these passages. Analytical repetition is not relabeled as independent reactor replication.

### Retained source claim 12

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.

Actual Figure 2 shows OD600 growth trajectories for the oil treatments and oil-free control, with an arrow marking second-phase addition. The caption gives an initial OD600 of 0.15 for this flask growth experiment and addition at approximately 0.8–1.0. It is a growth plot, not a 2-PE concentration plot. No numerical endpoint, error-bar statistic or reactor starting density is extracted from the graphic.

### Retained source claim 13

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.

The source separates 2-PE Bioprocess I from lactose-to-ethanol Bioprocess II. The explicitly reported 3 L final culture volume in Section 4.3.3 belongs to Bioprocess II, not the selected biphasic rice-oil cultures. Prior-strain results, tolerance screens, VOC profiles, the conceptual sequential-process scheme, downstream product claims and environmental or economic analyses are excluded from this cultivation record.

### Canonical equality, authentic history and independent authorship

provenance: supported. Targets: ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.

The bacterial agent authored both prospective inputs and made the bounded assay-scope correction. Root executed native CREATE with the author attribution. I authored neither scientific input nor native history; I independently read the public primary text, actual selected tables/Equation 1 and Figure 2, and reviewed the exact private correction. Private F1 wut240-reactor-oil-sample-preparation-scope was resolved before CREATE. Initialc5a76ae5 and successor 47faf25c retain exact lineage. The canonical record preserves reactor HPLC while declining to inherit the flask-specific centrifugation/acetonitrile extraction procedure. No canonical defect occurrence or synthetic resolution is asserted. The author ledger describes its original prospective scope and is not substituted for the corrected input.

### Primary coverage and rights limits

scope: supported. Targets: ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.

The independent private review directly read primary XML sections 2.1/2.2/3/4.1/4.2/4.3.1–4.3.3/4.5/4.6/5, complete JATS Tables 1/2/4, Equation 1 and definitions after Equation 9, and all figure captions. Actual Figure 2 was visually viewed. Public XML SHA c3e07492bbab55b131d0afcac9a26257a86d4d32c218e71933146b84b96b2dc4 was read at 13:18:12.721947Z; Figure 2 SHA 39f0d21702499fd6f789baa0e50e72b82a8e4ce42195cab968d7992c089e6262 at 13:18:58.828760Z. These sources were in memory; no new acquisition or nonexistent local snapshot is claimed. Current assessment freshly verifies canonical equality and reuses that exact firsthand source coverage. Primary article XML permissions directly identify CC BY 4.0, copyright2023 by the authors and MDPI; the selected Figure 2 caption has no special exception. No collection website, licensed API or source-library operation was used.

### Native and attributed integration gates

schema: supported. Targets: ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.

Fresh reviewer native validation and the actual root full/vendored terminal receipts pass for these held scientific bytes; these checks do not replace primary-source review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-1 | https://doi.org/10.3390/ijms24087560; Section 4.1, Yeast Strain and Media Composition, first paragraph | supports | The source identifies Kluyveromyces marxianus WUT240 and states that it is deposited in the Warsaw University of Technology Yeast Collection (WUT YC). This record preserves that source-reported organism and strain. The collection deposit is article-attributed; no independently verified collection record, taxonomy crosswalk or synonym is asserted. |
| primary-2 | https://doi.org/10.3390/ijms24087560; Section 4.3.1, 2-Phenylethanol Production in Two-Phase Batch Cultures in Shaking Flasks (Bioprocess I), sole paragraph; Section 2.1, second direct paragraph | supports | For Bioprocess I, an overnight SAB culture is diluted into 125 mL of WP25 medium in a 300 mL Erlenmeyer flask at a reported 2% inoculum concentration. The flask cultures run for 48 h at 30 °C with shaking at 240 rpm, in triplicate. Rice oil is one tested second phase, added at a reported 20% (v/v) when OD600 is approximately 0.8–1.0. The 300 mL label is the vessel size and 125 mL is the initial WP25 medium amount. No absolute inoculum, oil amount, working or final culture volume is calculated. The earlier 100 mL SAB seed flask is not a production condition. |
| primary-3 | https://doi.org/10.3390/ijms24087560; Section 4.3.2, Bioprocess I in 4.8-L Laboratory Bioreactor Scale, both direct paragraphs; Section 2.2, first direct paragraph | supports | Bioprocess I uses 2.4 L of WP25 medium inoculated from an overnight SAB culture in a 4.8-L Applikon EZ-control bioreactor. The two reported settings are 250 and 500 rpm; cultures run for 48 h at 30 °C and 0.80 vvm airflow. Rice oil at 20% (v/v) is added at OD600 approximately 0.8–1.0. The source reports pH, temperature and dissolved-oxygen control hardware, but the selected Methods paragraph gives no operating pH or DO setpoint. The 4.8-L vessel size and 2.4 L initial medium amount are distinct; no final Bioprocess I culture volume is stated here. Duplicate 1 mL samples are described separately from the two stirring settings. |
| primary-4 | https://doi.org/10.3390/ijms24087560; Actual Table 4, WP25 and SAB rows; Sections 4.3.1 and 4.3.2 | supports | Table 4 defines WP25 as 25 g/L whey permeate, 5 g/L L-phe and tap water at pH 5.4. The SAB seed medium contains 5 g/L meat peptone, 5 g/L casein peptone and 20 g/L glucose at pH 5.6. These formulation pH values do not establish maintained culture pH. All three selected production cultures use WP25 and rice oil; the WP200 medium and separate ethanol-production cultures are outside this record. |
| primary-5 | https://doi.org/10.3390/ijms24087560; Actual Table 1, Rice Oil column, 2-PEaq, 2-PEorg and 2-PEtot rows and caption; Section 2.1, paragraph beginning After determining; Section 4.6, Equation 1 | supports | At 48 h, the rice-oil column in Table 1 reports 2-PEaq 1.82 ± 0.07 g/L, 2-PEorg 4.36 ± 0.01 g/L and 2-PEtot 2.33 ± 0.04 g/L. Its caption identifies analyses in triplicate and mean ± SD. The aqueous and organic concentrations remain separate phase-specific assays; the total is the source calculation defined by Equation 1. The control, linseed-oil and rapeseed-oil columns are not substituted for this selected rice-oil culture. |
| primary-6 | https://doi.org/10.3390/ijms24087560; Actual Table 2, 250 rpm and 500 rpm columns, 2-PEaq, 2-PEorg and 2-PEtot rows and caption; Section 4.3.2, second direct paragraph; Section 4.6, Equation 1 | supports | For the 48 h rice-oil cultures, Table 2 reports at 250 rpm: 2-PEaq 1.02 ± 0.17 g/L, 2-PEorg 2.84 ± 0.13 g/L and 2-PEtot 1.38 ± 0.03 g/L. At 500 rpm it reports 1.44 ± 0.07, 3.73 ± 0.01 and 1.90 ± 0.04 g/L, respectively. The caption identifies duplicate analyses and mean ± SD. The source does not establish two independent replicate reactor cultures for each setting. Phase-specific assays and source-calculated totals retain different evidence levels. |
| primary-7 | https://doi.org/10.3390/ijms24087560; Section 2.1, fourth direct paragraph beginning After determining, directing the flask results to Table 1; Section 2.2, first direct paragraph; Section 4.3.2, both direct paragraphs; actual Table 2; Section 4.5, Analytical Methods, first direct paragraph | supports | For flask cultures summarized in Table 1, Section 2.1 describes HPLC determination after 48 h, endpoint phase separation by centrifugation and extraction of 2-PE from the oils with acetonitrile. For the reactor experiments, Sections 2.2 and 4.3.2 establish HPLC determination and Table 2 reports phase-specific concentrations, but those passages do not describe reactor-specific phase-separation or extraction preparation. Section 4.5 describes HPLC-DAD at 256 nm with a C18 column; its acetonitrile mobile phase does not establish the reactor sample-preparation procedure. Phase-specific measured concentrations remain distinct from the Equation 1 total calculation. Flask extraction volumes/recovery and the inspected HPLC calibration details remain unresolved. |
| primary-8 | https://doi.org/10.3390/ijms24087560; Section 4.6, Calculations, actual Equation 1 and variable definitions after Equation 9; Tables 1 and 2, 2-PEtot rows; Section 2.2, second direct paragraph | supports | Equation 1 defines total 2-PE concentration as (2PEaq × Vaq + 2PEorg × Vorg) / Vtot in g/L. Its definitions identify aqueous and oil phase concentrations and Vtot as total culture volume, but call both Vaq and Vorg the volume of the water phase. This internal volume-definition discrepancy is retained. Tables 1 and 2 supply the reported totals; no phase volume, total or weighted result is reconstructed. The Results phrase total yield refers here to a concentration in g/L, not a newly inferred substrate-normalized yield. |
| primary-9 | https://doi.org/10.3390/ijms24087560; Section 2.2, Efficient Management of Whey Permeate with K. marxianus WUT240 Strain Is Possible in a Laboratory-Scale Bioreactor, both direct paragraphs; Tables 1 and 2, selected rice-oil total rows; Sections 4.3.1 and 4.3.2 | supports | Section 2.2 explicitly compares the first reactor setting with the flask result: total 2-PE concentration is 1.38 ± 0.03 versus 2.33 ± 0.04 g/L. Table 2 identifies that first setting as 250 rpm. Both selected endpoints concern rice oil, WP25 and 48 h at 30 °C, but the flask and reactor differ in vessel geometry, shaking versus stirring, aeration, sampled replication and unspecified operating pH/DO. The source reports a directional reduction; no selected-pair significance test or volume-only causal effect is established. Its stated scale multiplier and percentage are not recalculated or used to infer missing volumes. |
| primary-10 | https://doi.org/10.3390/ijms24087560; Section 2.2, second direct paragraph, sentences beginning Therefore, in the subsequent experiments and This approach; Table 2, 2-PEtot row; Section 4.3.2 | supports | The subsequent comparison in Section 2.2 is between the 250 and 500 rpm reactor settings at the same reported reactor size, medium, temperature, airflow and duration. The authors report an increase in 2PEtot from 1.38 ± 0.03 to 1.90 ± 0.04 g/L. This is a same-scale process adjustment, retained as context rather than another scale transfer. It is not a directly reported flask-to-500 rpm pair. No pair-specific significance or causal conclusion beyond the described intervention is added. |
| primary-11 | https://doi.org/10.3390/ijms24087560; Section 4.6, final direct paragraph; Tables 1 and 2 captions; Sections 4.3.1 and 4.3.2 | supports | Section 4.6 gives a general two-to-four analytical-repetition statement, mean ± SD and Student unpaired t-tests with p &lt; 0.05 as the significance criterion. Table 1 more specifically gives triplicate analyses and Table 2 duplicate analyses. Section 4.3.1 separately reports triplicate flask cultures; Section 4.3.2 reports duplicate samples. The selected total-concentration comparisons have no separately assigned p value in these passages. Analytical repetition is not relabeled as independent reactor replication. |
| primary-12 | https://doi.org/10.3390/ijms24087560; Actual Figure 2 and caption; Section 2.1, second and third direct paragraphs | supports | Actual Figure 2 shows OD600 growth trajectories for the oil treatments and oil-free control, with an arrow marking second-phase addition. The caption gives an initial OD600 of 0.15 for this flask growth experiment and addition at approximately 0.8–1.0. It is a growth plot, not a 2-PE concentration plot. No numerical endpoint, error-bar statistic or reactor starting density is extracted from the graphic. |
| primary-13 | https://doi.org/10.3390/ijms24087560; Section 4.3.3, Fermentation of Lactose to Ethanol (Bioprocess II); Sections 2.1–2.3; Figure 1 caption; Section 4.2 | supports | The source separates 2-PE Bioprocess I from lactose-to-ethanol Bioprocess II. The explicitly reported 3 L final culture volume in Section 4.3.3 belongs to Bioprocess II, not the selected biphasic rice-oil cultures. Prior-strain results, tolerance screens, VOC profiles, the conceptual sequential-process scheme, downstream product claims and environmental or economic analyses are excluded from this cultivation record. |
| coverage-rights | .temp/oa-20261213/review-wut240-draft-initial.json; Exact captured independent private review: source rights, firsthand text/graphics coverage, original-source fingerprints and exclusions | supports | The independent private review directly read primary XML sections 2.1/2.2/3/4.1/4.2/4.3.1–4.3.3/4.5/4.6/5, complete JATS Tables 1/2/4, Equation 1 and definitions after Equation 9, and all figure captions. Actual Figure 2 was visually viewed. Public XML SHA c3e07492bbab55b131d0afcac9a26257a86d4d32c218e71933146b84b96b2dc4 was read at 13:18:12.721947Z; Figure 2 SHA 39f0d21702499fd6f789baa0e50e72b82a8e4ce42195cab968d7992c089e6262 at 13:18:58.828760Z. These sources were in memory; no new acquisition or nonexistent local snapshot is claimed. Current assessment freshly verifies canonical equality and reuses that exact firsthand source coverage. Primary article XML permissions directly identify CC BY 4.0, copyright2023 by the authors and MDPI; the selected Figure 2 caption has no special exception. No collection website, licensed API or source-library operation was used. |
| canonical-continuity | .temp/oa-20261213/fungal-four-canonical-continuity-check.json; wut240 target entry and captured native input/history identities | supports | Fresh exact canonical SHA 9d6ddf7570aa22e30fa93f48b8fd7c7e500be87a71edd69e920e45ea3d975de1 equals the independently reviewed final input in all science fields. 15 quantity checks and real-history native semantics pass. All inline history entries agree with their actual sidecars. Root receipts separately identify executor and authorship. Source originals were reaccessed unchanged where locally available; prior firsthand source coverage is explicitly reused. |
| private-lineage | .temp/oa-20261213/review-wut240-draft-assay-scope-resolved.json; Captured private assessments/corrections and present scientific input | context_only | Private F1 wut240-reactor-oil-sample-preparation-scope was resolved before CREATE. Initialc5a76ae5 and successor 47faf25c retain exact lineage. The canonical record preserves reactor HPLC while declining to inherit the flask-specific centrifugation/acetonitrile extraction procedure. No canonical defect occurrence or synthetic resolution is asserted. The author ledger describes its original prospective scope and is not substituted for the corrected input. |
| native | .temp/oa-20261213/fungal-four-forty-two-native.log; Reviewer .venv/bin/scaleupmech validate, actual exit0 | supports | Fresh reviewer execution validates 42 records. This native check is reused across these four sequential reviews while exact scientific bytes are held; it does not establish other-record scientific support. |
| full-suite | .temp/oa-20261213/check-forty-two-corrected.log; Root execution, exact terminal receipt forty-two-corrected-gates-receipt.json; log hash32e999a6bf4ce026a799d0f7f5284cf66b9ad8e93d60390c7915f232f1ac85f5 | supports | Actual root process exit 0 after all six CREATEs and both EDITs: 42 records, 231 tests passed, 3 skipped, 7 subtests passed in 21.06 s. Reviewer inspected log and matching terminal receipt; this is attributed root execution, not a fresh reviewer full-suite run or hosted check. |
| vendored | .temp/oa-20261213/check-vendored-forty-two-corrected.log; Root execution, same exact terminal receipt; log hashb1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6 | supports | Actual root process exit 0: all 22 governed artifacts match the pinned claw revision. Matching hash and actual exit are verified from root receipt; no hosted status or future validity is inferred. |

## Limits And Additional Notes

- Flask sample preparation is described in section 2.1; reactor-specific preparation remains unreported despite supported reactor HPLC.
- The source defines both Vaq and Vorg as water-phase volume despite separate aqueous/organic Equation 1 terms. No arithmetic repair, oil/working-volume calculation or substrate-yield denominator is introduced.
- Analytical triplicate/duplicate statements and duplicate reactor samples do not establish independent replicate reactors. Generic statistics are not a selected-pair p value.
- The independent private review directly read primary XML sections 2.1/2.2/3/4.1/4.2/4.3.1–4.3.3/4.5/4.6/5, complete JATS Tables 1/2/4, Equation 1 and definitions after Equation 9, and all figure captions. Actual Figure 2 was visually viewed. Public XML SHA c3e07492bbab55b131d0afcac9a26257a86d4d32c218e71933146b84b96b2dc4 was read at 13:18:12.721947Z; Figure 2 SHA 39f0d21702499fd6f789baa0e50e72b82a8e4ce42195cab968d7992c089e6262 at 13:18:58.828760Z. These sources were in memory; no new acquisition or nonexistent local snapshot is claimed. Current assessment freshly verifies canonical equality and reuses that exact firsthand source coverage.
- All source literals, units and denominators are retained without new ratios, conversions, graphic digitization or statistical reconstruction.
- The exact held working-tree source hashes are attested. Current HEAD identifies the committed base, not a claim that every reviewed working-tree record/update was already committed or remotely published.
- Root full/vendored process results are explicitly attributed. No hosted check, merge readiness, source sharing or other-record scientific verdict is asserted.
- Only this new immutable review bundle is saved; no native record/history, previous review, Git or source-library mutation is performed.
- Private F1 wut240-reactor-oil-sample-preparation-scope was resolved before CREATE. Initialc5a76ae5 and successor 47faf25c retain exact lineage. The canonical record preserves reactor HPLC while declining to inherit the flask-specific centrifugation/acetonitrile extraction procedure. No canonical defect occurrence or synthetic resolution is asserted. The author ledger describes its original prospective scope and is not substituted for the corrected input.
- Private source ledgers retain author/historical scopes. This review relies on independent firsthand source assessment and exact final-input equality, not merely the author’s claim of source support.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T140237Z-wut240-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent canonical review of WUT240 biphasic 2-phenylethanol cultivation
started_at: '2026-12-13T13:59:01.842690Z'
finished_at: '2026-12-13T14:02:37.185262Z'
reviewer:
  identity: Codex discover_yeast_fungal review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The bacterial agent authored both prospective inputs and made
    the bounded assay-scope correction. Root executed native CREATE with the author
    attribution. I authored neither scientific input nor native history; I independently
    read the public primary text, actual selected tables/Equation 1 and Figure 2,
    and reviewed the exact private correction.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: All fifteen quantities and the two explicit comparison pairs remain source-supported.
  Six phase concentrations are observed and three totals are source-reported calculations;
  phase denominators, uncertainty and the source equation-definition conflict are
  retained. Reactor assay attribution is narrow, and the same-scale agitation comparison
  remains context-only. No new findings.
source:
  git_revision: 9e45af66c92457a4054a908bbda186e662d58d1c
  state: working_tree
  inputs:
  - path: .temp/oa-20261213/check-forty-two-corrected.log
    sha256: 32e999a6bf4ce026a799d0f7f5284cf66b9ad8e93d60390c7915f232f1ac85f5
    role: context
  - path: .temp/oa-20261213/check-vendored-forty-two-corrected.log
    sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
    role: context
  - path: .temp/oa-20261213/forty-two-corrected-gates-receipt.json
    sha256: 47558b88f81b6c705d5d23d63c2c81c8692dbb210a62721abefde2ecf48cf906
    role: context
  - path: .temp/oa-20261213/fungal-four-canonical-continuity-check.json
    sha256: 983957de69589121912a26dd7a2fae61f2194e6fd47961fbe67fc107615cc3b3
    role: context
  - path: .temp/oa-20261213/fungal-four-forty-two-native.log
    sha256: ddd353a47c5ac842f3584a99b13452d8c38a031a1003c07cdb1b822af46361a9
    role: context
  - path: .temp/oa-20261213/kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer-assay-scoped.json
    sha256: 52c838270a5cf39c650491bac29b6f38c69cdc40f5eaffab3448137430530bd3
    role: context
  - path: .temp/oa-20261213/prepare_fungal_four_canonical.py
    sha256: b7679eeaeb99a30d0f95f33635091cd306a4cad20f919442b76f762f731a5a6b
    role: context
  - path: .temp/oa-20261213/review-wut240-draft-assay-scope-resolved.json
    sha256: 47faf25c69d372e2a39cf5e8dda232a6cf1f87f3a03801cab543c57d4c7c6245
    role: context
  - path: .temp/oa-20261213/review-wut240-draft-initial.json
    sha256: c5a76ae5387402a51948135f55cb6f2561929b55b8aea727ecda20ea5bfc6ae9
    role: context
  - path: .temp/oa-20261213/wut240-assay-scope-private-delta.json
    sha256: e6657cffa8ab71c761711c8fe8bf96fcf1c060b65561b4b7b4c777e622d403d8
    role: context
  - path: .temp/oa-20261213/wut240-author-handoff.json
    sha256: b7f4fb143807ca2e1e644f660b24c27ed424b10bb8b1065e81fba40eb9563887
    role: context
  - path: .temp/oa-20261213/wut240-native-apply-v1-receipt.json
    sha256: 227b26a8914bc35c0124cf8422c347e6ef107c7e4deb8e187861113479d969fd
    role: context
  - path: .temp/oa-20261213/wut240-source-ledger.md
    sha256: f10cea5ba3d8736dda1b4df88b5bd97da63d50deb9a5fe2fec3d3a0a048cef38
    role: context
  - path: data/scale_transfers/kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.yaml
    sha256: 9d6ddf7570aa22e30fa93f48b8fd7c7e500be87a71edd69e920e45ea3d975de1
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer/2026-12-13T134918Z-codex-discover-bacterial-c1d3bd.yaml
    sha256: 21f4b30bebe97feab5a8e247026800b8c779d99cb805dd719ba5a5ab8066bf4a
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: 'Full maintained record: three actual rice-oil cultures, fifteen quantities
    (six nominal/initial-medium volumes and nine 48-hour phase/total concentrations),
    two explicitly source-scoped comparisons, all thirteen distinct source claims
    and their84 placements, exclusions and authentic CREATE.'
  selection: Exact requested maintained record SHA256 9d6ddf7570aa22e30fa93f48b8fd7c7e500be87a71edd69e920e45ea3d975de1
    at held Git base 9e45af66c92457a4054a908bbda186e662d58d1c; no sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  exclusions:
  - target: Other oils/control arms, the separate ethanol process/final3 L, VOC outcomes,
      prior strains, environmental/economic results, unneeded actual Figures 1/3–8
      and unacquired supplementary artwork; other records/future versions.
    reason: Outside the retained/scoped assessment; no experimental or source-coverage
      claim is borrowed from these exclusions.
targets:
- target_id: ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  path: data/scale_transfers/kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.yaml
  label: Kluyveromyces marxianus WUT240 biphasic 2-PE scale transfer
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer.yaml
    role: Native maintained scientific record through just new-history
checks:
- check_id: primary
  name: Independent primary retained-claim assessment
  status: passed
  required: true
  summary: All fifteen quantities and the two explicit comparison pairs remain source-supported.
    Six phase concentrations are observed and three totals are source-reported calculations;
    phase denominators, uncertainty and the source equation-definition conflict are
    retained. Reactor assay attribution is narrow, and the same-scale agitation comparison
    remains context-only. No new findings.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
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
  - primary-10
  - primary-11
  - primary-12
  - primary-13
  - coverage-rights
  scope_note: Source reading and actual graphic coverage are explicitly the reviewer’s
    same-session independent assessment captured in private evidence; canonical bytes
    are freshly checked. No inferred publication-wide visual coverage.
- check_id: continuity
  name: Exact reviewed-input equality and native history
  status: passed
  required: true
  summary: All current science equals the final independently reviewed input; authentic
    inline history and sidecars agree. Private findings are not represented as canonical
    occurrences.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - canonical-continuity
  - private-lineage
- check_id: native
  name: Reviewer native corpus validation
  command: .venv/bin/scaleupmech validate
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Reviewer actual exit 0; 42 records validated.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - native
- check_id: full-suite
  name: Root full integration gate
  command: just check
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit 0; 42 records, 231 passed, 3 skipped, 7 subtests in 21.06
    s.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - full-suite
  scope_note: Explicitly attributed root execution after final record changes, inspected
    against exact terminal receipt. No hosted checks or later publication claimed.
- check_id: vendored
  name: Root governed-artifact gate
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit 0; all 22 governed artifacts match.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - vendored
evidence:
- evidence_id: primary-1
  kind: primary_source
  reference: https://doi.org/10.3390/ijms24087560
  locator: Section 4.1, Yeast Strain and Media Composition, first paragraph
  accessed_at: '2026-12-13T13:18:12.721947Z'
  support: supports
  summary: The source identifies Kluyveromyces marxianus WUT240 and states that it
    is deposited in the Warsaw University of Technology Yeast Collection (WUT YC).
    This record preserves that source-reported organism and strain. The collection
    deposit is article-attributed; no independently verified collection record, taxonomy
    crosswalk or synonym is asserted.
- evidence_id: primary-2
  kind: primary_source
  reference: https://doi.org/10.3390/ijms24087560
  locator: Section 4.3.1, 2-Phenylethanol Production in Two-Phase Batch Cultures in
    Shaking Flasks (Bioprocess I), sole paragraph; Section 2.1, second direct paragraph
  accessed_at: '2026-12-13T13:18:12.721947Z'
  support: supports
  summary: For Bioprocess I, an overnight SAB culture is diluted into 125 mL of WP25
    medium in a 300 mL Erlenmeyer flask at a reported 2% inoculum concentration. The
    flask cultures run for 48 h at 30 °C with shaking at 240 rpm, in triplicate. Rice
    oil is one tested second phase, added at a reported 20% (v/v) when OD600 is approximately
    0.8–1.0. The 300 mL label is the vessel size and 125 mL is the initial WP25 medium
    amount. No absolute inoculum, oil amount, working or final culture volume is calculated.
    The earlier 100 mL SAB seed flask is not a production condition.
- evidence_id: primary-3
  kind: primary_source
  reference: https://doi.org/10.3390/ijms24087560
  locator: Section 4.3.2, Bioprocess I in 4.8-L Laboratory Bioreactor Scale, both
    direct paragraphs; Section 2.2, first direct paragraph
  accessed_at: '2026-12-13T13:18:12.721947Z'
  support: supports
  summary: Bioprocess I uses 2.4 L of WP25 medium inoculated from an overnight SAB
    culture in a 4.8-L Applikon EZ-control bioreactor. The two reported settings are
    250 and 500 rpm; cultures run for 48 h at 30 °C and 0.80 vvm airflow. Rice oil
    at 20% (v/v) is added at OD600 approximately 0.8–1.0. The source reports pH, temperature
    and dissolved-oxygen control hardware, but the selected Methods paragraph gives
    no operating pH or DO setpoint. The 4.8-L vessel size and 2.4 L initial medium
    amount are distinct; no final Bioprocess I culture volume is stated here. Duplicate
    1 mL samples are described separately from the two stirring settings.
- evidence_id: primary-4
  kind: primary_source
  reference: https://doi.org/10.3390/ijms24087560
  locator: Actual Table 4, WP25 and SAB rows; Sections 4.3.1 and 4.3.2
  accessed_at: '2026-12-13T13:18:12.721947Z'
  support: supports
  summary: Table 4 defines WP25 as 25 g/L whey permeate, 5 g/L L-phe and tap water
    at pH 5.4. The SAB seed medium contains 5 g/L meat peptone, 5 g/L casein peptone
    and 20 g/L glucose at pH 5.6. These formulation pH values do not establish maintained
    culture pH. All three selected production cultures use WP25 and rice oil; the
    WP200 medium and separate ethanol-production cultures are outside this record.
- evidence_id: primary-5
  kind: primary_source
  reference: https://doi.org/10.3390/ijms24087560
  locator: Actual Table 1, Rice Oil column, 2-PEaq, 2-PEorg and 2-PEtot rows and caption;
    Section 2.1, paragraph beginning After determining; Section 4.6, Equation 1
  accessed_at: '2026-12-13T13:18:12.721947Z'
  support: supports
  summary: At 48 h, the rice-oil column in Table 1 reports 2-PEaq 1.82 ± 0.07 g/L,
    2-PEorg 4.36 ± 0.01 g/L and 2-PEtot 2.33 ± 0.04 g/L. Its caption identifies analyses
    in triplicate and mean ± SD. The aqueous and organic concentrations remain separate
    phase-specific assays; the total is the source calculation defined by Equation
    1. The control, linseed-oil and rapeseed-oil columns are not substituted for this
    selected rice-oil culture.
- evidence_id: primary-6
  kind: primary_source
  reference: https://doi.org/10.3390/ijms24087560
  locator: Actual Table 2, 250 rpm and 500 rpm columns, 2-PEaq, 2-PEorg and 2-PEtot
    rows and caption; Section 4.3.2, second direct paragraph; Section 4.6, Equation
    1
  accessed_at: '2026-12-13T13:18:12.721947Z'
  support: supports
  summary: 'For the 48 h rice-oil cultures, Table 2 reports at 250 rpm: 2-PEaq 1.02
    ± 0.17 g/L, 2-PEorg 2.84 ± 0.13 g/L and 2-PEtot 1.38 ± 0.03 g/L. At 500 rpm it
    reports 1.44 ± 0.07, 3.73 ± 0.01 and 1.90 ± 0.04 g/L, respectively. The caption
    identifies duplicate analyses and mean ± SD. The source does not establish two
    independent replicate reactor cultures for each setting. Phase-specific assays
    and source-calculated totals retain different evidence levels.'
- evidence_id: primary-7
  kind: primary_source
  reference: https://doi.org/10.3390/ijms24087560
  locator: Section 2.1, fourth direct paragraph beginning After determining, directing
    the flask results to Table 1; Section 2.2, first direct paragraph; Section 4.3.2,
    both direct paragraphs; actual Table 2; Section 4.5, Analytical Methods, first
    direct paragraph
  accessed_at: '2026-12-13T13:18:12.721947Z'
  support: supports
  summary: For flask cultures summarized in Table 1, Section 2.1 describes HPLC determination
    after 48 h, endpoint phase separation by centrifugation and extraction of 2-PE
    from the oils with acetonitrile. For the reactor experiments, Sections 2.2 and
    4.3.2 establish HPLC determination and Table 2 reports phase-specific concentrations,
    but those passages do not describe reactor-specific phase-separation or extraction
    preparation. Section 4.5 describes HPLC-DAD at 256 nm with a C18 column; its acetonitrile
    mobile phase does not establish the reactor sample-preparation procedure. Phase-specific
    measured concentrations remain distinct from the Equation 1 total calculation.
    Flask extraction volumes/recovery and the inspected HPLC calibration details remain
    unresolved.
- evidence_id: primary-8
  kind: primary_source
  reference: https://doi.org/10.3390/ijms24087560
  locator: Section 4.6, Calculations, actual Equation 1 and variable definitions after
    Equation 9; Tables 1 and 2, 2-PEtot rows; Section 2.2, second direct paragraph
  accessed_at: '2026-12-13T13:18:12.721947Z'
  support: supports
  summary: Equation 1 defines total 2-PE concentration as (2PEaq × Vaq + 2PEorg ×
    Vorg) / Vtot in g/L. Its definitions identify aqueous and oil phase concentrations
    and Vtot as total culture volume, but call both Vaq and Vorg the volume of the
    water phase. This internal volume-definition discrepancy is retained. Tables 1
    and 2 supply the reported totals; no phase volume, total or weighted result is
    reconstructed. The Results phrase total yield refers here to a concentration in
    g/L, not a newly inferred substrate-normalized yield.
- evidence_id: primary-9
  kind: primary_source
  reference: https://doi.org/10.3390/ijms24087560
  locator: Section 2.2, Efficient Management of Whey Permeate with K. marxianus WUT240
    Strain Is Possible in a Laboratory-Scale Bioreactor, both direct paragraphs; Tables
    1 and 2, selected rice-oil total rows; Sections 4.3.1 and 4.3.2
  accessed_at: '2026-12-13T13:18:12.721947Z'
  support: supports
  summary: 'Section 2.2 explicitly compares the first reactor setting with the flask
    result: total 2-PE concentration is 1.38 ± 0.03 versus 2.33 ± 0.04 g/L. Table
    2 identifies that first setting as 250 rpm. Both selected endpoints concern rice
    oil, WP25 and 48 h at 30 °C, but the flask and reactor differ in vessel geometry,
    shaking versus stirring, aeration, sampled replication and unspecified operating
    pH/DO. The source reports a directional reduction; no selected-pair significance
    test or volume-only causal effect is established. Its stated scale multiplier
    and percentage are not recalculated or used to infer missing volumes.'
- evidence_id: primary-10
  kind: primary_source
  reference: https://doi.org/10.3390/ijms24087560
  locator: Section 2.2, second direct paragraph, sentences beginning Therefore, in
    the subsequent experiments and This approach; Table 2, 2-PEtot row; Section 4.3.2
  accessed_at: '2026-12-13T13:18:12.721947Z'
  support: supports
  summary: The subsequent comparison in Section 2.2 is between the 250 and 500 rpm
    reactor settings at the same reported reactor size, medium, temperature, airflow
    and duration. The authors report an increase in 2PEtot from 1.38 ± 0.03 to 1.90
    ± 0.04 g/L. This is a same-scale process adjustment, retained as context rather
    than another scale transfer. It is not a directly reported flask-to-500 rpm pair.
    No pair-specific significance or causal conclusion beyond the described intervention
    is added.
- evidence_id: primary-11
  kind: primary_source
  reference: https://doi.org/10.3390/ijms24087560
  locator: Section 4.6, final direct paragraph; Tables 1 and 2 captions; Sections
    4.3.1 and 4.3.2
  accessed_at: '2026-12-13T13:18:12.721947Z'
  support: supports
  summary: Section 4.6 gives a general two-to-four analytical-repetition statement,
    mean ± SD and Student unpaired t-tests with p < 0.05 as the significance criterion.
    Table 1 more specifically gives triplicate analyses and Table 2 duplicate analyses.
    Section 4.3.1 separately reports triplicate flask cultures; Section 4.3.2 reports
    duplicate samples. The selected total-concentration comparisons have no separately
    assigned p value in these passages. Analytical repetition is not relabeled as
    independent reactor replication.
- evidence_id: primary-12
  kind: primary_source
  reference: https://doi.org/10.3390/ijms24087560
  locator: Actual Figure 2 and caption; Section 2.1, second and third direct paragraphs
  accessed_at: '2026-12-13T13:18:12.721947Z'
  support: supports
  summary: Actual Figure 2 shows OD600 growth trajectories for the oil treatments
    and oil-free control, with an arrow marking second-phase addition. The caption
    gives an initial OD600 of 0.15 for this flask growth experiment and addition at
    approximately 0.8–1.0. It is a growth plot, not a 2-PE concentration plot. No
    numerical endpoint, error-bar statistic or reactor starting density is extracted
    from the graphic.
- evidence_id: primary-13
  kind: primary_source
  reference: https://doi.org/10.3390/ijms24087560
  locator: Section 4.3.3, Fermentation of Lactose to Ethanol (Bioprocess II); Sections
    2.1–2.3; Figure 1 caption; Section 4.2
  accessed_at: '2026-12-13T13:18:12.721947Z'
  support: supports
  summary: The source separates 2-PE Bioprocess I from lactose-to-ethanol Bioprocess
    II. The explicitly reported 3 L final culture volume in Section 4.3.3 belongs
    to Bioprocess II, not the selected biphasic rice-oil cultures. Prior-strain results,
    tolerance screens, VOC profiles, the conceptual sequential-process scheme, downstream
    product claims and environmental or economic analyses are excluded from this cultivation
    record.
- evidence_id: coverage-rights
  kind: prior_review
  reference: .temp/oa-20261213/review-wut240-draft-initial.json
  locator: 'Exact captured independent private review: source rights, firsthand text/graphics
    coverage, original-source fingerprints and exclusions'
  accessed_at: '2026-12-13T14:02:37.185262Z'
  support: supports
  summary: The independent private review directly read primary XML sections 2.1/2.2/3/4.1/4.2/4.3.1–4.3.3/4.5/4.6/5,
    complete JATS Tables 1/2/4, Equation 1 and definitions after Equation 9, and all
    figure captions. Actual Figure 2 was visually viewed. Public XML SHA c3e07492bbab55b131d0afcac9a26257a86d4d32c218e71933146b84b96b2dc4
    was read at 13:18:12.721947Z; Figure 2 SHA 39f0d21702499fd6f789baa0e50e72b82a8e4ce42195cab968d7992c089e6262
    at 13:18:58.828760Z. These sources were in memory; no new acquisition or nonexistent
    local snapshot is claimed. Current assessment freshly verifies canonical equality
    and reuses that exact firsthand source coverage. Primary article XML permissions
    directly identify CC BY 4.0, copyright2023 by the authors and MDPI; the selected
    Figure 2 caption has no special exception. No collection website, licensed API
    or source-library operation was used.
- evidence_id: canonical-continuity
  kind: validation
  reference: .temp/oa-20261213/fungal-four-canonical-continuity-check.json
  locator: wut240 target entry and captured native input/history identities
  accessed_at: '2026-12-13T14:02:37.185262Z'
  support: supports
  summary: Fresh exact canonical SHA 9d6ddf7570aa22e30fa93f48b8fd7c7e500be87a71edd69e920e45ea3d975de1
    equals the independently reviewed final input in all science fields. 15 quantity
    checks and real-history native semantics pass. All inline history entries agree
    with their actual sidecars. Root receipts separately identify executor and authorship.
    Source originals were reaccessed unchanged where locally available; prior firsthand
    source coverage is explicitly reused.
- evidence_id: private-lineage
  kind: prior_review
  reference: .temp/oa-20261213/review-wut240-draft-assay-scope-resolved.json
  locator: Captured private assessments/corrections and present scientific input
  accessed_at: '2026-12-13T14:02:37.185262Z'
  support: context_only
  summary: Private F1 wut240-reactor-oil-sample-preparation-scope was resolved before
    CREATE. Initialc5a76ae5 and successor 47faf25c retain exact lineage. The canonical
    record preserves reactor HPLC while declining to inherit the flask-specific centrifugation/acetonitrile
    extraction procedure. No canonical defect occurrence or synthetic resolution is
    asserted. The author ledger describes its original prospective scope and is not
    substituted for the corrected input.
- evidence_id: native
  kind: validation
  reference: .temp/oa-20261213/fungal-four-forty-two-native.log
  locator: Reviewer .venv/bin/scaleupmech validate, actual exit0
  accessed_at: '2026-12-13T14:02:37.185262Z'
  support: supports
  summary: Fresh reviewer execution validates 42 records. This native check is reused
    across these four sequential reviews while exact scientific bytes are held; it
    does not establish other-record scientific support.
- evidence_id: full-suite
  kind: validation
  reference: .temp/oa-20261213/check-forty-two-corrected.log
  locator: Root execution, exact terminal receipt forty-two-corrected-gates-receipt.json;
    log hash32e999a6bf4ce026a799d0f7f5284cf66b9ad8e93d60390c7915f232f1ac85f5
  accessed_at: '2026-12-13T14:02:37.185262Z'
  support: supports
  summary: 'Actual root process exit 0 after all six CREATEs and both EDITs: 42 records,
    231 tests passed, 3 skipped, 7 subtests passed in 21.06 s. Reviewer inspected
    log and matching terminal receipt; this is attributed root execution, not a fresh
    reviewer full-suite run or hosted check.'
- evidence_id: vendored
  kind: validation
  reference: .temp/oa-20261213/check-vendored-forty-two-corrected.log
  locator: Root execution, same exact terminal receipt; log hashb1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
  accessed_at: '2026-12-13T14:02:37.185262Z'
  support: supports
  summary: 'Actual root process exit 0: all 22 governed artifacts match the pinned
    claw revision. Matching hash and actual exit are verified from root receipt; no
    hosted status or future validity is inferred.'
assessments:
- assessment_id: primary-1
  area: evidence
  topic: Retained source claim 1
  outcome: supported
  summary: The source identifies Kluyveromyces marxianus WUT240 and states that it
    is deposited in the Warsaw University of Technology Yeast Collection (WUT YC).
    This record preserves that source-reported organism and strain. The collection
    deposit is article-attributed; no independently verified collection record, taxonomy
    crosswalk or synonym is asserted.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - primary-1
- assessment_id: primary-2
  area: evidence
  topic: Retained source claim 2
  outcome: supported
  summary: For Bioprocess I, an overnight SAB culture is diluted into 125 mL of WP25
    medium in a 300 mL Erlenmeyer flask at a reported 2% inoculum concentration. The
    flask cultures run for 48 h at 30 °C with shaking at 240 rpm, in triplicate. Rice
    oil is one tested second phase, added at a reported 20% (v/v) when OD600 is approximately
    0.8–1.0. The 300 mL label is the vessel size and 125 mL is the initial WP25 medium
    amount. No absolute inoculum, oil amount, working or final culture volume is calculated.
    The earlier 100 mL SAB seed flask is not a production condition.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - primary-2
- assessment_id: primary-3
  area: evidence
  topic: Retained source claim 3
  outcome: supported
  summary: Bioprocess I uses 2.4 L of WP25 medium inoculated from an overnight SAB
    culture in a 4.8-L Applikon EZ-control bioreactor. The two reported settings are
    250 and 500 rpm; cultures run for 48 h at 30 °C and 0.80 vvm airflow. Rice oil
    at 20% (v/v) is added at OD600 approximately 0.8–1.0. The source reports pH, temperature
    and dissolved-oxygen control hardware, but the selected Methods paragraph gives
    no operating pH or DO setpoint. The 4.8-L vessel size and 2.4 L initial medium
    amount are distinct; no final Bioprocess I culture volume is stated here. Duplicate
    1 mL samples are described separately from the two stirring settings.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - primary-3
- assessment_id: primary-4
  area: evidence
  topic: Retained source claim 4
  outcome: supported
  summary: Table 4 defines WP25 as 25 g/L whey permeate, 5 g/L L-phe and tap water
    at pH 5.4. The SAB seed medium contains 5 g/L meat peptone, 5 g/L casein peptone
    and 20 g/L glucose at pH 5.6. These formulation pH values do not establish maintained
    culture pH. All three selected production cultures use WP25 and rice oil; the
    WP200 medium and separate ethanol-production cultures are outside this record.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - primary-4
- assessment_id: primary-5
  area: evidence
  topic: Retained source claim 5
  outcome: supported
  summary: At 48 h, the rice-oil column in Table 1 reports 2-PEaq 1.82 ± 0.07 g/L,
    2-PEorg 4.36 ± 0.01 g/L and 2-PEtot 2.33 ± 0.04 g/L. Its caption identifies analyses
    in triplicate and mean ± SD. The aqueous and organic concentrations remain separate
    phase-specific assays; the total is the source calculation defined by Equation
    1. The control, linseed-oil and rapeseed-oil columns are not substituted for this
    selected rice-oil culture.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - primary-5
- assessment_id: primary-6
  area: evidence
  topic: Retained source claim 6
  outcome: supported
  summary: 'For the 48 h rice-oil cultures, Table 2 reports at 250 rpm: 2-PEaq 1.02
    ± 0.17 g/L, 2-PEorg 2.84 ± 0.13 g/L and 2-PEtot 1.38 ± 0.03 g/L. At 500 rpm it
    reports 1.44 ± 0.07, 3.73 ± 0.01 and 1.90 ± 0.04 g/L, respectively. The caption
    identifies duplicate analyses and mean ± SD. The source does not establish two
    independent replicate reactor cultures for each setting. Phase-specific assays
    and source-calculated totals retain different evidence levels.'
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - primary-6
- assessment_id: primary-7
  area: evidence
  topic: Retained source claim 7
  outcome: supported
  summary: For flask cultures summarized in Table 1, Section 2.1 describes HPLC determination
    after 48 h, endpoint phase separation by centrifugation and extraction of 2-PE
    from the oils with acetonitrile. For the reactor experiments, Sections 2.2 and
    4.3.2 establish HPLC determination and Table 2 reports phase-specific concentrations,
    but those passages do not describe reactor-specific phase-separation or extraction
    preparation. Section 4.5 describes HPLC-DAD at 256 nm with a C18 column; its acetonitrile
    mobile phase does not establish the reactor sample-preparation procedure. Phase-specific
    measured concentrations remain distinct from the Equation 1 total calculation.
    Flask extraction volumes/recovery and the inspected HPLC calibration details remain
    unresolved.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - primary-7
- assessment_id: primary-8
  area: evidence
  topic: Retained source claim 8
  outcome: supported
  summary: Equation 1 defines total 2-PE concentration as (2PEaq × Vaq + 2PEorg ×
    Vorg) / Vtot in g/L. Its definitions identify aqueous and oil phase concentrations
    and Vtot as total culture volume, but call both Vaq and Vorg the volume of the
    water phase. This internal volume-definition discrepancy is retained. Tables 1
    and 2 supply the reported totals; no phase volume, total or weighted result is
    reconstructed. The Results phrase total yield refers here to a concentration in
    g/L, not a newly inferred substrate-normalized yield.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - primary-8
- assessment_id: primary-9
  area: evidence
  topic: Retained source claim 9
  outcome: supported
  summary: 'Section 2.2 explicitly compares the first reactor setting with the flask
    result: total 2-PE concentration is 1.38 ± 0.03 versus 2.33 ± 0.04 g/L. Table
    2 identifies that first setting as 250 rpm. Both selected endpoints concern rice
    oil, WP25 and 48 h at 30 °C, but the flask and reactor differ in vessel geometry,
    shaking versus stirring, aeration, sampled replication and unspecified operating
    pH/DO. The source reports a directional reduction; no selected-pair significance
    test or volume-only causal effect is established. Its stated scale multiplier
    and percentage are not recalculated or used to infer missing volumes.'
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - primary-9
- assessment_id: primary-10
  area: evidence
  topic: Retained source claim 10
  outcome: supported
  summary: The subsequent comparison in Section 2.2 is between the 250 and 500 rpm
    reactor settings at the same reported reactor size, medium, temperature, airflow
    and duration. The authors report an increase in 2PEtot from 1.38 ± 0.03 to 1.90
    ± 0.04 g/L. This is a same-scale process adjustment, retained as context rather
    than another scale transfer. It is not a directly reported flask-to-500 rpm pair.
    No pair-specific significance or causal conclusion beyond the described intervention
    is added.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - primary-10
- assessment_id: primary-11
  area: evidence
  topic: Retained source claim 11
  outcome: supported
  summary: Section 4.6 gives a general two-to-four analytical-repetition statement,
    mean ± SD and Student unpaired t-tests with p < 0.05 as the significance criterion.
    Table 1 more specifically gives triplicate analyses and Table 2 duplicate analyses.
    Section 4.3.1 separately reports triplicate flask cultures; Section 4.3.2 reports
    duplicate samples. The selected total-concentration comparisons have no separately
    assigned p value in these passages. Analytical repetition is not relabeled as
    independent reactor replication.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - primary-11
- assessment_id: primary-12
  area: evidence
  topic: Retained source claim 12
  outcome: supported
  summary: Actual Figure 2 shows OD600 growth trajectories for the oil treatments
    and oil-free control, with an arrow marking second-phase addition. The caption
    gives an initial OD600 of 0.15 for this flask growth experiment and addition at
    approximately 0.8–1.0. It is a growth plot, not a 2-PE concentration plot. No
    numerical endpoint, error-bar statistic or reactor starting density is extracted
    from the graphic.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - primary-12
- assessment_id: primary-13
  area: evidence
  topic: Retained source claim 13
  outcome: supported
  summary: The source separates 2-PE Bioprocess I from lactose-to-ethanol Bioprocess
    II. The explicitly reported 3 L final culture volume in Section 4.3.3 belongs
    to Bioprocess II, not the selected biphasic rice-oil cultures. Prior-strain results,
    tolerance screens, VOC profiles, the conceptual sequential-process scheme, downstream
    product claims and environmental or economic analyses are excluded from this cultivation
    record.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - primary-13
- assessment_id: provenance
  area: provenance
  topic: Canonical equality, authentic history and independent authorship
  outcome: supported
  summary: The bacterial agent authored both prospective inputs and made the bounded
    assay-scope correction. Root executed native CREATE with the author attribution.
    I authored neither scientific input nor native history; I independently read the
    public primary text, actual selected tables/Equation 1 and Figure 2, and reviewed
    the exact private correction. Private F1 wut240-reactor-oil-sample-preparation-scope
    was resolved before CREATE. Initialc5a76ae5 and successor 47faf25c retain exact
    lineage. The canonical record preserves reactor HPLC while declining to inherit
    the flask-specific centrifugation/acetonitrile extraction procedure. No canonical
    defect occurrence or synthetic resolution is asserted. The author ledger describes
    its original prospective scope and is not substituted for the corrected input.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - canonical-continuity
  - private-lineage
- assessment_id: source-scope
  area: scope
  topic: Primary coverage and rights limits
  outcome: supported
  summary: The independent private review directly read primary XML sections 2.1/2.2/3/4.1/4.2/4.3.1–4.3.3/4.5/4.6/5,
    complete JATS Tables 1/2/4, Equation 1 and definitions after Equation 9, and all
    figure captions. Actual Figure 2 was visually viewed. Public XML SHA c3e07492bbab55b131d0afcac9a26257a86d4d32c218e71933146b84b96b2dc4
    was read at 13:18:12.721947Z; Figure 2 SHA 39f0d21702499fd6f789baa0e50e72b82a8e4ce42195cab968d7992c089e6262
    at 13:18:58.828760Z. These sources were in memory; no new acquisition or nonexistent
    local snapshot is claimed. Current assessment freshly verifies canonical equality
    and reuses that exact firsthand source coverage. Primary article XML permissions
    directly identify CC BY 4.0, copyright2023 by the authors and MDPI; the selected
    Figure 2 caption has no special exception. No collection website, licensed API
    or source-library operation was used.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - coverage-rights
- assessment_id: checks
  area: schema
  topic: Native and attributed integration gates
  outcome: supported
  summary: Fresh reviewer native validation and the actual root full/vendored terminal
    receipts pass for these held scientific bytes; these checks do not replace primary-source
    review.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-wut240-biphasic-2pe-scale-transfer
  evidence_ids:
  - native
  - full-suite
  - vendored
findings: []
actions: []
limitations:
- Flask sample preparation is described in section 2.1; reactor-specific preparation
  remains unreported despite supported reactor HPLC.
- The source defines both Vaq and Vorg as water-phase volume despite separate aqueous/organic
  Equation 1 terms. No arithmetic repair, oil/working-volume calculation or substrate-yield
  denominator is introduced.
- Analytical triplicate/duplicate statements and duplicate reactor samples do not
  establish independent replicate reactors. Generic statistics are not a selected-pair
  p value.
- The independent private review directly read primary XML sections 2.1/2.2/3/4.1/4.2/4.3.1–4.3.3/4.5/4.6/5,
  complete JATS Tables 1/2/4, Equation 1 and definitions after Equation 9, and all
  figure captions. Actual Figure 2 was visually viewed. Public XML SHA c3e07492bbab55b131d0afcac9a26257a86d4d32c218e71933146b84b96b2dc4
  was read at 13:18:12.721947Z; Figure 2 SHA 39f0d21702499fd6f789baa0e50e72b82a8e4ce42195cab968d7992c089e6262
  at 13:18:58.828760Z. These sources were in memory; no new acquisition or nonexistent
  local snapshot is claimed. Current assessment freshly verifies canonical equality
  and reuses that exact firsthand source coverage.
- All source literals, units and denominators are retained without new ratios, conversions,
  graphic digitization or statistical reconstruction.
- The exact held working-tree source hashes are attested. Current HEAD identifies
  the committed base, not a claim that every reviewed working-tree record/update was
  already committed or remotely published.
- Root full/vendored process results are explicitly attributed. No hosted check, merge
  readiness, source sharing or other-record scientific verdict is asserted.
- Only this new immutable review bundle is saved; no native record/history, previous
  review, Git or source-library mutation is performed.
notes:
- Private F1 wut240-reactor-oil-sample-preparation-scope was resolved before CREATE.
  Initialc5a76ae5 and successor 47faf25c retain exact lineage. The canonical record
  preserves reactor HPLC while declining to inherit the flask-specific centrifugation/acetonitrile
  extraction procedure. No canonical defect occurrence or synthetic resolution is
  asserted. The author ledger describes its original prospective scope and is not
  substituted for the corrected input.
- Private source ledgers retain author/historical scopes. This review relies on independent
  firsthand source assessment and exact final-input equality, not merely the author’s
  claim of source support.
tags:
- independent
- canonical
- wut240
- bounded-source-coverage
```
