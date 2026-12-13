# Independent canonical source review: Aspergillus oryzae III3-5C-1 RML activity scale transfer

- Review: 20261213T182924Z-iii3-5c1-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T18:29:11.437845Z
- Finished UTC: 2026-12-13T18:29:24.316243Z
- Reviewer: Codex review_yanglinensis review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The selected III3-5C-1 5 L/50 L cultures retain three volume observations and 320.0/550.4 U/mL activity endpoints at the source 144 h clock, including the alternate 550.0 report, assay-unit and replication gaps. The corrected source-reported 72% activity increase is explicitly separated from 56% protein and supports the qualified directional comparison. No new canonical finding.

## Scope And Provenance

Complete retained science of one exact canonical record: two observed conditions, 5 quantities, two measurements, 1 comparison objects, ten distinct evidence objects and 46 placements, all limitations/gaps and sole CREATE.

Selection: Exact canonical SHA256 233a3f56a55d5b5b39b47eb998b253dc415f108344149a77c9780f6e90a636f4 at held Git base d40090aa4a495828dbee829b343ef288013d85be; independently reviewed private science with fresh native equality and source hash verification.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d40090aa4a495828dbee829b343ef288013d85be.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer | data/scale_transfers/aspergillus-oryzae-iii3-5c1-rml-scale-transfer.yaml | maintained | Aspergillus oryzae III3-5C-1 RML activity scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent complete retained-source assessment with explicit reused scope | passed | True | ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer | The selected III3-5C-1 5 L/50 L cultures retain three volume observations and 320.0/550.4 U/mL activity endpoints at the source 144 h clock, including the alternate 550.0 report, assay-unit and replication gaps. The corrected source-reported 72% activity increase is explicitly separated from 56% protein and supports the qualified directional comparison. |
| Fresh full native equality, CREATE and inspection capture | passed | True | ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer | All 5 complete quantities and all scientific fields equal the independently reviewed final private input; 56 exact inputs captured. |
| Reviewer native corpus validation | passed | True | ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer | Reviewer executed the native validator successfully on 76 records. |
| Root full integration gate | passed | True | ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer | Root terminal exit 0; 76 records, 231 passed, 3 skipped, 7 subtests in 24.49 s. |
| Root governed-artifact gate | passed | True | ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer | Root terminal exit 0; reviewer inspected the log confirming 22 governed artifacts. |

## Scientific And Domain Assessments

### Retained claim 1

identity: supported. Targets: ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer.

The paper identifies original Aspergillus oryzae CGMCC18825 separately from the high-yield A. oryzae labelled CGMCC3.16200 (III3-5C-1), obtained by ARTP mutagenesis. Results selects III3-5C-1 for the 5 L verification and subsequent 50 L scale-up. This record preserves that paper attribution; it does not establish an independently verified collection deposit, detailed genotype or equivalence between the two CGMCC identifiers. Rhizomucor miehei names the lipase source, not the cultivated host in these selected runs.

### Retained claim 2

evidence: supported. Targets: ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer.

Section 2.1 identifies a 5 L bioreactor and explicitly states an initial working volume of 2.5 L, with a separately reported 10% inoculum. It also identifies a 50 L bioreactor but does not separately state its working fill. The 5 L and 50 L equipment designations are retained without imposing an unstated nominal-versus-filled role; 2.5 L is specifically the initial working volume. No absolute inoculum, final fill or scale ratio is calculated. The 250 mL flask/50 mL working amount belongs to the separate flask protocol and is not assigned to either selected reactor culture.

### Retained claim 3

evidence: supported. Targets: ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer.

The selected mutant verifies the optimized nitrogen-supply and agitation strategy. The 5 L protocol states 28 °C for 144 h, 1 vvm, initial agitation 300 rpm and samples every 24 h. Section 2.2 describes 10% initial nitrogen source (3 g/L), remaining nitrogen fed intermittently, and the optimized Mode 2 agitation schedule. Figure A1 shows an experimental schedule; the figure label Model 2 is not a computational prediction. Section 2.1 describes the 50 L medium, sterilization, cultivation conditions and process control as similar to 5 L, and Section 3.4 reports a 144 h cultivation. Similar does not establish every setting or feed amount as identical: the 150 mL feeding aliquot from the optimization protocol is not assigned to 50 L. Actual Figure 6E and Appendix Figure A1 show the respective agitation schedules.

### Retained claim 4

evidence: supported. Targets: ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer.

The base fermentation medium contains corn dextrin, soybean peptone, yeast extract, defoamer and phosphate/magnesium salts. Nitrogen supply was modified to establish the selected strategy, with 10% (3 g/L) reported initially and the remainder supplied intermittently. The source calls the 50 L medium and process control similar to those at 5 L. This record preserves the staged supply without calculating a combined nitrogen concentration, imposing identical feed volumes across scales or treating the unmodified base recipe as the final optimized formulation.

### Retained claim 5

evidence: supported. Targets: ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer.

RML activity was experimentally assayed on diluted fermentation supernatant with p-nitrophenyl palmitate, a boiled sample blank, a 37 °C reaction for 15 min and absorbance at 410 nm. Section 2.3 describes three parallel assays. These U/mL values are empirical enzymatic activities, not protein mass concentrations or model predictions. The inspected activity Methods does not define one catalytic U or give a complete activity-conversion equation; the cited Wang (2012) thesis was not inspected. Section 2.5 separately calculates total RML activity from activity and working volume; that total and any inferred fill are excluded.

### Retained claim 6

evidence: supported. Targets: ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer.

Section 3.3 gives final RML activity of 320.0 U/mL for III3-5C-1 in the 5 L bioreactor. The 5 L Methods specifies 144 h, and actual Figure 5B shows the selected high-yield strain time series with the original strain separately identified. The exact activity comes from the prose; no graph value is digitized. The caption defines mean ± SD with n = 3 per group and timepoint, and visible error bars are present, but no numeric SD accompanies this selected prose value. The stated increase over the original strain is a within-scale strain comparison and is not reused as the scale-transfer effect.

### Retained claim 7

evidence: supported. Targets: ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer.

Section 3.4 gives RML activity of 550.4 U/mL after 144 h in the 50 L bioreactor using the selected high-yield strain. Actual Figure 6A is the 50 L activity profile and shows error bars; the exact retained value comes from prose. Abstract, Discussion and Conclusion instead report 550.0 U/mL. The record retains 550.4 from the scale-up Results and records the alternate 550.0 without rounding one into the other or adding a third measurement. The Figure 6 caption defines mean ± SD, n = 3 per group and timepoint; no numeric SD is supplied beside the selected Results value.

### Retained claim 8

evidence: supported. Targets: ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer.

Section 2.5 states triplicate experiments and mean values with standard deviations, with one-way ANOVA followed by Duncan analysis at p = 0.05. Figure 5 and Figure 6 captions specify n = 3 per group and timepoint; Section 2.3 separately states three parallel activity assays. The source does not clearly separate the independent full-reactor run count from analytical parallels for the retained two means. Actual Figure 6 places cross-scale significance symbols on pellet concentration/diameter panels C/D; those symbols are not transferred to the activity endpoint in panel A. No numerical error interval or cross-scale activity significance is inferred.

### Retained claim 9

evidence: supported. Targets: ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer.

Section 3.4 explicitly compares the selected high-yield strain after scale-up with the 5 L result and reports 72% higher RML activity at 50 L. The percentage is attributed to the authors and is not recalculated here; the adjacent 56% increase concerns protein concentration. Both selected endpoints belong to actual 144 h reactor cultivations using the verified morphology-control strategy. The paper describes the medium/control as similar and discusses different pellet characteristics and oxygen-uptake profiles. Its suggestion that oxygen supply and shear could improve morphology remains an author interpretation; no measured shear difference or isolated vessel-volume cause is established here. The observed directional comparison is retained without a new ratio, equivalence claim or unreported activity hypothesis test.

### Retained claim 10

evidence: supported. Targets: ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer.

The record excludes original-strain flask and bioreactor optimization, mutant flask screening/subculture comparisons, protein and biomass concentrations, pellet metrics, OUR, total activity and their derived fold changes as native measurements. In particular, effective final working-volume observations for original-strain optimization are not transferred to the selected mutant or the 50 L culture. Neither the source labels Mode/Model 1/2 nor its qualitative scale-up interpretation establish a simulated cultivation.

### Full retained source coverage with honest reuse

evidence: supported. Targets: ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer.

The selected III3-5C-1 5 L/50 L cultures retain three volume observations and 320.0/550.4 U/mL activity endpoints at the source 144 h clock, including the alternate 550.0 report, assay-unit and replication gaps. The corrected source-reported 72% activity increase is explicitly separated from 56% protein and supports the qualified directional comparison.

This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view.

### Immutable pre-CREATE assessment and correction boundaries

provenance: supported. Targets: ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer.

