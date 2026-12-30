# Independent acceptance review of local issue 184 and 185 editorial corrections

- Review: 20261230T193531Z-issues184185-independent-editorial-recheck
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-30T19:27:17.041308Z
- Finished UTC: 2026-12-30T19:35:31Z
- Reviewer: codex-independent-review-three-findings (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

At local commit 29e4f1a36ee90b7350608b79f75833f14d59fdaa, all 29 selected records pass the bounded editorial acceptance review: ten Cattleya claims are paraphrased, and 28 records receive 793 spaces across 90 distinct text/offset positions. No selected-source exception or new correction defect was found. This is local review evidence only; issues stay open and publication remains unauthorized.

## Scope And Provenance

Complete review of the issue 185 paraphrase and the issue 184 spacing-only delta; classification of six unchanged outside records is reported as excluded context.

Selection: Exactly the 28 paths linked in issue 184 plus the single Cattleya path in issue 185; compare published 55cf094fe3937d96839756195874bf3a5611dc9d with the frozen local correction commit.
Coverage: full; 29 reviewed / 29 in the declared population.
Source: git_commit at Git base 29e4f1a36ee90b7350608b79f75833f14d59fdaa.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:anthurium-andreanum-tropical-lara2004-multiplication-scale-context | data/scale_transfers/anthurium-andreanum-tropical-lara2004-multiplication-scale-context.yaml | maintained | Anthurium andreanum Tropical callus, jar preparation and complete Pectimorf/C-751 BIT experiments |
| ScaleupMech:bacillus-subtilis-c9-biosurfactant-production-scale-context | data/scale_transfers/bacillus-subtilis-c9-biosurfactant-production-scale-context.yaml | maintained | Bacillus subtilis C9 biosurfactant production and living co-culture scale context |
| ScaleupMech:bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer | data/scale_transfers/bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer.yaml | maintained | Bradyrhizobium japonicum SEMIA 5079 and SEMIA 5080 inoculum optimization and cultivation scale transfer |
| ScaleupMech:calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context | data/scale_transfers/calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context.yaml | maintained | Calystegia soldanella JBRI-S20-026 — Lee2025 airlift culture context |
| ScaleupMech:coelogyne-pandurata-jamaluddin2026-culture-system-context | data/scale_transfers/coelogyne-pandurata-jamaluddin2026-culture-system-context.yaml | maintained | Coelogyne pandurata — Jamaluddin 2026 photoperiod/immersion culture context |
| ScaleupMech:colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context | data/scale_transfers/colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context.yaml | maintained | Colocasia esculenta ‘Fontanesii’ cultivation outcomes in agar jars and liquid rockers (Adelberg and Toler, 2004) |
| ScaleupMech:daucus-carota-atomic-red-anthocyanin-scale-transfer | data/scale_transfers/daucus-carota-atomic-red-anthocyanin-scale-transfer.yaml | maintained | Daucus carota Atomic red cell-culture anthocyanin transfer under salt stress |
| ScaleupMech:dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context | data/scale_transfers/dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context.yaml | maintained | Dioscorea alata cultivar Guihuai No. 6 temporary-immersion cultivation context (Yan et al., 2011) |
| ScaleupMech:dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context | data/scale_transfers/dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context.yaml | maintained | Dioscorea fordii Prain et Burk cultivar Guihuai No. 2 temporary-immersion cultivation context (Yan et al., 2011) |
| ScaleupMech:eucalyptus-gn121-mcalister2003-multiplication-scale-context | data/scale_transfers/eucalyptus-gn121-mcalister2003-multiplication-scale-context.yaml | maintained | Eucalyptus GN121 continuous-liquid pilot and cultivation context (McAlister 2003) |
| ScaleupMech:eucalyptus-gu151-mcalister2003-multiplication-scale-context | data/scale_transfers/eucalyptus-gu151-mcalister2003-multiplication-scale-context.yaml | maintained | Eucalyptus GU151 continuous-liquid pilot and cultivation context (McAlister 2003) |
| ScaleupMech:haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context | data/scale_transfers/haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context.yaml | maintained | Haematococcus pluvialis FACHB-712 bottle and microbubble photobioreactor biomass context |
| ScaleupMech:hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context | data/scale_transfers/hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context.yaml | maintained | Hibiscus hamabo JBRI-S20-003 — Lee2025 airlift culture context |
| ScaleupMech:lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context | data/scale_transfers/lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context.yaml | maintained | Lycoris chejuensis JBRI-S20-012 — Lee2025 airlift culture context |
| ScaleupMech:myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer | data/scale_transfers/myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer.yaml | maintained | Myrtus communis Erdemli Beyazı cultivation outcomes in Plantform, solid culture and scion trials |
| ScaleupMech:myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer | data/scale_transfers/myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer.yaml | maintained | Myrtus communis Erdemli Siyahı cultivation outcomes in Plantform, solid culture and scion trials |
| ScaleupMech:myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer | data/scale_transfers/myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer.yaml | maintained | Myrtus communis Karaisalı Beyazı cultivation outcomes in Plantform, solid culture and scion trials |
| ScaleupMech:myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer | data/scale_transfers/myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer.yaml | maintained | Myrtus communis Karaisalı Siyahı cultivation outcomes in Plantform, solid culture and scion trials |
| ScaleupMech:olea-europaea-arbequina-donini2011-closure-context | data/scale_transfers/olea-europaea-arbequina-donini2011-closure-context.yaml | maintained | Olea europaea Arbequina: Donini2011 closure and silver-nitrate cultivation context |
| ScaleupMech:picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context | data/scale_transfers/picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context.yaml | maintained | Norway spruce 09:73:06: dispersed and non-dispersed somatic embryo maturation context — joint2018 article/2015 dissertation evidence |
| ScaleupMech:picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context | data/scale_transfers/picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context.yaml | maintained | Norway spruce 09:77:03: dispersed and non-dispersed somatic embryo maturation context — joint2018 article/2015 dissertation evidence |
| ScaleupMech:picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context | data/scale_transfers/picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context.yaml | maintained | Norway spruce 11:12:04 PEM nutrient distribution: assay, growth calibration and model context (Mamun2015) |
| ScaleupMech:rubber-tree-rrim600-dong2024-temporary-immersion-scale-context | data/scale_transfers/rubber-tree-rrim600-dong2024-temporary-immersion-scale-context.yaml | maintained | Rubber tree RRIM 600 temporary-immersion cultivation and subsequent plant establishment (Dong et al.,2024) |
| ScaleupMech:streptomyces-albulus-pd-1-epsilon-polylysine-scale-context | data/scale_transfers/streptomyces-albulus-pd-1-epsilon-polylysine-scale-context.yaml | maintained | Streptomyces albulus PD-1 ε-poly-L-lysine cultivation-scale context |
| ScaleupMech:streptomyces-albulus-pd-2-epsilon-polylysine-scale-context | data/scale_transfers/streptomyces-albulus-pd-2-epsilon-polylysine-scale-context.yaml | maintained | Streptomyces albulus PD-2 ε-poly-L-lysine cultivation-scale context |
| ScaleupMech:tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context | data/scale_transfers/tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context.yaml | maintained | Tetragonia tetragonoides JBRI-S21-003 — Lee2025 airlift culture context |
| ScaleupMech:ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context | data/scale_transfers/ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context.yaml | maintained | Ulva prolifera: Kumejima serial tank trials and complete reported outcomes |
| ScaleupMech:vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer | data/scale_transfers/vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer.yaml | maintained | Lingonberry P-120092 cultivation and biomass across flasks, wave, stirred tanks and single-use bags |
| ScaleupMech:cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context | data/scale_transfers/cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context.yaml | maintained | Cattleya loddigesii — Galdiano2012 charcoal, light and acclimatization context |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent exact-revision data/history audit | passed | True | ScaleupMech:anthurium-andreanum-tropical-lara2004-multiplication-scale-context, ScaleupMech:bacillus-subtilis-c9-biosurfactant-production-scale-context, ScaleupMech:bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer, ScaleupMech:calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context, ScaleupMech:coelogyne-pandurata-jamaluddin2026-culture-system-context, ScaleupMech:colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context, ScaleupMech:daucus-carota-atomic-red-anthocyanin-scale-transfer, ScaleupMech:dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context, ScaleupMech:dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context, ScaleupMech:eucalyptus-gn121-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu151-mcalister2003-multiplication-scale-context, ScaleupMech:haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context, ScaleupMech:hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context, ScaleupMech:lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context, ScaleupMech:myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer, ScaleupMech:myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer, ScaleupMech:myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer, ScaleupMech:myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer, ScaleupMech:olea-europaea-arbequina-donini2011-closure-context, ScaleupMech:picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context, ScaleupMech:picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context, ScaleupMech:picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context, ScaleupMech:rubber-tree-rrim600-dong2024-temporary-immersion-scale-context, ScaleupMech:streptomyces-albulus-pd-1-epsilon-polylysine-scale-context, ScaleupMech:streptomyces-albulus-pd-2-epsilon-polylysine-scale-context, ScaleupMech:tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context, ScaleupMech:ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context, ScaleupMech:vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer, ScaleupMech:cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context | 28 records contain only 793 added spaces and 28 appended EDITs; 90 distinct source contexts. Ten Cattleya paraphrases remain the reviewed version. Six outside files and the 596-record inventory are unchanged. |
| Independent cached-primary-source context reading | passed | True | ScaleupMech:anthurium-andreanum-tropical-lara2004-multiplication-scale-context, ScaleupMech:bacillus-subtilis-c9-biosurfactant-production-scale-context, ScaleupMech:bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer, ScaleupMech:calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context, ScaleupMech:coelogyne-pandurata-jamaluddin2026-culture-system-context, ScaleupMech:colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context, ScaleupMech:daucus-carota-atomic-red-anthocyanin-scale-transfer, ScaleupMech:dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context, ScaleupMech:dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context, ScaleupMech:eucalyptus-gn121-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu151-mcalister2003-multiplication-scale-context, ScaleupMech:haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context, ScaleupMech:hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context, ScaleupMech:lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context, ScaleupMech:myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer, ScaleupMech:myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer, ScaleupMech:myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer, ScaleupMech:myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer, ScaleupMech:olea-europaea-arbequina-donini2011-closure-context, ScaleupMech:picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context, ScaleupMech:picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context, ScaleupMech:picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context, ScaleupMech:rubber-tree-rrim600-dong2024-temporary-immersion-scale-context, ScaleupMech:streptomyces-albulus-pd-1-epsilon-polylysine-scale-context, ScaleupMech:streptomyces-albulus-pd-2-epsilon-polylysine-scale-context, ScaleupMech:tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context, ScaleupMech:ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context, ScaleupMech:vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer, ScaleupMech:cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context | Read 21 cached spacing/classification source groups and the Cattleya caption/table pages. No source-printed join exception among the 28 edited records; no downloads. |
| Required native lint, schema, data/history and tests | passed | True | ScaleupMech:anthurium-andreanum-tropical-lara2004-multiplication-scale-context, ScaleupMech:bacillus-subtilis-c9-biosurfactant-production-scale-context, ScaleupMech:bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer, ScaleupMech:calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context, ScaleupMech:coelogyne-pandurata-jamaluddin2026-culture-system-context, ScaleupMech:colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context, ScaleupMech:daucus-carota-atomic-red-anthocyanin-scale-transfer, ScaleupMech:dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context, ScaleupMech:dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context, ScaleupMech:eucalyptus-gn121-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu151-mcalister2003-multiplication-scale-context, ScaleupMech:haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context, ScaleupMech:hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context, ScaleupMech:lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context, ScaleupMech:myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer, ScaleupMech:myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer, ScaleupMech:myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer, ScaleupMech:myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer, ScaleupMech:olea-europaea-arbequina-donini2011-closure-context, ScaleupMech:picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context, ScaleupMech:picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context, ScaleupMech:picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context, ScaleupMech:rubber-tree-rrim600-dong2024-temporary-immersion-scale-context, ScaleupMech:streptomyces-albulus-pd-1-epsilon-polylysine-scale-context, ScaleupMech:streptomyces-albulus-pd-2-epsilon-polylysine-scale-context, ScaleupMech:tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context, ScaleupMech:ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context, ScaleupMech:vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer, ScaleupMech:cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context | Author ran serially on the final corrected data. Independently inspected result: 596 records validated; 337 tests passed, 3 skipped, 7 subtests passed. |
| Required immutable governed-artifact comparison | passed | True | ScaleupMech:anthurium-andreanum-tropical-lara2004-multiplication-scale-context, ScaleupMech:bacillus-subtilis-c9-biosurfactant-production-scale-context, ScaleupMech:bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer, ScaleupMech:calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context, ScaleupMech:coelogyne-pandurata-jamaluddin2026-culture-system-context, ScaleupMech:colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context, ScaleupMech:daucus-carota-atomic-red-anthocyanin-scale-transfer, ScaleupMech:dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context, ScaleupMech:dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context, ScaleupMech:eucalyptus-gn121-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu151-mcalister2003-multiplication-scale-context, ScaleupMech:haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context, ScaleupMech:hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context, ScaleupMech:lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context, ScaleupMech:myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer, ScaleupMech:myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer, ScaleupMech:myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer, ScaleupMech:myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer, ScaleupMech:olea-europaea-arbequina-donini2011-closure-context, ScaleupMech:picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context, ScaleupMech:picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context, ScaleupMech:picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context, ScaleupMech:rubber-tree-rrim600-dong2024-temporary-immersion-scale-context, ScaleupMech:streptomyces-albulus-pd-1-epsilon-polylysine-scale-context, ScaleupMech:streptomyces-albulus-pd-2-epsilon-polylysine-scale-context, ScaleupMech:tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context, ScaleupMech:ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context, ScaleupMech:vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer, ScaleupMech:cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context | All 22 governed artifacts match the pinned claw revision. |

## Scientific And Domain Assessments

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:anthurium-andreanum-tropical-lara2004-multiplication-scale-context.

3 spaces added at the approved curator boundaries, with one EDIT. The date references are curator prose: source issue year 2004 and received date 2005 remain distinct. Printed is not part of a source-quoted label.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:bacillus-subtilis-c9-biosurfactant-production-scale-context.

1 spaces added at the approved curator boundaries, with one EDIT. The primary source separates roughly from its percentage estimate; inserting the curator boundary preserves that reported estimate.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer.

4 spaces added at the approved curator boundaries, with one EDIT. Abstract and results separate the approximate qualifier from generation-time, growth-interval, absorbance and percent-change values. Qualifiers and numerical strings are retained.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context.

6 spaces added at the approved curator boundaries, with one EDIT. The source describes a fourth cycle and has ordinal table rows. The joined cycle4 token is a curator population descriptor; species codes and source values remain exact.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:coelogyne-pandurata-jamaluddin2026-culture-system-context.

4 spaces added at the approved curator boundaries, with one EDIT. The source separates the qualifier from the percentage and distinguishes reductions by a percentage from levels reduced to a percentage. The edit preserves that wording distinction.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context.

2 spaces added at the approved curator boundaries, with one EDIT. Table cells and adjacent prose retain their different numerical forms. Printed is curator framing, so adding its boundary does not alter either reported representation.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:daucus-carota-atomic-red-anthocyanin-scale-transfer.

454 spaces added at the approved curator boundaries, with one EDIT. The article footer identifies printed page 24509. The edit separates curator printed from that page numeral while retaining the stated PAL discrepancy.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context.

3 spaces added at the approved curator boundaries, with one EDIT. Temperature is a curator sentence prefix. The primary methods separately state incubation temperature; adding its word boundary does not change the reported condition.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context.

3 spaces added at the approved curator boundaries, with one EDIT. Temperature is a curator sentence prefix. The primary methods separately state incubation temperature; adding its word boundary does not change the reported condition.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:eucalyptus-gn121-mcalister2003-multiplication-scale-context.

25 spaces added at the approved curator boundaries, with one EDIT. The source chapter headings separate Chapter from 2 and 3. These are curator cross-references; clone labels and exclusions are unchanged.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:eucalyptus-gu151-mcalister2003-multiplication-scale-context.

2 spaces added at the approved curator boundaries, with one EDIT. The source chapter headings separate Chapter from 2 and 3. These are curator cross-references; clone labels and exclusions are unchanged.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context.

2 spaces added at the approved curator boundaries, with one EDIT. The results retain proximity to a growth-rate value and an approximate biomass comparison. Only the qualifier boundary changes; modeled and observed claims remain distinct.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context.

4 spaces added at the approved curator boundaries, with one EDIT. The source describes a fourth cycle and has ordinal table rows. The joined cycle4 token is a curator population descriptor; species codes and source values remain exact.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context.

2 spaces added at the approved curator boundaries, with one EDIT. The source describes a fourth cycle and has ordinal table rows. The joined cycle4 token is a curator population descriptor; species codes and source values remain exact.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer.

1 spaces added at the approved curator boundaries, with one EDIT. Printed is a curator prefix outside the source concentration phrase. The unusual mg/IBA wording is preserved, with no silent unit correction.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer.

1 spaces added at the approved curator boundaries, with one EDIT. Printed is a curator prefix outside the source concentration phrase. The unusual mg/IBA wording is preserved, with no silent unit correction.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer.

1 spaces added at the approved curator boundaries, with one EDIT. Printed is a curator prefix outside the source concentration phrase. The unusual mg/IBA wording is preserved, with no silent unit correction.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer.

1 spaces added at the approved curator boundaries, with one EDIT. Printed is a curator prefix outside the source concentration phrase. The unusual mg/IBA wording is preserved, with no silent unit correction.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:olea-europaea-arbequina-donini2011-closure-context.

34 spaces added at the approved curator boundaries, with one EDIT. The source separates the approximate descriptor from explant length and prints an unusual photon-flux unit. The English curator prefixes are separated without repairing the unit.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context.

10 spaces added at the approved curator boundaries, with one EDIT. Chapter headings 3, 4 and 5 are visibly separate tokens in the thesis. Curator chapter references receive spaces; line identities and experiment exclusions remain exact.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context.

10 spaces added at the approved curator boundaries, with one EDIT. Chapter headings 3, 4 and 5 are visibly separate tokens in the thesis. Curator chapter references receive spaces; line identities and experiment exclusions remain exact.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context.

34 spaces added at the approved curator boundaries, with one EDIT. Chapter headings 3, 4 and 5 are visibly separate tokens in the thesis. Curator chapter references receive spaces; line identities and experiment exclusions remain exact.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:rubber-tree-rrim600-dong2024-temporary-immersion-scale-context.

73 spaces added at the approved curator boundaries, with one EDIT. The source page headers identify 739 and 740 and the prose gives an approximate plant height. Printed and approximately are curator prefixes; source numerals, table rows and units are unchanged.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:streptomyces-albulus-pd-1-epsilon-polylysine-scale-context.

4 spaces added at the approved curator boundaries, with one EDIT. The source separates approximately from its glucose concentration. Curator condition descriptions gain that word boundary without any feed or concentration change.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:streptomyces-albulus-pd-2-epsilon-polylysine-scale-context.

8 spaces added at the approved curator boundaries, with one EDIT. The source separates approximately from its glucose concentration. Curator condition descriptions gain that word boundary without any feed or concentration change.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context.

4 spaces added at the approved curator boundaries, with one EDIT. The source describes a fourth cycle and has ordinal table rows. The joined cycle4 token is a curator population descriptor; species codes and source values remain exact.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context.

20 spaces added at the approved curator boundaries, with one EDIT. The source uses approximate symbols for preparation length and illuminance. The curator spells the qualifier out; inserting its word boundary leaves source values and scope intact.

### Issue 184 word-to-numeral spacing correction

representation: supported. Targets: ScaleupMech:vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer.

77 spaces added at the approved curator boundaries, with one EDIT. Methods and results separate approximate expressions from dimensions, volume, cultivation times and oxygen thresholds. Existing units, hypotheses and light dependence remain unchanged.

### Issue 185 ten-claim paraphrase and statistical-direction preservation

representation: supported. Targets: ScaleupMech:cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context.

All ten replacements use new English wording. Uppercase/lowercase grouping, the caption’s stated Tukey 5% interpretation and table conflict remain explicit. All other content and existing history are unchanged; one EDIT records the correction.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-lara | https://bdigital.zamorano.edu/items/8d0b3163-8bf7-470a-920c-34cf8230046b; Existing cached original, PDF pages 1,8 | supports | The date references are curator prose: source issue year 2004 and received date 2005 remain distinct. Printed is not part of a source-quoted label. |
| source-bacillus | https://doi.org/10.1038/s41598-018-23535-8; Existing cached original, PDF pages 2 | supports | The primary source separates roughly from its percentage estimate; inserting the curator boundary preserves that reported estimate. |
| source-bradyrhizobium | https://doi.org/10.1590/1678-4324-2026250298; Existing cached original, PDF pages 2,7 | supports | Abstract and results separate the approximate qualifier from generation-time, growth-interval, absorbance and percent-change values. Qualifiers and numerical strings are retained. |
| source-lee2025 | https://doi.org/10.7732/kjpr.2025.38.6.759; Existing cached original, PDF pages 5,6,7 | supports | The source describes a fourth cycle and has ordinal table rows. The joined cycle4 token is a curator population descriptor; species codes and source values remain exact. |
| source-coelogyne | https://doi.org/10.1007/s44447-026-00181-5; Existing cached original, PDF pages 5 | supports | The source separates the qualifier from the percentage and distinguishes reductions by a percentage from levels reduced to a percentage. The edit preserves that wording distinction. |
| source-colocasia | https://doi.org/10.21273/HORTSCI.39.5.1088; Existing cached original, PDF pages 4 | supports | Table cells and adjacent prose retain their different numerical forms. Printed is curator framing, so adding its boundary does not alter either reported representation. |
| source-daucus | https://doi.org/10.1021/acsomega.1c02941; Existing cached original, PDF pages 8 | supports | The article footer identifies printed page 24509. The edit separates curator printed from that page numeral while retaining the stated PAL discrepancy. |
| source-dioscorea | https://doi.org/10.5897/AJB11.2684; Existing cached original, PDF pages 2 | supports | Temperature is a curator sentence prefix. The primary methods separately state incubation temperature; adding its word boundary does not change the reported condition. |
| source-eucalyptus | https://researchspace.ukzn.ac.za/bitstreams/31b36b23-ac9a-4e77-822c-5365b80abc69/download; Existing cached original, PDF pages 7,8,69,84 | supports | The source chapter headings separate Chapter from 2 and 3. These are curator cross-references; clone labels and exclusions are unchanged. |
| source-haematococcus | https://doi.org/10.1016/j.isci.2021.103461; Existing cached original, PDF pages 10 | supports | The results retain proximity to a growth-rate value and an approximate biomass comparison. Only the qualifier boundary changes; modeled and observed claims remain distinct. |
| source-myrtus | https://doi.org/10.7717/peerj.16061; Existing cached original, PDF pages 8 | supports | Printed is a curator prefix outside the source concentration phrase. The unusual mg/IBA wording is preserved, with no silent unit correction. |
| source-olea | https://doi.org/10.1590/S0103-84782011000900007; Existing cached original, PDF pages 2 | supports | The source separates the approximate descriptor from explant length and prints an unusual photon-flux unit. The English curator prefixes are separated without repairing the unit. |
| source-picea | https://repository.gatech.edu/handle/1853/54886; Existing cached original, PDF pages 6,7,71,103,111 | supports | Chapter headings 3, 4 and 5 are visibly separate tokens in the thesis. Curator chapter references receive spaces; line identities and experiment exclusions remain exact. |
| source-rubber | https://doi.org/10.15886/j.cnki.rdswxb.20240068; Existing cached original, PDF pages 3,4 | supports | The source page headers identify 739 and 740 and the prose gives an approximate plant height. Printed and approximately are curator prefixes; source numerals, table rows and units are unchanged. |
| source-streptomyces | https://doi.org/10.4014/jmb.1506.06084; Existing cached original, PDF pages 3 | supports | The source separates approximately from its glucose concentration. Curator condition descriptions gain that word boundary without any feed or concentration change. |
| source-ulva | https://doi.org/10.3389/fmars.2026.2036122; Existing cached original, PDF pages 2,7 | supports | The source uses approximate symbols for preparation length and illuminance. The curator spells the qualifier out; inserting its word boundary leaves source values and scope intact. |
| source-vaccinium | https://trepo.tuni.fi/handle/123456789/26550; Existing cached original, PDF pages 34,35,57,58 | supports | Methods and results separate approximate expressions from dimensions, volume, cultivation times and oxygen thresholds. Existing units, hypotheses and light dependence remain unchanged. |
| source-cyberlindnera | https://doi.org/10.3390/fermentation5040103; Existing cached original, PDF pages 6,18,19 | supports | The source separates approximately from 23 in its pasteurization prose. The additional record match is inside an embedded literals array, expressly excluded by issue 184; it is not certified as a correct source-printed join. |
| source-hazelnut | https://libratez.cu.edu.tr/tezler/12972.pdf; Existing cached original, PDF pages 67,88 | supports | The checked footers are printed pages 49 and 70. Printed is the curator page-reference word in 39 placements per record; those missing boundaries are real prose errors outside the authorized edit list. |
| source-lachancea | https://doi.org/10.3389/fmicb.2020.00764; Existing cached original, PDF pages 5 | supports | Primary methods separate the temperature name from its factor levels. The extra match is inside a JSON-encoded conditions summary, excluded as embedded metadata; it is not a source-printed label. |
| source-porphyridium | https://escholarship.org/uc/item/1pj2t5kk; Existing cached original, PDF pages 27 | supports | The source separates approximately from 20 in the stock-pond passage. Five descriptions omit that curator word boundary and remain unchanged outside the authorized edit list. |
| source-cattleya | https://doi.org/10.1590/S0103-84782012005000019; Printed 803–805 / PDF 3–5; table footnotes and Figure 1 caption | supports | Direct cached-source reading confirms uppercase light grouping and lowercase charcoal grouping. The caption says different-letter bars do not differ at Tukey 5%, unlike the table-footnote direction. The English paraphrase retains this inconsistency without inferring heights. |
| audit | .temp/oa-20261213/three-findings-local-20261230/independent-review/commit-audit.json; Independent comparison of all selected record values and history against 55cf094fe3937d96839756195874bf3a5611dc9d | supports | The exact audit of 28 records, 793 spaces and 90 positions passes. Existing history is unchanged; 28 EDITs appended. Cattleya is unchanged since its separately reviewed commit. All six outside records are byte-identical and corpus remains 596 records. |
| caption-audit | https://github.com/CultureBotAI/ScaleupMech/commit/788d14959071c1d365c5c13b59bac9d0516dea4a; Ten issue 185 claim paths and one appended EDIT | supports | Independent recursive comparison found only the ten identical paraphrases plus one new EDIT. All other quantities, labels, citations, licence notices and previous history values are exact. |
| issue184 | https://github.com/CultureBotAI/ScaleupMech/issues/184; Acceptance list and explicit metadata/literal exclusions, frozen at 2026-12-30T19:13:56Z | context_only | 793 placements in 28 named records, 90 complete-text/offset positions; curator prose only. No issue mutation or terminal disposition is made. |
| issue185 | https://github.com/CultureBotAI/ScaleupMech/issues/185; Ten caption claim paths and acceptance criteria, frozen at 2026-12-30T19:13:55Z | context_only | Own wording must retain letter factors, the reported Tukey direction, table conflict, provenance and existing history. This observation does not close the issue. |
| native-check | .temp/oa-20261213/three-findings-local-20261230/final-checks/check.json; Root-executed serial just check, independently inspected command receipt | supports | All checks passed!<br>Validated 596 scale-transfer records<br>........................................................................ [ 21%]<br>........................................................................ [ 42%]<br>........................................................................ [ 63%]<br>................................................................. [ 82%]<br>........................................................sss              [100%]<br>337 passed, 3 skipped, 7 subtests passed in 110.87s (0:01:50) |
| vendored-check | .temp/oa-20261213/three-findings-local-20261230/final-checks/check-vendored.json; Root-executed serial just check-vendored, independently inspected receipt | supports | OK: 22 governed artifacts match the pinned claw revision |

## Limits And Additional Notes

- This editorial/source-context review does not re-establish every scientific claim or promote any native record status. Its pass is limited to the specified corrections and unchanged-content controls.
- The six outside files retain 124 matches: 122 genuine curator-prose errors (three hazelnut records with 39 each and Porphyridium with 5), plus two embedded metadata placements excluded by issue 184 (Cyberlindnera 1, Lachancea 1). The latter are not verified correct source-printed joins. No outside file was edited.
- Three tests were skipped by the existing suite; passing executed tests and source reading are distinct evidence.
- No source acquisition, GitHub mutation, issue closure, push, merge, new record admission or PR status change was performed by this reviewer. The observation does not retire existing issue/review history.
- Initial auxiliary audit counted the directory .gitkeep as a record and stopped at 597 files. Filtering the counter to native .yaml records produced 596 at both revisions; the repeated full bounded audit passed. No repository data changed for this setup correction.
- The user’s explicit local-only instruction overrides the normal same-day-publication guidance for this task.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261230T193531Z-issues184185-independent-editorial-recheck
kind: batch
repository: CultureBotAI/ScaleupMech
title: Independent acceptance review of local issue 184 and 185 editorial corrections
started_at: '2026-12-30T19:27:17.041308Z'
finished_at: '2026-12-30T19:35:31Z'
reviewer:
  identity: codex-independent-review-three-findings
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: Separate review agent did not author or apply record/history
    changes. Author context and proposed dispositions were visible; reviewer independently
    read cached primary pages, derived the immutable-revision delta, checked every
    selected target and inspected final check receipts.
skill: Direct user-requested issue-remediation review under docs/record-reviews.md
  and docs/record-review-profile.md
completion: completed
verdict: pass_with_limitations
scientific_review: false
summary: 'At local commit 29e4f1a36ee90b7350608b79f75833f14d59fdaa, all 29 selected
  records pass the bounded editorial acceptance review: ten Cattleya claims are paraphrased,
  and 28 records receive 793 spaces across 90 distinct text/offset positions. No selected-source
  exception or new correction defect was found. This is local review evidence only;
  issues stay open and publication remains unauthorized.'
source:
  git_revision: 29e4f1a36ee90b7350608b79f75833f14d59fdaa
  state: git_commit
  inputs:
  - path: AGENTS.md
    sha256: 121383a325204eccff91e11e7f7ee309f8fdfb78c106050c498ff88a0fb911f2
    role: context
  - path: data/scale_transfers/anthurium-andreanum-tropical-lara2004-multiplication-scale-context.yaml
    sha256: 22c93f3ed05b47ad54efa12673716b35efc3a04952330cece3c0dff6f525350f
    role: target
  - path: data/scale_transfers/bacillus-subtilis-c9-biosurfactant-production-scale-context.yaml
    sha256: 1db4e0d3a08ad1146f15d6cc6672565d3aa80abc41f8311597b7b49cdcf56d2f
    role: target
  - path: data/scale_transfers/bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer.yaml
    sha256: fc0d5f807f7ef1433341f4d2a6e5e4e9af21c9145719f483e88187bed89376b1
    role: target
  - path: data/scale_transfers/calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context.yaml
    sha256: a4bd92c3ad2b8c1df4766eabee3168fd1a192edb2e2445e0fc0a4deb9596e786
    role: target
  - path: data/scale_transfers/cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context.yaml
    sha256: 84c5dcc778ab9e6655b05aa9c1e0d0342d4c11891453954f11321fd864f7110d
    role: target
  - path: data/scale_transfers/coelogyne-pandurata-jamaluddin2026-culture-system-context.yaml
    sha256: 7edfaa98068cfe27827f26ed555834233cc02d17dbc7e9ec8eb8bb3d11d26cc3
    role: target
  - path: data/scale_transfers/colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context.yaml
    sha256: 776611535d84b3d3eb9ef2dde47e1769d08fd2a46d65fe60ab3d1c84d2a67fd5
    role: target
  - path: data/scale_transfers/daucus-carota-atomic-red-anthocyanin-scale-transfer.yaml
    sha256: 5413760329c2766742141b3c64005f7c14163f43bb0de897d2420932c4b1ea8c
    role: target
  - path: data/scale_transfers/dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context.yaml
    sha256: 1704551a0bb9c1a76c27dc4bd9a7abb59119619e4ac01b2cc5581ed50bcd54b1
    role: target
  - path: data/scale_transfers/dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context.yaml
    sha256: ccc15d2a45ff0ace85adde77cd50031eeac1eeb451c2f6889c3f2e38b748f701
    role: target
  - path: data/scale_transfers/eucalyptus-gn121-mcalister2003-multiplication-scale-context.yaml
    sha256: 875dd3885cafdefb5f501b945394fbe1e9ad850afeadb9fcddd44a0acad3d061
    role: target
  - path: data/scale_transfers/eucalyptus-gu151-mcalister2003-multiplication-scale-context.yaml
    sha256: c47f24382fb667f6b786004d94eed605c35d3faa630517be4517a193df0638f1
    role: target
  - path: data/scale_transfers/haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context.yaml
    sha256: e0c8155ad196e47803682325b6511ec619be3527a22539c9c083b8fd11c0f6a5
    role: target
  - path: data/scale_transfers/hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context.yaml
    sha256: 1e306d345beffd5370d8ab29560ff3f114b37bb5ac033eaf4a95280f5e90a388
    role: target
  - path: data/scale_transfers/lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context.yaml
    sha256: 184147f27e1f68b0fbb0956a4b1054af5b70efb3bbbc3d75adfdf9a691032d2c
    role: target
  - path: data/scale_transfers/myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer.yaml
    sha256: a3431ef2dd791353b7a6fde2f14ec946231a6ad5844f0fdfa1020ac9a0cbaa8e
    role: target
  - path: data/scale_transfers/myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer.yaml
    sha256: 84dd845a1289447617f03f62ec9804d8415cb657d216406642dd3cde022a51a2
    role: target
  - path: data/scale_transfers/myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer.yaml
    sha256: f9a93e3df681114776cdda343146c00973c4b8d515b55000f2eb55e240acec72
    role: target
  - path: data/scale_transfers/myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer.yaml
    sha256: 9d05ab2fc4bce081e5cfd88a7603eed518090049b61750c49a3581d5706abab7
    role: target
  - path: data/scale_transfers/olea-europaea-arbequina-donini2011-closure-context.yaml
    sha256: 1d9150fcd74657698b97fc81c31a44d73da9c5a66aec11e46aab31621ed03a6f
    role: target
  - path: data/scale_transfers/picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context.yaml
    sha256: 8602a0ed9326f4dcededd0e66009d6ab631f84124bc01ead4bc059721091ff83
    role: target
  - path: data/scale_transfers/picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context.yaml
    sha256: 77273200842c594d73326720a5e4946ccfc5e1bc88fba0ca605174d2d7ce1adc
    role: target
  - path: data/scale_transfers/picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context.yaml
    sha256: 4acafc2971637b4b9e222220e898815119466b81ef525cf7e26194aa20a3058f
    role: target
  - path: data/scale_transfers/rubber-tree-rrim600-dong2024-temporary-immersion-scale-context.yaml
    sha256: 07c7c8913d114b73ec4ddf8eaeeab4508179fb33c263a7df42ef66402e3c1abb
    role: target
  - path: data/scale_transfers/streptomyces-albulus-pd-1-epsilon-polylysine-scale-context.yaml
    sha256: 9ab3eb4441d57a15f758614027b64ad9393c301015baf5a58b611faa9483d815
    role: target
  - path: data/scale_transfers/streptomyces-albulus-pd-2-epsilon-polylysine-scale-context.yaml
    sha256: 52701b8fe324171a424a3f32248172820aa2e1e502dcaca2b0a34128bb3a6f67
    role: target
  - path: data/scale_transfers/tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context.yaml
    sha256: d6a801e5cb2efb25692deb0520b883ee4111cde0a66b12806c0629d5c249f2d2
    role: target
  - path: data/scale_transfers/ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context.yaml
    sha256: c93a4e81a4230aa689c037a7b03c43e25a44ca225611a4ed0e04ad3d67dbc1a0
    role: target
  - path: data/scale_transfers/vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer.yaml
    sha256: 73cca6459d5c94589b8d2bf8453cdefd41bfbb24750956837ce43e105dc87747
    role: target
  - path: docs/record-review-profile.md
    sha256: 8c2d2584aca031281216a2e20ead677dca21c24896681b6cfe33553ae493ca49
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: history/records/anthurium-andreanum-tropical-lara2004-multiplication-scale-context/2026-12-30T192157Z-codex-scaleup-researcher-a3b262.yaml
    sha256: 2989273db652ec1eb0faea863d6159eec979adecfabf45ce065d1b7505ed9fba
    role: context
  - path: history/records/bacillus-subtilis-c9-biosurfactant-production-scale-context/2026-12-30T192718Z-codex-scaleup-researcher-301f55.yaml
    sha256: 54b7fb44caaf8c9b7b8bf7c39143601b9b82e0e6c644ecc7f747301d03398963
    role: context
  - path: history/records/bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer/2026-12-30T192722Z-codex-scaleup-researcher-f84f84.yaml
    sha256: 990269e5ec51f55da656dcf66214b76b56d24a0001892a60e9c19354456aa9e9
    role: context
  - path: history/records/calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context/2026-12-30T192727Z-codex-scaleup-researcher-10b7c9.yaml
    sha256: 03c18478c8bc4e29d628d7675231c3d6039ddd77ddc09cb2f8aa067b4ad50fbf
    role: context
  - path: history/records/cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context/2026-12-30T065026Z-codex-scaleup-researcher-787503.yaml
    sha256: 6711747edc90c388a37366c5b9c8ae430c56b62e8be341020e83174123d393fa
    role: context
  - path: history/records/coelogyne-pandurata-jamaluddin2026-culture-system-context/2026-12-30T192732Z-codex-scaleup-researcher-14259c.yaml
    sha256: 0d1adeab35707a289937eef753a7447c69740951d0a15a5493d31d7934dc7a23
    role: context
  - path: history/records/colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context/2026-12-30T192736Z-codex-scaleup-researcher-27d291.yaml
    sha256: 3351c05b412b9ec0b1a1f6dae937e57ec82c8d4ee52b05cb5b007dae24e918e7
    role: context
  - path: history/records/daucus-carota-atomic-red-anthocyanin-scale-transfer/2026-12-30T192745Z-codex-scaleup-researcher-568a8f.yaml
    sha256: a21b81e95bc9a9bf9f9087f7f880b5ec64311040a385492b4e2a0a6658b7100d
    role: context
  - path: history/records/dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context/2026-12-30T192749Z-codex-scaleup-researcher-b39490.yaml
    sha256: 0e5e91ef43327a8e4660c4c6464a61b8e13d7f5de5ac76e43b0510f054e107b5
    role: context
  - path: history/records/dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context/2026-12-30T192753Z-codex-scaleup-researcher-255252.yaml
    sha256: 9b0b29b711dac53cb71d23db27f36e93bebd6facae57f0026ddf8ea2c6bbe257
    role: context
  - path: history/records/eucalyptus-gn121-mcalister2003-multiplication-scale-context/2026-12-30T192757Z-codex-scaleup-researcher-d482ba.yaml
    sha256: 3e1f2072d3fe4150f7bd818af9374c0a5a4e0f1ab491083375ab5dc248f7be71
    role: context
  - path: history/records/eucalyptus-gu151-mcalister2003-multiplication-scale-context/2026-12-30T192800Z-codex-scaleup-researcher-c0f3b7.yaml
    sha256: c6c62d93324fb3f9ca2595b5bd54f504340572f503fe2370db524bae8ebda6f5
    role: context
  - path: history/records/haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context/2026-12-30T192804Z-codex-scaleup-researcher-320236.yaml
    sha256: 6c21e94f4fc4307719cd4e2559fc6dc2f12f72d373c7ee6210f9a7cb3e34ec96
    role: context
  - path: history/records/hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context/2026-12-30T192808Z-codex-scaleup-researcher-d0be2d.yaml
    sha256: 28324996aff393f6053f7acbfec3794a78f5e1b18af7986fb6e305295fde485d
    role: context
  - path: history/records/lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context/2026-12-30T192813Z-codex-scaleup-researcher-347e74.yaml
    sha256: 545ee7fee9f2d1e531c680412df9dc420a926fea75e72790629c9fd78edadc77
    role: context
  - path: history/records/myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer/2026-12-30T192818Z-codex-scaleup-researcher-3296dd.yaml
    sha256: 7be04255143bd92ffca7754f8463db4713c532ae00bfd2fc18fee9c9ba142a2f
    role: context
  - path: history/records/myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer/2026-12-30T192823Z-codex-scaleup-researcher-9e709c.yaml
    sha256: d92f881397a4a1653ff8e14370d511607e5e41d7260fa0337b7158777c394838
    role: context
  - path: history/records/myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer/2026-12-30T192828Z-codex-scaleup-researcher-c075b1.yaml
    sha256: 102442bac5192c61fc4b794b7c1083fb66c85351c33f9fc7d0dd6f95f37745e5
    role: context
  - path: history/records/myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer/2026-12-30T192833Z-codex-scaleup-researcher-a77826.yaml
    sha256: 6b02d04c06164e7f0733e2647c20b4ac2ad4340fb07f066763fbf683ff7005f9
    role: context
  - path: history/records/olea-europaea-arbequina-donini2011-closure-context/2026-12-30T192837Z-codex-scaleup-researcher-3397ad.yaml
    sha256: 53e29397c5ea60a70995ac5637b98d47d65fd3b4b56f2f28c7da7ebcb5e5c3af
    role: context
  - path: history/records/picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context/2026-12-30T192841Z-codex-scaleup-researcher-14f7db.yaml
    sha256: b56c68f73f062fd3c42295ccf8dfba872a6409072d95a58f0620b4855d8b871e
    role: context
  - path: history/records/picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context/2026-12-30T192845Z-codex-scaleup-researcher-c830bb.yaml
    sha256: e562d2a766911d27b8804cff4baf4266996d4f6f6f5e54396d674a38bf2c4533
    role: context
  - path: history/records/picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context/2026-12-30T192849Z-codex-scaleup-researcher-eed141.yaml
    sha256: 50d02852cdab2c6172b0c38be68c7098fd44750037be739115771be393f6ef30
    role: context
  - path: history/records/rubber-tree-rrim600-dong2024-temporary-immersion-scale-context/2026-12-30T192853Z-codex-scaleup-researcher-e690f8.yaml
    sha256: 949b7257c88bccb340626c0d9a43a7f62474ec50d7218cbe88cc69ae6dbf1399
    role: context
  - path: history/records/streptomyces-albulus-pd-1-epsilon-polylysine-scale-context/2026-12-30T192857Z-codex-scaleup-researcher-62d7b2.yaml
    sha256: 126e9213b8f7781a977419b4997c1fb1320a49d9507694929f8733615502360f
    role: context
  - path: history/records/streptomyces-albulus-pd-2-epsilon-polylysine-scale-context/2026-12-30T192901Z-codex-scaleup-researcher-5382ed.yaml
    sha256: d99379a9a3b0169e47f726e707aee01ccb7d6541768d58a1f003c66425e5cdab
    role: context
  - path: history/records/tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context/2026-12-30T192905Z-codex-scaleup-researcher-1ab14c.yaml
    sha256: 7f48f0aa46dc13833df058022c1de4eac73b05e7f2ad0caba0903144d556a4af
    role: context
  - path: history/records/ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context/2026-12-30T192912Z-codex-scaleup-researcher-4ec02f.yaml
    sha256: 282da8e7d5cbb0817693caacb4ccbf15e2c8c46832793fd0b039f062b3019d5e
    role: context
  - path: history/records/vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer/2026-12-30T192918Z-codex-scaleup-researcher-b82dcc.yaml
    sha256: 23b8e1341623f0d115e51d208c3591418c765a373bdc983210021ff032de0b1e
    role: context
  - path: justfile
    sha256: 32dbaefb92028101a0f0cf33abc3be0d7fe6ea125ea055f056519045210c25d8
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
  snapshot_id: local-issues184185-29e4f1a36ee90b7350608b79f75833f14d59fdaa
scope:
  description: Complete review of the issue 185 paraphrase and the issue 184 spacing-only
    delta; classification of six unchanged outside records is reported as excluded
    context.
  selection: Exactly the 28 paths linked in issue 184 plus the single Cattleya path
    in issue 185; compare published 55cf094fe3937d96839756195874bf3a5611dc9d with
    the frozen local correction commit.
  coverage: full
  population_size: 29
  reviewed_target_ids:
  - ScaleupMech:anthurium-andreanum-tropical-lara2004-multiplication-scale-context
  - ScaleupMech:bacillus-subtilis-c9-biosurfactant-production-scale-context
  - ScaleupMech:bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer
  - ScaleupMech:calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context
  - ScaleupMech:coelogyne-pandurata-jamaluddin2026-culture-system-context
  - ScaleupMech:colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context
  - ScaleupMech:daucus-carota-atomic-red-anthocyanin-scale-transfer
  - ScaleupMech:dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context
  - ScaleupMech:dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context
  - ScaleupMech:eucalyptus-gn121-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu151-mcalister2003-multiplication-scale-context
  - ScaleupMech:haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context
  - ScaleupMech:hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context
  - ScaleupMech:lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context
  - ScaleupMech:myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer
  - ScaleupMech:myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer
  - ScaleupMech:myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer
  - ScaleupMech:myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer
  - ScaleupMech:olea-europaea-arbequina-donini2011-closure-context
  - ScaleupMech:picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context
  - ScaleupMech:picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context
  - ScaleupMech:picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context
  - ScaleupMech:rubber-tree-rrim600-dong2024-temporary-immersion-scale-context
  - ScaleupMech:streptomyces-albulus-pd-1-epsilon-polylysine-scale-context
  - ScaleupMech:streptomyces-albulus-pd-2-epsilon-polylysine-scale-context
  - ScaleupMech:tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context
  - ScaleupMech:ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context
  - ScaleupMech:vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer
  - ScaleupMech:cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context
  exclusions:
  - target: data/scale_transfers/cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context.yaml
    reason: 1 matches left unchanged. The source separates approximately from 23 in
      its pasteurization prose. The additional record match is inside an embedded
      literals array, expressly excluded by issue 184; it is not certified as a correct
      source-printed join.
  - target: data/scale_transfers/hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context.yaml
    reason: 39 matches left unchanged. The checked footers are printed pages 49 and
      70. Printed is the curator page-reference word in 39 placements per record;
      those missing boundaries are real prose errors outside the authorized edit list.
  - target: data/scale_transfers/hazelnut-fosa-elcicek2020-establishment-rooting-scale-context.yaml
    reason: 39 matches left unchanged. The checked footers are printed pages 49 and
      70. Printed is the curator page-reference word in 39 placements per record;
      those missing boundaries are real prose errors outside the authorized edit list.
  - target: data/scale_transfers/hazelnut-tombul-elcicek2020-establishment-rooting-scale-context.yaml
    reason: 39 matches left unchanged. The checked footers are printed pages 49 and
      70. Printed is the curator page-reference word in 39 placements per record;
      those missing boundaries are real prose errors outside the authorized edit list.
  - target: data/scale_transfers/lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context.yaml
    reason: 1 matches left unchanged. Primary methods separate the temperature name
      from its factor levels. The extra match is inside a JSON-encoded conditions
      summary, excluded as embedded metadata; it is not a source-printed label.
  - target: data/scale_transfers/porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context.yaml
    reason: 5 matches left unchanged. The source separates approximately from 20 in
      the stock-pond passage. Five descriptions omit that curator word boundary and
      remain unchanged outside the authorized edit list.
  - target: All other records and full measurement-level scientific support
    reason: No new scientific admission or broad corpus audit requested; all other
      native values are structurally preserved.
  - target: Issue 99 private-draft licence regeneration
    reason: Separate authorized private-draft task, outside this independent review
      of tasks 1 and 2.
targets:
- target_id: ScaleupMech:anthurium-andreanum-tropical-lara2004-multiplication-scale-context
  path: data/scale_transfers/anthurium-andreanum-tropical-lara2004-multiplication-scale-context.yaml
  label: Anthurium andreanum Tropical callus, jar preparation and complete Pectimorf/C-751
    BIT experiments
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/anthurium-andreanum-tropical-lara2004-multiplication-scale-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:bacillus-subtilis-c9-biosurfactant-production-scale-context
  path: data/scale_transfers/bacillus-subtilis-c9-biosurfactant-production-scale-context.yaml
  label: Bacillus subtilis C9 biosurfactant production and living co-culture scale
    context
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/bacillus-subtilis-c9-biosurfactant-production-scale-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer
  path: data/scale_transfers/bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer.yaml
  label: Bradyrhizobium japonicum SEMIA 5079 and SEMIA 5080 inoculum optimization
    and cultivation scale transfer
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context
  path: data/scale_transfers/calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context.yaml
  label: Calystegia soldanella JBRI-S20-026 — Lee2025 airlift culture context
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:coelogyne-pandurata-jamaluddin2026-culture-system-context
  path: data/scale_transfers/coelogyne-pandurata-jamaluddin2026-culture-system-context.yaml
  label: Coelogyne pandurata — Jamaluddin 2026 photoperiod/immersion culture context
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/coelogyne-pandurata-jamaluddin2026-culture-system-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context
  path: data/scale_transfers/colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context.yaml
  label: Colocasia esculenta ‘Fontanesii’ cultivation outcomes in agar jars and liquid
    rockers (Adelberg and Toler, 2004)
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:daucus-carota-atomic-red-anthocyanin-scale-transfer
  path: data/scale_transfers/daucus-carota-atomic-red-anthocyanin-scale-transfer.yaml
  label: Daucus carota Atomic red cell-culture anthocyanin transfer under salt stress
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/daucus-carota-atomic-red-anthocyanin-scale-transfer.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context
  path: data/scale_transfers/dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context.yaml
  label: Dioscorea alata cultivar Guihuai No. 6 temporary-immersion cultivation context
    (Yan et al., 2011)
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context
  path: data/scale_transfers/dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context.yaml
  label: Dioscorea fordii Prain et Burk cultivar Guihuai No. 2 temporary-immersion
    cultivation context (Yan et al., 2011)
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:eucalyptus-gn121-mcalister2003-multiplication-scale-context
  path: data/scale_transfers/eucalyptus-gn121-mcalister2003-multiplication-scale-context.yaml
  label: Eucalyptus GN121 continuous-liquid pilot and cultivation context (McAlister
    2003)
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/eucalyptus-gn121-mcalister2003-multiplication-scale-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:eucalyptus-gu151-mcalister2003-multiplication-scale-context
  path: data/scale_transfers/eucalyptus-gu151-mcalister2003-multiplication-scale-context.yaml
  label: Eucalyptus GU151 continuous-liquid pilot and cultivation context (McAlister
    2003)
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/eucalyptus-gu151-mcalister2003-multiplication-scale-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context
  path: data/scale_transfers/haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context.yaml
  label: Haematococcus pluvialis FACHB-712 bottle and microbubble photobioreactor
    biomass context
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context
  path: data/scale_transfers/hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context.yaml
  label: Hibiscus hamabo JBRI-S20-003 — Lee2025 airlift culture context
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context
  path: data/scale_transfers/lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context.yaml
  label: Lycoris chejuensis JBRI-S20-012 — Lee2025 airlift culture context
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer
  path: data/scale_transfers/myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer.yaml
  label: Myrtus communis Erdemli Beyazı cultivation outcomes in Plantform, solid culture
    and scion trials
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer
  path: data/scale_transfers/myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer.yaml
  label: Myrtus communis Erdemli Siyahı cultivation outcomes in Plantform, solid culture
    and scion trials
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer
  path: data/scale_transfers/myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer.yaml
  label: Myrtus communis Karaisalı Beyazı cultivation outcomes in Plantform, solid
    culture and scion trials
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer
  path: data/scale_transfers/myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer.yaml
  label: Myrtus communis Karaisalı Siyahı cultivation outcomes in Plantform, solid
    culture and scion trials
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:olea-europaea-arbequina-donini2011-closure-context
  path: data/scale_transfers/olea-europaea-arbequina-donini2011-closure-context.yaml
  label: 'Olea europaea Arbequina: Donini2011 closure and silver-nitrate cultivation
    context'
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/olea-europaea-arbequina-donini2011-closure-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context
  path: data/scale_transfers/picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context.yaml
  label: 'Norway spruce 09:73:06: dispersed and non-dispersed somatic embryo maturation
    context — joint2018 article/2015 dissertation evidence'
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context
  path: data/scale_transfers/picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context.yaml
  label: 'Norway spruce 09:77:03: dispersed and non-dispersed somatic embryo maturation
    context — joint2018 article/2015 dissertation evidence'
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context
  path: data/scale_transfers/picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context.yaml
  label: 'Norway spruce 11:12:04 PEM nutrient distribution: assay, growth calibration
    and model context (Mamun2015)'
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:rubber-tree-rrim600-dong2024-temporary-immersion-scale-context
  path: data/scale_transfers/rubber-tree-rrim600-dong2024-temporary-immersion-scale-context.yaml
  label: Rubber tree RRIM 600 temporary-immersion cultivation and subsequent plant
    establishment (Dong et al.,2024)
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/rubber-tree-rrim600-dong2024-temporary-immersion-scale-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:streptomyces-albulus-pd-1-epsilon-polylysine-scale-context
  path: data/scale_transfers/streptomyces-albulus-pd-1-epsilon-polylysine-scale-context.yaml
  label: Streptomyces albulus PD-1 ε-poly-L-lysine cultivation-scale context
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/streptomyces-albulus-pd-1-epsilon-polylysine-scale-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:streptomyces-albulus-pd-2-epsilon-polylysine-scale-context
  path: data/scale_transfers/streptomyces-albulus-pd-2-epsilon-polylysine-scale-context.yaml
  label: Streptomyces albulus PD-2 ε-poly-L-lysine cultivation-scale context
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/streptomyces-albulus-pd-2-epsilon-polylysine-scale-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context
  path: data/scale_transfers/tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context.yaml
  label: Tetragonia tetragonoides JBRI-S21-003 — Lee2025 airlift culture context
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context
  path: data/scale_transfers/ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context.yaml
  label: 'Ulva prolifera: Kumejima serial tank trials and complete reported outcomes'
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer
  path: data/scale_transfers/vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer.yaml
  label: Lingonberry P-120092 cultivation and biomass across flasks, wave, stirred
    tanks and single-use bags
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer.yaml
    role: Native curated record maintained through the history helper
- target_id: ScaleupMech:cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context
  path: data/scale_transfers/cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context.yaml
  label: Cattleya loddigesii — Galdiano2012 charcoal, light and acclimatization context
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context.yaml
    role: Native curated record maintained through the history helper
checks:
- check_id: independent-delta
  name: Independent exact-revision data/history audit
  status: passed
  required: true
  summary: 28 records contain only 793 added spaces and 28 appended EDITs; 90 distinct
    source contexts. Ten Cattleya paraphrases remain the reviewed version. Six outside
    files and the 596-record inventory are unchanged.
  target_ids:
  - ScaleupMech:anthurium-andreanum-tropical-lara2004-multiplication-scale-context
  - ScaleupMech:bacillus-subtilis-c9-biosurfactant-production-scale-context
  - ScaleupMech:bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer
  - ScaleupMech:calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context
  - ScaleupMech:coelogyne-pandurata-jamaluddin2026-culture-system-context
  - ScaleupMech:colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context
  - ScaleupMech:daucus-carota-atomic-red-anthocyanin-scale-transfer
  - ScaleupMech:dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context
  - ScaleupMech:dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context
  - ScaleupMech:eucalyptus-gn121-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu151-mcalister2003-multiplication-scale-context
  - ScaleupMech:haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context
  - ScaleupMech:hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context
  - ScaleupMech:lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context
  - ScaleupMech:myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer
  - ScaleupMech:myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer
  - ScaleupMech:myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer
  - ScaleupMech:myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer
  - ScaleupMech:olea-europaea-arbequina-donini2011-closure-context
  - ScaleupMech:picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context
  - ScaleupMech:picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context
  - ScaleupMech:picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context
  - ScaleupMech:rubber-tree-rrim600-dong2024-temporary-immersion-scale-context
  - ScaleupMech:streptomyces-albulus-pd-1-epsilon-polylysine-scale-context
  - ScaleupMech:streptomyces-albulus-pd-2-epsilon-polylysine-scale-context
  - ScaleupMech:tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context
  - ScaleupMech:ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context
  - ScaleupMech:vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer
  - ScaleupMech:cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context
  command: .venv/bin/python .temp/oa-20261213/three-findings-local-20261230/independent-review/audit_commits.py
    29e4f1a36ee90b7350608b79f75833f14d59fdaa
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - audit
  - caption-audit
- check_id: source-contexts
  name: Independent cached-primary-source context reading
  status: passed
  required: true
  summary: Read 21 cached spacing/classification source groups and the Cattleya caption/table
    pages. No source-printed join exception among the 28 edited records; no downloads.
  target_ids:
  - ScaleupMech:anthurium-andreanum-tropical-lara2004-multiplication-scale-context
  - ScaleupMech:bacillus-subtilis-c9-biosurfactant-production-scale-context
  - ScaleupMech:bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer
  - ScaleupMech:calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context
  - ScaleupMech:coelogyne-pandurata-jamaluddin2026-culture-system-context
  - ScaleupMech:colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context
  - ScaleupMech:daucus-carota-atomic-red-anthocyanin-scale-transfer
  - ScaleupMech:dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context
  - ScaleupMech:dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context
  - ScaleupMech:eucalyptus-gn121-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu151-mcalister2003-multiplication-scale-context
  - ScaleupMech:haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context
  - ScaleupMech:hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context
  - ScaleupMech:lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context
  - ScaleupMech:myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer
  - ScaleupMech:myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer
  - ScaleupMech:myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer
  - ScaleupMech:myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer
  - ScaleupMech:olea-europaea-arbequina-donini2011-closure-context
  - ScaleupMech:picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context
  - ScaleupMech:picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context
  - ScaleupMech:picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context
  - ScaleupMech:rubber-tree-rrim600-dong2024-temporary-immersion-scale-context
  - ScaleupMech:streptomyces-albulus-pd-1-epsilon-polylysine-scale-context
  - ScaleupMech:streptomyces-albulus-pd-2-epsilon-polylysine-scale-context
  - ScaleupMech:tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context
  - ScaleupMech:ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context
  - ScaleupMech:vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer
  - ScaleupMech:cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context
  command: .venv/bin/python .temp/oa-20261213/three-findings-local-20261230/independent-review/read_sources.py;
    pdftotext -f 3 -l 5 -layout .temp/oa-20261213/galdiano2012-fungal-source-v1/acquired-primary.pdf
    -
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - source-lara
  - source-bacillus
  - source-bradyrhizobium
  - source-lee2025
  - source-coelogyne
  - source-colocasia
  - source-daucus
  - source-dioscorea
  - source-eucalyptus
  - source-haematococcus
  - source-myrtus
  - source-olea
  - source-picea
  - source-rubber
  - source-streptomyces
  - source-ulva
  - source-vaccinium
  - source-cyberlindnera
  - source-hazelnut
  - source-lachancea
  - source-porphyridium
  - source-cattleya
  scope_note: Editorial source-context check only; does not repeat the complete scientific
    review of every underlying measurement.
- check_id: native-full
  name: Required native lint, schema, data/history and tests
  status: passed
  required: true
  summary: 'Author ran serially on the final corrected data. Independently inspected
    result: 596 records validated; 337 tests passed, 3 skipped, 7 subtests passed.'
  target_ids:
  - ScaleupMech:anthurium-andreanum-tropical-lara2004-multiplication-scale-context
  - ScaleupMech:bacillus-subtilis-c9-biosurfactant-production-scale-context
  - ScaleupMech:bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer
  - ScaleupMech:calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context
  - ScaleupMech:coelogyne-pandurata-jamaluddin2026-culture-system-context
  - ScaleupMech:colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context
  - ScaleupMech:daucus-carota-atomic-red-anthocyanin-scale-transfer
  - ScaleupMech:dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context
  - ScaleupMech:dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context
  - ScaleupMech:eucalyptus-gn121-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu151-mcalister2003-multiplication-scale-context
  - ScaleupMech:haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context
  - ScaleupMech:hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context
  - ScaleupMech:lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context
  - ScaleupMech:myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer
  - ScaleupMech:myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer
  - ScaleupMech:myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer
  - ScaleupMech:myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer
  - ScaleupMech:olea-europaea-arbequina-donini2011-closure-context
  - ScaleupMech:picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context
  - ScaleupMech:picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context
  - ScaleupMech:picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context
  - ScaleupMech:rubber-tree-rrim600-dong2024-temporary-immersion-scale-context
  - ScaleupMech:streptomyces-albulus-pd-1-epsilon-polylysine-scale-context
  - ScaleupMech:streptomyces-albulus-pd-2-epsilon-polylysine-scale-context
  - ScaleupMech:tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context
  - ScaleupMech:ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context
  - ScaleupMech:vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer
  - ScaleupMech:cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context
  command: just check
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - native-check
  scope_note: Root executed; reviewer inspected the exact captured receipt to respect
    the one-check-at-a-time limit.
- check_id: vendored
  name: Required immutable governed-artifact comparison
  status: passed
  required: true
  summary: All 22 governed artifacts match the pinned claw revision.
  target_ids:
  - ScaleupMech:anthurium-andreanum-tropical-lara2004-multiplication-scale-context
  - ScaleupMech:bacillus-subtilis-c9-biosurfactant-production-scale-context
  - ScaleupMech:bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer
  - ScaleupMech:calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context
  - ScaleupMech:coelogyne-pandurata-jamaluddin2026-culture-system-context
  - ScaleupMech:colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context
  - ScaleupMech:daucus-carota-atomic-red-anthocyanin-scale-transfer
  - ScaleupMech:dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context
  - ScaleupMech:dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context
  - ScaleupMech:eucalyptus-gn121-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu151-mcalister2003-multiplication-scale-context
  - ScaleupMech:haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context
  - ScaleupMech:hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context
  - ScaleupMech:lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context
  - ScaleupMech:myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer
  - ScaleupMech:myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer
  - ScaleupMech:myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer
  - ScaleupMech:myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer
  - ScaleupMech:olea-europaea-arbequina-donini2011-closure-context
  - ScaleupMech:picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context
  - ScaleupMech:picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context
  - ScaleupMech:picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context
  - ScaleupMech:rubber-tree-rrim600-dong2024-temporary-immersion-scale-context
  - ScaleupMech:streptomyces-albulus-pd-1-epsilon-polylysine-scale-context
  - ScaleupMech:streptomyces-albulus-pd-2-epsilon-polylysine-scale-context
  - ScaleupMech:tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context
  - ScaleupMech:ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context
  - ScaleupMech:vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer
  - ScaleupMech:cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - vendored-check
  scope_note: Root executed serially; reviewer inspected the exact captured receipt.
evidence:
- evidence_id: source-lara
  kind: primary_source
  reference: https://bdigital.zamorano.edu/items/8d0b3163-8bf7-470a-920c-34cf8230046b
  locator: Existing cached original, PDF pages 1,8
  accessed_at: '2026-12-30T19:28:23.562894Z'
  support: supports
  summary: 'The date references are curator prose: source issue year 2004 and received
    date 2005 remain distinct. Printed is not part of a source-quoted label.'
  snapshot_sha256: 583fdc0d9d3488f28979e7ae91e8cb539ad794f846c15e35367db0148f9f06cf
- evidence_id: source-bacillus
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-018-23535-8
  locator: Existing cached original, PDF pages 2
  accessed_at: '2026-12-30T19:28:23.586290Z'
  support: supports
  summary: The primary source separates roughly from its percentage estimate; inserting
    the curator boundary preserves that reported estimate.
  snapshot_sha256: 300d71525b14d53f5b722bf48aeee4f1b448c8dfe3dbe48f817e7cfc824c48b6
- evidence_id: source-bradyrhizobium
  kind: primary_source
  reference: https://doi.org/10.1590/1678-4324-2026250298
  locator: Existing cached original, PDF pages 2,7
  accessed_at: '2026-12-30T19:28:23.616863Z'
  support: supports
  summary: Abstract and results separate the approximate qualifier from generation-time,
    growth-interval, absorbance and percent-change values. Qualifiers and numerical
    strings are retained.
  snapshot_sha256: a7ba82114b423f7be63f65a315eca51c7a8be701e220a012f3729b6e9023bf19
- evidence_id: source-lee2025
  kind: primary_source
  reference: https://doi.org/10.7732/kjpr.2025.38.6.759
  locator: Existing cached original, PDF pages 5,6,7
  accessed_at: '2026-12-30T19:28:23.664903Z'
  support: supports
  summary: The source describes a fourth cycle and has ordinal table rows. The joined
    cycle4 token is a curator population descriptor; species codes and source values
    remain exact.
  snapshot_sha256: 8526dddc880b5da1d9d39135db801ebaf82764bad12cea6fb1f1213ba2f74b2c
- evidence_id: source-coelogyne
  kind: primary_source
  reference: https://doi.org/10.1007/s44447-026-00181-5
  locator: Existing cached original, PDF pages 5
  accessed_at: '2026-12-30T19:28:23.695113Z'
  support: supports
  summary: The source separates the qualifier from the percentage and distinguishes
    reductions by a percentage from levels reduced to a percentage. The edit preserves
    that wording distinction.
  snapshot_sha256: 9835f7360d45a40c5f349d1ff495a7070b9661519f251754460cb0c00f4a6390
- evidence_id: source-colocasia
  kind: primary_source
  reference: https://doi.org/10.21273/HORTSCI.39.5.1088
  locator: Existing cached original, PDF pages 4
  accessed_at: '2026-12-30T19:28:23.711367Z'
  support: supports
  summary: Table cells and adjacent prose retain their different numerical forms.
    Printed is curator framing, so adding its boundary does not alter either reported
    representation.
  snapshot_sha256: 81569ec8913b60cf3d7402e61680b21d4c6636fdd8a836f97b83c96d61bf40ab
- evidence_id: source-daucus
  kind: primary_source
  reference: https://doi.org/10.1021/acsomega.1c02941
  locator: Existing cached original, PDF pages 8
  accessed_at: '2026-12-30T19:28:23.730619Z'
  support: supports
  summary: The article footer identifies printed page 24509. The edit separates curator
    printed from that page numeral while retaining the stated PAL discrepancy.
  snapshot_sha256: 8856181012d7e81f459f610eab0b0bfdf111f069d4ed6d3837a56fb62191c4f4
- evidence_id: source-dioscorea
  kind: primary_source
  reference: https://doi.org/10.5897/AJB11.2684
  locator: Existing cached original, PDF pages 2
  accessed_at: '2026-12-30T19:28:23.746612Z'
  support: supports
  summary: Temperature is a curator sentence prefix. The primary methods separately
    state incubation temperature; adding its word boundary does not change the reported
    condition.
  snapshot_sha256: 581cc5751152ed7f362ba3735da653c437f238c184ee9b7c4ea83cea50893728
- evidence_id: source-eucalyptus
  kind: primary_source
  reference: https://researchspace.ukzn.ac.za/bitstreams/31b36b23-ac9a-4e77-822c-5365b80abc69/download
  locator: Existing cached original, PDF pages 7,8,69,84
  accessed_at: '2026-12-30T19:28:23.810039Z'
  support: supports
  summary: The source chapter headings separate Chapter from 2 and 3. These are curator
    cross-references; clone labels and exclusions are unchanged.
  snapshot_sha256: 86c96d9f9bd4f88e8393aef283ef80108d73e4392c8aeb0945cdcb52168a372f
- evidence_id: source-haematococcus
  kind: primary_source
  reference: https://doi.org/10.1016/j.isci.2021.103461
  locator: Existing cached original, PDF pages 10
  accessed_at: '2026-12-30T19:28:23.830533Z'
  support: supports
  summary: The results retain proximity to a growth-rate value and an approximate
    biomass comparison. Only the qualifier boundary changes; modeled and observed
    claims remain distinct.
  snapshot_sha256: fb8761e27676ab519e381faa6209924afba104ac15b362022c5b3465f2172ffc
- evidence_id: source-myrtus
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.16061
  locator: Existing cached original, PDF pages 8
  accessed_at: '2026-12-30T19:28:23.847124Z'
  support: supports
  summary: Printed is a curator prefix outside the source concentration phrase. The
    unusual mg/IBA wording is preserved, with no silent unit correction.
  snapshot_sha256: 86d48f48d03d50c1a5ad9c99e7019e22789954c0196b56ba90f8dd57b47faafa
- evidence_id: source-olea
  kind: primary_source
  reference: https://doi.org/10.1590/S0103-84782011000900007
  locator: Existing cached original, PDF pages 2
  accessed_at: '2026-12-30T19:28:23.861964Z'
  support: supports
  summary: The source separates the approximate descriptor from explant length and
    prints an unusual photon-flux unit. The English curator prefixes are separated
    without repairing the unit.
  snapshot_sha256: cbd64c3942a7a279ba101cdbc762ecf8ef95ea2015c15fe7b98824b06ae03717
- evidence_id: source-picea
  kind: primary_source
  reference: https://repository.gatech.edu/handle/1853/54886
  locator: Existing cached original, PDF pages 6,7,71,103,111
  accessed_at: '2026-12-30T19:28:23.935724Z'
  support: supports
  summary: Chapter headings 3, 4 and 5 are visibly separate tokens in the thesis.
    Curator chapter references receive spaces; line identities and experiment exclusions
    remain exact.
  snapshot_sha256: 442ceda384390955b921104cc7c3ff0f0dca6f8d118f3baea7e6bc53fca99eb6
- evidence_id: source-rubber
  kind: primary_source
  reference: https://doi.org/10.15886/j.cnki.rdswxb.20240068
  locator: Existing cached original, PDF pages 3,4
  accessed_at: '2026-12-30T19:28:23.984112Z'
  support: supports
  summary: The source page headers identify 739 and 740 and the prose gives an approximate
    plant height. Printed and approximately are curator prefixes; source numerals,
    table rows and units are unchanged.
  snapshot_sha256: 36fcd79350a64d472d8c9cb846b34a826d11a1ef83134b3e28a0ac07680c729c
- evidence_id: source-streptomyces
  kind: primary_source
  reference: https://doi.org/10.4014/jmb.1506.06084
  locator: Existing cached original, PDF pages 3
  accessed_at: '2026-12-30T19:28:24.001825Z'
  support: supports
  summary: The source separates approximately from its glucose concentration. Curator
    condition descriptions gain that word boundary without any feed or concentration
    change.
  snapshot_sha256: 865af47c6fcc10ce9df91d2bcd0166d10c79f9399c219737cd5c449da2b5dc9a
- evidence_id: source-ulva
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2026.2036122
  locator: Existing cached original, PDF pages 2,7
  accessed_at: '2026-12-30T19:28:24.036426Z'
  support: supports
  summary: The source uses approximate symbols for preparation length and illuminance.
    The curator spells the qualifier out; inserting its word boundary leaves source
    values and scope intact.
  snapshot_sha256: 919d4705241b80bafc6c47fb824dd604358611bbe7c72f6ca42ed3e84066c486
- evidence_id: source-vaccinium
  kind: primary_source
  reference: https://trepo.tuni.fi/handle/123456789/26550
  locator: Existing cached original, PDF pages 34,35,57,58
  accessed_at: '2026-12-30T19:28:24.128149Z'
  support: supports
  summary: Methods and results separate approximate expressions from dimensions, volume,
    cultivation times and oxygen thresholds. Existing units, hypotheses and light
    dependence remain unchanged.
  snapshot_sha256: 0e12bbec294c259468951679a720ceffdd84241b6f2d400f541c5aa3b6600295
- evidence_id: source-cyberlindnera
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation5040103
  locator: Existing cached original, PDF pages 6,18,19
  accessed_at: '2026-12-30T19:28:24.183073Z'
  support: supports
  summary: The source separates approximately from 23 in its pasteurization prose.
    The additional record match is inside an embedded literals array, expressly excluded
    by issue 184; it is not certified as a correct source-printed join.
  snapshot_sha256: c07f14196cc0a568f888931457cc699d3c697b00be0a04e69c9ab6492e5949b8
- evidence_id: source-hazelnut
  kind: primary_source
  reference: https://libratez.cu.edu.tr/tezler/12972.pdf
  locator: Existing cached original, PDF pages 67,88
  accessed_at: '2026-12-30T19:28:24.218796Z'
  support: supports
  summary: The checked footers are printed pages 49 and 70. Printed is the curator
    page-reference word in 39 placements per record; those missing boundaries are
    real prose errors outside the authorized edit list.
  snapshot_sha256: 104283001abd8dc6ba9048bd606acfaf22504b059111388643e0bc837cfb02d6
- evidence_id: source-lachancea
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2020.00764
  locator: Existing cached original, PDF pages 5
  accessed_at: '2026-12-30T19:28:24.238444Z'
  support: supports
  summary: Primary methods separate the temperature name from its factor levels. The
    extra match is inside a JSON-encoded conditions summary, excluded as embedded
    metadata; it is not a source-printed label.
  snapshot_sha256: 85f2e638862ab800160fd13aa40d03a4eec64fcd1792d2ba0fb75d84a64fb796
- evidence_id: source-porphyridium
  kind: primary_source
  reference: https://escholarship.org/uc/item/1pj2t5kk
  locator: Existing cached original, PDF pages 27
  accessed_at: '2026-12-30T19:28:24.257844Z'
  support: supports
  summary: The source separates approximately from 20 in the stock-pond passage. Five
    descriptions omit that curator word boundary and remain unchanged outside the
    authorized edit list.
  snapshot_sha256: 499ed4efad04e1bad9df32ce43902eccdca383abc34acf0376837ef6efb2d222
- evidence_id: source-cattleya
  kind: primary_source
  reference: https://doi.org/10.1590/S0103-84782012005000019
  locator: Printed 803–805 / PDF 3–5; table footnotes and Figure 1 caption
  accessed_at: '2026-12-30T19:27:35.678696Z'
  support: supports
  summary: Direct cached-source reading confirms uppercase light grouping and lowercase
    charcoal grouping. The caption says different-letter bars do not differ at Tukey
    5%, unlike the table-footnote direction. The English paraphrase retains this inconsistency
    without inferring heights.
  snapshot_sha256: ec44ddbef07df80f7320d1872a3248e619308d107c09fb7202a8394fa41e757e
- evidence_id: audit
  kind: validation
  reference: .temp/oa-20261213/three-findings-local-20261230/independent-review/commit-audit.json
  locator: Independent comparison of all selected record values and history against
    55cf094fe3937d96839756195874bf3a5611dc9d
  accessed_at: '2026-12-30T19:35:31Z'
  support: supports
  summary: The exact audit of 28 records, 793 spaces and 90 positions passes. Existing
    history is unchanged; 28 EDITs appended. Cattleya is unchanged since its separately
    reviewed commit. All six outside records are byte-identical and corpus remains
    596 records.
  snapshot_sha256: 316d54b81fccdd5c0869e5a7a43ce56d2ac922c6bb3eefee66c97a67c080e55e
- evidence_id: caption-audit
  kind: record_content
  reference: https://github.com/CultureBotAI/ScaleupMech/commit/788d14959071c1d365c5c13b59bac9d0516dea4a
  locator: Ten issue 185 claim paths and one appended EDIT
  accessed_at: '2026-12-30T19:35:31Z'
  support: supports
  summary: Independent recursive comparison found only the ten identical paraphrases
    plus one new EDIT. All other quantities, labels, citations, licence notices and
    previous history values are exact.
  snapshot_sha256: 462b1c5f0d99fb093b4316a25c78ba438ed8db4d48700411f1541bd1b47cd1fb
- evidence_id: issue184
  kind: record_content
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/184
  locator: Acceptance list and explicit metadata/literal exclusions, frozen at 2026-12-30T19:13:56Z
  accessed_at: '2026-12-30T19:13:56Z'
  support: context_only
  summary: 793 placements in 28 named records, 90 complete-text/offset positions;
    curator prose only. No issue mutation or terminal disposition is made.
- evidence_id: issue185
  kind: record_content
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/185
  locator: Ten caption claim paths and acceptance criteria, frozen at 2026-12-30T19:13:55Z
  accessed_at: '2026-12-30T19:13:55Z'
  support: context_only
  summary: Own wording must retain letter factors, the reported Tukey direction, table
    conflict, provenance and existing history. This observation does not close the
    issue.
- evidence_id: native-check
  kind: validation
  reference: .temp/oa-20261213/three-findings-local-20261230/final-checks/check.json
  locator: Root-executed serial just check, independently inspected command receipt
  accessed_at: '2026-12-30T19:35:31Z'
  support: supports
  summary: 'All checks passed!

    Validated 596 scale-transfer records

    ........................................................................ [ 21%]

    ........................................................................ [ 42%]

    ........................................................................ [ 63%]

    ................................................................. [ 82%]

    ........................................................sss              [100%]

    337 passed, 3 skipped, 7 subtests passed in 110.87s (0:01:50)'
  snapshot_sha256: 15dd8fb6a5f436f372a2ab07dcbe0f869f20be5f25fe28a3f9da96824e73b2fd
- evidence_id: vendored-check
  kind: validation
  reference: .temp/oa-20261213/three-findings-local-20261230/final-checks/check-vendored.json
  locator: Root-executed serial just check-vendored, independently inspected receipt
  accessed_at: '2026-12-30T19:35:31Z'
  support: supports
  summary: 'OK: 22 governed artifacts match the pinned claw revision'
  snapshot_sha256: 68717c7d73fec9db745b55d6f71b36de47e7f3ed54e76c0d7ba767c74951fb0b
assessments:
- assessment_id: spacing-1
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: '3 spaces added at the approved curator boundaries, with one EDIT. The
    date references are curator prose: source issue year 2004 and received date 2005
    remain distinct. Printed is not part of a source-quoted label.'
  target_ids:
  - ScaleupMech:anthurium-andreanum-tropical-lara2004-multiplication-scale-context
  evidence_ids:
  - source-lara
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 3
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-2
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 1 spaces added at the approved curator boundaries, with one EDIT. The primary
    source separates roughly from its percentage estimate; inserting the curator boundary
    preserves that reported estimate.
  target_ids:
  - ScaleupMech:bacillus-subtilis-c9-biosurfactant-production-scale-context
  evidence_ids:
  - source-bacillus
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 1
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-3
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 4 spaces added at the approved curator boundaries, with one EDIT. Abstract
    and results separate the approximate qualifier from generation-time, growth-interval,
    absorbance and percent-change values. Qualifiers and numerical strings are retained.
  target_ids:
  - ScaleupMech:bradyrhizobium-japonicum-semia5079-semia5080-candeo2026-scale-transfer
  evidence_ids:
  - source-bradyrhizobium
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 4
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-4
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 6 spaces added at the approved curator boundaries, with one EDIT. The source
    describes a fourth cycle and has ordinal table rows. The joined cycle4 token is
    a curator population descriptor; species codes and source values remain exact.
  target_ids:
  - ScaleupMech:calystegia-soldanella-jbri-s20-026-lee2025-airlift-culture-context
  evidence_ids:
  - source-lee2025
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 6
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-5
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 4 spaces added at the approved curator boundaries, with one EDIT. The source
    separates the qualifier from the percentage and distinguishes reductions by a
    percentage from levels reduced to a percentage. The edit preserves that wording
    distinction.
  target_ids:
  - ScaleupMech:coelogyne-pandurata-jamaluddin2026-culture-system-context
  evidence_ids:
  - source-coelogyne
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 4
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-6
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 2 spaces added at the approved curator boundaries, with one EDIT. Table
    cells and adjacent prose retain their different numerical forms. Printed is curator
    framing, so adding its boundary does not alter either reported representation.
  target_ids:
  - ScaleupMech:colocasia-esculenta-fontanesii-adelberg2004-multiplication-scale-context
  evidence_ids:
  - source-colocasia
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 2
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-7
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 454 spaces added at the approved curator boundaries, with one EDIT. The
    article footer identifies printed page 24509. The edit separates curator printed
    from that page numeral while retaining the stated PAL discrepancy.
  target_ids:
  - ScaleupMech:daucus-carota-atomic-red-anthocyanin-scale-transfer
  evidence_ids:
  - source-daucus
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 454
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-8
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 3 spaces added at the approved curator boundaries, with one EDIT. Temperature
    is a curator sentence prefix. The primary methods separately state incubation
    temperature; adding its word boundary does not change the reported condition.
  target_ids:
  - ScaleupMech:dioscorea-alata-guihuai6-yan2011-temporary-immersion-scale-context
  evidence_ids:
  - source-dioscorea
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 3
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-9
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 3 spaces added at the approved curator boundaries, with one EDIT. Temperature
    is a curator sentence prefix. The primary methods separately state incubation
    temperature; adding its word boundary does not change the reported condition.
  target_ids:
  - ScaleupMech:dioscorea-fordii-guihuai2-yan2011-temporary-immersion-scale-context
  evidence_ids:
  - source-dioscorea
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 3
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-10
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 25 spaces added at the approved curator boundaries, with one EDIT. The
    source chapter headings separate Chapter from 2 and 3. These are curator cross-references;
    clone labels and exclusions are unchanged.
  target_ids:
  - ScaleupMech:eucalyptus-gn121-mcalister2003-multiplication-scale-context
  evidence_ids:
  - source-eucalyptus
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 25
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-11
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 2 spaces added at the approved curator boundaries, with one EDIT. The source
    chapter headings separate Chapter from 2 and 3. These are curator cross-references;
    clone labels and exclusions are unchanged.
  target_ids:
  - ScaleupMech:eucalyptus-gu151-mcalister2003-multiplication-scale-context
  evidence_ids:
  - source-eucalyptus
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 2
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-12
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 2 spaces added at the approved curator boundaries, with one EDIT. The results
    retain proximity to a growth-rate value and an approximate biomass comparison.
    Only the qualifier boundary changes; modeled and observed claims remain distinct.
  target_ids:
  - ScaleupMech:haematococcus-pluvialis-fachb712-microbubble-biomass-scale-context
  evidence_ids:
  - source-haematococcus
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 2
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-13
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 4 spaces added at the approved curator boundaries, with one EDIT. The source
    describes a fourth cycle and has ordinal table rows. The joined cycle4 token is
    a curator population descriptor; species codes and source values remain exact.
  target_ids:
  - ScaleupMech:hibiscus-hamabo-jbri-s20-003-lee2025-airlift-culture-context
  evidence_ids:
  - source-lee2025
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 4
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-14
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 2 spaces added at the approved curator boundaries, with one EDIT. The source
    describes a fourth cycle and has ordinal table rows. The joined cycle4 token is
    a curator population descriptor; species codes and source values remain exact.
  target_ids:
  - ScaleupMech:lycoris-chejuensis-jbri-s20-012-lee2025-airlift-culture-context
  evidence_ids:
  - source-lee2025
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 2
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-15
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 1 spaces added at the approved curator boundaries, with one EDIT. Printed
    is a curator prefix outside the source concentration phrase. The unusual mg/IBA
    wording is preserved, with no silent unit correction.
  target_ids:
  - ScaleupMech:myrtus-communis-erdemli-beyazi-simsek2023-height-scale-transfer
  evidence_ids:
  - source-myrtus
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 1
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-16
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 1 spaces added at the approved curator boundaries, with one EDIT. Printed
    is a curator prefix outside the source concentration phrase. The unusual mg/IBA
    wording is preserved, with no silent unit correction.
  target_ids:
  - ScaleupMech:myrtus-communis-erdemli-siyahi-simsek2023-height-scale-transfer
  evidence_ids:
  - source-myrtus
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 1
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-17
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 1 spaces added at the approved curator boundaries, with one EDIT. Printed
    is a curator prefix outside the source concentration phrase. The unusual mg/IBA
    wording is preserved, with no silent unit correction.
  target_ids:
  - ScaleupMech:myrtus-communis-karaisali-beyazi-simsek2023-height-scale-transfer
  evidence_ids:
  - source-myrtus
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 1
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-18
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 1 spaces added at the approved curator boundaries, with one EDIT. Printed
    is a curator prefix outside the source concentration phrase. The unusual mg/IBA
    wording is preserved, with no silent unit correction.
  target_ids:
  - ScaleupMech:myrtus-communis-karaisali-siyahi-simsek2023-height-scale-transfer
  evidence_ids:
  - source-myrtus
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 1
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-19
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 34 spaces added at the approved curator boundaries, with one EDIT. The
    source separates the approximate descriptor from explant length and prints an
    unusual photon-flux unit. The English curator prefixes are separated without repairing
    the unit.
  target_ids:
  - ScaleupMech:olea-europaea-arbequina-donini2011-closure-context
  evidence_ids:
  - source-olea
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 34
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-20
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 10 spaces added at the approved curator boundaries, with one EDIT. Chapter
    headings 3, 4 and 5 are visibly separate tokens in the thesis. Curator chapter
    references receive spaces; line identities and experiment exclusions remain exact.
  target_ids:
  - ScaleupMech:picea-abies-09-73-06-mamun2018-somatic-embryo-scale-context
  evidence_ids:
  - source-picea
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 10
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-21
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 10 spaces added at the approved curator boundaries, with one EDIT. Chapter
    headings 3, 4 and 5 are visibly separate tokens in the thesis. Curator chapter
    references receive spaces; line identities and experiment exclusions remain exact.
  target_ids:
  - ScaleupMech:picea-abies-09-77-03-mamun2018-somatic-embryo-scale-context
  evidence_ids:
  - source-picea
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 10
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-22
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 34 spaces added at the approved curator boundaries, with one EDIT. Chapter
    headings 3, 4 and 5 are visibly separate tokens in the thesis. Curator chapter
    references receive spaces; line identities and experiment exclusions remain exact.
  target_ids:
  - ScaleupMech:picea-abies-11-12-04-mamun2015-nutrient-distribution-scale-context
  evidence_ids:
  - source-picea
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 34
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-23
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 73 spaces added at the approved curator boundaries, with one EDIT. The
    source page headers identify 739 and 740 and the prose gives an approximate plant
    height. Printed and approximately are curator prefixes; source numerals, table
    rows and units are unchanged.
  target_ids:
  - ScaleupMech:rubber-tree-rrim600-dong2024-temporary-immersion-scale-context
  evidence_ids:
  - source-rubber
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 73
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-24
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 4 spaces added at the approved curator boundaries, with one EDIT. The source
    separates approximately from its glucose concentration. Curator condition descriptions
    gain that word boundary without any feed or concentration change.
  target_ids:
  - ScaleupMech:streptomyces-albulus-pd-1-epsilon-polylysine-scale-context
  evidence_ids:
  - source-streptomyces
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 4
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-25
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 8 spaces added at the approved curator boundaries, with one EDIT. The source
    separates approximately from its glucose concentration. Curator condition descriptions
    gain that word boundary without any feed or concentration change.
  target_ids:
  - ScaleupMech:streptomyces-albulus-pd-2-epsilon-polylysine-scale-context
  evidence_ids:
  - source-streptomyces
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 8
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-26
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 4 spaces added at the approved curator boundaries, with one EDIT. The source
    describes a fourth cycle and has ordinal table rows. The joined cycle4 token is
    a curator population descriptor; species codes and source values remain exact.
  target_ids:
  - ScaleupMech:tetragonia-tetragonoides-jbri-s21-003-lee2025-airlift-culture-context
  evidence_ids:
  - source-lee2025
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 4
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-27
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 20 spaces added at the approved curator boundaries, with one EDIT. The
    source uses approximate symbols for preparation length and illuminance. The curator
    spells the qualifier out; inserting its word boundary leaves source values and
    scope intact.
  target_ids:
  - ScaleupMech:ulva-prolifera-unreported-strains-kakuma2026-tank-series-scale-context
  evidence_ids:
  - source-ulva
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 20
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: spacing-28
  area: representation
  topic: Issue 184 word-to-numeral spacing correction
  outcome: supported
  summary: 77 spaces added at the approved curator boundaries, with one EDIT. Methods
    and results separate approximate expressions from dimensions, volume, cultivation
    times and oxygen thresholds. Existing units, hypotheses and light dependence remain
    unchanged.
  target_ids:
  - ScaleupMech:vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer
  evidence_ids:
  - source-vaccinium
  - audit
  - issue184
  metrics:
  - name: Spaces inserted
    value: 77
    unit: characters
    definition: Literal ASCII spaces added at the issue 184 regex boundaries in this
      record; no other prose changes.
- assessment_id: caption-paraphrase
  area: representation
  topic: Issue 185 ten-claim paraphrase and statistical-direction preservation
  outcome: supported
  summary: All ten replacements use new English wording. Uppercase/lowercase grouping,
    the caption’s stated Tukey 5% interpretation and table conflict remain explicit.
    All other content and existing history are unchanged; one EDIT records the correction.
  target_ids:
  - ScaleupMech:cattleya-loddigesii-galdiano2012-charcoal-light-acclimatization-context
  evidence_ids:
  - source-cattleya
  - caption-audit
  - issue185
findings: []
actions: []
limitations:
- This editorial/source-context review does not re-establish every scientific claim
  or promote any native record status. Its pass is limited to the specified corrections
  and unchanged-content controls.
- 'The six outside files retain 124 matches: 122 genuine curator-prose errors (three
  hazelnut records with 39 each and Porphyridium with 5), plus two embedded metadata
  placements excluded by issue 184 (Cyberlindnera 1, Lachancea 1). The latter are
  not verified correct source-printed joins. No outside file was edited.'
- Three tests were skipped by the existing suite; passing executed tests and source
  reading are distinct evidence.
- No source acquisition, GitHub mutation, issue closure, push, merge, new record admission
  or PR status change was performed by this reviewer. The observation does not retire
  existing issue/review history.
notes:
- Initial auxiliary audit counted the directory .gitkeep as a record and stopped at
  597 files. Filtering the counter to native .yaml records produced 596 at both revisions;
  the repeated full bounded audit passed. No repository data changed for this setup
  correction.
- The user’s explicit local-only instruction overrides the normal same-day-publication
  guidance for this task.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/184
- https://github.com/CultureBotAI/ScaleupMech/issues/185
tags:
- editorial
- independent
- local-only
- issue184
- issue185
```
