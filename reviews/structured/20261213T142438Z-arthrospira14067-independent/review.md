# Independent canonical review of Arthrospira platensis 14067 laboratory and greenhouse scale context

- Review: 20261213T142438Z-arthrospira14067-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T14:22:44.519386Z
- Finished UTC: 2026-12-13T14:24:38.822448Z
- Reviewer: Codex discover_yeast_fungal review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The canonical record faithfully preserves two actual cultivation contexts and seven reported quantities for source strain 14067. Reactor designations remain distinct from unknown working fills; the calculated laboratory specific growth rate and greenhouse mean versus maximum productivities retain their different endpoints and day windows. SCALE_CONTEXT with no comparisons is appropriate. The source’s duration and photoinhibition conflicts, unreplicated runs and unresolved area/calculation details remain explicit. No findings.

## Scope And Provenance

Full maintained record: two actual conditions, seven quantities (two source-designated reactor volumes and five reported-calculation endpoints), all fourteen distinct source claims in fifty placements, zero comparison objects, explicit source conflicts/limits and authentic sole CREATE.

Selection: Exact requested current native record SHA-256 2e71f43c6b537d9032fcbe3d9298a0f68d947b84477325fdcc671bb4ff0862a6 at held Git base 84cbfe9b5fec198ad2ce44e5bc9c8053d9870677; no sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 84cbfe9b5fec198ad2ce44e5bc9c8053d9870677.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:arthrospira-platensis-14067-biomass-scale-context | data/scale_transfers/arthrospira-platensis-14067-biomass-scale-context.yaml | maintained | Arthrospira platensis 14067 laboratory and greenhouse biomass scale context |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent retained primary-source and figure assessment | passed | True | ScaleupMech:arthrospira-platensis-14067-biomass-scale-context | The canonical record faithfully preserves two actual cultivation contexts and seven reported quantities for source strain 14067. Reactor designations remain distinct from unknown working fills; the calculated laboratory specific growth rate and greenhouse mean versus maximum productivities retain their different endpoints and day windows. SCALE_CONTEXT with no comparisons is appropriate. The source’s duration and photoinhibition conflicts, unreplicated runs and unresolved area/calculation details remain explicit. No findings. |
| Reviewer exact native target, quantity and provenance checks | passed | True | ScaleupMech:arthrospira-platensis-14067-biomass-scale-context | Actual reviewer exit 0: exact full science equality, seven quantity checks, closed schema and validate_record with genuine target history pass; source originals and root log hashes match; fresh helper inspect captures seventeen inputs. |
| Root full integration gate | passed | True | ScaleupMech:arthrospira-platensis-14067-biomass-scale-context | Root actual exit 0: 44 records validated; 231 passed, 3 skipped, 7 subtests in 22.52 s. |
| Root governed-artifact gate | passed | True | ScaleupMech:arthrospira-platensis-14067-biomass-scale-context | Root actual exit 0: all 22 governed artifacts match. |

## Scientific And Domain Assessments

### Experimental strain identity

evidence: supported. Targets: ScaleupMech:arthrospira-platensis-14067-biomass-scale-context.

The experimental organism is reported as Arthrospira platensis from Paracas, Peru, strain no. 14067 from Limnologie, Rennes, France. The Lonar, India strain no. 14039 is mentioned only as an earlier selection comparator, with the comparative growth data not shown. No independently verified catalogue or taxonomy mapping is added.

### Vessel labels versus working volume

evidence: supported. Targets: ScaleupMech:arthrospira-platensis-14067-biomass-scale-context.

Section 2.2 describes laboratory 2 L photobioreactors and a 1000 L tubular Camargue photobioreactor in a greenhouse. These are reactor-size designations; the article does not separately identify nominal vessel capacity and measured working fill for the selected cultures. Initial medium, inoculum and final broth volumes are not resolved by those labels.

### Selected medium and unresolved run recipe

evidence: supported. Targets: ScaleupMech:arthrospira-platensis-14067-biomass-scale-context.

The modified Zarrouk, Hiri and Jourdan media were screened, and Section 3.1 states that modified Zarrouk’s medium was selected for the cultivation experiments. Table 1 gives the study formulations. Sections 3.3 and 3.4 investigate separate dilution and iron-source treatments; Sections 2.2, 3.5 and 3.6 do not explicitly assign a particular dilution or iron treatment to each selected light-series or greenhouse run. The study selection is retained without reconstructing those run-specific recipes.

### Laboratory light and control scope

evidence: supported. Targets: ScaleupMech:arthrospira-platensis-14067-biomass-scale-context.

The light-intensity experiments used 2 L photobioreactors at controlled 32 °C and 50 RPM with white LEDs. Section 3.5 identifies batch operation and five tested PPFD levels from 85 to 430 µmol/m²/s. The Section 2.2 PPFD values are volumetric averages measured over the reactor filled with ultrapure water, rather than measurements of light exposure within the growing biomass. The separate incubation-shaker settings are not assigned to this photobioreactor series.

### Laboratory source-calculated specific rate

evidence: supported. Targets: ScaleupMech:arthrospira-platensis-14067-biomass-scale-context.

The abstract reports the maximum specific growth rate in the selected light-intensity series as 0.12/day at 430 µmol/m²/s and explicitly describes the growth rates as calculated. Section 3.5 and Figure 8 bind this series to the 2 L batch photobioreactors. Figure 8 plots growth rate against PPFD and its caption specifies no replicate. The exact rate-calculation formula, culture-time window and OD-versus-dry-weight input for this specific rate are not supplied.

### Photoinhibition statements and actual Figure 8

evidence: supported. Targets: ScaleupMech:arthrospira-platensis-14067-biomass-scale-context.

Actual Figure 8 plots specific growth rate against PPFD, with the 85 µmol/m²/s point excluded from the displayed correlation. The retained 0.12/day is the abstract literal, not a digitized point or a value calculated from the fitted line. The abstract says photoinhibition was not observed at 430 µmol/m²/s, whereas Section 3.5 interprets the curve bending near 400 µmol/m²/s as reaching photoinhibition. These statements are not resolved into an extrapolated light optimum.

### Observed greenhouse run and date/day conflict

evidence: supported. Targets: ScaleupMech:arthrospira-platensis-14067-biomass-scale-context.

The greenhouse experiment used the 1000 L tubular Camargue photobioreactor in fed-batch mode, with harvesting and medium supplementation on days 12, 21 and 27. Section 3.6 calls it a 40-day run and also gives dates 11 March 2015 to 15 April 2015. The printed duration, calendar dates and source day indices are retained independently; no calendar-based replacement is calculated. Feed and harvest amounts and resulting liquid volumes are not provided.

### Actual Figure 9 and greenhouse exposure