The original private input and needs_curation initial remain immutable. Private issue52/F1 iii3-5c1-reported-activity-increase was resolved by a separate four-string input and exact private successor before CREATE. That successor inherits the initial retained-source scope and rechecks the 72% activity attribution separately from 56% protein. All five complete quantities and unrelated fields were preserved. This first canonical review has no new finding or fabricated canonical previous_occurrences ancestry.

### Authentic CREATE and unchanged source-scientific payload

provenance: supported. Targets: ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer.

The fungal agent authored both the original scientific input and separate four-string private correction; root operated the native CREATE writer. This reviewer authored neither scientific version nor history. I independently reviewed the complete retained source and separately rechecked the private correction. Those are source assessments, not an independent audit of my own report artifacts; a separate artifact auditor remains required. The CREATE sidecar, inline event and actual --apply execution agree; no stale dry-run-only prose is present.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | https://doi.org/10.3390/bioengineering9110610; Section 2.1 first paragraph, p. 2; Section 3.3 selection paragraph, p. 8; Section 3.4 first paragraph, p. 9; Introduction and title. | supports | The paper identifies original Aspergillus oryzae CGMCC18825 separately from the high-yield A. oryzae labelled CGMCC3.16200 (III3-5C-1), obtained by ARTP mutagenesis. Results selects III3-5C-1 for the 5 L verification and subsequent 50 L scale-up. This record preserves that paper attribution; it does not establish an independently verified collection deposit, detailed genotype or equivalence between the two CGMCC identifiers. Rhizomucor miehei names the lipase source, not the cultivated host in these selected runs. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-2 | https://doi.org/10.3390/bioengineering9110610; Section 2.1 shake-flask and bioreactor protocol, pp. 2–3, especially the initial-working-volume sentence on p. 2; Sections 3.3–3.4, pp. 8–10. | supports | Section 2.1 identifies a 5 L bioreactor and explicitly states an initial working volume of 2.5 L, with a separately reported 10% inoculum. It also identifies a 50 L bioreactor but does not separately state its working fill. The 5 L and 50 L equipment designations are retained without imposing an unstated nominal-versus-filled role; 2.5 L is specifically the initial working volume. No absolute inoculum, final fill or scale ratio is calculated. The 250 mL flask/50 mL working amount belongs to the separate flask protocol and is not assigned to either selected reactor culture. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-3 | https://doi.org/10.3390/bioengineering9110610; Sections 2.1–2.2, pp. 2–3; Section 3.2.2, pp. 7–8; Section 3.3, pp. 8–9; Section 3.4 paragraph, pp. 9–10; actual Figure 6E, p. 10, and Appendix Figure A1, p. 12. | supports | The selected mutant verifies the optimized nitrogen-supply and agitation strategy. The 5 L protocol states 28 °C for 144 h, 1 vvm, initial agitation 300 rpm and samples every 24 h. Section 2.2 describes 10% initial nitrogen source (3 g/L), remaining nitrogen fed intermittently, and the optimized Mode 2 agitation schedule. Figure A1 shows an experimental schedule; the figure label Model 2 is not a computational prediction. Section 2.1 describes the 50 L medium, sterilization, cultivation conditions and process control as similar to 5 L, and Section 3.4 reports a 144 h cultivation. Similar does not establish every setting or feed amount as identical: the 150 mL feeding aliquot from the optimization protocol is not assigned to 50 L. Actual Figure 6E and Appendix Figure A1 show the respective agitation schedules. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-4 | https://doi.org/10.3390/bioengineering9110610; Section 2.1 initial medium and 50 L protocol, pp. 2–3; Section 2.2 nitrogen-supply optimization, p. 3; Sections 3.3–3.4 strategy verification, pp. 8–10. | supports | The base fermentation medium contains corn dextrin, soybean peptone, yeast extract, defoamer and phosphate/magnesium salts. Nitrogen supply was modified to establish the selected strategy, with 10% (3 g/L) reported initially and the remainder supplied intermittently. The source calls the 50 L medium and process control similar to those at 5 L. This record preserves the staged supply without calculating a combined nitrogen concentration, imposing identical feed volumes across scales or treating the unmodified base recipe as the final optimized formulation. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-5 | https://doi.org/10.3390/bioengineering9110610; Section 2.3 first paragraph, p. 3; Section 2.5 Equation (1) and working-volume definition, p. 4; reference 24, p. 13. | supports | RML activity was experimentally assayed on diluted fermentation supernatant with p-nitrophenyl palmitate, a boiled sample blank, a 37 °C reaction for 15 min and absorbance at 410 nm. Section 2.3 describes three parallel assays. These U/mL values are empirical enzymatic activities, not protein mass concentrations or model predictions. The inspected activity Methods does not define one catalytic U or give a complete activity-conversion equation; the cited Wang (2012) thesis was not inspected. Section 2.5 separately calculates total RML activity from activity and working volume; that total and any inferred fill are excluded. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-6 | https://doi.org/10.3390/bioengineering9110610; Section 3.3 paragraph following Figure 5, p. 9; Section 2.1 144 h protocol, p. 2; actual Figure 5B and full caption, p. 9; Conclusions, p. 11. | supports | Section 3.3 gives final RML activity of 320.0 U/mL for III3-5C-1 in the 5 L bioreactor. The 5 L Methods specifies 144 h, and actual Figure 5B shows the selected high-yield strain time series with the original strain separately identified. The exact activity comes from the prose; no graph value is digitized. The caption defines mean ± SD with n = 3 per group and timepoint, and visible error bars are present, but no numeric SD accompanies this selected prose value. The stated increase over the original strain is a within-scale strain comparison and is not reused as the scale-transfer effect. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-7 | https://doi.org/10.3390/bioengineering9110610; Section 3.4 first paragraph, pp. 9–10, with 550.4 and 144 h on p. 9; actual Figure 6A and full caption, p. 10; alternate 550.0 in Abstract, p. 1, Discussion, p. 11, and Conclusions, p. 11. | supports | Section 3.4 gives RML activity of 550.4 U/mL after 144 h in the 50 L bioreactor using the selected high-yield strain. Actual Figure 6A is the 50 L activity profile and shows error bars; the exact retained value comes from prose. Abstract, Discussion and Conclusion instead report 550.0 U/mL. The record retains 550.4 from the scale-up Results and records the alternate 550.0 without rounding one into the other or adding a third measurement. The Figure 6 caption defines mean ± SD, n = 3 per group and timepoint; no numeric SD is supplied beside the selected Results value. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-8 | https://doi.org/10.3390/bioengineering9110610; Section 2.3 activity assay, p. 3; Section 2.5 final paragraph, p. 4; actual Figure 5B/full caption, p. 9, and Figure 6A/C/D/full caption, p. 10. | supports | Section 2.5 states triplicate experiments and mean values with standard deviations, with one-way ANOVA followed by Duncan analysis at p = 0.05. Figure 5 and Figure 6 captions specify n = 3 per group and timepoint; Section 2.3 separately states three parallel activity assays. The source does not clearly separate the independent full-reactor run count from analytical parallels for the retained two means. Actual Figure 6 places cross-scale significance symbols on pellet concentration/diameter panels C/D; those symbols are not transferred to the activity endpoint in panel A. No numerical error interval or cross-scale activity significance is inferred. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-9 | https://doi.org/10.3390/bioengineering9110610; Section 3.4 paragraph spanning pp. 9–10; Section 3.3 activity paragraph, p. 9; Section 2.1 final protocol sentence, p. 3; actual Figure 5B, p. 9, and Figure 6A/C–F, p. 10. | supports | Section 3.4 explicitly compares the selected high-yield strain after scale-up with the 5 L result and reports 72% higher RML activity at 50 L. The percentage is attributed to the authors and is not recalculated here; the adjacent 56% increase concerns protein concentration. Both selected endpoints belong to actual 144 h reactor cultivations using the verified morphology-control strategy. The paper describes the medium/control as similar and discusses different pellet characteristics and oxygen-uptake profiles. Its suggestion that oxygen supply and shear could improve morphology remains an author interpretation; no measured shear difference or isolated vessel-volume cause is established here. The observed directional comparison is retained without a new ratio, equivalence claim or unreported activity hypothesis test. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| source-10 | https://doi.org/10.3390/bioengineering9110610; Sections 3.1–3.3 and Tables 1–4, pp. 4–9; Section 2.5 Equation (1), p. 4; Figure 5A/C/D, p. 9; Figure 6B–F, p. 10; Appendix Figure A1, p. 12; Conclusions, p. 11. | supports | The record excludes original-strain flask and bioreactor optimization, mutant flask screening/subculture comparisons, protein and biomass concentrations, pellet metrics, OUR, total activity and their derived fold changes as native measurements. In particular, effective final working-volume observations for original-strain optimization are not transferred to the selected mutant or the 50 L culture. Neither the source labels Mode/Model 1/2 nor its qualitative scale-up interpretation establish a simulated cultivation. This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view. |
| private-1 | .temp/oa-20261213/review-iii3-5c1-draft-initial.json; Preserved private assessment, exact target, scope, limitations and findings | context_only | The original private input and needs_curation initial remain immutable. Private issue52/F1 iii3-5c1-reported-activity-increase was resolved by a separate four-string input and exact private successor before CREATE. That successor inherits the initial retained-source scope and rechecks the 72% activity attribution separately from 56% protein. All five complete quantities and unrelated fields were preserved. This first canonical review has no new finding or fabricated canonical previous_occurrences ancestry. Original completion: 2026-12-13T17:46:07.710060Z |
| private-2 | .temp/oa-20261213/review-iii3-5c1-draft-reported-increase-resolved.json; Preserved private assessment, exact target, scope, limitations and findings | context_only | The original private input and needs_curation initial remain immutable. Private issue52/F1 iii3-5c1-reported-activity-increase was resolved by a separate four-string input and exact private successor before CREATE. That successor inherits the initial retained-source scope and rechecks the 72% activity attribution separately from 56% protein. All five complete quantities and unrelated fields were preserved. This first canonical review has no new finding or fabricated canonical previous_occurrences ancestry. Original completion: 2026-12-13T17:54:40.325163Z |
| continuity | .temp/oa-20261213/iii3-5c1-canonical-v2-continuity-proof.json; Exact native/private quantities, source/receipt rehash and CREATE identity | supports | The fungal agent authored both the original scientific input and separate four-string private correction; root operated the native CREATE writer. This reviewer authored neither scientific version nor history. I independently reviewed the complete retained source and separately rechecked the private correction. Those are source assessments, not an independent audit of my own report artifacts; a separate artifact auditor remains required. The original private input and needs_curation initial remain immutable. Private issue52/F1 iii3-5c1-reported-activity-increase was resolved by a separate four-string input and exact private successor before CREATE. That successor inherits the initial retained-source scope and rechecks the 72% activity attribution separately from 56% protein. All five complete quantities and unrelated fields were preserved. This first canonical review has no new finding or fabricated canonical previous_occurrences ancestry. |
| native | .temp/oa-20261213/iii3-5c1-canonical-v2-native-check.json; Reviewer actual native validator receipt | supports | Actual reviewer exit 0, 76 native records validated. This deterministic scope is not a 76-paper assessment. |
| search | .temp/oa-20261213/iii3-5c1-canonical-v2-prior-search.json; Exact target-ID search before first canonical save | supports | No earlier canonical occurrence found in the stated ignored-inclusive scope; private findings remain context. |
| gates | .temp/oa-20261213/seventy-six-gates-terminal-receipt.json; Root actual terminal receipts and inspected exact logs | supports | Root execution, reviewer inspects exact terminal receipts/logs; 76 records/102 histories/121 bundles at gate start, 231 passed, 3 skipped, 7 subtests, 24.49 s; 22 governed artifacts. |

