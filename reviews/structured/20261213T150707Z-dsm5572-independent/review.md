# Independent canonical review of K. marxianus DSM 5572 lactose growth-rate scale transfer

- Review: 20261213T150707Z-dsm5572-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T15:07:06.343774Z
- Finished UTC: 2026-12-13T15:07:07.105145Z
- Reviewer: Codex discover_yeast_fungal review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The canonical record supports the actual DSM 5572 microtiter-to-flask SSM 50 g/L lactose comparison at 37 °C. All five quantities retain their exact source roles: 350 μL working volume, 100 mL flask with 40 mL initial medium, and source-calculated μmax 0.32/0.45 h−1. The explicit higher-flask interpretation, table-specific replication/RSD, timing and strain-label limits are preserved. Complete native science equals the independently reviewed input apart from its authentic CREATE; no canonical findings.

## Scope And Provenance

Full retained native science: two actual cultivation conditions, five quantities, two source-calculated rate measurements, one observed comparison, thirteen distinct evidence objects across fifty-one placements, limitations/gaps and the authentic sole CREATE.

Selection: Exact requested native SHA-256 68e40fa5d2098cb68b5b16ba50ce0ea0ffcdeec99fbc2eef3d4f08c6f96b1fef at held base 5181a0c643abc0e02a2f39ee25c62abca67fbf90; no sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 5181a0c643abc0e02a2f39ee25c62abca67fbf90.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer | data/scale_transfers/kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.yaml | maintained | Kluyveromyces marxianus DSM 5572 growth-rate comparison from microtiter culture to flask |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent retained source, actual figures and collection-scope review | passed | True | ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer | The canonical record supports the actual DSM 5572 microtiter-to-flask SSM 50 g/L lactose comparison at 37 °C. All five quantities retain their exact source roles: 350 μL working volume, 100 mL flask with 40 mL initial medium, and source-calculated μmax 0.32/0.45 h−1. The explicit higher-flask interpretation, table-specific replication/RSD, timing and strain-label limits are preserved. Complete native science equals the independently reviewed input apart from its authentic CREATE; no canonical findings. |
| Fresh canonical equality, authentic history and helper input capture | passed | True | ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer | Actual exit 0: all five quantities, closed shape and semantics pass with genuine target history; full science equals private input and all source/gate hashes match. Helper inspection captures 22 exact inputs. |
| Documented native validator launcher attempt | failed | False | ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer | Launcher failed before validation because sandbox denied opening the external uv cache. Original log and receipt retained; installed entrypoint completes the required check. |
| Installed native corpus validator | passed | True | ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer | This reviewer actual exit 0: validated 51 scale-transfer records. |
| Root full 51-record integration gate | passed | True | ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer | Root actual exit 0: 51 records validated; 231 passed, 3 skipped, 7 subtests in 24.85 s. |
| Root governed-artifact gate | passed | True | ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer | Root actual exit 0: all 22 governed artifacts match. |

## Scientific And Domain Assessments

### Article strain and selected cohort

identity: supported. Targets: ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.

Section 2.1 identifies wild-type Kluyveromyces marxianus DSM 5572 as one of three strains obtained from DSMZ. This record retains DSM 5572 alone at 37 °C on SSM with 50 g/L lactose. The other strains are separate cultures, not replicates or synonyms of this strain. Experimental attribution comes from the paper.

### Independent collection designation only

identity: supported. Targets: ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.

The official DSMZ page independently gives Name: Kluyveromyces marxianus and DSM No.: 5572. This verifies the collection designation and species label only. The paper supplies the cultivation experiments; catalogue maintenance conditions, origin, other collection numbers and historical labels are not imported.

### SSM formulation and medium-specific scope

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.

The selected cultures use semi-synthetic medium (SSM) with 50 g/L lactose at 37 °C. Section 2.3 gives the basal SSM as 5 g/L yeast extract, 0.7 g/L MgSO4, 1 g/L KH2PO4, 0.1 g/L K2HPO4 and 5 g/L (NH4)2SO4, with pH 5.5. The lactose stock is sterilized separately. This is the SSM cohort, not cheese whey permeate or later 130 g/L lactose medium. The formulation pH does not establish active pH control or matching pH trajectories.

### Washed preculture and separate seed volumes

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.

The general growth-kinetics inoculum protocol starts with a colony from YPDA, an overnight preculture in YPD and washing at least twice with water before inoculating the appropriate medium at initial OD600 0.1. The microtiter method explicitly repeats that starting OD600. Section 2.6 refers to the previously described washed preculture for flasks. An absolute transferred inoculum volume is not supplied for the selected pair; 4 mL YPD in a 15 mL tube describes the preceding culture, not either retained production-scale volume.

### Microtiter working volume and cultivation controls

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.

Growth testing uses 350 μL explicitly identified as working volume in a sterile round-bottom 96-well microtiter plate covered with gas-permeable transparent film and monitored using a Sunrise absorbance reader. Section 2.4 states 15 h monitoring, triplicate conditions and averages of at least two independent experiments. It does not specify cultivation agitation or oxygen-transfer measurements. The shaking program in Section 2.5.2 belongs to a separate enzyme-reaction assay and is not assigned to this growth culture.

### Flask vessel and initial-medium roles

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.

The selected flask arm is DSM 5572 at 37 °C in 40 mL SSM with 50 g/L lactose. Section 2.6 uses 100 mL Erlenmeyer flasks and agitation at 200 rpm. The vessel designation and medium amount are separate volume roles: the paper does not call 40 mL a final broth amount or explicitly a working volume. Analytical sample amounts are separate, and no inoculum is added to manufacture an unreported culture volume.

### Source-calculated exponential-phase endpoint

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.

The retained endpoint is maximum specific growth rate μmax calculated during exponential growth. Section 2.7.1 determines the rate by linear regression of ln OD600 against time in hours. These are source calculations from actual cultures, not final optical density, gravimetric biomass concentration, ethanol production, lag duration or a simulated scale result. The source does not state the exact fitted interval or regression uncertainty for the selected table cells.

### Microtiter rate, table replication and actual heatmap

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.

Table 1 assigns μmax 0.32 h−1 to the DSM 5572 block, Lactose 50 row, 37 °C column. Its footnote defines means with n = 3 and RSD &lt; 15%, without a cell-specific numerical uncertainty. The Methods separately describes triplicate conditions and averaging over at least two independent experiments; their aggregation is not reconstructed. Figure 1A identifies this strain/temperature/carbon-source cohort, while Figure 1B is maximum OD600, a distinct endpoint. Table 1 is the numerical authority.

### Flask rate, table replication and actual trajectory membership

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.

Table 5 assigns μmax 0.45 h−1 to DSM 5572 at 37 °C. Section 3.3 paragraph 5 describes its values as means of three independent experiments. This rate cell is unstarred and therefore has RSD &lt; 10% according to the table footnote. Its numerical SD or confidence interval is not stated. Biomass at 24 h, lactose at 10 h and yield confidence intervals belong to different columns. Actual Figure 3F is the corresponding strain at 37 °C; its OD600, pH, lactose and ethanol trajectories do not independently give the retained μmax or a fixed sampling time for it.

### Explicit directional observed transfer

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.

Section 3.3 explicitly presents flask scale-up on SSM with 50 g/L lactose from the microtiter tests. The Discussion states that flask μmax values on this medium are higher than microtiter values, while microcultivation is useful for anticipating physiological temperature response. Tables 1 and 5 support the separate DSM 5572, 37 °C pair 0.32 and 0.45 h−1. The directional interpretation is source-reported; no pair-specific significance test, equivalence, new fold change or causal volume effect is inferred. Predictive usefulness of the screen does not turn either culture into a model.

