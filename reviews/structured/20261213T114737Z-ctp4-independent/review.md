# Independent scientific review of Tetraselmis sp. CTP4 industrial biomass scale transfer

- Review: 20261213T114737Z-ctp4-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T11:45:46.365862Z
- Finished UTC: 2026-12-13T11:47:37.486060Z
- Reviewer: Codex discover_yeast_fungal review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

No confirmed curation defect in this canonical record. Nine quantities preserve separate source PBR labels, explicit graphical culture volumes, the approximate transferred inoculum and four author-calculated Table 2 productivity summaries. Only Mean/Total participates in the source-attributed scale comparison; Mean/Max, uncertain replication/statistic, differing end dates and operating-context limits remain explicit. Reviewer native and attributed root integration gates passed on the held 28-record working tree.

## Scope And Provenance

Entire named maintained record and sole CREATE sidecar; nine quantities, two actual industrial cultures, one source-supported comparison, all repeated evidence, scientific limits and exclusions. Source coverage is the independent same-session primary review plus the independently reviewed inoculum expansion.

Selection: Exact requested target at held Git base f9c9249f449fdc66baa516df4e6a51fccc4d7391, canonical SHA256 d36d3b75e77a6300de2c57443acd09f29c3d0fd44a8024d5a9a3a7c3a4c44820; no sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f9c9249f449fdc66baa516df4e6a51fccc4d7391.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer | data/scale_transfers/tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.yaml | maintained | Tetraselmis sp. CTP4 industrial semi-continuous biomass scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent retained-claim primary source assessment | passed | True | ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer | Full scientific content equals the independently assessed original plus explicitly reviewed inoculum expansion; all nine quantities and their limitations are supported. |
| Exact canonical science and CREATE continuity | passed | True | ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer | All requested hashes and source-reviewed input science match. Sole CREATE, target, actor and timestamp agree between inline event and sidecar. |
| Reviewer native corpus validation | passed | True | ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer | Actual reviewer exit 0; 28 records validated. |
| Root full integration gate | passed | True | ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer | Actual root exit 0; lint, 28 records, 231 passed, 3 skipped, 7 subtests in 21.00 s. |
| Root governed-artifact gate | passed | True | ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer | Actual root exit 0; 22 governed artifacts match the pin. |

## Scientific And Domain Assessments

### Source organism and strain identity

evidence: supported. Targets: ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.

The study explicitly selects Tetraselmis sp. CTP4 and uses that strain in the described experiments. Genus-level sp. is retained without an invented species epithet, accession, genotype or external taxonomy. The industrial pair is not an unnamed species or a comparator from a cited study.

### Vessel designation versus graphical culture volumes

evidence: supported. Targets: ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.

Methods/Table 2 label 35 and 100 m³ PBRs without specifying nominal or working roles. Actual Figure 7 independently prints 35 000 L and 100 000 L, and its caption explicitly calls the labels culture volumes. REPORTED_VOLUME_UNSPECIFIED for the m³ pair and ACTUAL_CULTURE_VOLUME for the graphical L pair are faithful. Neither value pair was obtained by unit conversion or assigned a constant initial/final amount throughout harvesting.

### Actual transfer lineage and seed exclusions

evidence: supported. Targets: ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.

The source describes pilot cultures inoculating the 35-m³ PBR and approximately 30 m³ from it inoculating the 100-m³ PBR, followed by regrowth of the remaining smaller culture with new medium. This establishes real cultivation/transfer rather than a simulated manufacturing reference. Upstream seed systems and residual volumes are not recast as selected production endpoints or calculated components.

### Shared medium and operating policies

evidence: supported. Targets: ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.

Artificial seawater salinity 20 g L−1, locally adapted Guillard F2 and source nitrate literals 5-mM/70 mg N L−1 are preserved without conversion. Industrial culture velocity 1.01 m s−1, pH 8.0 CO2-injection set point, approximate 70% harvest every 13–14 days and semi-continuous operation are explicit. Missing complete local recipe, refill amounts and control trajectories are not filled with assumptions. Source temperature/radiation observations do not establish a constant set point.

### Exact four Table 2 quantities and calculation levels

evidence: supported. Targets: ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.

The Mean/Total entries are 0.05 ± 0.02 and 0.08 ± 0.01 g L−1 d−1 for 35 and 100 m³; Mean/Max entries are 0.15 ± 0.03 and 0.17 ± 0.05. Values, numeric fields, units and a/b/a/a superscripts match. These are source-reported rate summaries from actual cultivation, appropriately REPORTED_CALCULATION. Mean/Max is not the single highest period value or an independently estimated instantaneous maximum.

### AFDW analytical basis and missing rate details

evidence: supported. Targets: ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.

The source measures OD600/740 and DW by filtration/washing/drying, determines ash at 550°C for 8 h, and uses a prior OD–AFDW correlation for growth curves. Table 2 explicitly gives an ash-free dry-weight basis. The draft does not equate AFDW with total dry biomass, lipid mass or purified product. Coefficients, point-specific processing and exact productivity/max-window formulas are not supplied in the inspected main-text passages; no calculation is reproduced.

### Four periods, overall dates and uncertainty limits

evidence: supported. Targets: ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.

Both PBRs share 17–30Oct, 2–14Nov, 17–29Nov and 1–14Dec 2016. Results/abstract end 14 Dec, whereas Methods/Table 2 caption and Figure 3 caption end 15 Dec. The source 60-day label is retained without creating a new elapsed-time denominator. Table 2 does not define the ± statistic. Duplicate pilot cultures and three independent microscopy samples do not establish independent industrial PBR replicates. Four sequential periods are not treated as four replicated reactors.

### Actual Figure 3 and Figure 7 visual evidence