## Limits And Additional Notes

- III3-5C-1 and CGMCC3.16200 are retained as the paper labels for the selected high-yield A. oryzae. Original CGMCC18825 is a separate source-labelled strain. No independent collection identity, genotype, deposit relationship or taxonomy synonym was established.
- The paper gives 5 L and 50 L bioreactor designations and explicitly gives 2.5 L as the initial working volume in 5 L. No separate working fill is stated for 50 L in the retained Methods, and no fill ratio, absolute inoculum amount or final volume is reconstructed.
- The selected strategy modifies the base nitrogen recipe and agitation. The 50 L Methods says conditions/control were similar to 5 L; that does not prove identical media, feed aliquots or all operating settings. The smaller-protocol 150 mL feed amount is not assigned to the larger reactor.
- The retained endpoint is an experimental supernatant lipase activity in U/mL. The main Methods describes the p-NPP assay but does not define one U or its full conversion equation; the referenced Wang2012 thesis was not independently read. No catalytic-unit definition, protein-mass conversion or purified-product titer is invented.
- Results Section 3.4 gives 550.4 U/mL at 144 h, while Abstract, Discussion and Conclusion give 550.0 U/mL. Both source formulations are preserved; the Results value is the selected quantity.
- General triplicate, caption n = 3 and three-parallel assay statements are separately retained. They do not unambiguously establish three independent full-reactor runs for each selected mean. Figures have error bars, but numeric SDs are not provided beside the selected prose values and are not digitized.
- The source explicitly describes higher activity at 50 L, supporting a directional observed comparison. Figure 6 significance marks concern morphology panels; no cross-scale activity significance, equivalence or isolated volume effect is inferred. The proposed oxygen/shear explanation remains attributed interpretation.
- Original-strain optimization and mutant flask screening are not additional conditions in this selected reactor pair. Total activity, final-volume observations, protein/DCW, pellet, OUR and within-scale strain ratios remain excluded from native measurements.
- This record covers the retained cultivation pair and its supporting passages/figures, not a comprehensive validation of every claim, cited study or ancillary endpoint in the publication.
- Own original PDF main text pp. 1–12 and reference-list pp. 13–14, bounded re-reads after truncated combined outputs. Personally viewed actual original full-page renders of Figure 5 p. 9, Figure 6 p. 10 and Appendix A1/A2 p. 12. Tables 1–4 were read as text for exclusion/cohort context; unselected earlier graphics and cited external works were not independently investigated.
- The lossless target-read checkpoint records 17:40:30Z. Earlier source checks and individual page opens occurred in this same review session but were not separately clock-instrumented; completion/proof times are actual script timestamps.
- The original private input and needs_curation initial remain immutable. Private issue52/F1 iii3-5c1-reported-activity-increase was resolved by a separate four-string input and exact private successor before CREATE. That successor inherits the initial retained-source scope and rechecks the 72% activity attribution separately from 56% protein. All five complete quantities and unrelated fields were preserved. This first canonical review has no new finding or fabricated canonical previous_occurrences ancestry.
- This evidence reuses my own earlier independent full retained-source assessment and, for III3-5C-1, its bounded four-string successor. Current source bytes and whole native equality were freshly checked. The access timestamp marks this canonical reuse/verification, not a second full-paper read or a claim of instrumented times for every earlier page view.
- Source access and registration attempts remain preserved in captured private reports/receipts. Existing durable registration and pending publication are not reported as completed sharing. No new library operation was performed for this review.
- Full coverage denotes all retained record claims, not every source experiment or referenced work. No new numeric calculations, graphic digitization or independent taxonomy mapping.
- This reviewer authored the prior/current review artifacts but neither the scientific input nor its correction. Root or another agent must separately audit these report artifacts; this report does not self-certify artifact independence.
- Root executed completed full/vendored gates; reviewer executed native validation and inspect. Later helper validate/save/check outcomes are not pre-attested here.
- No existing scientific record, history, review or source was edited. This report is not claimed committed, pushed or hosted-validated.
- The first PLU-D helper inspect failed on an absolute builder input path before saving any report. The original builder and failed inspect/native receipts are preserved; this version uses a repository-relative builder capture and separate v2 output names. This is invocation provenance, not a source finding.
- Fresh bounded original-text spotchecks of III3 p.9 and PLU-D printed p.760 are preserved in the captured preparation attestation; earlier full retained-source and graphical coverage is reused.
- The original private input and needs_curation initial remain immutable. Private issue52/F1 iii3-5c1-reported-activity-increase was resolved by a separate four-string input and exact private successor before CREATE. That successor inherits the initial retained-source scope and rechecks the 72% activity attribution separately from 56% protein. All five complete quantities and unrelated fields were preserved. This first canonical review has no new finding or fabricated canonical previous_occurrences ancestry.
- Native input differs from the reviewed final private input only in authentic CREATE history.
- Source view times before private completion were not individually instrumented; this report retains that limitation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T182924Z-iii3-5c1-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: 'Independent canonical source review: Aspergillus oryzae III3-5C-1 RML activity
  scale transfer'
started_at: '2026-12-13T18:29:11.437845Z'
finished_at: '2026-12-13T18:29:24.316243Z'
reviewer:
  identity: Codex review_yanglinensis review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The fungal agent authored both the original scientific input
    and separate four-string private correction; root operated the native CREATE writer.
    This reviewer authored neither scientific version nor history. I independently
    reviewed the complete retained source and separately rechecked the private correction.
    Those are source assessments, not an independent audit of my own report artifacts;
    a separate artifact auditor remains required.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The selected III3-5C-1 5 L/50 L cultures retain three volume observations
  and 320.0/550.4 U/mL activity endpoints at the source 144 h clock, including the
  alternate 550.0 report, assay-unit and replication gaps. The corrected source-reported
  72% activity increase is explicitly separated from 56% protein and supports the
  qualified directional comparison. No new canonical finding.