### Timing, concentration conflict and excluded cohorts

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.

Section 2.4 describes 15 h growth monitoring, whereas Section 3.1 paragraph 4 assigns final OD600 to 16 h. Neither observation duration is the fitted μmax interval. The low-sugar Methods literal 2 g/L differs from Table 1’s 20 g/L label; the selected 50 g/L lactose is consistently identified. General statistical methods and tests of other endpoints do not supply a significance test for this interscale growth-rate pair. The separate enzyme kinetics, 130 g/L lactose and actual whey cultures, other strains and temperatures, industrial simulation and techno-economic content are excluded.

### Strain-specific source-label conflict

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.

Section 2.1 and the selected Table 1 and Table 5 blocks identify DSM 5572. A separate glucose sentence in Section 3.1 paragraph 4 repeats DSM 5422 for the 0.34 h−1 glucose result which Table 1 places under DSM 5572. That disagreement is not used to reassign any selected lactose observation. The retained lactose rates are transcribed directly from the DSM 5572 table headers.

### Article-specific rights

evidence: supported. Targets: ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.

The article-specific JATS permissions identify copyright 2025 De Micco, Radice, Di Fidio, Agrimi and Pisano and link the Creative Commons Attribution licence to version 4.0. This applies to the inspected article evidence; no third-party licence exception is identified in the inspected Figures 1 and 3 captions.

### Authentic CREATE, exact scientific continuity and independent source-review scope

provenance: supported. Targets: ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.