evidence: supported. Targets: ScaleupMech:arthrospira-platensis-14067-biomass-scale-context.

Section 3.6 reports daily average greenhouse temperatures of 19.7–27.6 °C, with separate diurnal and nocturnal ranges. Actual Figure 9 plots daily average PPFD measured inside the greenhouse on the left axis and culture dry weight on the right axis against time since inoculation. The caption states no replicates. These variable greenhouse exposures are distinct from the controlled indoor laboratory conditions; graph values and uncertainty intervals are not digitized.

### Analytical method and rate basis

evidence: supported. Targets: ScaleupMech:arthrospira-platensis-14067-biomass-scale-context.

Dry weight was determined from 10 mL analytical culture samples collected on pre-weighed 0.7 µm filters, rinsed with ultrapure water and dried at 80 °C overnight. Optical density was measured at 880 nm. Section 2.3 defines productivities and nutrient-consumption rates using the change in dry weight or nutrient concentration divided by the elapsed time. The 10 mL assay aliquot is not an additional cultivation volume. The precise averaging of the greenhouse interval rates and the treatment of repeated harvests in those summaries are not specified.

### Pilot mean productivities and interval

evidence: supported. Targets: ScaleupMech:arthrospira-platensis-14067-biomass-scale-context.

Section 3.6 reports average volumetric and areal productivities of 55 mg/L/day and 6.19 g/m²/day from day 5 to day 40. These are the authors’ productivity summaries for the observed greenhouse culture, with the source calculation method described in Section 2.3. They are not final biomass concentrations, independent replicate means or quantities recalculated from Figure 9.

### Pilot maximum productivities and interval

evidence: supported. Targets: ScaleupMech:arthrospira-platensis-14067-biomass-scale-context.

The same paragraph reports maximum volumetric and areal productivities of 520 mg/L/day and 58.4 g/m²/day between day 10 and day 11. These maxima concern that interval, rather than the whole-run mean, and remain separate from the day 5–40 averages. No maximum is estimated from the graphic.

### Unresolved areal denominator

evidence: supported. Targets: ScaleupMech:arthrospira-platensis-14067-biomass-scale-context.

The areal-productivity unit is reported as g/m²/day. Section 2.2 gives the reactor specific area as 8.84 m²/m³, and Section 3.6 locates it in a 60 m² greenhouse, but the article does not explicitly identify which area supplies the denominator of the retained areal productivities. Neither figure is adopted as that denominator, and no area or conversion between areal and volumetric productivity is calculated.

### Scale-context boundary and replication

evidence: supported. Targets: ScaleupMech:arthrospira-platensis-14067-biomass-scale-context.

The source investigates indoor 2 L batch cultivation and a greenhouse 1000 L fed-batch run of the same reported strain. The selected laboratory endpoint is a specific growth rate, whereas the selected greenhouse endpoints are volumetric and areal biomass productivities over defined day intervals. These distinct endpoints, operating modes and exposures do not establish a matched cross-scale performance comparison or isolate volume as a causal factor. Figures 8 and 9 explicitly report no replicate or replicates, respectively.

### Article-specific rights

evidence: supported. Targets: ScaleupMech:arthrospira-platensis-14067-biomass-scale-context.

The article-specific notice licenses the 2017 authors’ article under Creative Commons Attribution 4.0. The paper is published in Fermentation, volume 3, article 59.

### Independent source continuity, native CREATE and attributed gates

provenance: supported. Targets: ScaleupMech:arthrospira-platensis-14067-biomass-scale-context.