source:
  git_revision: d40090aa4a495828dbee829b343ef288013d85be
  state: working_tree
  inputs:
  - path: .temp/oa-20261213/acquire_iii3_5c1_source_v2.py
    sha256: 8d61b79c1f2f68a78ca05c164b717930e7d43e4e4b453947ed7d5f11d8e2f658
    role: context
  - path: .temp/oa-20261213/acquire_iii3_5c1_source_v3.py
    sha256: 9af5611caec3418591b79645f44c8683e7839c710928c7c36916d3e2db9b54e8
    role: context
  - path: .temp/oa-20261213/aspergillus-oryzae-iii3-5c1-rml-scale-transfer-reported-increase.json
    sha256: f23ebbdefc027345a759865a2eda30abb030e027797382ba0c2a77719b941b9a
    role: context
  - path: .temp/oa-20261213/aspergillus-oryzae-iii3-5c1-rml-scale-transfer.json
    sha256: b2e8ce56cb8d8610ea93331b9f2c82df205489699700b2b53412a8c103566d03
    role: context
  - path: .temp/oa-20261213/build_iii3_5c1_private.py
    sha256: 8c2a2f479fa6dabbabd459ec03b6f40c92efb43cfe9568310f05e012cfb0ee7d
    role: context
  - path: .temp/oa-20261213/build_iii3_5c1_private_v2.py
    sha256: 7bd4bf1ed4473b89b76ba208db69ee99063de7541353b6fe317925a4a6ac3e6d
    role: context
  - path: .temp/oa-20261213/check-seventy-six.log
    sha256: 043cb080fc75f2720fb50fc6e213702a610d2dce58e170f026caf3f7f444f227
    role: context
  - path: .temp/oa-20261213/check-vendored-seventy-six.log
    sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
    role: context
  - path: .temp/oa-20261213/correct_iii3_5c1_reported_increase.py
    sha256: ad23ee4190f20f84f171185de65360c078879b81e5f1aa5df5befa40f3e01515
    role: context
  - path: .temp/oa-20261213/iii3-5c1-author-handoff.json
    sha256: f5b0e60976e852c05bb583163e1ae078221934a72f3bb8036e1d2c01307b0de7
    role: context
  - path: .temp/oa-20261213/iii3-5c1-canonical-v2-continuity-proof.json
    sha256: d19482ba059ade90a7365005b4d63a48b91df035588e3262258a09b69ac00f8c
    role: context
  - path: .temp/oa-20261213/iii3-5c1-canonical-v2-native-check.json
    sha256: c4b8ba86412d64bb5ea8a186a643452b97a25020298165ae390b8f912be70559
    role: context
  - path: .temp/oa-20261213/iii3-5c1-canonical-v2-prior-search.json
    sha256: 98fc009dc5281c9eacdaa617d8f4999bf89a0cb76f7c77eb74d4d4b872d05201
    role: context
  - path: .temp/oa-20261213/iii3-5c1-independent-lossless-input.json
    sha256: 2e3c2ae73fde05380b08e54c67feead970995d65e6aee79c583c005199cf589b
    role: context
  - path: .temp/oa-20261213/iii3-5c1-library-get-diagnostic.json
    sha256: 9153ad61af5884229aff2d2b10d7dca20c81e7d9ce70e601e5f34e49ee352eb5
    role: context
  - path: .temp/oa-20261213/iii3-5c1-library-get-receipt.json
    sha256: 0b8c45cda856e5365eb485d0d26fcb0bdb3849ec2335ddfef593952e05c5f113
    role: context
  - path: .temp/oa-20261213/iii3-5c1-library-ingest-receipt.json
    sha256: 2cf6ec31e919faeb83973a819444162f84491a746aeac9efa7465d7b3be9508d
    role: context
  - path: .temp/oa-20261213/iii3-5c1-native-apply-v2-receipt.json
    sha256: 92a811b926ce1559881c7509174f9d57b8408043dc02be59b7f2ddf2178c05b3
    role: context
  - path: .temp/oa-20261213/iii3-5c1-native-apply-v2.log
    sha256: d52ff15327e1ab0d47d01e09432857a0567c26473332924f3e09f5bc4c9b9112
    role: context
  - path: .temp/oa-20261213/iii3-5c1-native-dryrun-v2-receipt.json
    sha256: 2734ba0828093f79ef7dacb97829605d9ae5106c52dd911152b6c666817c0a43
    role: context
  - path: .temp/oa-20261213/iii3-5c1-native-dryrun-v2.log
    sha256: 203d060fd1ac87daeb8fae098597a5b7529549d4cbb1e3710d12c7cc20ed2f9e
    role: context
  - path: .temp/oa-20261213/iii3-5c1-private-author-validation.json
    sha256: 10a9b6b717dd3a25b45cbfc0a46972a95b3fc3cbaac6ed026b3a7bcdb9fb7374
    role: context
  - path: .temp/oa-20261213/iii3-5c1-public-acquisition-v3.json
    sha256: a538fafcb06827e4c0dd9d5dd3e01a3c0d060ce18d450e7c29d950ec6c537cde
    role: context
  - path: .temp/oa-20261213/iii3-5c1-public-acquisition.json
    sha256: b9c49d16265dd6bfae3aecb022f554515bd49ccd28e2e8e225c3f97c2858d115
    role: context
  - path: .temp/oa-20261213/iii3-5c1-reported-increase-addendum.md
    sha256: e365db6f5da0de6d5f3d21ded293cccfe9c84aa03de99f0a4c9d776d63330750
    role: context
  - path: .temp/oa-20261213/iii3-5c1-reported-increase-author-handoff.json
    sha256: d7308c9c5fac4caa03abc74d082e7abb9b556404b040a4164059f60feddfb6f4
    role: context
  - path: .temp/oa-20261213/iii3-5c1-reported-increase-private-delta.json
    sha256: 49897da41867df274e8b69c966b568b78341c495e2bf077337cb77c018622bdf
    role: context
  - path: .temp/oa-20261213/iii3-5c1-root-private-successor-integration.json
    sha256: 3e71fe6de0c63a5007edc2fe3a2e4e64a0169f62c4d82be2905cf6e46c358e3e
    role: context
  - path: .temp/oa-20261213/iii3-5c1-source-inspection-final.json
    sha256: 8214243f7260790751479c75f50ba748cf876801eaf163a9b9ea29eeed467a53
    role: context
  - path: .temp/oa-20261213/iii3-5c1-source-ledger-preacquisition.md
    sha256: bda11c43488cf77550b95bbf97de6dec5b6e60ef2ce12dea0ea660bb5515669c
    role: context
  - path: .temp/oa-20261213/iii3-5c1-source-ledger.md
    sha256: 0cab98ecc73c548a511c969c1e82af3bda5a9d8974b3b0d82a7f2f00ba5128c0
    role: context
  - path: .temp/oa-20261213/iii3-5c1-source-preflight.json
    sha256: 79eb39ab80580592683e97240707db3b4c2da0dc302e0c22f52d81bd2e776dd9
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
  - path: .temp/oa-20261213/plud-iii3-canonical-builder-preparation.json
    sha256: b49f85ac02af36eca83c7618697ff0a5ff6273f42fc1c34dbf7d469d85221bec
    role: context
  - path: .temp/oa-20261213/plud-iii3-canonical-builder-v2-preparation.json
    sha256: c7f732b21c49fb26d413b9e2b5b97c58cdf1fb540ec19bb55c82ae855f609680
    role: context
  - path: .temp/oa-20261213/plud-iii3-canonical-source-spotcheck.json
    sha256: 1b74cbb45aadea4d6b24e5c38b545fc3f1cf12ffd15dde007b787094d70534cb
    role: context
  - path: .temp/oa-20261213/plud_iii3_canonical_review.py
    sha256: 9804d325cfa4258db2bc54628f6a66c64d2885c65078685c12f731396322d868
    role: context
  - path: .temp/oa-20261213/plud_iii3_canonical_review_v2.py
    sha256: 0240511731ec6da001f4354312c4a4bb355c02523149d3de2c85823ef027a8e4
    role: context
  - path: .temp/oa-20261213/register_iii3_5c1_source.py
    sha256: c462a1008b73ba0a097e49519be59048d08e4b77d6a95e60f116983e7cfadab8
    role: context
  - path: .temp/oa-20261213/review-iii3-5c1-draft-initial.json
    sha256: d5ded9a18167fd494d8c6791e0f5b72aa72aef76a00fd55d6a65303f52dfbc4b
    role: context
  - path: .temp/oa-20261213/review-iii3-5c1-draft-initial.md
    sha256: ede194f0e4d620133decf5cb6ebc89d0622c25f904fa7c00ad3e82fad4124a38
    role: context
  - path: .temp/oa-20261213/review-iii3-5c1-draft-reported-increase-resolved.json
    sha256: 127b9b8708797180dc7bc141a753123b6243ada352a8bff86274ab77b6f0ca85
    role: context
  - path: .temp/oa-20261213/review-iii3-5c1-draft-reported-increase-resolved.md
    sha256: ee06ec7b10f48e8042317a51e4115733158d72ff83b4b4c7ff159c362a7b5cb0
    role: context
  - path: .temp/oa-20261213/review-iii3-5c1-independent-private-proof.json
    sha256: 8fb9b5bca837945365374ba79728ac806022c8080b8a03331287c9584f85bdfa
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
  - path: data/scale_transfers/aspergillus-oryzae-iii3-5c1-rml-scale-transfer.yaml
    sha256: 233a3f56a55d5b5b39b47eb998b253dc415f108344149a77c9780f6e90a636f4
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: history/records/aspergillus-oryzae-iii3-5c1-rml-scale-transfer/2026-12-13T181642Z-codex-discover-yeast-fungal-a3e94f.yaml
    sha256: 6279ac83ec1b60f7fad3f1439d2fe46a8e363bee6764c275183b406137ac3e81
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
targets:
- target_id: ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
  path: data/scale_transfers/aspergillus-oryzae-iii3-5c1-rml-scale-transfer.yaml
  label: Aspergillus oryzae III3-5C-1 RML activity scale transfer
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/aspergillus-oryzae-iii3-5c1-rml-scale-transfer.yaml
    role: The fungal agent authored both the original scientific input and separate
      four-string private correction; root operated the native CREATE writer. This
      reviewer authored neither scientific version nor history. I independently reviewed
      the complete retained source and separately rechecked the private correction.
      Those are source assessments, not an independent audit of my own report artifacts;
      a separate artifact auditor remains required.