All retained native science equals the privately reviewed input. Original source author, root writer executor and independent reviewer are distinguished. Source files and precise earlier access coverage are bound without claiming new catalogue access. Native validation attempts and root integration results are accurately attributed. This is the first canonical assessment, with no private finding promoted to canonical ancestry.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | https://doi.org/10.3389/fmicb.2025.1663736; Section 2.1 Strains and maintenance, sole paragraph; Table 1 and Table 5, DSM 5572 blocks | supports | Section 2.1 identifies wild-type Kluyveromyces marxianus DSM 5572 as one of three strains obtained from DSMZ. This record retains DSM 5572 alone at 37 °C on SSM with 50 g/L lactose. The other strains are separate cultures, not replicates or synonyms of this strain. Experimental attribution comes from the paper. |
| source-2 | https://www.dsmz.de/collection/catalogue/details/culture/DSM-5572; Official catalogue Name and DSM No. fields and copyright footer; directly read 13 December 2026 | supports | The official DSMZ page independently gives Name: Kluyveromyces marxianus and DSM No.: 5572. This verifies the collection designation and species label only. The paper supplies the cultivation experiments; catalogue maintenance conditions, origin, other collection numbers and historical labels are not imported. |
| source-3 | https://doi.org/10.3389/fmicb.2025.1663736; Section 2.3 Preparation of culture media, sole paragraph; Table 1 DSM 5572/Lactose 50/37 °C columns; Section 3.3 Flask fermentation tests, paragraph 1; Table 5 caption and DSM 5572/37 °C row | supports | The selected cultures use semi-synthetic medium (SSM) with 50 g/L lactose at 37 °C. Section 2.3 gives the basal SSM as 5 g/L yeast extract, 0.7 g/L MgSO4, 1 g/L KH2PO4, 0.1 g/L K2HPO4 and 5 g/L (NH4)2SO4, with pH 5.5. The lactose stock is sterilized separately. This is the SSM cohort, not cheese whey permeate or later 130 g/L lactose medium. The formulation pH does not establish active pH control or matching pH trajectories. |
| source-4 | https://doi.org/10.3389/fmicb.2025.1663736; Section 2.2 Inoculum preparation, sole paragraph; Section 2.4 Growth curves in microtiter plates, opening sentences; Section 2.6 Flask growth tests, opening sentences | supports | The general growth-kinetics inoculum protocol starts with a colony from YPDA, an overnight preculture in YPD and washing at least twice with water before inoculating the appropriate medium at initial OD600 0.1. The microtiter method explicitly repeats that starting OD600. Section 2.6 refers to the previously described washed preculture for flasks. An absolute transferred inoculum volume is not supplied for the selected pair; 4 mL YPD in a 15 mL tube describes the preceding culture, not either retained production-scale volume. |
| source-5 | https://doi.org/10.3389/fmicb.2025.1663736; Section 2.4 Growth curves in microtiter plates, sole paragraph; Section 2.5.2 Kinetics of o-nitrophenyl-β-galactose hydrolysis, separate assay | supports | Growth testing uses 350 μL explicitly identified as working volume in a sterile round-bottom 96-well microtiter plate covered with gas-permeable transparent film and monitored using a Sunrise absorbance reader. Section 2.4 states 15 h monitoring, triplicate conditions and averages of at least two independent experiments. It does not specify cultivation agitation or oxygen-transfer measurements. The shaking program in Section 2.5.2 belongs to a separate enzyme-reaction assay and is not assigned to this growth culture. |
| source-6 | https://doi.org/10.3389/fmicb.2025.1663736; Section 2.6 Flask growth tests, sole paragraph; Table 5 caption and DSM 5572/37 °C row | supports | The selected flask arm is DSM 5572 at 37 °C in 40 mL SSM with 50 g/L lactose. Section 2.6 uses 100 mL Erlenmeyer flasks and agitation at 200 rpm. The vessel designation and medium amount are separate volume roles: the paper does not call 40 mL a final broth amount or explicitly a working volume. Analytical sample amounts are separate, and no inoculum is added to manufacture an unreported culture volume. |
| source-7 | https://doi.org/10.3389/fmicb.2025.1663736; Section 2.4 Growth curves in microtiter plates, rate-calculation sentence; Section 2.7.1 Determination of cell biomass, final sentence | supports | The retained endpoint is maximum specific growth rate μmax calculated during exponential growth. Section 2.7.1 determines the rate by linear regression of ln OD600 against time in hours. These are source calculations from actual cultures, not final optical density, gravimetric biomass concentration, ethanol production, lag duration or a simulated scale result. The source does not state the exact fitted interval or regression uncertainty for the selected table cells. |
| source-8 | https://doi.org/10.3389/fmicb.2025.1663736; Table 1, DSM 5572 block, Lactose 50 row, μmax (h−1), 37 °C column, full caption and footnote; Section 2.4, final two sentences; actual Figure 1A–B and caption | supports | Table 1 assigns μmax 0.32 h−1 to the DSM 5572 block, Lactose 50 row, 37 °C column. Its footnote defines means with n = 3 and RSD &lt; 15%, without a cell-specific numerical uncertainty. The Methods separately describes triplicate conditions and averaging over at least two independent experiments; their aggregation is not reconstructed. Figure 1A identifies this strain/temperature/carbon-source cohort, while Figure 1B is maximum OD600, a distinct endpoint. Table 1 is the numerical authority. |
| source-9 | https://doi.org/10.3389/fmicb.2025.1663736; Table 5, DSM 5572 block, 37 °C row, μmax (h−1) column, caption and footnotes; Section 3.3 Flask fermentation tests, paragraphs 2 and 5; actual Figure 3F and caption | supports | Table 5 assigns μmax 0.45 h−1 to DSM 5572 at 37 °C. Section 3.3 paragraph 5 describes its values as means of three independent experiments. This rate cell is unstarred and therefore has RSD &lt; 10% according to the table footnote. Its numerical SD or confidence interval is not stated. Biomass at 24 h, lactose at 10 h and yield confidence intervals belong to different columns. Actual Figure 3F is the corresponding strain at 37 °C; its OD600, pH, lactose and ethanol trajectories do not independently give the retained μmax or a fixed sampling time for it. |
| source-10 | https://doi.org/10.3389/fmicb.2025.1663736; Section 3.3 Flask fermentation tests, paragraph 1; Section 4 Discussion, paragraph 9 beginning Regarding flask fermentation on SSM-50 g/L lactose; Table 1 DSM 5572/Lactose 50/37 °C and Table 5 DSM 5572/37 °C rate cells | supports | Section 3.3 explicitly presents flask scale-up on SSM with 50 g/L lactose from the microtiter tests. The Discussion states that flask μmax values on this medium are higher than microtiter values, while microcultivation is useful for anticipating physiological temperature response. Tables 1 and 5 support the separate DSM 5572, 37 °C pair 0.32 and 0.45 h−1. The directional interpretation is source-reported; no pair-specific significance test, equivalence, new fold change or causal volume effect is inferred. Predictive usefulness of the screen does not turn either culture into a model. |
| source-11 | https://doi.org/10.3389/fmicb.2025.1663736; Section 2.4; Section 3.1 Microtiter plate growth assays, paragraph 4; Table 1 caption; Section 2.8 Statistical methods; Sections 3.2–3.5 headings and cohort descriptions; Section 4 Discussion, paragraph 9 | supports | Section 2.4 describes 15 h growth monitoring, whereas Section 3.1 paragraph 4 assigns final OD600 to 16 h. Neither observation duration is the fitted μmax interval. The low-sugar Methods literal 2 g/L differs from Table 1’s 20 g/L label; the selected 50 g/L lactose is consistently identified. General statistical methods and tests of other endpoints do not supply a significance test for this interscale growth-rate pair. The separate enzyme kinetics, 130 g/L lactose and actual whey cultures, other strains and temperatures, industrial simulation and techno-economic content are excluded. |
| source-12 | https://doi.org/10.3389/fmicb.2025.1663736; Section 2.1; Table 1 DSM 5572 block, Glucose 50 and Lactose 50 rows at 37 °C; Table 5 DSM 5572/37 °C row; Section 3.1 Microtiter plate growth assays, paragraph 4 | supports | Section 2.1 and the selected Table 1 and Table 5 blocks identify DSM 5572. A separate glucose sentence in Section 3.1 paragraph 4 repeats DSM 5422 for the 0.34 h−1 glucose result which Table 1 places under DSM 5572. That disagreement is not used to reassign any selected lactose observation. The retained lactose rates are transcribed directly from the DSM 5572 table headers. |
| source-13 | https://doi.org/10.3389/fmicb.2025.1663736; JATS article-meta/permissions and licence href http://creativecommons.org/licenses/by/4.0/; Figure 1 and Figure 3 captions | supports | The article-specific JATS permissions identify copyright 2025 De Micco, Radice, Di Fidio, Agrimi and Pisano and link the Creative Commons Attribution licence to version 4.0. This applies to the inspected article evidence; no third-party licence exception is identified in the inspected Figures 1 and 3 captions. |
| source-coverage | https://doi.org/10.3389/fmicb.2025.1663736; Existing JATS original SHA-256 7e63524884b1759694a925138b670e5a0a1d9df34e7f2bfcbc6cb416a0cda04d; retained Methods/Results, full Tables 1/5, actual Figures 1/3, Discussion paragraph 9, Conclusion and permissions; source-check metadata 001175aae6860c4206a6ed178dad5a779e39303217030dab05992c72131365fa | context_only | My same-session private assessment independently read complete retained Methods 2.1–2.4, 2.6, 2.7.1 and 2.8; Results 3.1/3.3; actual JATS Tables 1/5 with headers, rowspans and footnotes; Discussion paragraph 9; Conclusion and relevant separate assay/cohort exclusions. Actual Figure 1 and Figure 3 images were viewed: Figure 1A is μmax, Figure 1B OD600, and Figure 3F is the selected DSM 5572/37 °C trajectory. Figure error bars are not rate uncertainty. Canonical preparation freshly rehashes the original and graphic files and verifies whole-input continuity; no second full source/figure/catalogue reread is claimed. Exact earlier coverage, limited failed/truncated reads and recovered passages remain in my private assessment. |
| private-review | .temp/oa-20261213/review-dsm5572-draft-initial.json; SHA-256 622f3ae082ab14caddb3b5fb4bad8e1567aa65b2bf58bfd60751ddfbd5949b65; all five quantities, thirteen distinct evidence objects in fifty-one placements; explicit source/collection coverage and limitations | context_only | The immutable private independent assessment passed with limitations and no findings. It supplies documented firsthand same-session source coverage. It is prospective context, not a prior canonical finding or synthetic resolution. |
| native-continuity | .temp/oa-20261213/dsm5572-canonical-continuity.json; Exact whole-science equality; actual sidecar/inline history; quantities/closed schema/semantic rules; source and receipt/log hashes | supports | Current native SHA-256 68e40fa5d2098cb68b5b16ba50ce0ea0ffcdeec99fbc2eef3d4f08c6f96b1fef equals independently reviewed draft 5ba55c6663279f840992dabe3cb24bc9aedc3293405e298b8125e997d8cc8b30 except its genuine sole CREATE. All five whole quantities, conditions, measurements, comparisons, evidence and limitations are identical. The inline and sidecar curator is codex-discover-bacterial, the actual source author; sidecar details and root process receipt explicitly distinguish root as native writer executor. No history placeholder or scientific edit was introduced by this reviewer. |
| native-attempts | .temp/oa-20261213/dsm7239-5572-canonical-native-validate-installed-receipt.json; Both original uv and installed-entrypoint logs/receipts are captured; uv exit 2 at 15:04:05Z, installed native validator exit 0 at 15:04:16Z | supports | My documented uv run --locked scaleupmech validate attempt failed before validation because sandbox access to the external uv cache was denied. The retained log is not described as a scientific or schema failure. I then ran .venv/bin/scaleupmech validate successfully: actual exit 0, 51 records. Both exact receipts/log hashes are preserved; no escalation, dependency change or duplicate integration run. |
| root-gates | .temp/oa-20261213/fifty-one-gates-terminal-receipt.json; Root terminal receipt and check-fifty-one.log SHA-256 2ae604faea006dee5bfbd48d904009e8a2cc9906dbae29fcab7b0d3365681222; check-vendored-fifty-one.log SHA-256 b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6 | supports | Root ran just check after all three native CREATEs, 14:59:55–15:00:23Z, actual exit 0: 51 records, 231 passed, 3 skipped, 7 subtests in 24.85 s. Root ran just check-vendored, actual exit 0 at 15:00:25Z: all 22 governed artifacts match. I independently inspected these exact receipts/log hashes and contents. Gate launch had 95 review bundles; later helper saves are checked separately. These are root executions, not my own full/vendored runs or scientific certification of other records. |

## Limits And Additional Notes