Fresh exact native equality and authentic history connect the current record to my prior independent firsthand source assessment. No private finding is promoted to a canonical occurrence. Root gate attribution and source-access limits are explicit.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-1 | https://doi.org/10.3390/fermentation3040059; PDF page 3, Section 2.1, Strain, first paragraph | supports | The experimental organism is reported as Arthrospira platensis from Paracas, Peru, strain no. 14067 from Limnologie, Rennes, France. The Lonar, India strain no. 14039 is mentioned only as an earlier selection comparator, with the comparative growth data not shown. No independently verified catalogue or taxonomy mapping is added. |
| primary-2 | https://doi.org/10.3390/fermentation3040059; PDF page 3, Section 2.2, Culture Conditions, second and third paragraphs; PDF page 10, Sections 3.5 and 3.6 | supports | Section 2.2 describes laboratory 2 L photobioreactors and a 1000 L tubular Camargue photobioreactor in a greenhouse. These are reactor-size designations; the article does not separately identify nominal vessel capacity and measured working fill for the selected cultures. Initial medium, inoculum and final broth volumes are not resolved by those labels. |
| primary-3 | https://doi.org/10.3390/fermentation3040059; PDF pages 3–4, Section 2.1, Table 1 and Section 3.1, Culture Media Comparison; PDF pages 6–10, Sections 3.3 and 3.4; PDF pages 10–11, Sections 3.5 and 3.6 | supports | The modified Zarrouk, Hiri and Jourdan media were screened, and Section 3.1 states that modified Zarrouk’s medium was selected for the cultivation experiments. Table 1 gives the study formulations. Sections 3.3 and 3.4 investigate separate dilution and iron-source treatments; Sections 2.2, 3.5 and 3.6 do not explicitly assign a particular dilution or iron treatment to each selected light-series or greenhouse run. The study selection is retained without reconstructing those run-specific recipes. |
| primary-4 | https://doi.org/10.3390/fermentation3040059; PDF page 3, Section 2.2, second paragraph; PDF page 10, Section 3.5, Effect of Light Intensity on Spirulina Growth, sole paragraph | supports | The light-intensity experiments used 2 L photobioreactors at controlled 32 °C and 50 RPM with white LEDs. Section 3.5 identifies batch operation and five tested PPFD levels from 85 to 430 µmol/m²/s. The Section 2.2 PPFD values are volumetric averages measured over the reactor filled with ultrapure water, rather than measurements of light exposure within the growing biomass. The separate incubation-shaker settings are not assigned to this photobioreactor series. |
| primary-5 | https://doi.org/10.3390/fermentation3040059; PDF page 1, Abstract, light-intensity sentences; PDF page 10, Section 3.5 and actual Figure 8, axes and caption | supports | The abstract reports the maximum specific growth rate in the selected light-intensity series as 0.12/day at 430 µmol/m²/s and explicitly describes the growth rates as calculated. Section 3.5 and Figure 8 bind this series to the 2 L batch photobioreactors. Figure 8 plots growth rate against PPFD and its caption specifies no replicate. The exact rate-calculation formula, culture-time window and OD-versus-dry-weight input for this specific rate are not supplied. |
| primary-6 | https://doi.org/10.3390/fermentation3040059; PDF page 1, Abstract; PDF page 10, Section 3.5, final sentence, and actual Figure 8 with caption | supports | Actual Figure 8 plots specific growth rate against PPFD, with the 85 µmol/m²/s point excluded from the displayed correlation. The retained 0.12/day is the abstract literal, not a digitized point or a value calculated from the fitted line. The abstract says photoinhibition was not observed at 430 µmol/m²/s, whereas Section 3.5 interprets the curve bending near 400 µmol/m²/s as reaching photoinhibition. These statements are not resolved into an extrapolated light optimum. |
| primary-7 | https://doi.org/10.3390/fermentation3040059; PDF page 10, Section 3.6, Spirulina Cultivation Run in a 1000 L Camargue PBR, opening paragraph continuing onto page 11 | supports | The greenhouse experiment used the 1000 L tubular Camargue photobioreactor in fed-batch mode, with harvesting and medium supplementation on days 12, 21 and 27. Section 3.6 calls it a 40-day run and also gives dates 11 March 2015 to 15 April 2015. The printed duration, calendar dates and source day indices are retained independently; no calendar-based replacement is calculated. Feed and harvest amounts and resulting liquid volumes are not provided. |
| primary-8 | https://doi.org/10.3390/fermentation3040059; PDF page 11, Section 3.6, temperature paragraph and actual Figure 9, both ordinate labels, time axis, legend and caption | supports | Section 3.6 reports daily average greenhouse temperatures of 19.7–27.6 °C, with separate diurnal and nocturnal ranges. Actual Figure 9 plots daily average PPFD measured inside the greenhouse on the left axis and culture dry weight on the right axis against time since inoculation. The caption states no replicates. These variable greenhouse exposures are distinct from the controlled indoor laboratory conditions; graph values and uncertainty intervals are not digitized. |
| primary-9 | https://doi.org/10.3390/fermentation3040059; PDF page 4, Section 2.3, Growth Data, all three paragraphs and rate equation; PDF pages 10–11, Section 3.6 | supports | Dry weight was determined from 10 mL analytical culture samples collected on pre-weighed 0.7 µm filters, rinsed with ultrapure water and dried at 80 °C overnight. Optical density was measured at 880 nm. Section 2.3 defines productivities and nutrient-consumption rates using the change in dry weight or nutrient concentration divided by the elapsed time. The 10 mL assay aliquot is not an additional cultivation volume. The precise averaging of the greenhouse interval rates and the treatment of repeated harvests in those summaries are not specified. |
| primary-10 | https://doi.org/10.3390/fermentation3040059; PDF page 11, Section 3.6, final paragraph after Figure 9, final clause; PDF page 4, Section 2.3, rate equation | supports | Section 3.6 reports average volumetric and areal productivities of 55 mg/L/day and 6.19 g/m²/day from day 5 to day 40. These are the authors’ productivity summaries for the observed greenhouse culture, with the source calculation method described in Section 2.3. They are not final biomass concentrations, independent replicate means or quantities recalculated from Figure 9. |
| primary-11 | https://doi.org/10.3390/fermentation3040059; PDF page 11, Section 3.6, final paragraph after Figure 9, maximum clause; PDF page 4, Section 2.3, rate equation | supports | The same paragraph reports maximum volumetric and areal productivities of 520 mg/L/day and 58.4 g/m²/day between day 10 and day 11. These maxima concern that interval, rather than the whole-run mean, and remain separate from the day 5–40 averages. No maximum is estimated from the graphic. |
| primary-12 | https://doi.org/10.3390/fermentation3040059; PDF page 3, Section 2.2, final sentence; PDF page 10, Section 3.6, opening paragraph; PDF page 11, Section 3.6, final paragraph | supports | The areal-productivity unit is reported as g/m²/day. Section 2.2 gives the reactor specific area as 8.84 m²/m³, and Section 3.6 locates it in a 60 m² greenhouse, but the article does not explicitly identify which area supplies the denominator of the retained areal productivities. Neither figure is adopted as that denominator, and no area or conversion between areal and volumetric productivity is calculated. |
| primary-13 | https://doi.org/10.3390/fermentation3040059; PDF pages 3–4, Sections 2.2 and 2.3; PDF pages 10–11, Sections 3.5 and 3.6 and Figures 8 and 9 captions | supports | The source investigates indoor 2 L batch cultivation and a greenhouse 1000 L fed-batch run of the same reported strain. The selected laboratory endpoint is a specific growth rate, whereas the selected greenhouse endpoints are volumetric and areal biomass productivities over defined day intervals. These distinct endpoints, operating modes and exposures do not establish a matched cross-scale performance comparison or isolate volume as a causal factor. Figures 8 and 9 explicitly report no replicate or replicates, respectively. |
| primary-14 | https://doi.org/10.3390/fermentation3040059; PDF page 1, publication header and DOI; PDF page 14, article-specific copyright and licence notice | supports | The article-specific notice licenses the 2017 authors’ article under Creative Commons Attribution 4.0. The paper is published in Fermentation, volume 3, article 59. |
| coverage-rights | https://mdpi-res.com/d_attachment/fermentation/fermentation-03-00059/article_deploy/fermentation-03-00059-v2.pdf; Original 14-page PDF SHA-256 29723d9750b49d5b9a633b6023a07023511eef2a1f196e7a77cbce152a8a4617; rights p. 14; actual original Figures 8 and 9 on pp. 10–11; private assessment source metadata and canonical continuity proof | context_only | My independent same-session source assessment completed at 2026-12-13T14:07:18.942776Z covered every retained claim, all seven quantities and actual Figures 8/9. The unchanged original PDF and both source-page images are freshly rehashed, and Figures 8/9 were viewed again during canonical preparation. The private report specifies exact text coverage and truncated excluded passages. CC BY 4.0 was read directly. No new complete-publication reread, supplement coverage, library transport or successful Drive publication is claimed. |
| canonical-continuity | .temp/oa-20261213/arthrospira14067-canonical-continuity.json; Full canonical/draft equality with history excluded; seven quantities; actual target schema and semantic checks; authentic CREATE sidecar | supports | Current canonical SHA-256 2e71f43c6b537d9032fcbe3d9298a0f68d947b84477325fdcc671bb4ff0862a6 equals frozen independently reviewed science 6cc02240739e610653d21dca8add35979dd21d20d33ce0893f46a69defc9c929 plus its sole authentic CREATE. Inline history and sidecar identify codex-review-yanglinensis as the prospective author; sidecar details and root receipt distinguish root writer execution. All seven complete quantities, both conditions, five measurements, absent comparisons and every other scientific field are unchanged. |
| private-assessment | .temp/oa-20261213/review-arthrospira-14067-draft-initial.json; SHA-256 0355722450e312cfe4623d44ff53266a96e882368fef2909503c4027cb7b3d2b; source, supported_assessments, quantity_audit, evidence_audit and limitations | context_only | Earlier independent private assessment passed with limitations and no findings. It covers all fourteen distinct source claims in fifty placements, seven quantities and actual Figures 8/9. It is private provenance for this first canonical assessment, not a canonical predecessor or resolved finding. |
| full-suite | .temp/oa-20261213/forty-four-gates-terminal-receipt.json; Root just check result and check-forty-four.log SHA-256 2fe190e9ebdc39ec92436e1193fa539f349ba48f35dafec83d73276799fbf585 | supports | Root executed just check after the two new CREATEs, starting 14:20:18Z and finishing 14:20:42Z with actual exit 0. The inspected exact log validates 44 records and reports 231 passed, 3 skipped, 7 subtests passed in 22.52 s. These are attributed integration results, not a new reviewer execution or scientific certification of other records. |
| vendored | .temp/oa-20261213/forty-four-gates-terminal-receipt.json; Root just check-vendored result and check-vendored-forty-four.log SHA-256 b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6 | supports | Root executed just check-vendored after the current CREATEs, finishing 14:20:45Z with actual exit 0. The exact inspected log confirms all 22 governed artifacts match. No hosted-check or later publication claim is made. |