evidence: supported. Targets: ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.

Figure 3 shows distinct 35/100-m³ AFDW curves below varying temperature/radiation traces and dashed culture-period boundaries. No error bars are visible and the caption gives no independent reactor replicate count. Figure 7 directly confirms both selected L labels and the stepwise lineage. No concentration, rate, interval, temperature or additional volume was digitized.

### Bounded explicit scale comparison

evidence: supported. Targets: ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.

The source explicitly reports higher Total-mean volumetric productivity at 100 m³ with p &lt; 0.05, consistent with b versus a letters. The structured comparison references only those two matching Total-mean measurements and covers both actual conditions. Max means have matching a/a letters and a separately reported p &gt; 0.05; they are not promoted to statistical equivalence or substituted into the Total comparison. Geometry, light availability and unresolved independent replication qualify any causal interpretation.

### Excluded experiments and contamination scope

evidence: supported. Targets: ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.

Monoalgal cultures coexist with nonphotosynthetic contaminants and do not imply axenic cultivation. Pilot batch optimisation and physical Algem cultures under programmed seasonal conditions remain distinct from the industrial semi-continuous pair. CO2 balances, areal rates, photosynthetic efficiency, lipid outcomes and economic/process implications are excluded from retained quantities.

### Receiving-condition approximate inoculum amount

quantity: supported. Targets: ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.

The separately reported approximate 30-m³ inoculum is assigned to the 100-m³ recipient and preserves its qualifier and source-specific transfer basis. No source-derived residual or final volume is manufactured.

### Identity, licence and source coverage

provenance: supported. Targets: ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.

Article identity and CC BY 4.0 attribution are verified. Independent full primary text/table and actual Figure 3/7 coverage support the retained claims, with supplement embedded-object limits explicit.

### Exact canonical continuity and authentic CREATE

consistency: supported. Targets: ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.

The entire scientific record equals the independently reviewed expanded input. Native CREATE is authentic and consistent with its sidecar. The Total-mean comparison alone references matching mean-productivity names and known conditions; separately retained Mean/Max summaries are not substituted.

### Fresh native and attributed full/vendored checks

schema: supported. Targets: ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.