- The selected rate calculations use exponential-phase OD600 observations. Exact fit bounds, fit uncertainty and numerical per-rate SD/CI are not reported; source RSD thresholds are not converted into intervals.
- Table 1 means n = 3/RSD &lt; 15% and Methods triplicate conditions/at least two independent experiments have unresolved aggregation. Table 5 means three independent experiments and unstarred RSD &lt; 10% remain separate. Figure 3 trajectory mean ± SD does not supply μmax uncertainty.
- Methods 15 h monitoring and Results 16 h final OD remain distinct from rate timing. Separate Table 5 concentration/yield timepoints and confidence intervals do not belong to the rate column.
- The 350 μL working volume, 100 mL nominal flask and 40 mL initial-medium amount are distinct roles. Seed, inoculum, final broth and nominal well capacity are not inferred or summed.
- Same strain/SSM lactose concentration/temperature and the explicit source comparison support the selected directional pair. Different geometry/film and unreported plate agitation prevent matched oxygen-transfer or volume-only causal claims. Medium formulation pH 5.5 does not imply matched controlled trajectories.
- The separate Section 3.1 glucose result repeats DSM 5422 for 0.34 h−1 while Table 1 assigns that glucose value to DSM 5572. This source-label disagreement remains outside the retained lactose pair; no cross-strain reassignment is inferred.
- The source lacks a rate-pair significance or equivalence result. General statistical methods, other endpoints and microculture predictive usefulness are not model-culture evidence or pair-specific inference.
- CC BY 4.0 applies to the inspected article. Official DSMZ identity/designation corroboration remains separate from its ©2026 footer; no open catalogue licence, alternative accession, taxonomy mapping, maintenance conditions or origin is imported.
- The earlier same-session source/table/figure/catalogue inspection is documented precisely in the captured private assessment. Its completion timestamp bounds uninstrumented individual local/view access; no artificial exact access time is assigned. Fresh canonical work rehashes originals and verifies target continuity, not a second full-publication or catalogue reread.
- The optional uv launcher failed before validation; its exact attempt is retained and the installed native validator passed. Root full/vendored results are attributed, not represented as this reviewer’s executions.
- Private prospective review is contextual provenance with no findings; no canonical predecessor or synthetic resolution is created. New working-tree records/reviews are not claimed as already committed, published or remotely validated, and no Drive-sharing completion is asserted.
- Only this target receives a scientific verdict; no scientific certification of the other 50 records. Records, history, previous reviews, source originals, Git and library state remain unchanged.
- Source-specific table and figure assignments remain strain-specific despite the shared paper. The independently reviewed source metadata and private source review are captured as provenance, not represented as newly fetched full text.
- The source author and native inline curator are codex-discover-bacterial. The authentic sidecar and root receipt explicitly state that root executes the native writer. Reviewer identity is the distinct discover_yeast_fungal agent.
- The original failed uv receipt and successful installed-validator receipt are both captured. No failed or partial attempt was deleted or overwritten.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T150707Z-dsm5572-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent canonical review of K. marxianus DSM 5572 lactose growth-rate scale
  transfer
started_at: '2026-12-13T15:07:06.343774Z'
finished_at: '2026-12-13T15:07:07.105145Z'
reviewer:
  identity: Codex discover_yeast_fungal review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The bacterial agent authored this prospective scientific record
    and its ledger; root executed native CREATE using that author identity and explicit
    executor attribution. I authored neither the scientific input nor the native record/history
    and have not edited them. I independently read the retained primary text, actual
    figures and official collection metadata in my private assessment, then freshly
    read canonical fields, verified exact whole-input equality and authenticated history/source/receipt
    hashes. The other same-paper strains remain separately assessed targets.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: 'The canonical record supports the actual DSM 5572 microtiter-to-flask SSM
  50 g/L lactose comparison at 37 °C. All five quantities retain their exact source
  roles: 350 μL working volume, 100 mL flask with 40 mL initial medium, and source-calculated
  μmax 0.32/0.45 h−1. The explicit higher-flask interpretation, table-specific replication/RSD,
  timing and strain-label limits are preserved. Complete native science equals the
  independently reviewed input apart from its authentic CREATE; no canonical findings.'
source:
  git_revision: 5181a0c643abc0e02a2f39ee25c62abca67fbf90
  state: working_tree
  inputs:
  - path: .temp/oa-20261213/check-fifty-one.log
    sha256: 2ae604faea006dee5bfbd48d904009e8a2cc9906dbae29fcab7b0d3365681222
    role: context
  - path: .temp/oa-20261213/check-vendored-fifty-one.log
    sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
    role: context
  - path: .temp/oa-20261213/dsm5572-canonical-continuity.json
    sha256: 844455135486b63dc7435f99de8c8feaa6be3dccafd82a049c9daf3d86302378
    role: context
  - path: .temp/oa-20261213/dsm5572-native-apply-v1.log
    sha256: 51a6991a6d6ce255de40b6bbdafe04563096458d18776fcb7ccf8510d347856e
    role: context
  - path: .temp/oa-20261213/dsm5572-source-ledger.md
    sha256: e9156440921fcfb814529a7c0ed882118e69d19948a0cf526a3d5b6ee610a81d
    role: context
  - path: .temp/oa-20261213/dsm7239-5572-canonical-native-validate-installed-receipt.json
    sha256: cf10a7eb375a170f1850e59173b7148ffbf84f3817f716302ed75e00f18e12fc
    role: context
  - path: .temp/oa-20261213/dsm7239-5572-canonical-native-validate-installed.log
    sha256: c2bfe602bbc4f6cf3accc21406539d856f5b316a0170d65dcb7647cdfde6392b
    role: context
  - path: .temp/oa-20261213/dsm7239-5572-canonical-native-validate-receipt.json
    sha256: 60dcd32132c9843f8875377fc932ed5a577ee3659b17dd1c0408d5c9ea3efed3
    role: context
  - path: .temp/oa-20261213/dsm7239-5572-canonical-native-validate.log
    sha256: b51fba8fc74f9b458a4bbbbe3846cf46757c3ef1baeb95a7d7d0e90fbc09253e
    role: context
  - path: .temp/oa-20261213/dsm7239-5572-independent-source-check.json
    sha256: 001175aae6860c4206a6ed178dad5a779e39303217030dab05992c72131365fa
    role: context
  - path: .temp/oa-20261213/dsm7239-5572-source-metadata.json
    sha256: 50de8bca2d55a1fe22805cf150d8197532d98c8c40a15e337beed97b92d70b78
    role: context
  - path: .temp/oa-20261213/fifty-one-gates-terminal-receipt.json
    sha256: c2d60c11de69c7feac36550d2e168941812d533bd5079c9d8b55acf3d796bbdc
    role: context
  - path: .temp/oa-20261213/fifty-one-native-apply-receipts.json
    sha256: 5d21628150c391be58891f9cecf95bbbcd346a3445ded48948704175c1cf4a8e
    role: context
  - path: .temp/oa-20261213/fifty-one-root-native-proof.json
    sha256: 4747f2752eaf2ea79aafd302068fefcc9d30baa7637c7bf46ada269aa3a4ff3c
    role: context
  - path: .temp/oa-20261213/kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.json
    sha256: 5ba55c6663279f840992dabe3cb24bc9aedc3293405e298b8125e997d8cc8b30
    role: context
  - path: .temp/oa-20261213/prepare_dsm_canonical_reviews.py
    sha256: 840d45c57660c4e38a82c602040db017f66827031a8218e051f60acf090ad31b
    role: context
  - path: .temp/oa-20261213/review-dsm5572-draft-initial.json
    sha256: 622f3ae082ab14caddb3b5fb4bad8e1567aa65b2bf58bfd60751ddfbd5949b65
    role: context
  - path: .temp/oa-20261213/review-dsm5572-draft-initial.md
    sha256: 6fa74415ff443094ac299d0a3209304e1497192d215e4c7788191f8dcd1a4ee6
    role: context
  - path: data/scale_transfers/kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.yaml
    sha256: 68e40fa5d2098cb68b5b16ba50ce0ea0ffcdeec99fbc2eef3d4f08c6f96b1fef
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer/2026-12-13T145937Z-codex-discover-bacterial-1fc258.yaml
    sha256: 426c647ab65397e6aa00f74c48ab6e19393d6f19c55df8b89776bfd88a2aa9d9
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
targets:
- target_id: ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  path: data/scale_transfers/kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.yaml
  label: Kluyveromyces marxianus DSM 5572 growth-rate comparison from microtiter culture
    to flask
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer.yaml
    role: Native maintained scientific record through just new-history