## Limits And Additional Notes

- The source explicitly identifies Paracas strain 14067; no independent catalogue or taxonomy mapping was established. Lonar 14039 remains a selection comparator with data not shown.
- Reactor designations 2 L and 1000 L do not specify actual working fills. Initial medium, transferred inoculum, harvest amounts and final culture volumes remain unresolved.
- The laboratory specific-rate formula, calculation window and OD-versus-dry-weight input, and the greenhouse areal denominator, averaging and harvest-accounting details remain unreported. No rate, area, ratio or fill is newly calculated.
- Figure 8 states no replicate and Figure 9 no replicates. Means and maxima refer to different source day windows; no numerical uncertainty or independent-run replication is borrowed from other experiments.
- The source’s 40-day wording versus 11 March–15 April 2015 dates, and its photoinhibition statements, remain unresolved. Distinct laboratory and greenhouse endpoints/modes/exposures justify scale context without a manufactured quantitative transfer comparison.
- Primary text coverage is exactly that documented in the private assessment: pp. 1–6, p. 8, retained pp. 10–11, conclusions/references/licence pp. 12–14. The broader pp. 7–9 extraction was partly truncated and excluded numeric tables were not claimed fully assessed. All retained claims were recovered through focused text or actual figures. Current work freshly views Figures 8/9 and verifies original hashes; it does not claim a second complete-publication reread.
- The current held working-tree bytes and authentic history are attested. The captured Git revision is the committed base, not a claim that these new working-tree files have already been committed or published.
- Root integration results are explicitly attributed. No hosted check, merge decision, source sharing or scientific verdict for another record is asserted. Source files remain outside Git and library transport was not invoked.
- Only this new immutable review bundle is saved. The scientific record, history, earlier private review and author ledger remain unchanged.
- This is the first canonical scientific assessment by this reviewer for the target. The earlier private assessment 0355722450e312cfe4623d44ff53266a96e882368fef2909503c4027cb7b3d2b contained no findings; it is contextual provenance, not a canonical predecessor or synthetic resolution.
- Source-file fingerprints and actual access coverage are retained in the private assessment and fresh captured continuity proof. The helper captures repository-local metadata/ledgers, while original full text remains outside the repository.
- The first inspection invocation rejected an absolute script path before producing a capture. The path was corrected to repository-relative and the complete preparation/check command then exited 0. This was a local capture-command correction, not a record or source defect.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T142438Z-arthrospira14067-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent canonical review of Arthrospira platensis 14067 laboratory and
  greenhouse scale context
started_at: '2026-12-13T14:22:44.519386Z'
finished_at: '2026-12-13T14:24:38.822448Z'
reviewer:
  identity: Codex discover_yeast_fungal review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: Yang (/root/review_yanglinensis) authored the prospective science
    and source ledger. Root executed native CREATE with that author attribution. I
    authored neither this scientific input nor its native history and did not edit
    either. I independently assessed the primary text and actual Figures 8/9 for the
    frozen private draft, then freshly verified the complete canonical science, authentic
    history and unchanged originals. My unrelated algal drafts are not this target.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The canonical record faithfully preserves two actual cultivation contexts
  and seven reported quantities for source strain 14067. Reactor designations remain
  distinct from unknown working fills; the calculated laboratory specific growth rate
  and greenhouse mean versus maximum productivities retain their different endpoints
  and day windows. SCALE_CONTEXT with no comparisons is appropriate. The source’s
  duration and photoinhibition conflicts, unreplicated runs and unresolved area/calculation
  details remain explicit. No findings.
source:
  git_revision: 84cbfe9b5fec198ad2ce44e5bc9c8053d9870677
  state: working_tree
  inputs:
  - path: .temp/oa-20261213/arthrospira-14067-source-ledger.md
    sha256: fb994522d890ebeaf4d127a8b7f6a5f8424a0948e7cdae01a1e7265f30903cd3
    role: context
  - path: .temp/oa-20261213/arthrospira-platensis-14067-biomass-scale-context.json
    sha256: 6cc02240739e610653d21dca8add35979dd21d20d33ce0893f46a69defc9c929
    role: context
  - path: .temp/oa-20261213/arthrospira14067-canonical-continuity.json
    sha256: 7e6465e79eb7a77b1661e1830ea4c473effc67220ae00554a30571b72c3ca192
    role: context
  - path: .temp/oa-20261213/arthrospira14067-native-apply-v1-receipt.json
    sha256: b3528c4c9637401b25e2bd609521d722affafa18f7d6664f6481d06594d4f578
    role: context
  - path: .temp/oa-20261213/arthrospira14067-native-apply-v1.log
    sha256: f89d9999e360f23d85572f59cb99b24784cd5034d6d5415969f69aafd3732705
    role: context
  - path: .temp/oa-20261213/check-forty-four.log
    sha256: 2fe190e9ebdc39ec92436e1193fa539f349ba48f35dafec83d73276799fbf585
    role: context
  - path: .temp/oa-20261213/check-vendored-forty-four.log
    sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
    role: context
  - path: .temp/oa-20261213/forty-four-gates-terminal-receipt.json
    sha256: ed4108412acc05234eec7d921f9b95d6da330285b94652ee2dac715384dfec9f
    role: context
  - path: .temp/oa-20261213/forty-four-native-apply-receipts.json
    sha256: 107c26b86bfbe186c3797eba4082695f68750bbe4fa14420e53b3c29a7d47387
    role: context
  - path: .temp/oa-20261213/forty-four-root-native-proof.json
    sha256: 9b68f99ff2ddf2246606f3b1f6720fdd931f2f123fe8fcd96eec654200e1bef2
    role: context
  - path: .temp/oa-20261213/prepare_arthrospira14067_canonical.py
    sha256: 6d17e97d96e9a5c2df5002076833e771d1d070f44504272dd832d482ddc4c6b8
    role: context
  - path: .temp/oa-20261213/review-arthrospira-14067-draft-initial.json
    sha256: 0355722450e312cfe4623d44ff53266a96e882368fef2909503c4027cb7b3d2b
    role: context
  - path: .temp/oa-20261213/review-arthrospira-14067-draft-initial.md
    sha256: 8d4320d8470661aad84328876e58f5637e2828fe46d8422e1d30e99de6dd2ae0
    role: context
  - path: data/scale_transfers/arthrospira-platensis-14067-biomass-scale-context.yaml
    sha256: 2e71f43c6b537d9032fcbe3d9298a0f68d947b84477325fdcc671bb4ff0862a6
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/arthrospira-platensis-14067-biomass-scale-context/2026-12-13T141950Z-codex-review-yanglinensis-ac7814.yaml
    sha256: acb2aad0f7fda7129858548250b23b0f552b45cdbf1cbb514b68042919e3ccc0
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
targets:
- target_id: ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  path: data/scale_transfers/arthrospira-platensis-14067-biomass-scale-context.yaml
  label: Arthrospira platensis 14067 laboratory and greenhouse biomass scale context
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/arthrospira-platensis-14067-biomass-scale-context.yaml
    role: Native maintained scientific record through just new-history