Reviewer native validation passed 28 records. Root full and vendored gates completed with actual exit 0 and were independently read. Deterministic checks do not extend the scientific verdict to other records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-1 | https://doi.org/10.1038/s41598-018-23340-3; Methods Sec10, sole paragraph; Introduction Sec1 paragraph 3; Table 2 caption | supports | The study explicitly selects Tetraselmis sp. CTP4 and uses that strain in the described experiments. Genus-level sp. is retained without an invented species epithet, accession, genotype or external taxonomy. The industrial pair is not an unnamed species or a comparator from a cited study. |
| primary-2 | https://doi.org/10.1038/s41598-018-23340-3; Methods Sec13 opening sentences; Table 2 PBR row labels; actual Figure 7 final two labels and caption | supports | Methods/Table 2 label 35 and 100 m³ PBRs without specifying nominal or working roles. Actual Figure 7 independently prints 35 000 L and 100 000 L, and its caption explicitly calls the labels culture volumes. REPORTED_VOLUME_UNSPECIFIED for the m³ pair and ACTUAL_CULTURE_VOLUME for the graphical L pair are faithful. Neither value pair was obtained by unit conversion or assigned a constant initial/final amount throughout harvesting. |
| primary-3 | https://doi.org/10.1038/s41598-018-23340-3; Methods Sec11, sole paragraph steps vi–viii; actual Figure 7 | supports | The source describes pilot cultures inoculating the 35-m³ PBR and approximately 30 m³ from it inoculating the 100-m³ PBR, followed by regrowth of the remaining smaller culture with new medium. This establishes real cultivation/transfer rather than a simulated manufacturing reference. Upstream seed systems and residual volumes are not recast as selected production endpoints or calculated components. |
| primary-4 | https://doi.org/10.1038/s41598-018-23340-3; Methods Sec10 and Sec13, each sole paragraph | supports | Artificial seawater salinity 20 g L−1, locally adapted Guillard F2 and source nitrate literals 5-mM/70 mg N L−1 are preserved without conversion. Industrial culture velocity 1.01 m s−1, pH 8.0 CO2-injection set point, approximate 70% harvest every 13–14 days and semi-continuous operation are explicit. Missing complete local recipe, refill amounts and control trajectories are not filled with assumptions. Source temperature/radiation observations do not establish a constant set point. |
| primary-5 | https://doi.org/10.1038/s41598-018-23340-3; Table 2 both Mean rows, first Total/Max pair under biomass productivity, original units and superscripts | supports | The Mean/Total entries are 0.05 ± 0.02 and 0.08 ± 0.01 g L−1 d−1 for 35 and 100 m³; Mean/Max entries are 0.15 ± 0.03 and 0.17 ± 0.05. Values, numeric fields, units and a/b/a/a superscripts match. These are source-reported rate summaries from actual cultivation, appropriately REPORTED_CALCULATION. Mean/Max is not the single highest period value or an independently estimated instantaneous maximum. |
| primary-6 | https://doi.org/10.1038/s41598-018-23340-3; Methods Sec15, sole paragraph; Table 2 caption and units | supports | The source measures OD600/740 and DW by filtration/washing/drying, determines ash at 550°C for 8 h, and uses a prior OD–AFDW correlation for growth curves. Table 2 explicitly gives an ash-free dry-weight basis. The draft does not equate AFDW with total dry biomass, lipid mass or purified product. Coefficients, point-specific processing and exact productivity/max-window formulas are not supplied in the inspected main-text passages; no calculation is reproduced. |
| primary-7 | https://doi.org/10.1038/s41598-018-23340-3; Table 2 all dated rows/caption; Sec4 paragraph 1; Sec10/Sec13; Sec12; Sec14; Sec20 | supports | Both PBRs share 17–30Oct, 2–14Nov, 17–29Nov and 1–14Dec 2016. Results/abstract end 14 Dec, whereas Methods/Table 2 caption and Figure 3 caption end 15 Dec. The source 60-day label is retained without creating a new elapsed-time denominator. Table 2 does not define the ± statistic. Duplicate pilot cultures and three independent microscopy samples do not establish independent industrial PBR replicates. Four sequential periods are not treated as four replicated reactors. |
| primary-8 | https://doi.org/10.1038/s41598-018-23340-3; Actual Figure 3 all panels and caption; actual Figure 7 full schematic and caption | supports | Figure 3 shows distinct 35/100-m³ AFDW curves below varying temperature/radiation traces and dashed culture-period boundaries. No error bars are visible and the caption gives no independent reactor replicate count. Figure 7 directly confirms both selected L labels and the stepwise lineage. No concentration, rate, interval, temperature or additional volume was digitized. |
| primary-9 | https://doi.org/10.1038/s41598-018-23340-3; Results Sec4 paragraphs 1–2; Table 2 Mean rows and caption; Discussion Sec7 paragraph 3; statistical Methods Sec20 | supports | The source explicitly reports higher Total-mean volumetric productivity at 100 m³ with p &lt; 0.05, consistent with b versus a letters. The structured comparison references only those two matching Total-mean measurements and covers both actual conditions. Max means have matching a/a letters and a separately reported p &gt; 0.05; they are not promoted to statistical equivalence or substituted into the Total comparison. Geometry, light availability and unresolved independent replication qualify any causal interpretation. |
| primary-10 | https://doi.org/10.1038/s41598-018-23340-3; Discussion Sec7 paragraphs 2–3/7; Methods Sec12/19; Results Sec6; Table 1 and Table 2 | supports | Monoalgal cultures coexist with nonphotosynthetic contaminants and do not imply axenic cultivation. Pilot batch optimisation and physical Algem cultures under programmed seasonal conditions remain distinct from the industrial semi-continuous pair. CO2 balances, areal rates, photosynthetic efficiency, lipid outcomes and economic/process implications are excluded from retained quantities. |
| inoculum | https://pmc-oa-opendata.s3.amazonaws.com/PMC5865139.1/PMC5865139.1.xml; Methods Scale-up of CTP4 cultures (Sec11), sole paragraph, step viii; actual Figure 7 and caption for sequence context | supports | Methods Sec11 explicitly assigns approximately 30 m³ from the 35-m³ PBR as the inoculum into the 100-m³ PBR. The canonical receiving-condition quantity preserves INOCULUM_VOLUME, APPROXIMATE, literal approximately 30, numeric 30 and m³. It does not describe a repeated refill, final broth or calculated residual. Figure 7 supports the sequence, while the prose supports the numerical inoculum amount. |
| rights-source | https://www.nature.com/articles/s41598-018-23340-3; Primary NLM JATS metadata, permissions, full scientific body and Tables 1–2; actual Figures 3 and 7; supplement extractable text | supports | Publication identity and article-specific CC BY 4.0 were independently verified. NLM JATS was 100016 bytes, SHA256 4b70f4ce62e13bc59991e6b672889a7019b77e0021a51dbb910a3aedd6aea12f. Actual Figure 3 was 185630 bytes, SHA256 7aff5218ce781abd6b0b508e17a7e1dc1df8fee42526cef35d85d15d0328f14b; Figure 7 was 182980 bytes, SHA256 00d740fa978959f356a49e8ef3f8d56c3b27e1a0b0a87a5aec171525a4d58bdb. Both complete graphics were directly viewed. The supplement was 155136 bytes, SHA256 83a8122dde4695d4e57375e401423ea1d7b657b08e768d1a2b9165d0449a1d62; its extractable text was read but embedded equations were not visually rendered. No retained numerical claim depends on those embedded equations. These are same-session independent source readings, not newly acquired files or shared-library attestations. |
| canonical-continuity | data/scale_transfers/tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.yaml; Entire canonical record and sole CREATE sidecar history/records/tetraselmis-sp-ctp4-industrial-biomass-scale-transfer/2026-12-13T114255Z-codex-discover-bacterial-d7e970.yaml | supports | The exact requested canonical SHA256 d36d3b75e77a6300de2c57443acd09f29c3d0fd44a8024d5a9a3a7c3a4c44820 is verified. Every scientific field equals independently reviewed expanded input SHA256 569d3f447210f34d297788222ef6800dfbd7ac1bf68216761d6ad5151e1473b9; only the authentic native CREATE event is added. The inline event and sidecar agree on target, timestamp, CREATE action and bacterial author attribution. All nine quantities, volume roles, qualifiers, source-calculation levels, comparison IDs and source limits remain unchanged. |
| private-context | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-ctp4-draft-initial.json; Original private assessment plus /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-ctp4-draft-with-inoculum.json | context_only | The original eight-quantity private review SHA256 44e9ab566338543c5345f899aa9f58b025a6ed417363014d5564bc61e42db748 was a qualified pass without findings. The private expansion review SHA256 d42299ebc3f3b26529f399e59ff76b1e6157cf95d1a775382b689b6b24df7c04 verified the source-supported inoculum addition and exact preservation of all old fields. This is the first canonical scientific observation, with no fabricated canonical finding or previous_occurrences. |
| native-validation | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-ctp4-canonical-native.log | supports | Reviewer directly ran .venv/bin/scaleupmech validate after fresh helper inspection. Actual exit 0; all 28 records validated, including native shape, quantities, references, comparison endpoint names and history links. |
| full-suite | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-twenty-eight-initial.log | supports | Root confirmed actual process exit 0 after all four CREATE transactions. Reviewer independently read the log: lint passed, 28 records validated, 231 tests passed, 3 skipped and 7 subtests passed in 21.00 s. This is attributed root execution on the held working tree, not a reviewer-run full suite. |
| vendored | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-vendored-twenty-eight-initial.log | supports | Root confirmed actual process exit 0. Reviewer read the complete log confirming all 22 governed artifacts match the pinned revision. |