scope:
  description: 'Full retained native science: two actual cultivation conditions, five
    quantities, two source-calculated rate measurements, one observed comparison,
    thirteen distinct evidence objects across fifty-one placements, limitations/gaps
    and the authentic sole CREATE.'
  selection: Exact requested native SHA-256 68e40fa5d2098cb68b5b16ba50ce0ea0ffcdeec99fbc2eef3d4f08c6f96b1fef
    at held base 5181a0c643abc0e02a2f39ee25c62abca67fbf90; no sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  exclusions:
  - target: Other strains and temperatures, other sugars, enzyme-reaction assays,
      high-lactose and actual whey cohorts, excluded analytical endpoints, industrial/TEA
      claims, PISCES, future versions and other native records.
    reason: Outside this selected strain-specific source-calculated rate pair. No
      quantitative fit interval, ratio, converted volume, culture aggregation or unreported
      endpoint uncertainty is reconstructed.
checks:
- check_id: science
  name: Independent retained source, actual figures and collection-scope review
  status: passed
  required: true
  summary: 'The canonical record supports the actual DSM 5572 microtiter-to-flask
    SSM 50 g/L lactose comparison at 37 °C. All five quantities retain their exact
    source roles: 350 μL working volume, 100 mL flask with 40 mL initial medium, and
    source-calculated μmax 0.32/0.45 h−1. The explicit higher-flask interpretation,
    table-specific replication/RSD, timing and strain-label limits are preserved.
    Complete native science equals the independently reviewed input apart from its
    authentic CREATE; no canonical findings.'
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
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
  - source-12
  - source-13
  - source-coverage
  - private-review
  scope_note: Documented earlier same-session firsthand source assessment plus fresh
    whole-native equality and original-file rehash. No second complete source or catalogue
    reread is asserted.
- check_id: continuity
  name: Fresh canonical equality, authentic history and helper input capture
  command: .venv/bin/python .temp/oa-20261213/prepare_dsm_canonical_reviews.py 5572
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: 'Actual exit 0: all five quantities, closed shape and semantics pass with
    genuine target history; full science equals private input and all source/gate
    hashes match. Helper inspection captures 22 exact inputs.'
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - native-continuity
  - source-coverage
- check_id: uv-attempt
  name: Documented native validator launcher attempt
  command: uv run --locked scaleupmech validate
  status: failed
  required: false
  exit_code: 2
  expected_exit_code: 0
  summary: Launcher failed before validation because sandbox denied opening the external
    uv cache. Original log and receipt retained; installed entrypoint completes the
    required check.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - native-attempts
  scope_note: Environment/launcher attempt only, not a scientific or native-schema
    failure.
- check_id: native
  name: Installed native corpus validator
  command: .venv/bin/scaleupmech validate
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: 'This reviewer actual exit 0: validated 51 scale-transfer records.'
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - native-attempts
  scope_note: Same installed native validator without uv cache access; no dependency
    modification.
- check_id: full-suite
  name: Root full 51-record integration gate
  command: just check
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: 'Root actual exit 0: 51 records validated; 231 passed, 3 skipped, 7 subtests
    in 24.85 s.'
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - root-gates
  scope_note: Root execution after CREATE, independently verified exact receipt/log.
    The gate began with 95 review bundles; new saved bundles are checked separately.
- check_id: vendored
  name: Root governed-artifact gate
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: 'Root actual exit 0: all 22 governed artifacts match.'
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - root-gates
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2025.1663736
  locator: Section 2.1 Strains and maintenance, sole paragraph; Table 1 and Table
    5, DSM 5572 blocks
  accessed_at: '2026-12-13T14:49:47.630861Z'
  support: supports
  summary: Section 2.1 identifies wild-type Kluyveromyces marxianus DSM 5572 as one
    of three strains obtained from DSMZ. This record retains DSM 5572 alone at 37
    °C on SSM with 50 g/L lactose. The other strains are separate cultures, not replicates
    or synonyms of this strain. Experimental attribution comes from the paper.
- evidence_id: source-2
  kind: database
  reference: https://www.dsmz.de/collection/catalogue/details/culture/DSM-5572
  locator: Official catalogue Name and DSM No. fields and copyright footer; directly
    read 13 December 2026
  accessed_at: '2026-12-13T14:49:47.630861Z'
  support: supports
  summary: 'The official DSMZ page independently gives Name: Kluyveromyces marxianus
    and DSM No.: 5572. This verifies the collection designation and species label
    only. The paper supplies the cultivation experiments; catalogue maintenance conditions,
    origin, other collection numbers and historical labels are not imported.'
- evidence_id: source-3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2025.1663736
  locator: Section 2.3 Preparation of culture media, sole paragraph; Table 1 DSM 5572/Lactose
    50/37 °C columns; Section 3.3 Flask fermentation tests, paragraph 1; Table 5 caption
    and DSM 5572/37 °C row
  accessed_at: '2026-12-13T14:49:47.630861Z'
  support: supports
  summary: The selected cultures use semi-synthetic medium (SSM) with 50 g/L lactose
    at 37 °C. Section 2.3 gives the basal SSM as 5 g/L yeast extract, 0.7 g/L MgSO4,
    1 g/L KH2PO4, 0.1 g/L K2HPO4 and 5 g/L (NH4)2SO4, with pH 5.5. The lactose stock
    is sterilized separately. This is the SSM cohort, not cheese whey permeate or
    later 130 g/L lactose medium. The formulation pH does not establish active pH
    control or matching pH trajectories.
- evidence_id: source-4
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2025.1663736
  locator: Section 2.2 Inoculum preparation, sole paragraph; Section 2.4 Growth curves
    in microtiter plates, opening sentences; Section 2.6 Flask growth tests, opening
    sentences
  accessed_at: '2026-12-13T14:49:47.630861Z'
  support: supports
  summary: The general growth-kinetics inoculum protocol starts with a colony from
    YPDA, an overnight preculture in YPD and washing at least twice with water before
    inoculating the appropriate medium at initial OD600 0.1. The microtiter method
    explicitly repeats that starting OD600. Section 2.6 refers to the previously described
    washed preculture for flasks. An absolute transferred inoculum volume is not supplied
    for the selected pair; 4 mL YPD in a 15 mL tube describes the preceding culture,
    not either retained production-scale volume.
- evidence_id: source-5
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2025.1663736
  locator: Section 2.4 Growth curves in microtiter plates, sole paragraph; Section
    2.5.2 Kinetics of o-nitrophenyl-β-galactose hydrolysis, separate assay
  accessed_at: '2026-12-13T14:49:47.630861Z'
  support: supports
  summary: Growth testing uses 350 μL explicitly identified as working volume in a
    sterile round-bottom 96-well microtiter plate covered with gas-permeable transparent
    film and monitored using a Sunrise absorbance reader. Section 2.4 states 15 h
    monitoring, triplicate conditions and averages of at least two independent experiments.
    It does not specify cultivation agitation or oxygen-transfer measurements. The
    shaking program in Section 2.5.2 belongs to a separate enzyme-reaction assay and
    is not assigned to this growth culture.