scope:
  description: 'Full maintained record: two actual conditions, seven quantities (two
    source-designated reactor volumes and five reported-calculation endpoints), all
    fourteen distinct source claims in fifty placements, zero comparison objects,
    explicit source conflicts/limits and authentic sole CREATE.'
  selection: Exact requested current native record SHA-256 2e71f43c6b537d9032fcbe3d9298a0f68d947b84477325fdcc671bb4ff0862a6
    at held Git base 84cbfe9b5fec198ad2ce44e5bc9c8053d9870677; no sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  exclusions:
  - target: Separate media/dilution/iron endpoints, earlier selection comparator strain
      14039, techno-economic model, uninspected excluded graphics, future versions
      and other records.
    reason: Outside the retained scientific scope. No missing working volume, areal
      denominator, raw rate, uncertainty interval or matched cross-scale endpoint
      is reconstructed.
checks:
- check_id: primary
  name: Independent retained primary-source and figure assessment
  status: passed
  required: true
  summary: The canonical record faithfully preserves two actual cultivation contexts
    and seven reported quantities for source strain 14067. Reactor designations remain
    distinct from unknown working fills; the calculated laboratory specific growth
    rate and greenhouse mean versus maximum productivities retain their different
    endpoints and day windows. SCALE_CONTEXT with no comparisons is appropriate. The
    source’s duration and photoinhibition conflicts, unreplicated runs and unresolved
    area/calculation details remain explicit. No findings.
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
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
  - primary-14
  - coverage-rights
  scope_note: Full retained science coverage uses my actual same-session source work,
    documented in the private assessment, with fresh original-file hashes and Figures
    8/9 viewing. This is not a claim that every excluded publication graphic was inspected.
- check_id: native-target
  name: Reviewer exact native target, quantity and provenance checks
  command: .venv/bin/python .temp/oa-20261213/prepare_arthrospira14067_canonical.py
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: 'Actual reviewer exit 0: exact full science equality, seven quantity checks,
    closed schema and validate_record with genuine target history pass; source originals
    and root log hashes match; fresh helper inspect captures seventeen inputs.'
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - canonical-continuity
  - private-assessment
- check_id: full-suite
  name: Root full integration gate
  command: just check
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: 'Root actual exit 0: 44 records validated; 231 passed, 3 skipped, 7 subtests
    in 22.52 s.'
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - full-suite
  scope_note: Root execution after both new CREATEs, independently inspected receipt/log
    hashes. No duplicate full gate execution by this reviewer.
- check_id: vendored
  name: Root governed-artifact gate
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: 'Root actual exit 0: all 22 governed artifacts match.'
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - vendored
evidence:
- evidence_id: primary-1
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation3040059
  locator: PDF page 3, Section 2.1, Strain, first paragraph
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: supports
  summary: The experimental organism is reported as Arthrospira platensis from Paracas,
    Peru, strain no. 14067 from Limnologie, Rennes, France. The Lonar, India strain
    no. 14039 is mentioned only as an earlier selection comparator, with the comparative
    growth data not shown. No independently verified catalogue or taxonomy mapping
    is added.
- evidence_id: primary-2
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation3040059
  locator: PDF page 3, Section 2.2, Culture Conditions, second and third paragraphs;
    PDF page 10, Sections 3.5 and 3.6
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: supports
  summary: Section 2.2 describes laboratory 2 L photobioreactors and a 1000 L tubular
    Camargue photobioreactor in a greenhouse. These are reactor-size designations;
    the article does not separately identify nominal vessel capacity and measured
    working fill for the selected cultures. Initial medium, inoculum and final broth
    volumes are not resolved by those labels.
- evidence_id: primary-3
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation3040059
  locator: PDF pages 3–4, Section 2.1, Table 1 and Section 3.1, Culture Media Comparison;
    PDF pages 6–10, Sections 3.3 and 3.4; PDF pages 10–11, Sections 3.5 and 3.6
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: supports
  summary: The modified Zarrouk, Hiri and Jourdan media were screened, and Section
    3.1 states that modified Zarrouk’s medium was selected for the cultivation experiments.
    Table 1 gives the study formulations. Sections 3.3 and 3.4 investigate separate
    dilution and iron-source treatments; Sections 2.2, 3.5 and 3.6 do not explicitly
    assign a particular dilution or iron treatment to each selected light-series or
    greenhouse run. The study selection is retained without reconstructing those run-specific
    recipes.
- evidence_id: primary-4
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation3040059
  locator: PDF page 3, Section 2.2, second paragraph; PDF page 10, Section 3.5, Effect
    of Light Intensity on Spirulina Growth, sole paragraph
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: supports
  summary: The light-intensity experiments used 2 L photobioreactors at controlled
    32 °C and 50 RPM with white LEDs. Section 3.5 identifies batch operation and five
    tested PPFD levels from 85 to 430 µmol/m²/s. The Section 2.2 PPFD values are volumetric
    averages measured over the reactor filled with ultrapure water, rather than measurements
    of light exposure within the growing biomass. The separate incubation-shaker settings
    are not assigned to this photobioreactor series.