## Limits And Additional Notes

- Source m³ PBR designations do not explicitly distinguish nominal and working roles; separate Figure 7 L labels are culture-volume literals, not unit conversions or constant initial/final amounts throughout harvesting.
- Approximately 30 m³ is the reported scale-up inoculum into the 100-m³ reactor, not a later cycle refill or a basis for residual subtraction.
- Table 2 gives source-calculated AFDW productivity. Mean/Total and Mean/Max are distinct summaries, and no rate, maximum window, OD calibration or uncertainty is recalculated.
- The ± statistic and independent industrial replication remain unresolved. Four sequential periods are not four independent reactors, and duplicate pilot experiments do not establish industrial replication.
- Overall source end dates differ between 14 and 15 December 2016. Source row dates and the 60-day label are retained without deriving a new elapsed-time denominator.
- Source p &lt; 0.05 relates to Total-mean productivity. The separate Max comparison and shared superscripts do not establish equivalence. Geometry, light and time-dependent controls preclude attributing a difference to volume alone.
- Actual Figures 3 and 7 were directly viewed; supplement extractable text was read but embedded equations were not rendered. No selected claim depends on those objects and no graphic was digitized.
- Source fingerprints refer to independent same-session reading, not a new download or shared-library state. The present save covers held working-tree science, not future Git publication, hosted checks or merge.
- This is the first canonical scientific observation for this target. Both earlier private passes are context only; no canonical prior finding or resolution is manufactured.
- An ignored-inclusive search of reviews/structured for the exact CTP4 and WiKim target IDs found no earlier canonical bundle before these saves. No scientific record, history, source file, Git object or library entry was changed by this reviewer.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T114737Z-ctp4-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent scientific review of Tetraselmis sp. CTP4 industrial biomass scale
  transfer
started_at: '2026-12-13T11:45:46.365862Z'
finished_at: '2026-12-13T11:47:37.486060Z'
reviewer:
  identity: Codex discover_yeast_fungal review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The bacterial agent authored the original scientific input;
    root added the inoculum quantity and applied native CREATE. This reviewer authored
    neither version nor canonical record/history. It independently read primary text,
    tables, rights, actual Figures 3/7 and supplement text, assessed the initial input
    and then the bounded expansion, and now verifies exact applied science and history.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: No confirmed curation defect in this canonical record. Nine quantities preserve
  separate source PBR labels, explicit graphical culture volumes, the approximate
  transferred inoculum and four author-calculated Table 2 productivity summaries.
  Only Mean/Total participates in the source-attributed scale comparison; Mean/Max,
  uncertain replication/statistic, differing end dates and operating-context limits
  remain explicit. Reviewer native and attributed root integration gates passed on
  the held 28-record working tree.
source:
  git_revision: f9c9249f449fdc66baa516df4e6a51fccc4d7391
  state: working_tree
  inputs:
  - path: .temp/oa-20261213/check-twenty-eight-initial.log
    sha256: 4d471177fee74a0a9af6f890edc347943bf5affe4b9366a45966abcaa662a49d
    role: context
  - path: .temp/oa-20261213/check-vendored-twenty-eight-initial.log
    sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
    role: context
  - path: .temp/oa-20261213/ctp4-source-ledger.md
    sha256: 760eea43620d818020660ae4b99d5ebfc9733c3770732da08055256b5b365551
    role: context
  - path: .temp/oa-20261213/review-ctp4-draft-initial.json
    sha256: 44e9ab566338543c5345f899aa9f58b025a6ed417363014d5564bc61e42db748
    role: context
  - path: .temp/oa-20261213/review-ctp4-draft-with-inoculum.json
    sha256: d42299ebc3f3b26529f399e59ff76b1e6157cf95d1a775382b689b6b24df7c04
    role: context
  - path: .temp/oa-20261213/tetraselmis-sp-ctp4-industrial-biomass-scale-transfer-with-inoculum.json
    sha256: 569d3f447210f34d297788222ef6800dfbd7ac1bf68216761d6ad5151e1473b9
    role: context
  - path: .temp/oa-20261213/twenty-eight-native-apply-receipts.json
    sha256: 1c0c1f47065e27f80147ce8f32abde89be929743b673eb62ceca1d214fdbeca3
    role: context
  - path: .temp/oa-20261213/twenty-eight-native-dryrun-receipts.json
    sha256: 5ade841e73aa7710970c2b3329a7ceefee7dc737c1b354df74b2e4580a0eb29e
    role: context
  - path: data/scale_transfers/tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.yaml
    sha256: d36d3b75e77a6300de2c57443acd09f29c3d0fd44a8024d5a9a3a7c3a4c44820
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/tetraselmis-sp-ctp4-industrial-biomass-scale-transfer/2026-12-13T114255Z-codex-discover-bacterial-d7e970.yaml
    sha256: beeaf65a4c9e975ffc7abe36e0b32aa9400399892c78473bcab6ca72b851a024
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Entire named maintained record and sole CREATE sidecar; nine quantities,
    two actual industrial cultures, one source-supported comparison, all repeated
    evidence, scientific limits and exclusions. Source coverage is the independent
    same-session primary review plus the independently reviewed inoculum expansion.
  selection: Exact requested target at held Git base f9c9249f449fdc66baa516df4e6a51fccc4d7391,
    canonical SHA256 d36d3b75e77a6300de2c57443acd09f29c3d0fd44a8024d5a9a3a7c3a4c44820;
    no sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  exclusions:
  - target: Other 27 records and future revisions
    reason: Corpus validation does not establish source support for other records
      or later bytes.
  - target: Unselected seed/pilot optimization outputs, CO2 balances, economics, raw-data
      reproduction and PISCES mapping
    reason: These do not supply the retained cultivation-scale quantities. Supplement
      embedded equations are outside the numerical claims.