- evidence_id: source-6
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2025.1663736
  locator: Section 2.6 Flask growth tests, sole paragraph; Table 5 caption and DSM
    5572/37 °C row
  accessed_at: '2026-12-13T14:49:47.630861Z'
  support: supports
  summary: 'The selected flask arm is DSM 5572 at 37 °C in 40 mL SSM with 50 g/L lactose.
    Section 2.6 uses 100 mL Erlenmeyer flasks and agitation at 200 rpm. The vessel
    designation and medium amount are separate volume roles: the paper does not call
    40 mL a final broth amount or explicitly a working volume. Analytical sample amounts
    are separate, and no inoculum is added to manufacture an unreported culture volume.'
- evidence_id: source-7
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2025.1663736
  locator: Section 2.4 Growth curves in microtiter plates, rate-calculation sentence;
    Section 2.7.1 Determination of cell biomass, final sentence
  accessed_at: '2026-12-13T14:49:47.630861Z'
  support: supports
  summary: The retained endpoint is maximum specific growth rate μmax calculated during
    exponential growth. Section 2.7.1 determines the rate by linear regression of
    ln OD600 against time in hours. These are source calculations from actual cultures,
    not final optical density, gravimetric biomass concentration, ethanol production,
    lag duration or a simulated scale result. The source does not state the exact
    fitted interval or regression uncertainty for the selected table cells.
- evidence_id: source-8
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2025.1663736
  locator: Table 1, DSM 5572 block, Lactose 50 row, μmax (h−1), 37 °C column, full
    caption and footnote; Section 2.4, final two sentences; actual Figure 1A–B and
    caption
  accessed_at: '2026-12-13T14:49:47.630861Z'
  support: supports
  summary: Table 1 assigns μmax 0.32 h−1 to the DSM 5572 block, Lactose 50 row, 37
    °C column. Its footnote defines means with n = 3 and RSD < 15%, without a cell-specific
    numerical uncertainty. The Methods separately describes triplicate conditions
    and averaging over at least two independent experiments; their aggregation is
    not reconstructed. Figure 1A identifies this strain/temperature/carbon-source
    cohort, while Figure 1B is maximum OD600, a distinct endpoint. Table 1 is the
    numerical authority.
- evidence_id: source-9
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2025.1663736
  locator: Table 5, DSM 5572 block, 37 °C row, μmax (h−1) column, caption and footnotes;
    Section 3.3 Flask fermentation tests, paragraphs 2 and 5; actual Figure 3F and
    caption
  accessed_at: '2026-12-13T14:49:47.630861Z'
  support: supports
  summary: Table 5 assigns μmax 0.45 h−1 to DSM 5572 at 37 °C. Section 3.3 paragraph
    5 describes its values as means of three independent experiments. This rate cell
    is unstarred and therefore has RSD < 10% according to the table footnote. Its
    numerical SD or confidence interval is not stated. Biomass at 24 h, lactose at
    10 h and yield confidence intervals belong to different columns. Actual Figure
    3F is the corresponding strain at 37 °C; its OD600, pH, lactose and ethanol trajectories
    do not independently give the retained μmax or a fixed sampling time for it.
- evidence_id: source-10
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2025.1663736
  locator: Section 3.3 Flask fermentation tests, paragraph 1; Section 4 Discussion,
    paragraph 9 beginning Regarding flask fermentation on SSM-50 g/L lactose; Table
    1 DSM 5572/Lactose 50/37 °C and Table 5 DSM 5572/37 °C rate cells
  accessed_at: '2026-12-13T14:49:47.630861Z'
  support: supports
  summary: Section 3.3 explicitly presents flask scale-up on SSM with 50 g/L lactose
    from the microtiter tests. The Discussion states that flask μmax values on this
    medium are higher than microtiter values, while microcultivation is useful for
    anticipating physiological temperature response. Tables 1 and 5 support the separate
    DSM 5572, 37 °C pair 0.32 and 0.45 h−1. The directional interpretation is source-reported;
    no pair-specific significance test, equivalence, new fold change or causal volume
    effect is inferred. Predictive usefulness of the screen does not turn either culture
    into a model.
- evidence_id: source-11
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2025.1663736
  locator: Section 2.4; Section 3.1 Microtiter plate growth assays, paragraph 4; Table
    1 caption; Section 2.8 Statistical methods; Sections 3.2–3.5 headings and cohort
    descriptions; Section 4 Discussion, paragraph 9
  accessed_at: '2026-12-13T14:49:47.630861Z'
  support: supports
  summary: Section 2.4 describes 15 h growth monitoring, whereas Section 3.1 paragraph
    4 assigns final OD600 to 16 h. Neither observation duration is the fitted μmax
    interval. The low-sugar Methods literal 2 g/L differs from Table 1’s 20 g/L label;
    the selected 50 g/L lactose is consistently identified. General statistical methods
    and tests of other endpoints do not supply a significance test for this interscale
    growth-rate pair. The separate enzyme kinetics, 130 g/L lactose and actual whey
    cultures, other strains and temperatures, industrial simulation and techno-economic
    content are excluded.
- evidence_id: source-12
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2025.1663736
  locator: Section 2.1; Table 1 DSM 5572 block, Glucose 50 and Lactose 50 rows at
    37 °C; Table 5 DSM 5572/37 °C row; Section 3.1 Microtiter plate growth assays,
    paragraph 4
  accessed_at: '2026-12-13T14:49:47.630861Z'
  support: supports
  summary: Section 2.1 and the selected Table 1 and Table 5 blocks identify DSM 5572.
    A separate glucose sentence in Section 3.1 paragraph 4 repeats DSM 5422 for the
    0.34 h−1 glucose result which Table 1 places under DSM 5572. That disagreement
    is not used to reassign any selected lactose observation. The retained lactose
    rates are transcribed directly from the DSM 5572 table headers.
- evidence_id: source-13
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2025.1663736
  locator: JATS article-meta/permissions and licence href http://creativecommons.org/licenses/by/4.0/;
    Figure 1 and Figure 3 captions
  accessed_at: '2026-12-13T14:49:47.630861Z'
  support: supports
  summary: The article-specific JATS permissions identify copyright 2025 De Micco,
    Radice, Di Fidio, Agrimi and Pisano and link the Creative Commons Attribution
    licence to version 4.0. This applies to the inspected article evidence; no third-party
    licence exception is identified in the inspected Figures 1 and 3 captions.
- evidence_id: source-coverage
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2025.1663736
  locator: Existing JATS original SHA-256 7e63524884b1759694a925138b670e5a0a1d9df34e7f2bfcbc6cb416a0cda04d;
    retained Methods/Results, full Tables 1/5, actual Figures 1/3, Discussion paragraph
    9, Conclusion and permissions; source-check metadata 001175aae6860c4206a6ed178dad5a779e39303217030dab05992c72131365fa
  accessed_at: '2026-12-13T15:07:06.475224Z'
  support: context_only
  summary: 'My same-session private assessment independently read complete retained
    Methods 2.1–2.4, 2.6, 2.7.1 and 2.8; Results 3.1/3.3; actual JATS Tables 1/5 with
    headers, rowspans and footnotes; Discussion paragraph 9; Conclusion and relevant
    separate assay/cohort exclusions. Actual Figure 1 and Figure 3 images were viewed:
    Figure 1A is μmax, Figure 1B OD600, and Figure 3F is the selected DSM 5572/37
    °C trajectory. Figure error bars are not rate uncertainty. Canonical preparation
    freshly rehashes the original and graphic files and verifies whole-input continuity;
    no second full source/figure/catalogue reread is claimed. Exact earlier coverage,
    limited failed/truncated reads and recovered passages remain in my private assessment.'