- evidence_id: primary-5
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation3040059
  locator: PDF page 1, Abstract, light-intensity sentences; PDF page 10, Section 3.5
    and actual Figure 8, axes and caption
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: supports
  summary: The abstract reports the maximum specific growth rate in the selected light-intensity
    series as 0.12/day at 430 µmol/m²/s and explicitly describes the growth rates
    as calculated. Section 3.5 and Figure 8 bind this series to the 2 L batch photobioreactors.
    Figure 8 plots growth rate against PPFD and its caption specifies no replicate.
    The exact rate-calculation formula, culture-time window and OD-versus-dry-weight
    input for this specific rate are not supplied.
- evidence_id: primary-6
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation3040059
  locator: PDF page 1, Abstract; PDF page 10, Section 3.5, final sentence, and actual
    Figure 8 with caption
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: supports
  summary: Actual Figure 8 plots specific growth rate against PPFD, with the 85 µmol/m²/s
    point excluded from the displayed correlation. The retained 0.12/day is the abstract
    literal, not a digitized point or a value calculated from the fitted line. The
    abstract says photoinhibition was not observed at 430 µmol/m²/s, whereas Section
    3.5 interprets the curve bending near 400 µmol/m²/s as reaching photoinhibition.
    These statements are not resolved into an extrapolated light optimum.
- evidence_id: primary-7
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation3040059
  locator: PDF page 10, Section 3.6, Spirulina Cultivation Run in a 1000 L Camargue
    PBR, opening paragraph continuing onto page 11
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: supports
  summary: The greenhouse experiment used the 1000 L tubular Camargue photobioreactor
    in fed-batch mode, with harvesting and medium supplementation on days 12, 21 and
    27. Section 3.6 calls it a 40-day run and also gives dates 11 March 2015 to 15
    April 2015. The printed duration, calendar dates and source day indices are retained
    independently; no calendar-based replacement is calculated. Feed and harvest amounts
    and resulting liquid volumes are not provided.
- evidence_id: primary-8
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation3040059
  locator: PDF page 11, Section 3.6, temperature paragraph and actual Figure 9, both
    ordinate labels, time axis, legend and caption
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: supports
  summary: Section 3.6 reports daily average greenhouse temperatures of 19.7–27.6
    °C, with separate diurnal and nocturnal ranges. Actual Figure 9 plots daily average
    PPFD measured inside the greenhouse on the left axis and culture dry weight on
    the right axis against time since inoculation. The caption states no replicates.
    These variable greenhouse exposures are distinct from the controlled indoor laboratory
    conditions; graph values and uncertainty intervals are not digitized.
- evidence_id: primary-9
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation3040059
  locator: PDF page 4, Section 2.3, Growth Data, all three paragraphs and rate equation;
    PDF pages 10–11, Section 3.6
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: supports
  summary: Dry weight was determined from 10 mL analytical culture samples collected
    on pre-weighed 0.7 µm filters, rinsed with ultrapure water and dried at 80 °C
    overnight. Optical density was measured at 880 nm. Section 2.3 defines productivities
    and nutrient-consumption rates using the change in dry weight or nutrient concentration
    divided by the elapsed time. The 10 mL assay aliquot is not an additional cultivation
    volume. The precise averaging of the greenhouse interval rates and the treatment
    of repeated harvests in those summaries are not specified.
- evidence_id: primary-10
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation3040059
  locator: PDF page 11, Section 3.6, final paragraph after Figure 9, final clause;
    PDF page 4, Section 2.3, rate equation
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: supports
  summary: Section 3.6 reports average volumetric and areal productivities of 55 mg/L/day
    and 6.19 g/m²/day from day 5 to day 40. These are the authors’ productivity summaries
    for the observed greenhouse culture, with the source calculation method described
    in Section 2.3. They are not final biomass concentrations, independent replicate
    means or quantities recalculated from Figure 9.
- evidence_id: primary-11
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation3040059
  locator: PDF page 11, Section 3.6, final paragraph after Figure 9, maximum clause;
    PDF page 4, Section 2.3, rate equation
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: supports
  summary: The same paragraph reports maximum volumetric and areal productivities
    of 520 mg/L/day and 58.4 g/m²/day between day 10 and day 11. These maxima concern
    that interval, rather than the whole-run mean, and remain separate from the day
    5–40 averages. No maximum is estimated from the graphic.
- evidence_id: primary-12
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation3040059
  locator: PDF page 3, Section 2.2, final sentence; PDF page 10, Section 3.6, opening
    paragraph; PDF page 11, Section 3.6, final paragraph
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: supports
  summary: The areal-productivity unit is reported as g/m²/day. Section 2.2 gives
    the reactor specific area as 8.84 m²/m³, and Section 3.6 locates it in a 60 m²
    greenhouse, but the article does not explicitly identify which area supplies the
    denominator of the retained areal productivities. Neither figure is adopted as
    that denominator, and no area or conversion between areal and volumetric productivity
    is calculated.
- evidence_id: primary-13
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation3040059
  locator: PDF pages 3–4, Sections 2.2 and 2.3; PDF pages 10–11, Sections 3.5 and
    3.6 and Figures 8 and 9 captions
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: supports
  summary: The source investigates indoor 2 L batch cultivation and a greenhouse 1000
    L fed-batch run of the same reported strain. The selected laboratory endpoint
    is a specific growth rate, whereas the selected greenhouse endpoints are volumetric
    and areal biomass productivities over defined day intervals. These distinct endpoints,
    operating modes and exposures do not establish a matched cross-scale performance
    comparison or isolate volume as a causal factor. Figures 8 and 9 explicitly report
    no replicate or replicates, respectively.
- evidence_id: primary-14
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation3040059
  locator: PDF page 1, publication header and DOI; PDF page 14, article-specific copyright
    and licence notice
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: supports
  summary: The article-specific notice licenses the 2017 authors’ article under Creative
    Commons Attribution 4.0. The paper is published in Fermentation, volume 3, article
    59.
- evidence_id: coverage-rights
  kind: primary_source
  reference: https://mdpi-res.com/d_attachment/fermentation/fermentation-03-00059/article_deploy/fermentation-03-00059-v2.pdf
  locator: Original 14-page PDF SHA-256 29723d9750b49d5b9a633b6023a07023511eef2a1f196e7a77cbce152a8a4617;
    rights p. 14; actual original Figures 8 and 9 on pp. 10–11; private assessment
    source metadata and canonical continuity proof
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: context_only
  summary: My independent same-session source assessment completed at 2026-12-13T14:07:18.942776Z
    covered every retained claim, all seven quantities and actual Figures 8/9. The
    unchanged original PDF and both source-page images are freshly rehashed, and Figures
    8/9 were viewed again during canonical preparation. The private report specifies
    exact text coverage and truncated excluded passages. CC BY 4.0 was read directly.
    No new complete-publication reread, supplement coverage, library transport or
    successful Drive publication is claimed.
