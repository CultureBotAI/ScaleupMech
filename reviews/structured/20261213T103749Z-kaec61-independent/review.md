# Independent scientific review of Rhodotorula glutinis KAEC-61 lipid scale context

- Review: 20261213T103749Z-kaec61-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T10:36:15.050277Z
- Finished UTC: 2026-12-13T10:37:49.251169Z
- Reviewer: Codex independent review agent (/root/review_yanglinensis) (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

No confirmed curation defect. The four volume and four observed outcome quantities are source-supported. SCALE_CONTEXT preserves the baseline glucose flask at 72 h and optimized xylose batch at 96 h, with different settings and explicit source conflicts. Validation is not misassigned to a flask; uncertainty, replication and graphical-control contradictions remain unresolved. Actual canonical CREATE and fresh twenty-record native validation pass; completed root full/vendored logs were inspected.

## Scope And Provenance

Complete current KAEC-61 record: two actual cultures, four volume quantities, four outcomes, two CONTEXT_ONLY comparisons, all repeated evidence/limitations/gaps and sole CREATE history. Selected primary Methods/Results, actual Figures 2/5, complete Tables 6/7, exclusions and rights were assessed.

Selection: Exact new target at held Git base 14a3e1153372d9a05621ec2906f03c207fc4db06; scientific content matches frozen draft e4825d9c2b09fbf436612fd836db2826de8c1921ac786df1b9383e3c618efbfe. No sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 14a3e1153372d9a05621ec2906f03c207fc4db06.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context | data/scale_transfers/rhodotorula-glutinis-kaec61-lipid-scale-context.yaml | maintained | Rhodotorula glutinis KAEC-61 baseline flask and optimized batch lipid scale context |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary-source assessment and canonical equality | passed | True | ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context | The complete retained science was independently compared with primary text, complete Tables 6/7 and actual Figures 2/5 during preliminary review completed 2026-12-13T10:26:25.630764Z. Current canonical science exactly matches, with no altered quantity or limitation; only actual CREATE history is new. No confirmed defect. |
| Fresh native schema, references and history validation | passed | True | ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context | Reviewer observed exit 0 and twenty validated records, including KAEC-61 and its actual CREATE history. |
| Completed root native integration gate | passed | True | ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context | Root observed terminal exit 0; reviewer inspected twenty-record validation and 231 passed, 3 skipped, 7 subtests in 18.60 s. |
| Completed root governed-artifact gate | passed | True | ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context | Root observed terminal exit 0; reviewer inspected twenty-two matching artifacts. |

## Scientific And Domain Assessments

### Reported producer and source-label discrepancy

identity: supported. Targets: ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context.

KAEC-61 is the source strain; KH-61 wording and sequence-accession scope remain explicit without remapping.

### Four volume roles and culture settings

quantity: supported. Targets: ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context.

Flask capacity/initial medium and reactor capacity/working volume are supported. Missing inoculum/final amounts are not calculated; fed-batch controls are not assigned to batch.

### Two 72-h baseline observations

quantity: supported. Targets: ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context.

Exact biomass/lipid literals and SD/triplicate context are preserved. Taller later biomass bars prevent an unsupported unique-maximum claim.

### Two 96-h optimized batch observations

quantity: supported. Targets: ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context.

Exact selected biomass/lipid literals, explicit 96-h assignment and Figure 5 duplicate scope are retained with conflicting discussion uncertainty and Table 7 replication.

### Cell-associated lipid material and unresolved analytical details

evidence: supported. Targets: ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context.

Reactor pellet gravimetry is explicit; flask extraction/quantification details remain limited. No extracellular or purified-product claim is introduced.

### Changed media and unestablished matched comparability

scope: supported. Targets: ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context.

SCALE_CONTEXT and both CONTEXT_ONLY comparisons preserve a development sequence with different substrate, controls, timing and replication. Shared endpoint names/units do not create scale-only or analytical equivalence.

### Source contradictions and excluded model-validation outcomes

consistency: supported. Targets: ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context.

Validation is explicitly reactor-associated and remains excluded without invented raw-run identity. Graphical pH/DO, timing, uncertainty and replicate discrepancies remain qualitative source limits.

### Article licence and actual canonical CREATE

provenance: supported. Targets: ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context.

Primary CC BY-NC-ND attribution and evidence placement are supported. Captured record/sidecar hashes and fresh native validation support the actual CREATE transaction.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| identity | https://pmc-oa-opendata.s3.amazonaws.com/PMC12589418.1/PMC12589418.1.xml; Article title/abstract; Screening and identification of oleaginous yeasts, Par66 | supports | The source producer is Rhodotorula glutinis KAEC-61. Par66 initially uses KH-61 before naming KAEC-61 from partial 26S LSU sequencing. The record retains that discrepancy and describes PV626841 only as the reported sequence accession, without independent taxonomy or culture-deposit mapping. |
| baseline-conditions | https://pmc-oa-opendata.s3.amazonaws.com/PMC12589418.1/PMC12589418.1.xml; Cultivation of yeast strains for lipid production, Par30; OVAT context Par31–Par36 | supports | The baseline uses a 250 mL Erlenmeyer with 50 mL prepared nitrogen-limited medium before preculture inoculation, glucose 40.0 g/L, initial pH 5.5, 30 C and 180 rpm. No absolute inoculum or post-inoculation liquid volume follows. The baseline time course is distinct from later optimized one-variable arms; their different settings are not combined. |
| baseline-results | https://pmc-oa-opendata.s3.amazonaws.com/PMC12589418.1/PMC12589418.1.xml; Abstract; Flask-Level optimization, Par70; Figure 2 caption Par79 | supports | The non-optimized baseline literals are 1.9 ± 0.10 g/L biomass and 0.56 ± 0.06 g/L lipid at 72 h. Figure 2 caption defines mean ± SD from three independent experiments. The source calls 72 h the maximum; the record retains only the explicit time-point observations because the actual later biomass bars are taller. |
| baseline-graphic | https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-025-22643-6/MediaObjects/41598_2025_22643_Fig2_HTML.png; Actual Figure 2A; other panels inspected for excluded-arm separation | supports | The original graphic was viewed directly in memory. Selected baseline bars have visible uncertainty; later biomass bars exceed the 72-h bar visually. Other temperature/pH/agitation/CN arms are separate panels. No numerical bar value, significance claim or uncertainty interval is digitized. |
| reactor-conditions | https://pmc-oa-opendata.s3.amazonaws.com/PMC12589418.1/PMC12589418.1.xml; Bioreactor setup and operation, Par52–Par53; Evaluation of pH control, Par54; Model validation, Par95/Table 6; batch Results, Par97 | supports | Source 7 L vessel and explicit 5 L working volume are correctly distinguished. Temperature is 35 C; source pH control is 5.5 using 1 M HCl or 2 M NaOH. The DO 20%, 150–400 rpm cascade and 1.0 vvm sentence explicitly concerns fed-batch cultures and is not borrowed for the batch. Optimized xylose, yeast extract, CaCl2·2H2O and Na2HPO4 settings are 53.7, 5.5, 5 and 1.5 g/L. The remaining formulation is not reconstructed. |
| reactor-results | https://pmc-oa-opendata.s3.amazonaws.com/PMC12589418.1/PMC12589418.1.xml; Batch Results Par97; Figure 5 caption Par98; pH-control discussion Par100; Discussion Par125 | supports | Par97 explicitly reports 20.95 ± 1.20 g/L biomass and 9.35 ± 0.35 g/L lipid after 96 h in the selected pH-controlled xylose batch. Par100 associates complete sugar use with 72 h and repeats peak concentrations; it does not replace the explicit selected 96-h assignment. Par125 instead prints lipid ±1.35, which remains an attributed conflicting literal. Figure 5 states mean ± SD from two independent biological reactor experiments. |
| reactor-graphic-conflicts | https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-025-22643-6/MediaObjects/41598_2025_22643_Fig5_HTML.png; Actual Figure 5A/B; caption Par98; compare Par101 and complete Table 7 footnote | supports | The actual original graphic was viewed directly: selected trajectories show uncertainty, the controlled cyan pH line lies higher than the stated 5.5 setting on its printed pH axis, and DO traces remain at baseline rather than recovering after 72 h as prose says. Table 7 separately states three independent experiments and omits SDs below 5%; its calculated metrics are excluded. The record preserves qualitative control and replicate-count conflicts without deriving replacement measurements. |
| assay | https://pmc-oa-opendata.s3.amazonaws.com/PMC12589418.1/PMC12589418.1.xml; Lipid extraction procedures Par24; Lipid quantification Par25; Cultivation Par30; Biomass and lipid analysis Par56 | supports | Freeze-dried biomass is extracted by a Bligh–Dyer procedure for gravimetric crude lipid. A separate paragraph describes olive-oil-calibrated spectrophotometry. Reactor analysis explicitly discards supernatant and uses the pellet for gravimetric lipid quantification. Cell-associated lipid concentration is supported, while exact flask assay linkage, biomass drying details and recovery remain unresolved. No extracellular lipid or pure compound is asserted. |
| validation-and-exclusions | https://pmc-oa-opendata.s3.amazonaws.com/PMC12589418.1/PMC12589418.1.xml; RSM Methods Par48; Model validation Par95 and complete Table 6; pH-control Par100; OVAT Par31–Par36/Par80; fed-batch Par106–Par108; Discussion Par119/Par125 | supports | Par48 explicitly places constrained-optimum validation in the 7-L bioreactor. Table 6 separates predicted 13.4 g/L from actual 17.44 g/L; Par95 gives 17.44 ± 1.0 and Par100 repeats it for the uncontrolled reactor. Their precise relationship is not resolved, and none is assigned to the selected flask or an extra matched culture. OVAT combinations, fed-batch/PDW results, source improvement ratios, yields/productivities and nutritional/commercial claims remain excluded. |
| rights | https://pmc-oa-opendata.s3.amazonaws.com/PMC12589418.1/PMC12589418.1.xml; Article metadata and complete permissions statement | supports | Elazzazy et al. (2025), DOI 10.1038/s41598-025-22643-6, © The Author(s) 2025 and article-specific CC BY-NC-ND 4.0 are supported, including the stated third-party caveat. It is not CC BY 4.0. Factual curation does not reproduce the full article or adapt figures. |
| canonical-history | data/scale_transfers/rhodotorula-glutinis-kaec61-lipid-scale-context.yaml; Complete current record and history/records/rhodotorula-glutinis-kaec61-lipid-scale-context/2026-12-13T103213Z-codex-discover-yeast-fungal-91d752.yaml | supports | Canonical SHA256 b20cce735a96be3ad57ea191e27a6d8f67b7713c86fe98f81ee2e649d4a4f0e1 has exact scientific equality to the independently reviewed frozen draft e4825d9c2b09fbf436612fd836db2826de8c1921ac786df1b9383e3c618efbfe. Only the CREATE entry was added. The actual sidecar identifies this record, timestamp 2026-12-13T10:32:13Z, AI actor codex-discover-yeast-fungal, GPT-Rosalind and Codex. Four volume and four outcome quantities, both comparisons and all limitations are unchanged. |
| native-log | .temp/oa-20261213/review-kaec61-native.log; Complete direct validator output | supports | Reviewer directly ran UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate and observed exit 0 for twenty current records, including this canonical target and actual CREATE history. |
| full-log | .temp/oa-20261213/check-next-six-20.log; Complete root execution log | supports | Root reported terminal exit 0. Reviewer inspected lint success, twenty-record validation, 231 tests passed, three skipped and seven subtests passed in 18.60 s. This full execution belongs to root. |
| vendored-log | .temp/oa-20261213/check-vendored-next-six-20.log; Complete root execution log | supports | Root reported terminal exit 0. Reviewer inspected the completed log confirming twenty-two governed artifacts match the pinned revision. |

## Limits And Additional Notes

- This is source-faithfulness review, not biological reproduction, raw-data validation, taxonomic verification or confirmation of nutritional/commercial suitability.
- Primary sources were read during the stated preliminary review; original access times are retained. Current canonical scientific content is identical and the actual CREATE history was separately inspected.
- The publication contains unresolved uncertainty, timing, replication, control-trajectory, strain-label and model-validation attribution conflicts. No source value, graph or genotype was repaired.
- Different glucose/xylose media, 30/35 C temperature, controls and 72/96-h observations preclude a matched scale-only interpretation. No new ratio, yield denominator, unit conversion, mean or uncertainty was calculated.
- Detailed flask assay linkage, biomass drying/recovery, complete remaining optimized recipe and batch-specific airflow/agitation/DO policy remain unresolved. Explicit fed-batch settings do not fill those gaps.
- The selected source XML and original publisher graphics were read in memory; no source file or shared-library publication is claimed. Failed browser access was replaced by successful anonymous primary XML/image access.
- No gene/module mechanistic claim requires an iModulonDB cross-check; reported sequence accession is not promoted to a strain-collection or taxonomy mapping. No verified PISCES resource or exhaustive literature absence is asserted.
- Fresh native validation covers twenty records. Root executed full/vendored gates and reported terminal exits; logs were read here. Three tests were skipped. The scientific verdict covers only KAEC-61; exact future Git-head/hosted review remains separate.
- No canonical record/history, Git/GitHub or source-library mutation was performed by this reviewer.
- The preliminary private assessment .temp/oa-20261213/review-kaec61-draft-initial.json had no findings. It is source-work history, not a canonical finding predecessor.
- Preliminary empty-history schema and disposable semantic-fixture checks are superseded for this target by actual canonical CREATE/native validation; no fabricated fixture history was saved.
- Root will separately audit this newly authored report artifact; that future audit is not claimed as completed here.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T103749Z-kaec61-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent scientific review of Rhodotorula glutinis KAEC-61 lipid scale context
started_at: '2026-12-13T10:36:15.050277Z'
finished_at: '2026-12-13T10:37:49.251169Z'
reviewer:
  identity: Codex independent review agent (/root/review_yanglinensis)
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The fungal agent authored the frozen scientific draft and root
    applied its CREATE. This reviewer did not author or edit the draft, canonical
    record or history. It independently reviewed the entire draft against primary
    XML, complete selected tables and actual figures, then verified complete canonical
    scientific equality and inspected the new CREATE history. It does not self-certify
    earlier review artifacts.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: No confirmed curation defect. The four volume and four observed outcome quantities
  are source-supported. SCALE_CONTEXT preserves the baseline glucose flask at 72 h
  and optimized xylose batch at 96 h, with different settings and explicit source
  conflicts. Validation is not misassigned to a flask; uncertainty, replication and
  graphical-control contradictions remain unresolved. Actual canonical CREATE and
  fresh twenty-record native validation pass; completed root full/vendored logs were
  inspected.
source:
  git_revision: 14a3e1153372d9a05621ec2906f03c207fc4db06
  state: working_tree
  inputs:
  - path: data/scale_transfers/rhodotorula-glutinis-kaec61-lipid-scale-context.yaml
    sha256: b20cce735a96be3ad57ea191e27a6d8f67b7713c86fe98f81ee2e649d4a4f0e1
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/rhodotorula-glutinis-kaec61-lipid-scale-context/2026-12-13T103213Z-codex-discover-yeast-fungal-91d752.yaml
    sha256: ea7c9d777d29a59ea5b0ed06a79c3c1986460b6f2c855f4f95ecc8b95baa04f2
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: 'Complete current KAEC-61 record: two actual cultures, four volume
    quantities, four outcomes, two CONTEXT_ONLY comparisons, all repeated evidence/limitations/gaps
    and sole CREATE history. Selected primary Methods/Results, actual Figures 2/5,
    complete Tables 6/7, exclusions and rights were assessed.'
  selection: Exact new target at held Git base 14a3e1153372d9a05621ec2906f03c207fc4db06;
    scientific content matches frozen draft e4825d9c2b09fbf436612fd836db2826de8c1921ac786df1b9383e3c618efbfe.
    No sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context
  exclusions:
  - target: Other nineteen canonical records and future Git heads
    reason: Native and root integration checks cover twenty current records deterministically;
      this scientific verdict covers only KAEC-61.
  - target: Other OVAT arms, ambiguous validation raw-run identity, fed-batch/PDW
      cultures, fatty-acid composition and mechanistic/nutritional/commercial claims
    reason: These are outside the selected narrow scale-context record. Their boundaries
      were checked without validating all experiments, reconstructing raw measurements
      or importing excluded endpoints.
targets:
- target_id: ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context
  path: data/scale_transfers/rhodotorula-glutinis-kaec61-lipid-scale-context.yaml
  label: Rhodotorula glutinis KAEC-61 baseline flask and optimized batch lipid scale
    context
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/rhodotorula-glutinis-kaec61-lipid-scale-context.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-science
  name: Independent primary-source assessment and canonical equality
  status: passed
  required: true
  summary: The complete retained science was independently compared with primary text,
    complete Tables 6/7 and actual Figures 2/5 during preliminary review completed
    2026-12-13T10:26:25.630764Z. Current canonical science exactly matches, with no
    altered quantity or limitation; only actual CREATE history is new. No confirmed
    defect.
  target_ids:
  - ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context
  evidence_ids:
  - identity
  - baseline-conditions
  - baseline-results
  - baseline-graphic
  - reactor-conditions
  - reactor-results
  - reactor-graphic-conflicts
  - assay
  - validation-and-exclusions
  - rights
  - canonical-history
- check_id: native
  name: Fresh native schema, references and history validation
  status: passed
  required: true
  summary: Reviewer observed exit 0 and twenty validated records, including KAEC-61
    and its actual CREATE history.
  target_ids:
  - ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context
  evidence_ids:
  - native-log
  command: UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  scope_note: Full-corpus structural validation is separate from this one-record scientific
    verdict.
- check_id: full-suite
  name: Completed root native integration gate
  status: passed
  required: true
  summary: Root observed terminal exit 0; reviewer inspected twenty-record validation
    and 231 passed, 3 skipped, 7 subtests in 18.60 s.
  target_ids:
  - ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context
  evidence_ids:
  - full-log
  command: just check
  exit_code: 0
  expected_exit_code: 0
  scope_note: Root execution, not reviewer-run full suite.
- check_id: vendored
  name: Completed root governed-artifact gate
  status: passed
  required: true
  summary: Root observed terminal exit 0; reviewer inspected twenty-two matching artifacts.
  target_ids:
  - ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context
  evidence_ids:
  - vendored-log
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  scope_note: Root execution independently inspected.
evidence:
- evidence_id: identity
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12589418.1/PMC12589418.1.xml
  locator: Article title/abstract; Screening and identification of oleaginous yeasts,
    Par66
  accessed_at: '2026-12-13T10:26:25.630764Z'
  support: supports
  summary: The source producer is Rhodotorula glutinis KAEC-61. Par66 initially uses
    KH-61 before naming KAEC-61 from partial 26S LSU sequencing. The record retains
    that discrepancy and describes PV626841 only as the reported sequence accession,
    without independent taxonomy or culture-deposit mapping.
- evidence_id: baseline-conditions
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12589418.1/PMC12589418.1.xml
  locator: Cultivation of yeast strains for lipid production, Par30; OVAT context
    Par31–Par36
  accessed_at: '2026-12-13T10:26:25.630764Z'
  support: supports
  summary: The baseline uses a 250 mL Erlenmeyer with 50 mL prepared nitrogen-limited
    medium before preculture inoculation, glucose 40.0 g/L, initial pH 5.5, 30 C and
    180 rpm. No absolute inoculum or post-inoculation liquid volume follows. The baseline
    time course is distinct from later optimized one-variable arms; their different
    settings are not combined.
- evidence_id: baseline-results
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12589418.1/PMC12589418.1.xml
  locator: Abstract; Flask-Level optimization, Par70; Figure 2 caption Par79
  accessed_at: '2026-12-13T10:26:25.630764Z'
  support: supports
  summary: The non-optimized baseline literals are 1.9 ± 0.10 g/L biomass and 0.56
    ± 0.06 g/L lipid at 72 h. Figure 2 caption defines mean ± SD from three independent
    experiments. The source calls 72 h the maximum; the record retains only the explicit
    time-point observations because the actual later biomass bars are taller.
- evidence_id: baseline-graphic
  kind: primary_source
  reference: https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-025-22643-6/MediaObjects/41598_2025_22643_Fig2_HTML.png
  locator: Actual Figure 2A; other panels inspected for excluded-arm separation
  accessed_at: '2026-12-13T10:26:25.630764Z'
  support: supports
  summary: The original graphic was viewed directly in memory. Selected baseline bars
    have visible uncertainty; later biomass bars exceed the 72-h bar visually. Other
    temperature/pH/agitation/CN arms are separate panels. No numerical bar value,
    significance claim or uncertainty interval is digitized.
- evidence_id: reactor-conditions
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12589418.1/PMC12589418.1.xml
  locator: Bioreactor setup and operation, Par52–Par53; Evaluation of pH control,
    Par54; Model validation, Par95/Table 6; batch Results, Par97
  accessed_at: '2026-12-13T10:26:25.630764Z'
  support: supports
  summary: Source 7 L vessel and explicit 5 L working volume are correctly distinguished.
    Temperature is 35 C; source pH control is 5.5 using 1 M HCl or 2 M NaOH. The DO
    20%, 150–400 rpm cascade and 1.0 vvm sentence explicitly concerns fed-batch cultures
    and is not borrowed for the batch. Optimized xylose, yeast extract, CaCl2·2H2O
    and Na2HPO4 settings are 53.7, 5.5, 5 and 1.5 g/L. The remaining formulation is
    not reconstructed.
- evidence_id: reactor-results
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12589418.1/PMC12589418.1.xml
  locator: Batch Results Par97; Figure 5 caption Par98; pH-control discussion Par100;
    Discussion Par125
  accessed_at: '2026-12-13T10:26:25.630764Z'
  support: supports
  summary: Par97 explicitly reports 20.95 ± 1.20 g/L biomass and 9.35 ± 0.35 g/L lipid
    after 96 h in the selected pH-controlled xylose batch. Par100 associates complete
    sugar use with 72 h and repeats peak concentrations; it does not replace the explicit
    selected 96-h assignment. Par125 instead prints lipid ±1.35, which remains an
    attributed conflicting literal. Figure 5 states mean ± SD from two independent
    biological reactor experiments.
- evidence_id: reactor-graphic-conflicts
  kind: primary_source
  reference: https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-025-22643-6/MediaObjects/41598_2025_22643_Fig5_HTML.png
  locator: Actual Figure 5A/B; caption Par98; compare Par101 and complete Table 7
    footnote
  accessed_at: '2026-12-13T10:26:25.630764Z'
  support: supports
  summary: 'The actual original graphic was viewed directly: selected trajectories
    show uncertainty, the controlled cyan pH line lies higher than the stated 5.5
    setting on its printed pH axis, and DO traces remain at baseline rather than recovering
    after 72 h as prose says. Table 7 separately states three independent experiments
    and omits SDs below 5%; its calculated metrics are excluded. The record preserves
    qualitative control and replicate-count conflicts without deriving replacement
    measurements.'
- evidence_id: assay
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12589418.1/PMC12589418.1.xml
  locator: Lipid extraction procedures Par24; Lipid quantification Par25; Cultivation
    Par30; Biomass and lipid analysis Par56
  accessed_at: '2026-12-13T10:26:25.630764Z'
  support: supports
  summary: Freeze-dried biomass is extracted by a Bligh–Dyer procedure for gravimetric
    crude lipid. A separate paragraph describes olive-oil-calibrated spectrophotometry.
    Reactor analysis explicitly discards supernatant and uses the pellet for gravimetric
    lipid quantification. Cell-associated lipid concentration is supported, while
    exact flask assay linkage, biomass drying details and recovery remain unresolved.
    No extracellular lipid or pure compound is asserted.
- evidence_id: validation-and-exclusions
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12589418.1/PMC12589418.1.xml
  locator: RSM Methods Par48; Model validation Par95 and complete Table 6; pH-control
    Par100; OVAT Par31–Par36/Par80; fed-batch Par106–Par108; Discussion Par119/Par125
  accessed_at: '2026-12-13T10:26:25.630764Z'
  support: supports
  summary: Par48 explicitly places constrained-optimum validation in the 7-L bioreactor.
    Table 6 separates predicted 13.4 g/L from actual 17.44 g/L; Par95 gives 17.44
    ± 1.0 and Par100 repeats it for the uncontrolled reactor. Their precise relationship
    is not resolved, and none is assigned to the selected flask or an extra matched
    culture. OVAT combinations, fed-batch/PDW results, source improvement ratios,
    yields/productivities and nutritional/commercial claims remain excluded.
- evidence_id: rights
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12589418.1/PMC12589418.1.xml
  locator: Article metadata and complete permissions statement
  accessed_at: '2026-12-13T10:26:25.630764Z'
  support: supports
  summary: Elazzazy et al. (2025), DOI 10.1038/s41598-025-22643-6, © The Author(s)
    2025 and article-specific CC BY-NC-ND 4.0 are supported, including the stated
    third-party caveat. It is not CC BY 4.0. Factual curation does not reproduce the
    full article or adapt figures.
- evidence_id: canonical-history
  kind: record_content
  reference: data/scale_transfers/rhodotorula-glutinis-kaec61-lipid-scale-context.yaml
  locator: Complete current record and history/records/rhodotorula-glutinis-kaec61-lipid-scale-context/2026-12-13T103213Z-codex-discover-yeast-fungal-91d752.yaml
  accessed_at: '2026-12-13T10:37:49.251169Z'
  support: supports
  summary: Canonical SHA256 b20cce735a96be3ad57ea191e27a6d8f67b7713c86fe98f81ee2e649d4a4f0e1
    has exact scientific equality to the independently reviewed frozen draft e4825d9c2b09fbf436612fd836db2826de8c1921ac786df1b9383e3c618efbfe.
    Only the CREATE entry was added. The actual sidecar identifies this record, timestamp
    2026-12-13T10:32:13Z, AI actor codex-discover-yeast-fungal, GPT-Rosalind and Codex.
    Four volume and four outcome quantities, both comparisons and all limitations
    are unchanged.
- evidence_id: native-log
  kind: validation
  reference: .temp/oa-20261213/review-kaec61-native.log
  locator: Complete direct validator output
  accessed_at: '2026-12-13T10:37:49.251169Z'
  support: supports
  summary: Reviewer directly ran UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech
    validate and observed exit 0 for twenty current records, including this canonical
    target and actual CREATE history.
  snapshot_sha256: 3e5748b0076ec0b242df567e5449e54dc89765201ecb90879820997c2283a9a5
- evidence_id: full-log
  kind: validation
  reference: .temp/oa-20261213/check-next-six-20.log
  locator: Complete root execution log
  accessed_at: '2026-12-13T10:37:49.251169Z'
  support: supports
  summary: Root reported terminal exit 0. Reviewer inspected lint success, twenty-record
    validation, 231 tests passed, three skipped and seven subtests passed in 18.60
    s. This full execution belongs to root.
  snapshot_sha256: 7e6637e21f2095ba16fc992946e2df2b5b3fc9df1d413d84200cf2d39ef65fcb
- evidence_id: vendored-log
  kind: validation
  reference: .temp/oa-20261213/check-vendored-next-six-20.log
  locator: Complete root execution log
  accessed_at: '2026-12-13T10:37:49.251169Z'
  support: supports
  summary: Root reported terminal exit 0. Reviewer inspected the completed log confirming
    twenty-two governed artifacts match the pinned revision.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
assessments:
- assessment_id: identity
  area: identity
  topic: Reported producer and source-label discrepancy
  outcome: supported
  summary: KAEC-61 is the source strain; KH-61 wording and sequence-accession scope
    remain explicit without remapping.
  target_ids:
  - ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context
  evidence_ids:
  - identity
- assessment_id: volumes
  area: quantity
  topic: Four volume roles and culture settings
  outcome: supported
  summary: Flask capacity/initial medium and reactor capacity/working volume are supported.
    Missing inoculum/final amounts are not calculated; fed-batch controls are not
    assigned to batch.
  target_ids:
  - ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context
  evidence_ids:
  - baseline-conditions
  - reactor-conditions
- assessment_id: baseline
  area: quantity
  topic: Two 72-h baseline observations
  outcome: supported
  summary: Exact biomass/lipid literals and SD/triplicate context are preserved. Taller
    later biomass bars prevent an unsupported unique-maximum claim.
  target_ids:
  - ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context
  evidence_ids:
  - baseline-results
  - baseline-graphic
- assessment_id: reactor
  area: quantity
  topic: Two 96-h optimized batch observations
  outcome: supported
  summary: Exact selected biomass/lipid literals, explicit 96-h assignment and Figure
    5 duplicate scope are retained with conflicting discussion uncertainty and Table
    7 replication.
  target_ids:
  - ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context
  evidence_ids:
  - reactor-results
  - reactor-graphic-conflicts
- assessment_id: assay
  area: evidence
  topic: Cell-associated lipid material and unresolved analytical details
  outcome: supported
  summary: Reactor pellet gravimetry is explicit; flask extraction/quantification
    details remain limited. No extracellular or purified-product claim is introduced.
  target_ids:
  - ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context
  evidence_ids:
  - assay
- assessment_id: context
  area: scope
  topic: Changed media and unestablished matched comparability
  outcome: supported
  summary: SCALE_CONTEXT and both CONTEXT_ONLY comparisons preserve a development
    sequence with different substrate, controls, timing and replication. Shared endpoint
    names/units do not create scale-only or analytical equivalence.
  target_ids:
  - ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context
  evidence_ids:
  - baseline-conditions
  - reactor-conditions
  - baseline-results
  - reactor-results
  - validation-and-exclusions
- assessment_id: conflicts
  area: consistency
  topic: Source contradictions and excluded model-validation outcomes
  outcome: supported
  summary: Validation is explicitly reactor-associated and remains excluded without
    invented raw-run identity. Graphical pH/DO, timing, uncertainty and replicate
    discrepancies remain qualitative source limits.
  target_ids:
  - ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context
  evidence_ids:
  - validation-and-exclusions
  - reactor-graphic-conflicts
  - reactor-results
- assessment_id: provenance
  area: provenance
  topic: Article licence and actual canonical CREATE
  outcome: supported
  summary: Primary CC BY-NC-ND attribution and evidence placement are supported. Captured
    record/sidecar hashes and fresh native validation support the actual CREATE transaction.
  target_ids:
  - ScaleupMech:rhodotorula-glutinis-kaec61-lipid-scale-context
  evidence_ids:
  - rights
  - canonical-history
  - native-log
findings: []
actions: []
limitations:
- This is source-faithfulness review, not biological reproduction, raw-data validation,
  taxonomic verification or confirmation of nutritional/commercial suitability.
- Primary sources were read during the stated preliminary review; original access
  times are retained. Current canonical scientific content is identical and the actual
  CREATE history was separately inspected.
- The publication contains unresolved uncertainty, timing, replication, control-trajectory,
  strain-label and model-validation attribution conflicts. No source value, graph
  or genotype was repaired.
- Different glucose/xylose media, 30/35 C temperature, controls and 72/96-h observations
  preclude a matched scale-only interpretation. No new ratio, yield denominator, unit
  conversion, mean or uncertainty was calculated.
- Detailed flask assay linkage, biomass drying/recovery, complete remaining optimized
  recipe and batch-specific airflow/agitation/DO policy remain unresolved. Explicit
  fed-batch settings do not fill those gaps.
- The selected source XML and original publisher graphics were read in memory; no
  source file or shared-library publication is claimed. Failed browser access was
  replaced by successful anonymous primary XML/image access.
- No gene/module mechanistic claim requires an iModulonDB cross-check; reported sequence
  accession is not promoted to a strain-collection or taxonomy mapping. No verified
  PISCES resource or exhaustive literature absence is asserted.
- Fresh native validation covers twenty records. Root executed full/vendored gates
  and reported terminal exits; logs were read here. Three tests were skipped. The
  scientific verdict covers only KAEC-61; exact future Git-head/hosted review remains
  separate.
- No canonical record/history, Git/GitHub or source-library mutation was performed
  by this reviewer.
notes:
- The preliminary private assessment .temp/oa-20261213/review-kaec61-draft-initial.json
  had no findings. It is source-work history, not a canonical finding predecessor.
- Preliminary empty-history schema and disposable semantic-fixture checks are superseded
  for this target by actual canonical CREATE/native validation; no fabricated fixture
  history was saved.
- Root will separately audit this newly authored report artifact; that future audit
  is not claimed as completed here.
links:
- https://www.nature.com/articles/s41598-025-22643-6
- https://pmc-oa-opendata.s3.amazonaws.com/PMC12589418.1/PMC12589418.1.xml
- https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-025-22643-6/MediaObjects/41598_2025_22643_Fig2_HTML.png
- https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41598-025-22643-6/MediaObjects/41598_2025_22643_Fig5_HTML.png
- https://creativecommons.org/licenses/by-nc-nd/4.0/
tags:
- independent
- scientific-review
- scale-context
- source-conflicts
- canonical-create
```