targets:
- target_id: ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  path: data/scale_transfers/tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.yaml
  label: Tetraselmis sp. CTP4 industrial semi-continuous biomass scale transfer
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-support
  name: Independent retained-claim primary source assessment
  status: passed
  required: true
  summary: Full scientific content equals the independently assessed original plus
    explicitly reviewed inoculum expansion; all nine quantities and their limitations
    are supported.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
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
  - inoculum
  - rights-source
- check_id: application
  name: Exact canonical science and CREATE continuity
  status: passed
  required: true
  summary: All requested hashes and source-reviewed input science match. Sole CREATE,
    target, actor and timestamp agree between inline event and sidecar.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - canonical-continuity
  - private-context
- check_id: native-validation
  name: Reviewer native corpus validation
  command: .venv/bin/scaleupmech validate
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Actual reviewer exit 0; 28 records validated.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - native-validation
  scope_note: Reviewer native execution and root integration executions are separately
    attributed. No hosted or other-record scientific attestation.
- check_id: full-suite
  name: Root full integration gate
  command: just check
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Actual root exit 0; lint, 28 records, 231 passed, 3 skipped, 7 subtests
    in 21.00 s.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - full-suite
  scope_note: Reviewer native execution and root integration executions are separately
    attributed. No hosted or other-record scientific attestation.
- check_id: vendored
  name: Root governed-artifact gate
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Actual root exit 0; 22 governed artifacts match the pin.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - vendored
  scope_note: Reviewer native execution and root integration executions are separately
    attributed. No hosted or other-record scientific attestation.
evidence:
- evidence_id: primary-1
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-018-23340-3
  locator: Methods Sec10, sole paragraph; Introduction Sec1 paragraph 3; Table 2 caption
  accessed_at: '2026-12-13T11:19:29.306648Z'
  support: supports
  summary: The study explicitly selects Tetraselmis sp. CTP4 and uses that strain
    in the described experiments. Genus-level sp. is retained without an invented
    species epithet, accession, genotype or external taxonomy. The industrial pair
    is not an unnamed species or a comparator from a cited study.
- evidence_id: primary-2
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-018-23340-3
  locator: Methods Sec13 opening sentences; Table 2 PBR row labels; actual Figure
    7 final two labels and caption
  accessed_at: '2026-12-13T11:19:29.306648Z'
  support: supports
  summary: Methods/Table 2 label 35 and 100 m³ PBRs without specifying nominal or
    working roles. Actual Figure 7 independently prints 35 000 L and 100 000 L, and
    its caption explicitly calls the labels culture volumes. REPORTED_VOLUME_UNSPECIFIED
    for the m³ pair and ACTUAL_CULTURE_VOLUME for the graphical L pair are faithful.
    Neither value pair was obtained by unit conversion or assigned a constant initial/final
    amount throughout harvesting.
- evidence_id: primary-3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-018-23340-3
  locator: Methods Sec11, sole paragraph steps vi–viii; actual Figure 7
  accessed_at: '2026-12-13T11:19:29.306648Z'
  support: supports
  summary: The source describes pilot cultures inoculating the 35-m³ PBR and approximately
    30 m³ from it inoculating the 100-m³ PBR, followed by regrowth of the remaining
    smaller culture with new medium. This establishes real cultivation/transfer rather
    than a simulated manufacturing reference. Upstream seed systems and residual volumes
    are not recast as selected production endpoints or calculated components.
- evidence_id: primary-4
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-018-23340-3
  locator: Methods Sec10 and Sec13, each sole paragraph
  accessed_at: '2026-12-13T11:19:29.306648Z'
  support: supports
  summary: Artificial seawater salinity 20 g L−1, locally adapted Guillard F2 and
    source nitrate literals 5-mM/70 mg N L−1 are preserved without conversion. Industrial
    culture velocity 1.01 m s−1, pH 8.0 CO2-injection set point, approximate 70% harvest
    every 13–14 days and semi-continuous operation are explicit. Missing complete
    local recipe, refill amounts and control trajectories are not filled with assumptions.
    Source temperature/radiation observations do not establish a constant set point.
- evidence_id: primary-5
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-018-23340-3
  locator: Table 2 both Mean rows, first Total/Max pair under biomass productivity,
    original units and superscripts
  accessed_at: '2026-12-13T11:19:29.306648Z'
  support: supports
  summary: The Mean/Total entries are 0.05 ± 0.02 and 0.08 ± 0.01 g L−1 d−1 for 35
    and 100 m³; Mean/Max entries are 0.15 ± 0.03 and 0.17 ± 0.05. Values, numeric
    fields, units and a/b/a/a superscripts match. These are source-reported rate summaries
    from actual cultivation, appropriately REPORTED_CALCULATION. Mean/Max is not the
    single highest period value or an independently estimated instantaneous maximum.