- evidence_id: canonical-continuity
  kind: validation
  reference: .temp/oa-20261213/arthrospira14067-canonical-continuity.json
  locator: Full canonical/draft equality with history excluded; seven quantities;
    actual target schema and semantic checks; authentic CREATE sidecar
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: supports
  summary: Current canonical SHA-256 2e71f43c6b537d9032fcbe3d9298a0f68d947b84477325fdcc671bb4ff0862a6
    equals frozen independently reviewed science 6cc02240739e610653d21dca8add35979dd21d20d33ce0893f46a69defc9c929
    plus its sole authentic CREATE. Inline history and sidecar identify codex-review-yanglinensis
    as the prospective author; sidecar details and root receipt distinguish root writer
    execution. All seven complete quantities, both conditions, five measurements,
    absent comparisons and every other scientific field are unchanged.
- evidence_id: private-assessment
  kind: prior_review
  reference: .temp/oa-20261213/review-arthrospira-14067-draft-initial.json
  locator: SHA-256 0355722450e312cfe4623d44ff53266a96e882368fef2909503c4027cb7b3d2b;
    source, supported_assessments, quantity_audit, evidence_audit and limitations
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: context_only
  summary: Earlier independent private assessment passed with limitations and no findings.
    It covers all fourteen distinct source claims in fifty placements, seven quantities
    and actual Figures 8/9. It is private provenance for this first canonical assessment,
    not a canonical predecessor or resolved finding.
- evidence_id: full-suite
  kind: validation
  reference: .temp/oa-20261213/forty-four-gates-terminal-receipt.json
  locator: Root just check result and check-forty-four.log SHA-256 2fe190e9ebdc39ec92436e1193fa539f349ba48f35dafec83d73276799fbf585
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: supports
  summary: Root executed just check after the two new CREATEs, starting 14:20:18Z
    and finishing 14:20:42Z with actual exit 0. The inspected exact log validates
    44 records and reports 231 passed, 3 skipped, 7 subtests passed in 22.52 s. These
    are attributed integration results, not a new reviewer execution or scientific
    certification of other records.
- evidence_id: vendored
  kind: validation
  reference: .temp/oa-20261213/forty-four-gates-terminal-receipt.json
  locator: Root just check-vendored result and check-vendored-forty-four.log SHA-256
    b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
  accessed_at: '2026-12-13T14:22:44.642813Z'
  support: supports
  summary: Root executed just check-vendored after the current CREATEs, finishing
    14:20:45Z with actual exit 0. The exact inspected log confirms all 22 governed
    artifacts match. No hosted-check or later publication claim is made.