scope:
  description: 'Complete retained science of one exact canonical record: two observed
    conditions, 5 quantities, two measurements, 1 comparison objects, ten distinct
    evidence objects and 46 placements, all limitations/gaps and sole CREATE.'
  selection: Exact canonical SHA256 233a3f56a55d5b5b39b47eb998b253dc415f108344149a77c9780f6e90a636f4
    at held Git base d40090aa4a495828dbee829b343ef288013d85be; independently reviewed
    private science with fresh native equality and source hash verification.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
  exclusions:
  - target: Other 75 canonical scientific records and all other review artifacts
    reason: Covered only by deterministic native/full checks, not by this scientific
      assessment or an independent audit of my own review artifacts.
  - target: Unselected source experiments, external cited protocols, taxonomy and
      unavailable raw data
    reason: Own original PDF main text pp. 1–12 and reference-list pp. 13–14, bounded
      re-reads after truncated combined outputs. Personally viewed actual original
      full-page renders of Figure 5 p. 9, Figure 6 p. 10 and Appendix A1/A2 p. 12.
      Tables 1–4 were read as text for exclusion/cohort context; unselected earlier
      graphics and cited external works were not independently investigated.
checks:
- check_id: science
  name: Independent complete retained-source assessment with explicit reused scope
  status: passed
  required: true
  summary: The selected III3-5C-1 5 L/50 L cultures retain three volume observations
    and 320.0/550.4 U/mL activity endpoints at the source 144 h clock, including the
    alternate 550.0 report, assay-unit and replication gaps. The corrected source-reported
    72% activity increase is explicitly separated from 56% protein and supports the
    qualified directional comparison.
  scope_note: This evidence reuses my own earlier independent full retained-source
    assessment and, for III3-5C-1, its bounded four-string successor. Current source
    bytes and whole native equality were freshly checked. The access timestamp marks
    this canonical reuse/verification, not a second full-paper read or a claim of
    instrumented times for every earlier page view.
  target_ids:
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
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
  - private-2
- check_id: continuity
  name: Fresh full native equality, CREATE and inspection capture
  status: passed
  required: true
  summary: All 5 complete quantities and all scientific fields equal the independently
    reviewed final private input; 56 exact inputs captured.
  target_ids:
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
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
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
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
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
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
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
  evidence_ids:
  - gates
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: https://doi.org/10.3390/bioengineering9110610
  locator: Section 2.1 first paragraph, p. 2; Section 3.3 selection paragraph, p.
    8; Section 3.4 first paragraph, p. 9; Introduction and title.
  accessed_at: '2026-12-13T18:29:24.316191Z'
  snapshot_sha256: ef381ee19d63892d6d11918c982c9d0892202e5495c2c7b1d887a113b0fdfcc2
  support: supports
  summary: The paper identifies original Aspergillus oryzae CGMCC18825 separately
    from the high-yield A. oryzae labelled CGMCC3.16200 (III3-5C-1), obtained by ARTP
    mutagenesis. Results selects III3-5C-1 for the 5 L verification and subsequent
    50 L scale-up. This record preserves that paper attribution; it does not establish
    an independently verified collection deposit, detailed genotype or equivalence
    between the two CGMCC identifiers. Rhizomucor miehei names the lipase source,
    not the cultivated host in these selected runs. This evidence reuses my own earlier
    independent full retained-source assessment and, for III3-5C-1, its bounded four-string
    successor. Current source bytes and whole native equality were freshly checked.
    The access timestamp marks this canonical reuse/verification, not a second full-paper
    read or a claim of instrumented times for every earlier page view.
- evidence_id: source-2
  kind: primary_source
  reference: https://doi.org/10.3390/bioengineering9110610
  locator: Section 2.1 shake-flask and bioreactor protocol, pp. 2–3, especially the
    initial-working-volume sentence on p. 2; Sections 3.3–3.4, pp. 8–10.
  accessed_at: '2026-12-13T18:29:24.316191Z'
  snapshot_sha256: ef381ee19d63892d6d11918c982c9d0892202e5495c2c7b1d887a113b0fdfcc2
  support: supports
  summary: Section 2.1 identifies a 5 L bioreactor and explicitly states an initial
    working volume of 2.5 L, with a separately reported 10% inoculum. It also identifies
    a 50 L bioreactor but does not separately state its working fill. The 5 L and
    50 L equipment designations are retained without imposing an unstated nominal-versus-filled
    role; 2.5 L is specifically the initial working volume. No absolute inoculum,
    final fill or scale ratio is calculated. The 250 mL flask/50 mL working amount
    belongs to the separate flask protocol and is not assigned to either selected
    reactor culture. This evidence reuses my own earlier independent full retained-source
    assessment and, for III3-5C-1, its bounded four-string successor. Current source
    bytes and whole native equality were freshly checked. The access timestamp marks
    this canonical reuse/verification, not a second full-paper read or a claim of
    instrumented times for every earlier page view.
- evidence_id: source-3
  kind: primary_source
  reference: https://doi.org/10.3390/bioengineering9110610
  locator: Sections 2.1–2.2, pp. 2–3; Section 3.2.2, pp. 7–8; Section 3.3, pp. 8–9;
    Section 3.4 paragraph, pp. 9–10; actual Figure 6E, p. 10, and Appendix Figure
    A1, p. 12.
  accessed_at: '2026-12-13T18:29:24.316191Z'
  snapshot_sha256: ef381ee19d63892d6d11918c982c9d0892202e5495c2c7b1d887a113b0fdfcc2
  support: supports
  summary: 'The selected mutant verifies the optimized nitrogen-supply and agitation
    strategy. The 5 L protocol states 28 °C for 144 h, 1 vvm, initial agitation 300
    rpm and samples every 24 h. Section 2.2 describes 10% initial nitrogen source
    (3 g/L), remaining nitrogen fed intermittently, and the optimized Mode 2 agitation
    schedule. Figure A1 shows an experimental schedule; the figure label Model 2 is
    not a computational prediction. Section 2.1 describes the 50 L medium, sterilization,
    cultivation conditions and process control as similar to 5 L, and Section 3.4
    reports a 144 h cultivation. Similar does not establish every setting or feed
    amount as identical: the 150 mL feeding aliquot from the optimization protocol
    is not assigned to 50 L. Actual Figure 6E and Appendix Figure A1 show the respective
    agitation schedules. This evidence reuses my own earlier independent full retained-source
    assessment and, for III3-5C-1, its bounded four-string successor. Current source
    bytes and whole native equality were freshly checked. The access timestamp marks
    this canonical reuse/verification, not a second full-paper read or a claim of
    instrumented times for every earlier page view.'
- evidence_id: source-4
  kind: primary_source
  reference: https://doi.org/10.3390/bioengineering9110610
  locator: Section 2.1 initial medium and 50 L protocol, pp. 2–3; Section 2.2 nitrogen-supply
    optimization, p. 3; Sections 3.3–3.4 strategy verification, pp. 8–10.
  accessed_at: '2026-12-13T18:29:24.316191Z'
  snapshot_sha256: ef381ee19d63892d6d11918c982c9d0892202e5495c2c7b1d887a113b0fdfcc2
  support: supports
  summary: The base fermentation medium contains corn dextrin, soybean peptone, yeast
    extract, defoamer and phosphate/magnesium salts. Nitrogen supply was modified
    to establish the selected strategy, with 10% (3 g/L) reported initially and the
    remainder supplied intermittently. The source calls the 50 L medium and process
    control similar to those at 5 L. This record preserves the staged supply without
    calculating a combined nitrogen concentration, imposing identical feed volumes
    across scales or treating the unmodified base recipe as the final optimized formulation.
    This evidence reuses my own earlier independent full retained-source assessment
    and, for III3-5C-1, its bounded four-string successor. Current source bytes and
    whole native equality were freshly checked. The access timestamp marks this canonical
    reuse/verification, not a second full-paper read or a claim of instrumented times
    for every earlier page view.