- evidence_id: private-review
  kind: prior_review
  reference: .temp/oa-20261213/review-dsm5572-draft-initial.json
  locator: SHA-256 622f3ae082ab14caddb3b5fb4bad8e1567aa65b2bf58bfd60751ddfbd5949b65;
    all five quantities, thirteen distinct evidence objects in fifty-one placements;
    explicit source/collection coverage and limitations
  accessed_at: '2026-12-13T15:07:06.475224Z'
  support: context_only
  summary: The immutable private independent assessment passed with limitations and
    no findings. It supplies documented firsthand same-session source coverage. It
    is prospective context, not a prior canonical finding or synthetic resolution.
- evidence_id: native-continuity
  kind: validation
  reference: .temp/oa-20261213/dsm5572-canonical-continuity.json
  locator: Exact whole-science equality; actual sidecar/inline history; quantities/closed
    schema/semantic rules; source and receipt/log hashes
  accessed_at: '2026-12-13T15:07:06.475224Z'
  support: supports
  summary: Current native SHA-256 68e40fa5d2098cb68b5b16ba50ce0ea0ffcdeec99fbc2eef3d4f08c6f96b1fef
    equals independently reviewed draft 5ba55c6663279f840992dabe3cb24bc9aedc3293405e298b8125e997d8cc8b30
    except its genuine sole CREATE. All five whole quantities, conditions, measurements,
    comparisons, evidence and limitations are identical. The inline and sidecar curator
    is codex-discover-bacterial, the actual source author; sidecar details and root
    process receipt explicitly distinguish root as native writer executor. No history
    placeholder or scientific edit was introduced by this reviewer.
- evidence_id: native-attempts
  kind: validation
  reference: .temp/oa-20261213/dsm7239-5572-canonical-native-validate-installed-receipt.json
  locator: Both original uv and installed-entrypoint logs/receipts are captured; uv
    exit 2 at 15:04:05Z, installed native validator exit 0 at 15:04:16Z
  accessed_at: '2026-12-13T15:07:06.475224Z'
  support: supports
  summary: 'My documented uv run --locked scaleupmech validate attempt failed before
    validation because sandbox access to the external uv cache was denied. The retained
    log is not described as a scientific or schema failure. I then ran .venv/bin/scaleupmech
    validate successfully: actual exit 0, 51 records. Both exact receipts/log hashes
    are preserved; no escalation, dependency change or duplicate integration run.'
- evidence_id: root-gates
  kind: validation
  reference: .temp/oa-20261213/fifty-one-gates-terminal-receipt.json
  locator: Root terminal receipt and check-fifty-one.log SHA-256 2ae604faea006dee5bfbd48d904009e8a2cc9906dbae29fcab7b0d3365681222;
    check-vendored-fifty-one.log SHA-256 b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
  accessed_at: '2026-12-13T15:07:06.475224Z'
  support: supports
  summary: 'Root ran just check after all three native CREATEs, 14:59:55–15:00:23Z,
    actual exit 0: 51 records, 231 passed, 3 skipped, 7 subtests in 24.85 s. Root
    ran just check-vendored, actual exit 0 at 15:00:25Z: all 22 governed artifacts
    match. I independently inspected these exact receipts/log hashes and contents.
    Gate launch had 95 review bundles; later helper saves are checked separately.
    These are root executions, not my own full/vendored runs or scientific certification
    of other records.'
assessments:
- assessment_id: claim-1
  area: identity
  topic: Article strain and selected cohort
  outcome: supported
  summary: Section 2.1 identifies wild-type Kluyveromyces marxianus DSM 5572 as one
    of three strains obtained from DSMZ. This record retains DSM 5572 alone at 37
    °C on SSM with 50 g/L lactose. The other strains are separate cultures, not replicates
    or synonyms of this strain. Experimental attribution comes from the paper.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - source-1
- assessment_id: claim-2
  area: identity
  topic: Independent collection designation only
  outcome: supported
  summary: 'The official DSMZ page independently gives Name: Kluyveromyces marxianus
    and DSM No.: 5572. This verifies the collection designation and species label
    only. The paper supplies the cultivation experiments; catalogue maintenance conditions,
    origin, other collection numbers and historical labels are not imported.'
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - source-2
- assessment_id: claim-3
  area: evidence
  topic: SSM formulation and medium-specific scope
  outcome: supported
  summary: The selected cultures use semi-synthetic medium (SSM) with 50 g/L lactose
    at 37 °C. Section 2.3 gives the basal SSM as 5 g/L yeast extract, 0.7 g/L MgSO4,
    1 g/L KH2PO4, 0.1 g/L K2HPO4 and 5 g/L (NH4)2SO4, with pH 5.5. The lactose stock
    is sterilized separately. This is the SSM cohort, not cheese whey permeate or
    later 130 g/L lactose medium. The formulation pH does not establish active pH
    control or matching pH trajectories.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - source-3
- assessment_id: claim-4
  area: evidence
  topic: Washed preculture and separate seed volumes
  outcome: supported
  summary: The general growth-kinetics inoculum protocol starts with a colony from
    YPDA, an overnight preculture in YPD and washing at least twice with water before
    inoculating the appropriate medium at initial OD600 0.1. The microtiter method
    explicitly repeats that starting OD600. Section 2.6 refers to the previously described
    washed preculture for flasks. An absolute transferred inoculum volume is not supplied
    for the selected pair; 4 mL YPD in a 15 mL tube describes the preceding culture,
    not either retained production-scale volume.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - source-4
- assessment_id: claim-5
  area: evidence
  topic: Microtiter working volume and cultivation controls
  outcome: supported
  summary: Growth testing uses 350 μL explicitly identified as working volume in a
    sterile round-bottom 96-well microtiter plate covered with gas-permeable transparent
    film and monitored using a Sunrise absorbance reader. Section 2.4 states 15 h
    monitoring, triplicate conditions and averages of at least two independent experiments.
    It does not specify cultivation agitation or oxygen-transfer measurements. The
    shaking program in Section 2.5.2 belongs to a separate enzyme-reaction assay and
    is not assigned to this growth culture.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - source-5
- assessment_id: claim-6
  area: evidence
  topic: Flask vessel and initial-medium roles
  outcome: supported
  summary: 'The selected flask arm is DSM 5572 at 37 °C in 40 mL SSM with 50 g/L lactose.
    Section 2.6 uses 100 mL Erlenmeyer flasks and agitation at 200 rpm. The vessel
    designation and medium amount are separate volume roles: the paper does not call
    40 mL a final broth amount or explicitly a working volume. Analytical sample amounts
    are separate, and no inoculum is added to manufacture an unreported culture volume.'
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - source-6
- assessment_id: claim-7
  area: evidence
  topic: Source-calculated exponential-phase endpoint
  outcome: supported
  summary: The retained endpoint is maximum specific growth rate μmax calculated during
    exponential growth. Section 2.7.1 determines the rate by linear regression of
    ln OD600 against time in hours. These are source calculations from actual cultures,
    not final optical density, gravimetric biomass concentration, ethanol production,
    lag duration or a simulated scale result. The source does not state the exact
    fitted interval or regression uncertainty for the selected table cells.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - source-7