assessments:
- assessment_id: primary-1
  area: evidence
  topic: Experimental strain identity
  outcome: supported
  summary: The experimental organism is reported as Arthrospira platensis from Paracas,
    Peru, strain no. 14067 from Limnologie, Rennes, France. The Lonar, India strain
    no. 14039 is mentioned only as an earlier selection comparator, with the comparative
    growth data not shown. No independently verified catalogue or taxonomy mapping
    is added.
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - primary-1
- assessment_id: primary-2
  area: evidence
  topic: Vessel labels versus working volume
  outcome: supported
  summary: Section 2.2 describes laboratory 2 L photobioreactors and a 1000 L tubular
    Camargue photobioreactor in a greenhouse. These are reactor-size designations;
    the article does not separately identify nominal vessel capacity and measured
    working fill for the selected cultures. Initial medium, inoculum and final broth
    volumes are not resolved by those labels.
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - primary-2
- assessment_id: primary-3
  area: evidence
  topic: Selected medium and unresolved run recipe
  outcome: supported
  summary: The modified Zarrouk, Hiri and Jourdan media were screened, and Section
    3.1 states that modified Zarrouk’s medium was selected for the cultivation experiments.
    Table 1 gives the study formulations. Sections 3.3 and 3.4 investigate separate
    dilution and iron-source treatments; Sections 2.2, 3.5 and 3.6 do not explicitly
    assign a particular dilution or iron treatment to each selected light-series or
    greenhouse run. The study selection is retained without reconstructing those run-specific
    recipes.
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - primary-3
- assessment_id: primary-4
  area: evidence
  topic: Laboratory light and control scope
  outcome: supported
  summary: The light-intensity experiments used 2 L photobioreactors at controlled
    32 °C and 50 RPM with white LEDs. Section 3.5 identifies batch operation and five
    tested PPFD levels from 85 to 430 µmol/m²/s. The Section 2.2 PPFD values are volumetric
    averages measured over the reactor filled with ultrapure water, rather than measurements
    of light exposure within the growing biomass. The separate incubation-shaker settings
    are not assigned to this photobioreactor series.
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - primary-4
- assessment_id: primary-5
  area: evidence
  topic: Laboratory source-calculated specific rate
  outcome: supported
  summary: The abstract reports the maximum specific growth rate in the selected light-intensity
    series as 0.12/day at 430 µmol/m²/s and explicitly describes the growth rates
    as calculated. Section 3.5 and Figure 8 bind this series to the 2 L batch photobioreactors.
    Figure 8 plots growth rate against PPFD and its caption specifies no replicate.
    The exact rate-calculation formula, culture-time window and OD-versus-dry-weight
    input for this specific rate are not supplied.
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - primary-5
- assessment_id: primary-6
  area: evidence
  topic: Photoinhibition statements and actual Figure 8
  outcome: supported
  summary: Actual Figure 8 plots specific growth rate against PPFD, with the 85 µmol/m²/s
    point excluded from the displayed correlation. The retained 0.12/day is the abstract
    literal, not a digitized point or a value calculated from the fitted line. The
    abstract says photoinhibition was not observed at 430 µmol/m²/s, whereas Section
    3.5 interprets the curve bending near 400 µmol/m²/s as reaching photoinhibition.
    These statements are not resolved into an extrapolated light optimum.
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - primary-6
- assessment_id: primary-7
  area: evidence
  topic: Observed greenhouse run and date/day conflict
  outcome: supported
  summary: The greenhouse experiment used the 1000 L tubular Camargue photobioreactor
    in fed-batch mode, with harvesting and medium supplementation on days 12, 21 and
    27. Section 3.6 calls it a 40-day run and also gives dates 11 March 2015 to 15
    April 2015. The printed duration, calendar dates and source day indices are retained
    independently; no calendar-based replacement is calculated. Feed and harvest amounts
    and resulting liquid volumes are not provided.
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - primary-7
- assessment_id: primary-8
  area: evidence
  topic: Actual Figure 9 and greenhouse exposure
  outcome: supported
  summary: Section 3.6 reports daily average greenhouse temperatures of 19.7–27.6
    °C, with separate diurnal and nocturnal ranges. Actual Figure 9 plots daily average
    PPFD measured inside the greenhouse on the left axis and culture dry weight on
    the right axis against time since inoculation. The caption states no replicates.
    These variable greenhouse exposures are distinct from the controlled indoor laboratory
    conditions; graph values and uncertainty intervals are not digitized.
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - primary-8
- assessment_id: primary-9
  area: evidence
  topic: Analytical method and rate basis
  outcome: supported
  summary: Dry weight was determined from 10 mL analytical culture samples collected
    on pre-weighed 0.7 µm filters, rinsed with ultrapure water and dried at 80 °C
    overnight. Optical density was measured at 880 nm. Section 2.3 defines productivities
    and nutrient-consumption rates using the change in dry weight or nutrient concentration
    divided by the elapsed time. The 10 mL assay aliquot is not an additional cultivation
    volume. The precise averaging of the greenhouse interval rates and the treatment
    of repeated harvests in those summaries are not specified.
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - primary-9
- assessment_id: primary-10
  area: evidence
  topic: Pilot mean productivities and interval
  outcome: supported
  summary: Section 3.6 reports average volumetric and areal productivities of 55 mg/L/day
    and 6.19 g/m²/day from day 5 to day 40. These are the authors’ productivity summaries
    for the observed greenhouse culture, with the source calculation method described
    in Section 2.3. They are not final biomass concentrations, independent replicate
    means or quantities recalculated from Figure 9.
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - primary-10
- assessment_id: primary-11
  area: evidence
  topic: Pilot maximum productivities and interval
  outcome: supported
  summary: The same paragraph reports maximum volumetric and areal productivities
    of 520 mg/L/day and 58.4 g/m²/day between day 10 and day 11. These maxima concern
    that interval, rather than the whole-run mean, and remain separate from the day
    5–40 averages. No maximum is estimated from the graphic.
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - primary-11
- assessment_id: primary-12
  area: evidence
  topic: Unresolved areal denominator
  outcome: supported
  summary: The areal-productivity unit is reported as g/m²/day. Section 2.2 gives
    the reactor specific area as 8.84 m²/m³, and Section 3.6 locates it in a 60 m²
    greenhouse, but the article does not explicitly identify which area supplies the
    denominator of the retained areal productivities. Neither figure is adopted as
    that denominator, and no area or conversion between areal and volumetric productivity
    is calculated.
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - primary-12
- assessment_id: primary-13
  area: evidence
  topic: Scale-context boundary and replication
  outcome: supported
  summary: The source investigates indoor 2 L batch cultivation and a greenhouse 1000
    L fed-batch run of the same reported strain. The selected laboratory endpoint
    is a specific growth rate, whereas the selected greenhouse endpoints are volumetric
    and areal biomass productivities over defined day intervals. These distinct endpoints,
    operating modes and exposures do not establish a matched cross-scale performance
    comparison or isolate volume as a causal factor. Figures 8 and 9 explicitly report
    no replicate or replicates, respectively.
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - primary-13
- assessment_id: primary-14
  area: evidence
  topic: Article-specific rights
  outcome: supported
  summary: The article-specific notice licenses the 2017 authors’ article under Creative
    Commons Attribution 4.0. The paper is published in Fermentation, volume 3, article
    59.
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - primary-14
- assessment_id: canonical-provenance
  area: provenance
  topic: Independent source continuity, native CREATE and attributed gates
  outcome: supported
  summary: Fresh exact native equality and authentic history connect the current record
    to my prior independent firsthand source assessment. No private finding is promoted
    to a canonical occurrence. Root gate attribution and source-access limits are
    explicit.
  target_ids:
  - ScaleupMech:arthrospira-platensis-14067-biomass-scale-context
  evidence_ids:
  - canonical-continuity
  - private-assessment
  - coverage-rights
  - full-suite
  - vendored
findings: []
actions: []
limitations:
- The source explicitly identifies Paracas strain 14067; no independent catalogue
  or taxonomy mapping was established. Lonar 14039 remains a selection comparator
  with data not shown.
- Reactor designations 2 L and 1000 L do not specify actual working fills. Initial
  medium, transferred inoculum, harvest amounts and final culture volumes remain unresolved.
- The laboratory specific-rate formula, calculation window and OD-versus-dry-weight
  input, and the greenhouse areal denominator, averaging and harvest-accounting details
  remain unreported. No rate, area, ratio or fill is newly calculated.
- Figure 8 states no replicate and Figure 9 no replicates. Means and maxima refer
  to different source day windows; no numerical uncertainty or independent-run replication
  is borrowed from other experiments.
- The source’s 40-day wording versus 11 March–15 April 2015 dates, and its photoinhibition
  statements, remain unresolved. Distinct laboratory and greenhouse endpoints/modes/exposures
  justify scale context without a manufactured quantitative transfer comparison.
- 'Primary text coverage is exactly that documented in the private assessment: pp.
  1–6, p. 8, retained pp. 10–11, conclusions/references/licence pp. 12–14. The broader
  pp. 7–9 extraction was partly truncated and excluded numeric tables were not claimed
  fully assessed. All retained claims were recovered through focused text or actual
  figures. Current work freshly views Figures 8/9 and verifies original hashes; it
  does not claim a second complete-publication reread.'
- The current held working-tree bytes and authentic history are attested. The captured
  Git revision is the committed base, not a claim that these new working-tree files
  have already been committed or published.
- Root integration results are explicitly attributed. No hosted check, merge decision,
  source sharing or scientific verdict for another record is asserted. Source files
  remain outside Git and library transport was not invoked.
- Only this new immutable review bundle is saved. The scientific record, history,
  earlier private review and author ledger remain unchanged.
notes:
- This is the first canonical scientific assessment by this reviewer for the target.
  The earlier private assessment 0355722450e312cfe4623d44ff53266a96e882368fef2909503c4027cb7b3d2b
  contained no findings; it is contextual provenance, not a canonical predecessor
  or synthetic resolution.
- Source-file fingerprints and actual access coverage are retained in the private
  assessment and fresh captured continuity proof. The helper captures repository-local
  metadata/ledgers, while original full text remains outside the repository.
- The first inspection invocation rejected an absolute script path before producing
  a capture. The path was corrected to repository-relative and the complete preparation/check
  command then exited 0. This was a local capture-command correction, not a record
  or source defect.
tags:
- independent
- canonical
- arthrospira14067
- scale-context
- bounded-source-coverage
```