- evidence_id: source-5
  kind: primary_source
  reference: https://doi.org/10.3390/bioengineering9110610
  locator: Section 2.3 first paragraph, p. 3; Section 2.5 Equation (1) and working-volume
    definition, p. 4; reference 24, p. 13.
  accessed_at: '2026-12-13T18:29:24.316191Z'
  snapshot_sha256: ef381ee19d63892d6d11918c982c9d0892202e5495c2c7b1d887a113b0fdfcc2
  support: supports
  summary: RML activity was experimentally assayed on diluted fermentation supernatant
    with p-nitrophenyl palmitate, a boiled sample blank, a 37 °C reaction for 15 min
    and absorbance at 410 nm. Section 2.3 describes three parallel assays. These U/mL
    values are empirical enzymatic activities, not protein mass concentrations or
    model predictions. The inspected activity Methods does not define one catalytic
    U or give a complete activity-conversion equation; the cited Wang (2012) thesis
    was not inspected. Section 2.5 separately calculates total RML activity from activity
    and working volume; that total and any inferred fill are excluded. This evidence
    reuses my own earlier independent full retained-source assessment and, for III3-5C-1,
    its bounded four-string successor. Current source bytes and whole native equality
    were freshly checked. The access timestamp marks this canonical reuse/verification,
    not a second full-paper read or a claim of instrumented times for every earlier
    page view.
- evidence_id: source-6
  kind: primary_source
  reference: https://doi.org/10.3390/bioengineering9110610
  locator: Section 3.3 paragraph following Figure 5, p. 9; Section 2.1 144 h protocol,
    p. 2; actual Figure 5B and full caption, p. 9; Conclusions, p. 11.
  accessed_at: '2026-12-13T18:29:24.316191Z'
  snapshot_sha256: ef381ee19d63892d6d11918c982c9d0892202e5495c2c7b1d887a113b0fdfcc2
  support: supports
  summary: Section 3.3 gives final RML activity of 320.0 U/mL for III3-5C-1 in the
    5 L bioreactor. The 5 L Methods specifies 144 h, and actual Figure 5B shows the
    selected high-yield strain time series with the original strain separately identified.
    The exact activity comes from the prose; no graph value is digitized. The caption
    defines mean ± SD with n = 3 per group and timepoint, and visible error bars are
    present, but no numeric SD accompanies this selected prose value. The stated increase
    over the original strain is a within-scale strain comparison and is not reused
    as the scale-transfer effect. This evidence reuses my own earlier independent
    full retained-source assessment and, for III3-5C-1, its bounded four-string successor.
    Current source bytes and whole native equality were freshly checked. The access
    timestamp marks this canonical reuse/verification, not a second full-paper read
    or a claim of instrumented times for every earlier page view.
- evidence_id: source-7
  kind: primary_source
  reference: https://doi.org/10.3390/bioengineering9110610
  locator: Section 3.4 first paragraph, pp. 9–10, with 550.4 and 144 h on p. 9; actual
    Figure 6A and full caption, p. 10; alternate 550.0 in Abstract, p. 1, Discussion,
    p. 11, and Conclusions, p. 11.
  accessed_at: '2026-12-13T18:29:24.316191Z'
  snapshot_sha256: ef381ee19d63892d6d11918c982c9d0892202e5495c2c7b1d887a113b0fdfcc2
  support: supports
  summary: Section 3.4 gives RML activity of 550.4 U/mL after 144 h in the 50 L bioreactor
    using the selected high-yield strain. Actual Figure 6A is the 50 L activity profile
    and shows error bars; the exact retained value comes from prose. Abstract, Discussion
    and Conclusion instead report 550.0 U/mL. The record retains 550.4 from the scale-up
    Results and records the alternate 550.0 without rounding one into the other or
    adding a third measurement. The Figure 6 caption defines mean ± SD, n = 3 per
    group and timepoint; no numeric SD is supplied beside the selected Results value.
    This evidence reuses my own earlier independent full retained-source assessment
    and, for III3-5C-1, its bounded four-string successor. Current source bytes and
    whole native equality were freshly checked. The access timestamp marks this canonical
    reuse/verification, not a second full-paper read or a claim of instrumented times
    for every earlier page view.
- evidence_id: source-8
  kind: primary_source
  reference: https://doi.org/10.3390/bioengineering9110610
  locator: Section 2.3 activity assay, p. 3; Section 2.5 final paragraph, p. 4; actual
    Figure 5B/full caption, p. 9, and Figure 6A/C/D/full caption, p. 10.
  accessed_at: '2026-12-13T18:29:24.316191Z'
  snapshot_sha256: ef381ee19d63892d6d11918c982c9d0892202e5495c2c7b1d887a113b0fdfcc2
  support: supports
  summary: Section 2.5 states triplicate experiments and mean values with standard
    deviations, with one-way ANOVA followed by Duncan analysis at p = 0.05. Figure
    5 and Figure 6 captions specify n = 3 per group and timepoint; Section 2.3 separately
    states three parallel activity assays. The source does not clearly separate the
    independent full-reactor run count from analytical parallels for the retained
    two means. Actual Figure 6 places cross-scale significance symbols on pellet concentration/diameter
    panels C/D; those symbols are not transferred to the activity endpoint in panel
    A. No numerical error interval or cross-scale activity significance is inferred.
    This evidence reuses my own earlier independent full retained-source assessment
    and, for III3-5C-1, its bounded four-string successor. Current source bytes and
    whole native equality were freshly checked. The access timestamp marks this canonical
    reuse/verification, not a second full-paper read or a claim of instrumented times
    for every earlier page view.
- evidence_id: source-9
  kind: primary_source
  reference: https://doi.org/10.3390/bioengineering9110610
  locator: Section 3.4 paragraph spanning pp. 9–10; Section 3.3 activity paragraph,
    p. 9; Section 2.1 final protocol sentence, p. 3; actual Figure 5B, p. 9, and Figure
    6A/C–F, p. 10.
  accessed_at: '2026-12-13T18:29:24.316191Z'
  snapshot_sha256: ef381ee19d63892d6d11918c982c9d0892202e5495c2c7b1d887a113b0fdfcc2
  support: supports
  summary: Section 3.4 explicitly compares the selected high-yield strain after scale-up
    with the 5 L result and reports 72% higher RML activity at 50 L. The percentage
    is attributed to the authors and is not recalculated here; the adjacent 56% increase
    concerns protein concentration. Both selected endpoints belong to actual 144 h
    reactor cultivations using the verified morphology-control strategy. The paper
    describes the medium/control as similar and discusses different pellet characteristics
    and oxygen-uptake profiles. Its suggestion that oxygen supply and shear could
    improve morphology remains an author interpretation; no measured shear difference
    or isolated vessel-volume cause is established here. The observed directional
    comparison is retained without a new ratio, equivalence claim or unreported activity
    hypothesis test. This evidence reuses my own earlier independent full retained-source
    assessment and, for III3-5C-1, its bounded four-string successor. Current source
    bytes and whole native equality were freshly checked. The access timestamp marks
    this canonical reuse/verification, not a second full-paper read or a claim of
    instrumented times for every earlier page view.
- evidence_id: source-10
  kind: primary_source
  reference: https://doi.org/10.3390/bioengineering9110610
  locator: Sections 3.1–3.3 and Tables 1–4, pp. 4–9; Section 2.5 Equation (1), p.
    4; Figure 5A/C/D, p. 9; Figure 6B–F, p. 10; Appendix Figure A1, p. 12; Conclusions,
    p. 11.
  accessed_at: '2026-12-13T18:29:24.316191Z'
  snapshot_sha256: ef381ee19d63892d6d11918c982c9d0892202e5495c2c7b1d887a113b0fdfcc2
  support: supports
  summary: The record excludes original-strain flask and bioreactor optimization,
    mutant flask screening/subculture comparisons, protein and biomass concentrations,
    pellet metrics, OUR, total activity and their derived fold changes as native measurements.
    In particular, effective final working-volume observations for original-strain
    optimization are not transferred to the selected mutant or the 50 L culture. Neither
    the source labels Mode/Model 1/2 nor its qualitative scale-up interpretation establish
    a simulated cultivation. This evidence reuses my own earlier independent full
    retained-source assessment and, for III3-5C-1, its bounded four-string successor.
    Current source bytes and whole native equality were freshly checked. The access
    timestamp marks this canonical reuse/verification, not a second full-paper read
    or a claim of instrumented times for every earlier page view.