- assessment_id: claim-8
  area: evidence
  topic: Microtiter rate, table replication and actual heatmap
  outcome: supported
  summary: Table 1 assigns μmax 0.32 h−1 to the DSM 5572 block, Lactose 50 row, 37
    °C column. Its footnote defines means with n = 3 and RSD < 15%, without a cell-specific
    numerical uncertainty. The Methods separately describes triplicate conditions
    and averaging over at least two independent experiments; their aggregation is
    not reconstructed. Figure 1A identifies this strain/temperature/carbon-source
    cohort, while Figure 1B is maximum OD600, a distinct endpoint. Table 1 is the
    numerical authority.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - source-8
- assessment_id: claim-9
  area: evidence
  topic: Flask rate, table replication and actual trajectory membership
  outcome: supported
  summary: Table 5 assigns μmax 0.45 h−1 to DSM 5572 at 37 °C. Section 3.3 paragraph
    5 describes its values as means of three independent experiments. This rate cell
    is unstarred and therefore has RSD < 10% according to the table footnote. Its
    numerical SD or confidence interval is not stated. Biomass at 24 h, lactose at
    10 h and yield confidence intervals belong to different columns. Actual Figure
    3F is the corresponding strain at 37 °C; its OD600, pH, lactose and ethanol trajectories
    do not independently give the retained μmax or a fixed sampling time for it.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - source-9
- assessment_id: claim-10
  area: evidence
  topic: Explicit directional observed transfer
  outcome: supported
  summary: Section 3.3 explicitly presents flask scale-up on SSM with 50 g/L lactose
    from the microtiter tests. The Discussion states that flask μmax values on this
    medium are higher than microtiter values, while microcultivation is useful for
    anticipating physiological temperature response. Tables 1 and 5 support the separate
    DSM 5572, 37 °C pair 0.32 and 0.45 h−1. The directional interpretation is source-reported;
    no pair-specific significance test, equivalence, new fold change or causal volume
    effect is inferred. Predictive usefulness of the screen does not turn either culture
    into a model.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - source-10
- assessment_id: claim-11
  area: evidence
  topic: Timing, concentration conflict and excluded cohorts
  outcome: supported
  summary: Section 2.4 describes 15 h growth monitoring, whereas Section 3.1 paragraph
    4 assigns final OD600 to 16 h. Neither observation duration is the fitted μmax
    interval. The low-sugar Methods literal 2 g/L differs from Table 1’s 20 g/L label;
    the selected 50 g/L lactose is consistently identified. General statistical methods
    and tests of other endpoints do not supply a significance test for this interscale
    growth-rate pair. The separate enzyme kinetics, 130 g/L lactose and actual whey
    cultures, other strains and temperatures, industrial simulation and techno-economic
    content are excluded.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - source-11
- assessment_id: claim-12
  area: evidence
  topic: Strain-specific source-label conflict
  outcome: supported
  summary: Section 2.1 and the selected Table 1 and Table 5 blocks identify DSM 5572.
    A separate glucose sentence in Section 3.1 paragraph 4 repeats DSM 5422 for the
    0.34 h−1 glucose result which Table 1 places under DSM 5572. That disagreement
    is not used to reassign any selected lactose observation. The retained lactose
    rates are transcribed directly from the DSM 5572 table headers.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - source-12
- assessment_id: claim-13
  area: evidence
  topic: Article-specific rights
  outcome: supported
  summary: The article-specific JATS permissions identify copyright 2025 De Micco,
    Radice, Di Fidio, Agrimi and Pisano and link the Creative Commons Attribution
    licence to version 4.0. This applies to the inspected article evidence; no third-party
    licence exception is identified in the inspected Figures 1 and 3 captions.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - source-13
- assessment_id: native-provenance
  area: provenance
  topic: Authentic CREATE, exact scientific continuity and independent source-review
    scope
  outcome: supported
  summary: All retained native science equals the privately reviewed input. Original
    source author, root writer executor and independent reviewer are distinguished.
    Source files and precise earlier access coverage are bound without claiming new
    catalogue access. Native validation attempts and root integration results are
    accurately attributed. This is the first canonical assessment, with no private
    finding promoted to canonical ancestry.
  target_ids:
  - ScaleupMech:kluyveromyces-marxianus-dsm5572-ssm-growth-rate-scale-transfer
  evidence_ids:
  - source-coverage
  - private-review
  - native-continuity
  - native-attempts
  - root-gates
findings: []
actions: []
limitations:
- The selected rate calculations use exponential-phase OD600 observations. Exact fit
  bounds, fit uncertainty and numerical per-rate SD/CI are not reported; source RSD
  thresholds are not converted into intervals.
- Table 1 means n = 3/RSD < 15% and Methods triplicate conditions/at least two independent
  experiments have unresolved aggregation. Table 5 means three independent experiments
  and unstarred RSD < 10% remain separate. Figure 3 trajectory mean ± SD does not
  supply μmax uncertainty.
- Methods 15 h monitoring and Results 16 h final OD remain distinct from rate timing.
  Separate Table 5 concentration/yield timepoints and confidence intervals do not
  belong to the rate column.
- The 350 μL working volume, 100 mL nominal flask and 40 mL initial-medium amount
  are distinct roles. Seed, inoculum, final broth and nominal well capacity are not
  inferred or summed.
- Same strain/SSM lactose concentration/temperature and the explicit source comparison
  support the selected directional pair. Different geometry/film and unreported plate
  agitation prevent matched oxygen-transfer or volume-only causal claims. Medium formulation
  pH 5.5 does not imply matched controlled trajectories.
- The separate Section 3.1 glucose result repeats DSM 5422 for 0.34 h−1 while Table
  1 assigns that glucose value to DSM 5572. This source-label disagreement remains
  outside the retained lactose pair; no cross-strain reassignment is inferred.
- The source lacks a rate-pair significance or equivalence result. General statistical
  methods, other endpoints and microculture predictive usefulness are not model-culture
  evidence or pair-specific inference.
- CC BY 4.0 applies to the inspected article. Official DSMZ identity/designation corroboration
  remains separate from its ©2026 footer; no open catalogue licence, alternative accession,
  taxonomy mapping, maintenance conditions or origin is imported.
- The earlier same-session source/table/figure/catalogue inspection is documented
  precisely in the captured private assessment. Its completion timestamp bounds uninstrumented
  individual local/view access; no artificial exact access time is assigned. Fresh
  canonical work rehashes originals and verifies target continuity, not a second full-publication
  or catalogue reread.
- The optional uv launcher failed before validation; its exact attempt is retained
  and the installed native validator passed. Root full/vendored results are attributed,
  not represented as this reviewer’s executions.
- Private prospective review is contextual provenance with no findings; no canonical
  predecessor or synthetic resolution is created. New working-tree records/reviews
  are not claimed as already committed, published or remotely validated, and no Drive-sharing
  completion is asserted.
- Only this target receives a scientific verdict; no scientific certification of the
  other 50 records. Records, history, previous reviews, source originals, Git and
  library state remain unchanged.
notes:
- Source-specific table and figure assignments remain strain-specific despite the
  shared paper. The independently reviewed source metadata and private source review
  are captured as provenance, not represented as newly fetched full text.
- The source author and native inline curator are codex-discover-bacterial. The authentic
  sidecar and root receipt explicitly state that root executes the native writer.
  Reviewer identity is the distinct discover_yeast_fungal agent.
- The original failed uv receipt and successful installed-validator receipt are both
  captured. No failed or partial attempt was deleted or overwritten.
tags:
- independent
- canonical
- dsm5572
- observed-scale-transfer
- source-calculated-growth-rate
```