- evidence_id: primary-6
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-018-23340-3
  locator: Methods Sec15, sole paragraph; Table 2 caption and units
  accessed_at: '2026-12-13T11:19:29.306648Z'
  support: supports
  summary: The source measures OD600/740 and DW by filtration/washing/drying, determines
    ash at 550°C for 8 h, and uses a prior OD–AFDW correlation for growth curves.
    Table 2 explicitly gives an ash-free dry-weight basis. The draft does not equate
    AFDW with total dry biomass, lipid mass or purified product. Coefficients, point-specific
    processing and exact productivity/max-window formulas are not supplied in the
    inspected main-text passages; no calculation is reproduced.
- evidence_id: primary-7
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-018-23340-3
  locator: Table 2 all dated rows/caption; Sec4 paragraph 1; Sec10/Sec13; Sec12; Sec14;
    Sec20
  accessed_at: '2026-12-13T11:19:29.306648Z'
  support: supports
  summary: Both PBRs share 17–30Oct, 2–14Nov, 17–29Nov and 1–14Dec 2016. Results/abstract
    end 14 Dec, whereas Methods/Table 2 caption and Figure 3 caption end 15 Dec. The
    source 60-day label is retained without creating a new elapsed-time denominator.
    Table 2 does not define the ± statistic. Duplicate pilot cultures and three independent
    microscopy samples do not establish independent industrial PBR replicates. Four
    sequential periods are not treated as four replicated reactors.
- evidence_id: primary-8
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-018-23340-3
  locator: Actual Figure 3 all panels and caption; actual Figure 7 full schematic
    and caption
  accessed_at: '2026-12-13T11:19:29.306648Z'
  support: supports
  summary: Figure 3 shows distinct 35/100-m³ AFDW curves below varying temperature/radiation
    traces and dashed culture-period boundaries. No error bars are visible and the
    caption gives no independent reactor replicate count. Figure 7 directly confirms
    both selected L labels and the stepwise lineage. No concentration, rate, interval,
    temperature or additional volume was digitized.
- evidence_id: primary-9
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-018-23340-3
  locator: Results Sec4 paragraphs 1–2; Table 2 Mean rows and caption; Discussion
    Sec7 paragraph 3; statistical Methods Sec20
  accessed_at: '2026-12-13T11:19:29.306648Z'
  support: supports
  summary: The source explicitly reports higher Total-mean volumetric productivity
    at 100 m³ with p < 0.05, consistent with b versus a letters. The structured comparison
    references only those two matching Total-mean measurements and covers both actual
    conditions. Max means have matching a/a letters and a separately reported p >
    0.05; they are not promoted to statistical equivalence or substituted into the
    Total comparison. Geometry, light availability and unresolved independent replication
    qualify any causal interpretation.
- evidence_id: primary-10
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-018-23340-3
  locator: Discussion Sec7 paragraphs 2–3/7; Methods Sec12/19; Results Sec6; Table
    1 and Table 2
  accessed_at: '2026-12-13T11:19:29.306648Z'
  support: supports
  summary: Monoalgal cultures coexist with nonphotosynthetic contaminants and do not
    imply axenic cultivation. Pilot batch optimisation and physical Algem cultures
    under programmed seasonal conditions remain distinct from the industrial semi-continuous
    pair. CO2 balances, areal rates, photosynthetic efficiency, lipid outcomes and
    economic/process implications are excluded from retained quantities.
- evidence_id: inoculum
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5865139.1/PMC5865139.1.xml
  locator: Methods Scale-up of CTP4 cultures (Sec11), sole paragraph, step viii; actual
    Figure 7 and caption for sequence context
  accessed_at: '2026-12-13T11:23:22.661954Z'
  support: supports
  summary: Methods Sec11 explicitly assigns approximately 30 m³ from the 35-m³ PBR
    as the inoculum into the 100-m³ PBR. The canonical receiving-condition quantity
    preserves INOCULUM_VOLUME, APPROXIMATE, literal approximately 30, numeric 30 and
    m³. It does not describe a repeated refill, final broth or calculated residual.
    Figure 7 supports the sequence, while the prose supports the numerical inoculum
    amount.
- evidence_id: rights-source
  kind: primary_source
  reference: https://www.nature.com/articles/s41598-018-23340-3
  locator: Primary NLM JATS metadata, permissions, full scientific body and Tables
    1–2; actual Figures 3 and 7; supplement extractable text
  accessed_at: '2026-12-13T11:19:29.306648Z'
  support: supports
  summary: Publication identity and article-specific CC BY 4.0 were independently
    verified. NLM JATS was 100016 bytes, SHA256 4b70f4ce62e13bc59991e6b672889a7019b77e0021a51dbb910a3aedd6aea12f.
    Actual Figure 3 was 185630 bytes, SHA256 7aff5218ce781abd6b0b508e17a7e1dc1df8fee42526cef35d85d15d0328f14b;
    Figure 7 was 182980 bytes, SHA256 00d740fa978959f356a49e8ef3f8d56c3b27e1a0b0a87a5aec171525a4d58bdb.
    Both complete graphics were directly viewed. The supplement was 155136 bytes,
    SHA256 83a8122dde4695d4e57375e401423ea1d7b657b08e768d1a2b9165d0449a1d62; its extractable
    text was read but embedded equations were not visually rendered. No retained numerical
    claim depends on those embedded equations. These are same-session independent
    source readings, not newly acquired files or shared-library attestations.