- evidence_id: private-1
  kind: prior_review
  reference: .temp/oa-20261213/review-iii3-5c1-draft-initial.json
  locator: Preserved private assessment, exact target, scope, limitations and findings
  accessed_at: '2026-12-13T18:29:24.316191Z'
  snapshot_sha256: d5ded9a18167fd494d8c6791e0f5b72aa72aef76a00fd55d6a65303f52dfbc4b
  support: context_only
  summary: 'The original private input and needs_curation initial remain immutable.
    Private issue52/F1 iii3-5c1-reported-activity-increase was resolved by a separate
    four-string input and exact private successor before CREATE. That successor inherits
    the initial retained-source scope and rechecks the 72% activity attribution separately
    from 56% protein. All five complete quantities and unrelated fields were preserved.
    This first canonical review has no new finding or fabricated canonical previous_occurrences
    ancestry. Original completion: 2026-12-13T17:46:07.710060Z'
- evidence_id: private-2
  kind: prior_review
  reference: .temp/oa-20261213/review-iii3-5c1-draft-reported-increase-resolved.json
  locator: Preserved private assessment, exact target, scope, limitations and findings
  accessed_at: '2026-12-13T18:29:24.316191Z'
  snapshot_sha256: 127b9b8708797180dc7bc141a753123b6243ada352a8bff86274ab77b6f0ca85
  support: context_only
  summary: 'The original private input and needs_curation initial remain immutable.
    Private issue52/F1 iii3-5c1-reported-activity-increase was resolved by a separate
    four-string input and exact private successor before CREATE. That successor inherits
    the initial retained-source scope and rechecks the 72% activity attribution separately
    from 56% protein. All five complete quantities and unrelated fields were preserved.
    This first canonical review has no new finding or fabricated canonical previous_occurrences
    ancestry. Original completion: 2026-12-13T17:54:40.325163Z'
- evidence_id: continuity
  kind: validation
  reference: .temp/oa-20261213/iii3-5c1-canonical-v2-continuity-proof.json
  locator: Exact native/private quantities, source/receipt rehash and CREATE identity
  accessed_at: '2026-12-13T18:29:24.316191Z'
  snapshot_sha256: d19482ba059ade90a7365005b4d63a48b91df035588e3262258a09b69ac00f8c
  support: supports
  summary: The fungal agent authored both the original scientific input and separate
    four-string private correction; root operated the native CREATE writer. This reviewer
    authored neither scientific version nor history. I independently reviewed the
    complete retained source and separately rechecked the private correction. Those
    are source assessments, not an independent audit of my own report artifacts; a
    separate artifact auditor remains required. The original private input and needs_curation
    initial remain immutable. Private issue52/F1 iii3-5c1-reported-activity-increase
    was resolved by a separate four-string input and exact private successor before
    CREATE. That successor inherits the initial retained-source scope and rechecks
    the 72% activity attribution separately from 56% protein. All five complete quantities
    and unrelated fields were preserved. This first canonical review has no new finding
    or fabricated canonical previous_occurrences ancestry.
- evidence_id: native
  kind: validation
  reference: .temp/oa-20261213/iii3-5c1-canonical-v2-native-check.json
  locator: Reviewer actual native validator receipt
  accessed_at: '2026-12-13T18:29:24.316191Z'
  snapshot_sha256: c4b8ba86412d64bb5ea8a186a643452b97a25020298165ae390b8f912be70559
  support: supports
  summary: Actual reviewer exit 0, 76 native records validated. This deterministic
    scope is not a 76-paper assessment.
- evidence_id: search
  kind: search
  reference: .temp/oa-20261213/iii3-5c1-canonical-v2-prior-search.json
  locator: Exact target-ID search before first canonical save
  accessed_at: '2026-12-13T18:29:24.316191Z'
  snapshot_sha256: 98fc009dc5281c9eacdaa617d8f4999bf89a0cb76f7c77eb74d4d4b872d05201
  support: supports
  summary: No earlier canonical occurrence found in the stated ignored-inclusive scope;
    private findings remain context.
  search_scope: Current reviews/structured tree, including hidden and ignored files;
    excludes private reports and other worktrees.
- evidence_id: gates
  kind: validation
  reference: .temp/oa-20261213/seventy-six-gates-terminal-receipt.json
  locator: Root actual terminal receipts and inspected exact logs
  accessed_at: '2026-12-13T18:29:24.316191Z'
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
  summary: The paper identifies original Aspergillus oryzae CGMCC18825 separately
    from the high-yield A. oryzae labelled CGMCC3.16200 (III3-5C-1), obtained by ARTP
    mutagenesis. Results selects III3-5C-1 for the 5 L verification and subsequent
    50 L scale-up. This record preserves that paper attribution; it does not establish
    an independently verified collection deposit, detailed genotype or equivalence
    between the two CGMCC identifiers. Rhizomucor miehei names the lipase source,
    not the cultivated host in these selected runs.
  target_ids:
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
  evidence_ids:
  - source-1
- assessment_id: claim-2
  area: evidence
  topic: Retained claim 2
  outcome: supported
  summary: Section 2.1 identifies a 5 L bioreactor and explicitly states an initial
    working volume of 2.5 L, with a separately reported 10% inoculum. It also identifies
    a 50 L bioreactor but does not separately state its working fill. The 5 L and
    50 L equipment designations are retained without imposing an unstated nominal-versus-filled
    role; 2.5 L is specifically the initial working volume. No absolute inoculum,
    final fill or scale ratio is calculated. The 250 mL flask/50 mL working amount
    belongs to the separate flask protocol and is not assigned to either selected
    reactor culture.
  target_ids:
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
  evidence_ids:
  - source-2
- assessment_id: claim-3
  area: evidence
  topic: Retained claim 3
  outcome: supported
  summary: 'The selected mutant verifies the optimized nitrogen-supply and agitation
    strategy. The 5 L protocol states 28 °C for 144 h, 1 vvm, initial agitation 300
    rpm and samples every 24 h. Section 2.2 describes 10% initial nitrogen source
    (3 g/L), remaining nitrogen fed intermittently, and the optimized Mode 2 agitation
    schedule. Figure A1 shows an experimental schedule; the figure label Model 2 is
    not a computational prediction. Section 2.1 describes the 50 L medium, sterilization,
    cultivation conditions and process control as similar to 5 L, and Section 3.4
    reports a 144 h cultivation. Similar does not establish every setting or feed
    amount as identical: the 150 mL feeding aliquot from the optimization protocol
    is not assigned to 50 L. Actual Figure 6E and Appendix Figure A1 show the respective
    agitation schedules.'
  target_ids:
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
  evidence_ids:
  - source-3
- assessment_id: claim-4
  area: evidence
  topic: Retained claim 4
  outcome: supported
  summary: The base fermentation medium contains corn dextrin, soybean peptone, yeast
    extract, defoamer and phosphate/magnesium salts. Nitrogen supply was modified
    to establish the selected strategy, with 10% (3 g/L) reported initially and the
    remainder supplied intermittently. The source calls the 50 L medium and process
    control similar to those at 5 L. This record preserves the staged supply without
    calculating a combined nitrogen concentration, imposing identical feed volumes
    across scales or treating the unmodified base recipe as the final optimized formulation.
  target_ids:
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
  evidence_ids:
  - source-4
- assessment_id: claim-5
  area: evidence
  topic: Retained claim 5
  outcome: supported
  summary: RML activity was experimentally assayed on diluted fermentation supernatant
    with p-nitrophenyl palmitate, a boiled sample blank, a 37 °C reaction for 15 min
    and absorbance at 410 nm. Section 2.3 describes three parallel assays. These U/mL
    values are empirical enzymatic activities, not protein mass concentrations or
    model predictions. The inspected activity Methods does not define one catalytic
    U or give a complete activity-conversion equation; the cited Wang (2012) thesis
    was not inspected. Section 2.5 separately calculates total RML activity from activity
    and working volume; that total and any inferred fill are excluded.
  target_ids:
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
  evidence_ids:
  - source-5
- assessment_id: claim-6
  area: evidence
  topic: Retained claim 6
  outcome: supported
  summary: Section 3.3 gives final RML activity of 320.0 U/mL for III3-5C-1 in the
    5 L bioreactor. The 5 L Methods specifies 144 h, and actual Figure 5B shows the
    selected high-yield strain time series with the original strain separately identified.
    The exact activity comes from the prose; no graph value is digitized. The caption
    defines mean ± SD with n = 3 per group and timepoint, and visible error bars are
    present, but no numeric SD accompanies this selected prose value. The stated increase
    over the original strain is a within-scale strain comparison and is not reused
    as the scale-transfer effect.
  target_ids:
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
  evidence_ids:
  - source-6
