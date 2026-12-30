# Independent scientific review of Yarrowia lipolytica Hi-SA2 modified-CM1 scale transfer

- Review: 20261213T103522Z-hisa2-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T10:33:33.892891Z
- Finished UTC: 2026-12-13T10:35:22.969725Z
- Reviewer: Codex independent review agent (/root/review_yanglinensis) (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

No confirmed curation defect. The three volume quantities and two observed modified-CM1 titers preserve their source roles, distinct 48-h/62-h endpoints, uncertainty and assay limits. Genotype and source-data-header conflicts remain explicit without new calculations. Canonical science exactly matches the primary-reviewed draft; actual CREATE history and fresh native twenty-record validation pass. Completed root full/vendored logs were inspected.

## Scope And Provenance

Complete current Hi-SA2 record: two observed cultures, three volumes, two titers, one comparison, all repeated evidence, limitations, research gaps and sole CREATE history. Primary text, actual Supplementary Figure 13/Figure 6a, selected Tables/workbook cells and rights were reviewed.

Selection: Exact newly created target at held Git base 14a3e1153372d9a05621ec2906f03c207fc4db06; canonical scientific content matches frozen draft 63f2cab227b2f2d91a8e428f76c77389fb49deaed842faaebe81735cb491e6f9. No sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 14a3e1153372d9a05621ec2906f03c207fc4db06.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer | data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml | maintained | Yarrowia lipolytica Hi-SA2 modified-CM1 succinic-acid scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary-source assessment and canonical equality | passed | True | ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer | All retained claims were independently reviewed against primary text, actual selected graphics and workbook cells during the preliminary review completed 2026-12-13T10:18:57.237298+00:00. Current canonical science is byte-equivalent after excluding the newly appended CREATE history; claims, quantities, naming and source boundaries were rechecked. No confirmed defect. |
| Fresh native schema, references and history validation | passed | True | ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer | Reviewer observed exit 0 and twenty validated records, including Hi-SA2 and its actual CREATE history. |
| Completed root integration gate | passed | True | ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer | Root observed terminal exit 0; reviewer inspected twenty-record validation and 231 passed, 3 skipped, 7 subtests in 18.60 s. |
| Completed root governed-artifact gate | passed | True | ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer | Root observed terminal exit 0; reviewer inspected twenty-two matching artifacts. |

## Scientific And Domain Assessments

### Reported strain and unresolved genotype description

identity: supported. Targets: ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.

Exact Hi-SA2 identity is supported; source genotype conflict is preserved without accession or pathway remapping.

### Three volume literals and production-medium boundaries

quantity: supported. Targets: ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.

Nominal 5/50 L and 34 L initial medium are correctly distinguished. Seed amounts are not combined into an unreported liquid total; modified-CM1 and YPD arms remain separate.

### Two observed titers and endpoint assignments

quantity: supported. Targets: ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.

80.2 and 111.9 g/L retain the selected modified-CM1 arms and 48/62 h times. Sample counts and mean ± s.e.m. are retained without inferring complete reactor replication or numeric uncertainty.

### Filtered fermentation extract and reported mass concentration

evidence: supported. Targets: ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.

HPLC supports the source titer designation with explicit fraction/normalization gaps. No recovery or mitochondrial fraction is borrowed.

### Observed transfer with unestablished matched comparison

scope: supported. Targets: ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.

Explicit actual source transfer supports OBSERVED_SCALE_TRANSFER; differing feed, seed, control and sampling contexts support NOT_ESTABLISHED matched quantitative comparability. No scale-only causality, ratio, yield or productivity is added.

### Source-data and genotype conflicts retained

consistency: supported. Targets: ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.

Both conflicts remain scoped and do not supply invented measurements or repaired identities. Excluded arms and downstream content are not imported.

### Primary attribution and actual canonical CREATE

provenance: supported. Targets: ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.

Rights and citations are supported. Current record and CREATE sidecar have exact captured hashes and pass fresh native validation.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| identity | https://www.nature.com/articles/s41467-023-44245-4; Results, Hi-SA2 construction and scaled-up SA production paragraphs; Methods, Fed-batch fermentation in bioreactors | supports | The exact source strain Yarrowia lipolytica Hi-SA2 is used in both selected modified-CM1 cultures. Hi-SA0, Hi-SA1 and further derivatives are distinct. No collection accession or taxonomy mapping is inferred. |
| genotype-source-boundary | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-44245-4/MediaObjects/41467_2023_44245_MOESM5_ESM.xlsx; Supplementary Data 2, Sheet1 A51:C51; compare main Results construction paragraph; additional-files description and SI Table 2 | supports | Direct workbook-cell inspection identifies Hi-SA2, mYlPyc and EcFum in Hi-SA0, with this-study attribution. Main Results instead describes YlPyc and YlFum localized in Hi-SA2. The record preserves this description conflict without reconstructing a genotype. SI Table 2 is fumarate-reductase screening; the separate Data 2 workbook is the strain list. |
| volumes-medium-controls | https://www.nature.com/articles/s41467-023-44245-4; Methods, Strains and media formulation paragraph; both complete Fed-batch fermentation in bioreactors paragraphs; Results modified-CM1 production paragraphs | supports | Methods names 5-L and 50-L production vessels. For the larger culture, 34 L CM1 is present before the separately stated 5% seed addition. Seed flask amounts are distinct; no small-culture liquid volume or new working total follows. CM1 salts and corn-steep-powder selection, 60–80 g/L small-culture glucose and 60 g/L larger-culture glucose, different seed histories, 400/300 rpm, 1/0.5 vvm and feed thresholds/targets are correctly attributed. No alkali is added for pH control; final larger-culture pH 2.49 is source-reported. |
| titers-large-figure | https://www.nature.com/articles/s41467-023-44245-4; Results, Scaled-up SA production by Y. lipolytica Hi-SA2, consecutive production paragraphs; actual Figure 6a and caption | supports | Results reports 80.2 g/L for the selected 5-L modified-CM1 culture and maximum 111.9 g/L at 62 h for the 50-L culture. The separate 80.9 g/L YPD result is excluded. Actual Figure 6a was viewed; its caption defines mean ± s.e.m., n=3 biologically independent samples, without independently establishing three complete reactor runs. No error interval is calculated or digitized. Figure 6b recovery is excluded. |
| small-figure | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-44245-4/MediaObjects/41467_2023_44245_MOESM1_ESM.pdf; Supplementary Information PDF page 14, actual Supplementary Figure 13 and caption | supports | Direct original-page rendering confirms Hi-SA2 in a 5-L bioreactor with modified CM1 and a final 48-h sample. The caption defines mean ± s.e.m., n=2 biologically independent samples. Visible bars are preserved as uncertainty context; no numerical interval is attached to the 80.2 g/L prose literal or derived from pixels. |
| source-data | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-44245-4/MediaObjects/41467_2023_44245_MOESM9_ESM.xlsx; Source Data sheets Supplementary Fig. 13 and Fig. 6a, headers and final row 13; compare actual Supplementary Figure 13 | supports | Direct XLSX XML inspection confirms A13=48 in the small-culture sheet with SA in B/C, and A13=62 in Fig. 6a with SA in B/C/D. No mean or uncertainty is recomputed. Small-culture D/E glucose headers and F/G OD600 headers conflict with corresponding plotted trajectories. The draft preserves that mismatch, restricts endpoint binding to SA/time columns and derives no glucose accounting, biomass or yield. |
| assay | https://www.nature.com/articles/s41467-023-44245-4; Methods, Analytical methods, first paragraph; distinct mitochondrial and recovery preparations | supports | Fermentation-broth metabolites are measured by HPLC with an Aminex HPX-87H column and refractive-index detector; extract solution is filtered through 0.22 micrometre before analysis. No separate supernatant assignment or complete extraction-to-broth normalization is supplied. Preparations for mitochondrial assays or downstream recovery do not support a broader fraction claim. |
| rights | https://www.nature.com/articles/s41467-023-44245-4; Article citation and Rights and permissions; supplementary and Source Data links | supports | Cui et al. (2023), DOI 10.1038/s41467-023-44245-4, article attribution and CC BY 4.0 were directly verified, including the third-party credit caveat. The selected linked figure/data entries show no different credit. |
| canonical-history | data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml; Entire current record and history/records/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer/2026-12-13T103211Z-codex-researcher-f2f0cf.yaml | supports | Current canonical SHA256 0613f32757e28bdebd6caaf0895db0c014537a9a5bb3f108eb9f360a26d1bcb1 has scientific content exactly equal to the independently reviewed frozen draft 63f2cab227b2f2d91a8e428f76c77389fb49deaed842faaebe81735cb491e6f9. Only the sole CREATE event is added. The sidecar identifies this exact target, timestamp 2026-12-13T10:32:11Z, AI actor codex-researcher, GPT-Rosalind and Codex. All five quantity objects and every limitation are unchanged. |
| native-log | .temp/oa-20261213/review-hisa2-native.log; Complete direct native-validator output | supports | Reviewer directly ran UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate; exit 0 validated twenty current records, including this canonical target and its actual CREATE history. |
| full-log | .temp/oa-20261213/check-next-six-20.log; Complete root execution log | supports | Root reported actual terminal exit 0. Reviewer inspected the completed log: lint passed, twenty records validated, 231 tests passed, three skipped and seven subtests passed in 18.60 s. This execution belongs to root. |
| vendored-log | .temp/oa-20261213/check-vendored-next-six-20.log; Complete root execution log | supports | Root reported actual terminal exit 0. Reviewer inspected the completed log confirming twenty-two governed artifacts match the pinned revision. |

## Limits And Additional Notes

- This is source-faithfulness review, not experimental reproduction, raw-data validation, independent taxonomy resolution or proof of the study’s metabolic mechanisms.
- Primary evidence was inspected during the stated preliminary review; access times are retained rather than falsely describing all source reads as new. Current canonical science is identical and the actual new CREATE history was inspected.
- The source genotype descriptions and small-culture glucose/OD600 workbook columns conflict. No raw labels, genotype, yield accounting or biomass endpoint is repaired.
- 48 h and 62 h differ. Figure-caption biological samples do not independently establish complete reactor replicates. No numerical mean, uncertainty, ratio or unit conversion was calculated.
- Working/final liquid volumes, small-culture initial medium and detailed assay recovery remain unreported or unestablished in the selected evidence. Method-stated six-hour sampling is not promoted to a uniform observed plotting schedule.
- No gene/module mechanism assertion requires an iModulonDB cross-check; source-specific construct-description conflict is retained without database mapping. No verified PISCES resource or exhaustive resource absence is claimed.
- Full/vendored exits were observed by root and logs inspected here; fresh native validation was executed by this reviewer. Three full-suite tests were skipped. Scientific scope is this record only; future exact-head/hosted assessment remains separate.
- No source file, library operation, canonical record/history edit or Git/GitHub mutation was performed by this reviewer. Source-byte evidence from prior in-memory reads is not a shared-library publication claim.
- The preliminary private assessment is .temp/oa-20261213/review-hisa2-draft-initial.json and had no findings. It is evidence-work history, not a canonical finding predecessor.
- Root will separately audit this newly authored review artifact; this report does not claim that future independent audit has occurred.
- Initial private content validation required UTC Z spelling rather than equivalent +00:00 offsets; timestamps were normalized before save without changing their instants or any canonical input.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T103522Z-hisa2-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent scientific review of Yarrowia lipolytica Hi-SA2 modified-CM1 scale
  transfer
started_at: '2026-12-13T10:33:33.892891Z'
finished_at: '2026-12-13T10:35:22.969725Z'
reviewer:
  identity: Codex independent review agent (/root/review_yanglinensis)
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: Root authored the draft and applied its CREATE. This reviewer
    supplied an earlier source-evidence handoff but did not author or edit the scientific
    draft, canonical record or history. It independently reread the primary text,
    selected actual graphics and workbook cells for the frozen draft, then checked
    complete canonical equality, all retained claims and the added history. This report
    does not independently certify earlier reviewer-authored artifacts.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: No confirmed curation defect. The three volume quantities and two observed
  modified-CM1 titers preserve their source roles, distinct 48-h/62-h endpoints, uncertainty
  and assay limits. Genotype and source-data-header conflicts remain explicit without
  new calculations. Canonical science exactly matches the primary-reviewed draft;
  actual CREATE history and fresh native twenty-record validation pass. Completed
  root full/vendored logs were inspected.
source:
  git_revision: 14a3e1153372d9a05621ec2906f03c207fc4db06
  state: working_tree
  inputs:
  - path: data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml
    sha256: 0613f32757e28bdebd6caaf0895db0c014537a9a5bb3f108eb9f360a26d1bcb1
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer/2026-12-13T103211Z-codex-researcher-f2f0cf.yaml
    sha256: 465de8cc18fcba24af891f4f0baba6bea3511d4863081e6bdcce4c970a20dfbd
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: 'Complete current Hi-SA2 record: two observed cultures, three volumes,
    two titers, one comparison, all repeated evidence, limitations, research gaps
    and sole CREATE history. Primary text, actual Supplementary Figure 13/Figure 6a,
    selected Tables/workbook cells and rights were reviewed.'
  selection: Exact newly created target at held Git base 14a3e1153372d9a05621ec2906f03c207fc4db06;
    canonical scientific content matches frozen draft 63f2cab227b2f2d91a8e428f76c77389fb49deaed842faaebe81735cb491e6f9.
    No sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  exclusions:
  - target: Other nineteen current records and future Git heads
    reason: Fresh native and parent integration checks cover twenty records deterministically;
      this scientific verdict covers only Hi-SA2.
  - target: Other strain experiments, YPD production arm, flux models, yield/productivity
      reconstruction, recovery panel and raw-data validation
    reason: These are outside the narrow selected two-titer record. No graph digitization,
      inferred genotype or complete experimental-model validation is claimed.
targets:
- target_id: ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  path: data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml
  label: Yarrowia lipolytica Hi-SA2 modified-CM1 succinic-acid scale transfer
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-science
  name: Independent primary-source assessment and canonical equality
  status: passed
  required: true
  summary: All retained claims were independently reviewed against primary text, actual
    selected graphics and workbook cells during the preliminary review completed 2026-12-13T10:18:57.237298+00:00.
    Current canonical science is byte-equivalent after excluding the newly appended
    CREATE history; claims, quantities, naming and source boundaries were rechecked.
    No confirmed defect.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - identity
  - genotype-source-boundary
  - volumes-medium-controls
  - titers-large-figure
  - small-figure
  - source-data
  - assay
  - rights
  - canonical-history
- check_id: native
  name: Fresh native schema, references and history validation
  status: passed
  required: true
  summary: Reviewer observed exit 0 and twenty validated records, including Hi-SA2
    and its actual CREATE history.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - native-log
  command: UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  scope_note: Whole-corpus deterministic coverage does not extend this one-record
    scientific verdict.
- check_id: full-suite
  name: Completed root integration gate
  status: passed
  required: true
  summary: Root observed terminal exit 0; reviewer inspected twenty-record validation
    and 231 passed, 3 skipped, 7 subtests in 18.60 s.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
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
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - vendored-log
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  scope_note: Root execution independently inspected.
evidence:
- evidence_id: identity
  kind: primary_source
  reference: https://www.nature.com/articles/s41467-023-44245-4
  locator: Results, Hi-SA2 construction and scaled-up SA production paragraphs; Methods,
    Fed-batch fermentation in bioreactors
  accessed_at: '2026-12-13T10:18:57.237298Z'
  support: supports
  summary: The exact source strain Yarrowia lipolytica Hi-SA2 is used in both selected
    modified-CM1 cultures. Hi-SA0, Hi-SA1 and further derivatives are distinct. No
    collection accession or taxonomy mapping is inferred.
- evidence_id: genotype-source-boundary
  kind: primary_source
  reference: https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-44245-4/MediaObjects/41467_2023_44245_MOESM5_ESM.xlsx
  locator: Supplementary Data 2, Sheet1 A51:C51; compare main Results construction
    paragraph; additional-files description and SI Table 2
  accessed_at: '2026-12-13T10:18:57.237298Z'
  support: supports
  summary: Direct workbook-cell inspection identifies Hi-SA2, mYlPyc and EcFum in
    Hi-SA0, with this-study attribution. Main Results instead describes YlPyc and
    YlFum localized in Hi-SA2. The record preserves this description conflict without
    reconstructing a genotype. SI Table 2 is fumarate-reductase screening; the separate
    Data 2 workbook is the strain list.
- evidence_id: volumes-medium-controls
  kind: primary_source
  reference: https://www.nature.com/articles/s41467-023-44245-4
  locator: Methods, Strains and media formulation paragraph; both complete Fed-batch
    fermentation in bioreactors paragraphs; Results modified-CM1 production paragraphs
  accessed_at: '2026-12-13T10:18:57.237298Z'
  support: supports
  summary: Methods names 5-L and 50-L production vessels. For the larger culture,
    34 L CM1 is present before the separately stated 5% seed addition. Seed flask
    amounts are distinct; no small-culture liquid volume or new working total follows.
    CM1 salts and corn-steep-powder selection, 60–80 g/L small-culture glucose and
    60 g/L larger-culture glucose, different seed histories, 400/300 rpm, 1/0.5 vvm
    and feed thresholds/targets are correctly attributed. No alkali is added for pH
    control; final larger-culture pH 2.49 is source-reported.
- evidence_id: titers-large-figure
  kind: primary_source
  reference: https://www.nature.com/articles/s41467-023-44245-4
  locator: Results, Scaled-up SA production by Y. lipolytica Hi-SA2, consecutive production
    paragraphs; actual Figure 6a and caption
  accessed_at: '2026-12-13T10:18:57.237298Z'
  support: supports
  summary: Results reports 80.2 g/L for the selected 5-L modified-CM1 culture and
    maximum 111.9 g/L at 62 h for the 50-L culture. The separate 80.9 g/L YPD result
    is excluded. Actual Figure 6a was viewed; its caption defines mean ± s.e.m., n=3
    biologically independent samples, without independently establishing three complete
    reactor runs. No error interval is calculated or digitized. Figure 6b recovery
    is excluded.
- evidence_id: small-figure
  kind: primary_source
  reference: https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-44245-4/MediaObjects/41467_2023_44245_MOESM1_ESM.pdf
  locator: Supplementary Information PDF page 14, actual Supplementary Figure 13 and
    caption
  accessed_at: '2026-12-13T10:18:57.237298Z'
  support: supports
  summary: Direct original-page rendering confirms Hi-SA2 in a 5-L bioreactor with
    modified CM1 and a final 48-h sample. The caption defines mean ± s.e.m., n=2 biologically
    independent samples. Visible bars are preserved as uncertainty context; no numerical
    interval is attached to the 80.2 g/L prose literal or derived from pixels.
- evidence_id: source-data
  kind: primary_source
  reference: https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-44245-4/MediaObjects/41467_2023_44245_MOESM9_ESM.xlsx
  locator: Source Data sheets Supplementary Fig. 13 and Fig. 6a, headers and final
    row 13; compare actual Supplementary Figure 13
  accessed_at: '2026-12-13T10:18:57.237298Z'
  support: supports
  summary: Direct XLSX XML inspection confirms A13=48 in the small-culture sheet with
    SA in B/C, and A13=62 in Fig. 6a with SA in B/C/D. No mean or uncertainty is recomputed.
    Small-culture D/E glucose headers and F/G OD600 headers conflict with corresponding
    plotted trajectories. The draft preserves that mismatch, restricts endpoint binding
    to SA/time columns and derives no glucose accounting, biomass or yield.
- evidence_id: assay
  kind: primary_source
  reference: https://www.nature.com/articles/s41467-023-44245-4
  locator: Methods, Analytical methods, first paragraph; distinct mitochondrial and
    recovery preparations
  accessed_at: '2026-12-13T10:18:57.237298Z'
  support: supports
  summary: Fermentation-broth metabolites are measured by HPLC with an Aminex HPX-87H
    column and refractive-index detector; extract solution is filtered through 0.22
    micrometre before analysis. No separate supernatant assignment or complete extraction-to-broth
    normalization is supplied. Preparations for mitochondrial assays or downstream
    recovery do not support a broader fraction claim.
- evidence_id: rights
  kind: primary_source
  reference: https://www.nature.com/articles/s41467-023-44245-4
  locator: Article citation and Rights and permissions; supplementary and Source Data
    links
  accessed_at: '2026-12-13T10:18:57.237298Z'
  support: supports
  summary: Cui et al. (2023), DOI 10.1038/s41467-023-44245-4, article attribution
    and CC BY 4.0 were directly verified, including the third-party credit caveat.
    The selected linked figure/data entries show no different credit.
- evidence_id: canonical-history
  kind: record_content
  reference: data/scale_transfers/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer.yaml
  locator: Entire current record and history/records/yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer/2026-12-13T103211Z-codex-researcher-f2f0cf.yaml
  accessed_at: '2026-12-13T10:35:22.969725Z'
  support: supports
  summary: Current canonical SHA256 0613f32757e28bdebd6caaf0895db0c014537a9a5bb3f108eb9f360a26d1bcb1
    has scientific content exactly equal to the independently reviewed frozen draft
    63f2cab227b2f2d91a8e428f76c77389fb49deaed842faaebe81735cb491e6f9. Only the sole
    CREATE event is added. The sidecar identifies this exact target, timestamp 2026-12-13T10:32:11Z,
    AI actor codex-researcher, GPT-Rosalind and Codex. All five quantity objects and
    every limitation are unchanged.
- evidence_id: native-log
  kind: validation
  reference: .temp/oa-20261213/review-hisa2-native.log
  locator: Complete direct native-validator output
  accessed_at: '2026-12-13T10:35:22.969725Z'
  support: supports
  summary: Reviewer directly ran UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech
    validate; exit 0 validated twenty current records, including this canonical target
    and its actual CREATE history.
  snapshot_sha256: 3e5748b0076ec0b242df567e5449e54dc89765201ecb90879820997c2283a9a5
- evidence_id: full-log
  kind: validation
  reference: .temp/oa-20261213/check-next-six-20.log
  locator: Complete root execution log
  accessed_at: '2026-12-13T10:35:22.969725Z'
  support: supports
  summary: 'Root reported actual terminal exit 0. Reviewer inspected the completed
    log: lint passed, twenty records validated, 231 tests passed, three skipped and
    seven subtests passed in 18.60 s. This execution belongs to root.'
  snapshot_sha256: 7e6637e21f2095ba16fc992946e2df2b5b3fc9df1d413d84200cf2d39ef65fcb
- evidence_id: vendored-log
  kind: validation
  reference: .temp/oa-20261213/check-vendored-next-six-20.log
  locator: Complete root execution log
  accessed_at: '2026-12-13T10:35:22.969725Z'
  support: supports
  summary: Root reported actual terminal exit 0. Reviewer inspected the completed
    log confirming twenty-two governed artifacts match the pinned revision.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
assessments:
- assessment_id: identity
  area: identity
  topic: Reported strain and unresolved genotype description
  outcome: supported
  summary: Exact Hi-SA2 identity is supported; source genotype conflict is preserved
    without accession or pathway remapping.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - identity
  - genotype-source-boundary
- assessment_id: volumes
  area: quantity
  topic: Three volume literals and production-medium boundaries
  outcome: supported
  summary: Nominal 5/50 L and 34 L initial medium are correctly distinguished. Seed
    amounts are not combined into an unreported liquid total; modified-CM1 and YPD
    arms remain separate.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - volumes-medium-controls
- assessment_id: titers
  area: quantity
  topic: Two observed titers and endpoint assignments
  outcome: supported
  summary: 80.2 and 111.9 g/L retain the selected modified-CM1 arms and 48/62 h times.
    Sample counts and mean ± s.e.m. are retained without inferring complete reactor
    replication or numeric uncertainty.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - titers-large-figure
  - small-figure
  - source-data
- assessment_id: assay
  area: evidence
  topic: Filtered fermentation extract and reported mass concentration
  outcome: supported
  summary: HPLC supports the source titer designation with explicit fraction/normalization
    gaps. No recovery or mitochondrial fraction is borrowed.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - assay
- assessment_id: comparison
  area: scope
  topic: Observed transfer with unestablished matched comparison
  outcome: supported
  summary: Explicit actual source transfer supports OBSERVED_SCALE_TRANSFER; differing
    feed, seed, control and sampling contexts support NOT_ESTABLISHED matched quantitative
    comparability. No scale-only causality, ratio, yield or productivity is added.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - volumes-medium-controls
  - titers-large-figure
  - small-figure
  - source-data
- assessment_id: conflicts
  area: consistency
  topic: Source-data and genotype conflicts retained
  outcome: supported
  summary: Both conflicts remain scoped and do not supply invented measurements or
    repaired identities. Excluded arms and downstream content are not imported.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - genotype-source-boundary
  - source-data
  - titers-large-figure
- assessment_id: provenance
  area: provenance
  topic: Primary attribution and actual canonical CREATE
  outcome: supported
  summary: Rights and citations are supported. Current record and CREATE sidecar have
    exact captured hashes and pass fresh native validation.
  target_ids:
  - ScaleupMech:yarrowia-lipolytica-hi-sa2-succinic-acid-scale-transfer
  evidence_ids:
  - rights
  - canonical-history
  - native-log
findings: []
actions: []
limitations:
- This is source-faithfulness review, not experimental reproduction, raw-data validation,
  independent taxonomy resolution or proof of the study’s metabolic mechanisms.
- Primary evidence was inspected during the stated preliminary review; access times
  are retained rather than falsely describing all source reads as new. Current canonical
  science is identical and the actual new CREATE history was inspected.
- The source genotype descriptions and small-culture glucose/OD600 workbook columns
  conflict. No raw labels, genotype, yield accounting or biomass endpoint is repaired.
- 48 h and 62 h differ. Figure-caption biological samples do not independently establish
  complete reactor replicates. No numerical mean, uncertainty, ratio or unit conversion
  was calculated.
- Working/final liquid volumes, small-culture initial medium and detailed assay recovery
  remain unreported or unestablished in the selected evidence. Method-stated six-hour
  sampling is not promoted to a uniform observed plotting schedule.
- No gene/module mechanism assertion requires an iModulonDB cross-check; source-specific
  construct-description conflict is retained without database mapping. No verified
  PISCES resource or exhaustive resource absence is claimed.
- Full/vendored exits were observed by root and logs inspected here; fresh native
  validation was executed by this reviewer. Three full-suite tests were skipped. Scientific
  scope is this record only; future exact-head/hosted assessment remains separate.
- No source file, library operation, canonical record/history edit or Git/GitHub mutation
  was performed by this reviewer. Source-byte evidence from prior in-memory reads
  is not a shared-library publication claim.
notes:
- The preliminary private assessment is .temp/oa-20261213/review-hisa2-draft-initial.json
  and had no findings. It is evidence-work history, not a canonical finding predecessor.
- Root will separately audit this newly authored review artifact; this report does
  not claim that future independent audit has occurred.
- Initial private content validation required UTC Z spelling rather than equivalent
  +00:00 offsets; timestamps were normalized before save without changing their instants
  or any canonical input.
links:
- https://www.nature.com/articles/s41467-023-44245-4
- https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-44245-4/MediaObjects/41467_2023_44245_MOESM1_ESM.pdf
- https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-44245-4/MediaObjects/41467_2023_44245_MOESM5_ESM.xlsx
- https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-44245-4/MediaObjects/41467_2023_44245_MOESM9_ESM.xlsx
- https://creativecommons.org/licenses/by/4.0/
tags:
- independent
- scientific-review
- observed-scale-transfer
- source-conflicts
- canonical-create
```