- evidence_id: canonical-continuity
  kind: record_content
  reference: data/scale_transfers/tetraselmis-sp-ctp4-industrial-biomass-scale-transfer.yaml
  locator: Entire canonical record and sole CREATE sidecar history/records/tetraselmis-sp-ctp4-industrial-biomass-scale-transfer/2026-12-13T114255Z-codex-discover-bacterial-d7e970.yaml
  accessed_at: '2026-12-13T11:47:37.486060Z'
  support: supports
  summary: The exact requested canonical SHA256 d36d3b75e77a6300de2c57443acd09f29c3d0fd44a8024d5a9a3a7c3a4c44820
    is verified. Every scientific field equals independently reviewed expanded input
    SHA256 569d3f447210f34d297788222ef6800dfbd7ac1bf68216761d6ad5151e1473b9; only
    the authentic native CREATE event is added. The inline event and sidecar agree
    on target, timestamp, CREATE action and bacterial author attribution. All nine
    quantities, volume roles, qualifiers, source-calculation levels, comparison IDs
    and source limits remain unchanged.
- evidence_id: private-context
  kind: prior_review
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-ctp4-draft-initial.json
  locator: Original private assessment plus /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-ctp4-draft-with-inoculum.json
  accessed_at: '2026-12-13T11:47:37.486060Z'
  support: context_only
  summary: The original eight-quantity private review SHA256 44e9ab566338543c5345f899aa9f58b025a6ed417363014d5564bc61e42db748
    was a qualified pass without findings. The private expansion review SHA256 d42299ebc3f3b26529f399e59ff76b1e6157cf95d1a775382b689b6b24df7c04
    verified the source-supported inoculum addition and exact preservation of all
    old fields. This is the first canonical scientific observation, with no fabricated
    canonical finding or previous_occurrences.
- evidence_id: native-validation
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-ctp4-canonical-native.log
  accessed_at: '2026-12-13T11:47:37.486060Z'
  support: supports
  summary: Reviewer directly ran .venv/bin/scaleupmech validate after fresh helper
    inspection. Actual exit 0; all 28 records validated, including native shape, quantities,
    references, comparison endpoint names and history links.
- evidence_id: full-suite
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-twenty-eight-initial.log
  accessed_at: '2026-12-13T11:47:37.486060Z'
  support: supports
  summary: 'Root confirmed actual process exit 0 after all four CREATE transactions.
    Reviewer independently read the log: lint passed, 28 records validated, 231 tests
    passed, 3 skipped and 7 subtests passed in 21.00 s. This is attributed root execution
    on the held working tree, not a reviewer-run full suite.'
- evidence_id: vendored
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-vendored-twenty-eight-initial.log
  accessed_at: '2026-12-13T11:47:37.486060Z'
  support: supports
  summary: Root confirmed actual process exit 0. Reviewer read the complete log confirming
    all 22 governed artifacts match the pinned revision.
assessments:
- assessment_id: primary-1
  area: evidence
  topic: Source organism and strain identity
  outcome: supported
  summary: The study explicitly selects Tetraselmis sp. CTP4 and uses that strain
    in the described experiments. Genus-level sp. is retained without an invented
    species epithet, accession, genotype or external taxonomy. The industrial pair
    is not an unnamed species or a comparator from a cited study.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - primary-1
- assessment_id: primary-2
  area: evidence
  topic: Vessel designation versus graphical culture volumes
  outcome: supported
  summary: Methods/Table 2 label 35 and 100 m³ PBRs without specifying nominal or
    working roles. Actual Figure 7 independently prints 35 000 L and 100 000 L, and
    its caption explicitly calls the labels culture volumes. REPORTED_VOLUME_UNSPECIFIED
    for the m³ pair and ACTUAL_CULTURE_VOLUME for the graphical L pair are faithful.
    Neither value pair was obtained by unit conversion or assigned a constant initial/final
    amount throughout harvesting.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - primary-2
- assessment_id: primary-3
  area: evidence
  topic: Actual transfer lineage and seed exclusions
  outcome: supported
  summary: The source describes pilot cultures inoculating the 35-m³ PBR and approximately
    30 m³ from it inoculating the 100-m³ PBR, followed by regrowth of the remaining
    smaller culture with new medium. This establishes real cultivation/transfer rather
    than a simulated manufacturing reference. Upstream seed systems and residual volumes
    are not recast as selected production endpoints or calculated components.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - primary-3
- assessment_id: primary-4
  area: evidence
  topic: Shared medium and operating policies
  outcome: supported
  summary: Artificial seawater salinity 20 g L−1, locally adapted Guillard F2 and
    source nitrate literals 5-mM/70 mg N L−1 are preserved without conversion. Industrial
    culture velocity 1.01 m s−1, pH 8.0 CO2-injection set point, approximate 70% harvest
    every 13–14 days and semi-continuous operation are explicit. Missing complete
    local recipe, refill amounts and control trajectories are not filled with assumptions.
    Source temperature/radiation observations do not establish a constant set point.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - primary-4
- assessment_id: primary-5
  area: evidence
  topic: Exact four Table 2 quantities and calculation levels
  outcome: supported
  summary: The Mean/Total entries are 0.05 ± 0.02 and 0.08 ± 0.01 g L−1 d−1 for 35
    and 100 m³; Mean/Max entries are 0.15 ± 0.03 and 0.17 ± 0.05. Values, numeric
    fields, units and a/b/a/a superscripts match. These are source-reported rate summaries
    from actual cultivation, appropriately REPORTED_CALCULATION. Mean/Max is not the
    single highest period value or an independently estimated instantaneous maximum.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - primary-5
- assessment_id: primary-6
  area: evidence
  topic: AFDW analytical basis and missing rate details
  outcome: supported
  summary: The source measures OD600/740 and DW by filtration/washing/drying, determines
    ash at 550°C for 8 h, and uses a prior OD–AFDW correlation for growth curves.
    Table 2 explicitly gives an ash-free dry-weight basis. The draft does not equate
    AFDW with total dry biomass, lipid mass or purified product. Coefficients, point-specific
    processing and exact productivity/max-window formulas are not supplied in the
    inspected main-text passages; no calculation is reproduced.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - primary-6