- assessment_id: claim-7
  area: evidence
  topic: Retained claim 7
  outcome: supported
  summary: Section 3.4 gives RML activity of 550.4 U/mL after 144 h in the 50 L bioreactor
    using the selected high-yield strain. Actual Figure 6A is the 50 L activity profile
    and shows error bars; the exact retained value comes from prose. Abstract, Discussion
    and Conclusion instead report 550.0 U/mL. The record retains 550.4 from the scale-up
    Results and records the alternate 550.0 without rounding one into the other or
    adding a third measurement. The Figure 6 caption defines mean ± SD, n = 3 per
    group and timepoint; no numeric SD is supplied beside the selected Results value.
  target_ids:
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
  evidence_ids:
  - source-7
- assessment_id: claim-8
  area: evidence
  topic: Retained claim 8
  outcome: supported
  summary: Section 2.5 states triplicate experiments and mean values with standard
    deviations, with one-way ANOVA followed by Duncan analysis at p = 0.05. Figure
    5 and Figure 6 captions specify n = 3 per group and timepoint; Section 2.3 separately
    states three parallel activity assays. The source does not clearly separate the
    independent full-reactor run count from analytical parallels for the retained
    two means. Actual Figure 6 places cross-scale significance symbols on pellet concentration/diameter
    panels C/D; those symbols are not transferred to the activity endpoint in panel
    A. No numerical error interval or cross-scale activity significance is inferred.
  target_ids:
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
  evidence_ids:
  - source-8
- assessment_id: claim-9
  area: evidence
  topic: Retained claim 9
  outcome: supported
  summary: Section 3.4 explicitly compares the selected high-yield strain after scale-up
    with the 5 L result and reports 72% higher RML activity at 50 L. The percentage
    is attributed to the authors and is not recalculated here; the adjacent 56% increase
    concerns protein concentration. Both selected endpoints belong to actual 144 h
    reactor cultivations using the verified morphology-control strategy. The paper
    describes the medium/control as similar and discusses different pellet characteristics
    and oxygen-uptake profiles. Its suggestion that oxygen supply and shear could
    improve morphology remains an author interpretation; no measured shear difference
    or isolated vessel-volume cause is established here. The observed directional
    comparison is retained without a new ratio, equivalence claim or unreported activity
    hypothesis test.
  target_ids:
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
  evidence_ids:
  - source-9
- assessment_id: claim-10
  area: evidence
  topic: Retained claim 10
  outcome: supported
  summary: The record excludes original-strain flask and bioreactor optimization,
    mutant flask screening/subculture comparisons, protein and biomass concentrations,
    pellet metrics, OUR, total activity and their derived fold changes as native measurements.
    In particular, effective final working-volume observations for original-strain
    optimization are not transferred to the selected mutant or the 50 L culture. Neither
    the source labels Mode/Model 1/2 nor its qualitative scale-up interpretation establish
    a simulated cultivation.
  target_ids:
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
  evidence_ids:
  - source-10
- assessment_id: full-retained-source
  area: evidence
  topic: Full retained source coverage with honest reuse
  outcome: supported
  summary: The selected III3-5C-1 5 L/50 L cultures retain three volume observations
    and 320.0/550.4 U/mL activity endpoints at the source 144 h clock, including the
    alternate 550.0 report, assay-unit and replication gaps. The corrected source-reported
    72% activity increase is explicitly separated from 56% protein and supports the
    qualified directional comparison.
  details: This evidence reuses my own earlier independent full retained-source assessment
    and, for III3-5C-1, its bounded four-string successor. Current source bytes and
    whole native equality were freshly checked. The access timestamp marks this canonical
    reuse/verification, not a second full-paper read or a claim of instrumented times
    for every earlier page view.
  target_ids:
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
  evidence_ids:
  - private-1
  - private-2
  - continuity
- assessment_id: private-lineage
  area: provenance
  topic: Immutable pre-CREATE assessment and correction boundaries
  outcome: supported
  summary: The original private input and needs_curation initial remain immutable.
    Private issue52/F1 iii3-5c1-reported-activity-increase was resolved by a separate
    four-string input and exact private successor before CREATE. That successor inherits
    the initial retained-source scope and rechecks the 72% activity attribution separately
    from 56% protein. All five complete quantities and unrelated fields were preserved.
    This first canonical review has no new finding or fabricated canonical previous_occurrences
    ancestry.
  target_ids:
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
  evidence_ids:
  - private-1
  - private-2
  - continuity
  - search
- assessment_id: native-provenance
  area: provenance
  topic: Authentic CREATE and unchanged source-scientific payload
  outcome: supported
  summary: The fungal agent authored both the original scientific input and separate
    four-string private correction; root operated the native CREATE writer. This reviewer
    authored neither scientific version nor history. I independently reviewed the
    complete retained source and separately rechecked the private correction. Those
    are source assessments, not an independent audit of my own report artifacts; a
    separate artifact auditor remains required. The CREATE sidecar, inline event and
    actual --apply execution agree; no stale dry-run-only prose is present.
  target_ids:
  - ScaleupMech:aspergillus-oryzae-iii3-5c1-rml-scale-transfer
  evidence_ids:
  - continuity
  - native
  - gates
findings: []
actions: []
limitations:
- III3-5C-1 and CGMCC3.16200 are retained as the paper labels for the selected high-yield
  A. oryzae. Original CGMCC18825 is a separate source-labelled strain. No independent
  collection identity, genotype, deposit relationship or taxonomy synonym was established.
- The paper gives 5 L and 50 L bioreactor designations and explicitly gives 2.5 L
  as the initial working volume in 5 L. No separate working fill is stated for 50
  L in the retained Methods, and no fill ratio, absolute inoculum amount or final
  volume is reconstructed.
- The selected strategy modifies the base nitrogen recipe and agitation. The 50 L
  Methods says conditions/control were similar to 5 L; that does not prove identical
  media, feed aliquots or all operating settings. The smaller-protocol 150 mL feed
  amount is not assigned to the larger reactor.
- The retained endpoint is an experimental supernatant lipase activity in U/mL. The
  main Methods describes the p-NPP assay but does not define one U or its full conversion
  equation; the referenced Wang2012 thesis was not independently read. No catalytic-unit
  definition, protein-mass conversion or purified-product titer is invented.
- Results Section 3.4 gives 550.4 U/mL at 144 h, while Abstract, Discussion and Conclusion
  give 550.0 U/mL. Both source formulations are preserved; the Results value is the
  selected quantity.
- General triplicate, caption n = 3 and three-parallel assay statements are separately
  retained. They do not unambiguously establish three independent full-reactor runs
  for each selected mean. Figures have error bars, but numeric SDs are not provided
  beside the selected prose values and are not digitized.
- The source explicitly describes higher activity at 50 L, supporting a directional
  observed comparison. Figure 6 significance marks concern morphology panels; no cross-scale
  activity significance, equivalence or isolated volume effect is inferred. The proposed
  oxygen/shear explanation remains attributed interpretation.
- Original-strain optimization and mutant flask screening are not additional conditions
  in this selected reactor pair. Total activity, final-volume observations, protein/DCW,
  pellet, OUR and within-scale strain ratios remain excluded from native measurements.
- This record covers the retained cultivation pair and its supporting passages/figures,
  not a comprehensive validation of every claim, cited study or ancillary endpoint
  in the publication.
- Own original PDF main text pp. 1–12 and reference-list pp. 13–14, bounded re-reads
  after truncated combined outputs. Personally viewed actual original full-page renders
  of Figure 5 p. 9, Figure 6 p. 10 and Appendix A1/A2 p. 12. Tables 1–4 were read
  as text for exclusion/cohort context; unselected earlier graphics and cited external
  works were not independently investigated.
- The lossless target-read checkpoint records 17:40:30Z. Earlier source checks and
  individual page opens occurred in this same review session but were not separately
  clock-instrumented; completion/proof times are actual script timestamps.
- The original private input and needs_curation initial remain immutable. Private
  issue52/F1 iii3-5c1-reported-activity-increase was resolved by a separate four-string
  input and exact private successor before CREATE. That successor inherits the initial
  retained-source scope and rechecks the 72% activity attribution separately from
  56% protein. All five complete quantities and unrelated fields were preserved. This
  first canonical review has no new finding or fabricated canonical previous_occurrences
  ancestry.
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
- The original private input and needs_curation initial remain immutable. Private
  issue52/F1 iii3-5c1-reported-activity-increase was resolved by a separate four-string
  input and exact private successor before CREATE. That successor inherits the initial
  retained-source scope and rechecks the 72% activity attribution separately from
  56% protein. All five complete quantities and unrelated fields were preserved. This
  first canonical review has no new finding or fabricated canonical previous_occurrences
  ancestry.
- Native input differs from the reviewed final private input only in authentic CREATE
  history.
- Source view times before private completion were not individually instrumented;
  this report retains that limitation.
links:
- https://doi.org/10.3390/bioengineering9110610
- https://github.com/CultureBotAI/ScaleupMech/issues/52
```