- assessment_id: primary-7
  area: evidence
  topic: Four periods, overall dates and uncertainty limits
  outcome: supported
  summary: Both PBRs share 17–30Oct, 2–14Nov, 17–29Nov and 1–14Dec 2016. Results/abstract
    end 14 Dec, whereas Methods/Table 2 caption and Figure 3 caption end 15 Dec. The
    source 60-day label is retained without creating a new elapsed-time denominator.
    Table 2 does not define the ± statistic. Duplicate pilot cultures and three independent
    microscopy samples do not establish independent industrial PBR replicates. Four
    sequential periods are not treated as four replicated reactors.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - primary-7
- assessment_id: primary-8
  area: evidence
  topic: Actual Figure 3 and Figure 7 visual evidence
  outcome: supported
  summary: Figure 3 shows distinct 35/100-m³ AFDW curves below varying temperature/radiation
    traces and dashed culture-period boundaries. No error bars are visible and the
    caption gives no independent reactor replicate count. Figure 7 directly confirms
    both selected L labels and the stepwise lineage. No concentration, rate, interval,
    temperature or additional volume was digitized.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - primary-8
- assessment_id: primary-9
  area: evidence
  topic: Bounded explicit scale comparison
  outcome: supported
  summary: The source explicitly reports higher Total-mean volumetric productivity
    at 100 m³ with p < 0.05, consistent with b versus a letters. The structured comparison
    references only those two matching Total-mean measurements and covers both actual
    conditions. Max means have matching a/a letters and a separately reported p >
    0.05; they are not promoted to statistical equivalence or substituted into the
    Total comparison. Geometry, light availability and unresolved independent replication
    qualify any causal interpretation.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - primary-9
- assessment_id: primary-10
  area: evidence
  topic: Excluded experiments and contamination scope
  outcome: supported
  summary: Monoalgal cultures coexist with nonphotosynthetic contaminants and do not
    imply axenic cultivation. Pilot batch optimisation and physical Algem cultures
    under programmed seasonal conditions remain distinct from the industrial semi-continuous
    pair. CO2 balances, areal rates, photosynthetic efficiency, lipid outcomes and
    economic/process implications are excluded from retained quantities.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - primary-10
- assessment_id: inoculum
  area: quantity
  topic: Receiving-condition approximate inoculum amount
  outcome: supported
  summary: The separately reported approximate 30-m³ inoculum is assigned to the 100-m³
    recipient and preserves its qualifier and source-specific transfer basis. No source-derived
    residual or final volume is manufactured.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - inoculum
- assessment_id: rights
  area: provenance
  topic: Identity, licence and source coverage
  outcome: supported
  summary: Article identity and CC BY 4.0 attribution are verified. Independent full
    primary text/table and actual Figure 3/7 coverage support the retained claims,
    with supplement embedded-object limits explicit.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - rights-source
- assessment_id: canonical
  area: consistency
  topic: Exact canonical continuity and authentic CREATE
  outcome: supported
  summary: The entire scientific record equals the independently reviewed expanded
    input. Native CREATE is authentic and consistent with its sidecar. The Total-mean
    comparison alone references matching mean-productivity names and known conditions;
    separately retained Mean/Max summaries are not substituted.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - canonical-continuity
  - private-context
  - native-validation
- assessment_id: gates
  area: schema
  topic: Fresh native and attributed full/vendored checks
  outcome: supported
  summary: Reviewer native validation passed 28 records. Root full and vendored gates
    completed with actual exit 0 and were independently read. Deterministic checks
    do not extend the scientific verdict to other records.
  target_ids:
  - ScaleupMech:tetraselmis-sp-ctp4-industrial-biomass-scale-transfer
  evidence_ids:
  - native-validation
  - full-suite
  - vendored
findings: []
actions: []
limitations:
- Source m³ PBR designations do not explicitly distinguish nominal and working roles;
  separate Figure 7 L labels are culture-volume literals, not unit conversions or
  constant initial/final amounts throughout harvesting.
- Approximately 30 m³ is the reported scale-up inoculum into the 100-m³ reactor, not
  a later cycle refill or a basis for residual subtraction.
- Table 2 gives source-calculated AFDW productivity. Mean/Total and Mean/Max are distinct
  summaries, and no rate, maximum window, OD calibration or uncertainty is recalculated.
- The ± statistic and independent industrial replication remain unresolved. Four sequential
  periods are not four independent reactors, and duplicate pilot experiments do not
  establish industrial replication.
- Overall source end dates differ between 14 and 15 December 2016. Source row dates
  and the 60-day label are retained without deriving a new elapsed-time denominator.
- Source p < 0.05 relates to Total-mean productivity. The separate Max comparison
  and shared superscripts do not establish equivalence. Geometry, light and time-dependent
  controls preclude attributing a difference to volume alone.
- Actual Figures 3 and 7 were directly viewed; supplement extractable text was read
  but embedded equations were not rendered. No selected claim depends on those objects
  and no graphic was digitized.
- Source fingerprints refer to independent same-session reading, not a new download
  or shared-library state. The present save covers held working-tree science, not
  future Git publication, hosted checks or merge.
notes:
- This is the first canonical scientific observation for this target. Both earlier
  private passes are context only; no canonical prior finding or resolution is manufactured.
- An ignored-inclusive search of reviews/structured for the exact CTP4 and WiKim target
  IDs found no earlier canonical bundle before these saves. No scientific record,
  history, source file, Git object or library entry was changed by this reviewer.
links:
- https://doi.org/10.1038/s41598-018-23340-3
- https://www.nature.com/articles/s41598-018-23340-3
tags:
- independent
- scientific-review
- first-canonical-review
- source-calculated-productivity
- graphics-inspected
```
