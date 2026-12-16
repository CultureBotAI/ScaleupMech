# Independent source review of Candida glabrata 4H2 pyruvic-acid scale transfer

- Review: 20261213T085316Z-4h2-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T08:51:13Z
- Finished UTC: 2026-12-13T08:53:16Z
- Reviewer: Codex subagent /root/review_yanglinensis (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The canonical 4H2 record is source-supported with no confirmed findings. It preserves producer-versus-parent identity, nominal and working volumes, the seed-only role of spent-yeast powder, exact outcomes and source-calculated metrics. Different durations, yield accounting limits and the 60-versus-72-h agitation discrepancy remain explicit. Fresh native validation passed for six records. The parent-run full suite and vendored gate completed successfully and their logs were inspected.

## Scope And Provenance

The complete canonical 4H2 record and its CREATE history, including two observed conditions, ten measurements, three comparisons, all unique evidence and scoped exclusions.

Selection: Exact requested record; every scientific field and native history entry reviewed, without sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ce512aba6bfe343166ab03f97a97f320c07b48c5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer | data/scale_transfers/candida-glabrata-4h2-pyruvic-acid-scale-transfer.yaml | maintained | Candida glabrata 4H2 pyruvic acid production in 5- and 50-L bioreactors |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native closed schema, reference and history validation | passed | True | ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer | Reviewer-run native validation exited 0 and validated six current records, including 4H2 and its CREATE history. |
| Applied record versus frozen independently reviewed draft | passed | True | ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer | Parsed JSON equality for every field except curation_history passed. The only added content is the inspected native CREATE history; no scientific drift occurred during application. |
| Full native lint and test suite | passed | True | ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer | Parent-run just check completed with exit 0: lint passed, six records validated, 231 tests passed, 3 skipped and 7 subtests passed in 22.12 s. The reviewer read the complete retained log. |
| Vendored governance integrity | passed | True | ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer | Parent-run just check-vendored completed with exit 0; the reviewer read the complete log confirming all 22 governed artifacts match the pinned revision. |

## Scientific And Domain Assessments

### Producer strain versus parent accession

identity: supported. Targets: ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer.

The source strain label is retained exactly. The parent collection identifier is neither assigned to 4H2 nor turned into an inferred taxonomy mapping.

### Reported volume categories

quantity: supported. Targets: ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer.

Nominal capacity and explicit working volume are separate observations. No volume is manufactured from inoculation percentage or seed-flask medium.

### Seed nitrogen and production-medium attribution

scope: supported. Targets: ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer.

Powder is scoped to seed preparation; selected 5-L optimization and incomplete separate 50-L recipe reporting remain visible. Magnesium salt-versus-ion notation is not converted.

### Exact endpoint values and periods

quantity: supported. Targets: ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer.

All selected Table 3 literals, units and 70/95-h contexts match. Biomass values use their separate exact locations and retain their distinct sampling limits.

### Observed concentration versus calculated summaries

representation: supported. Targets: ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer.

HPLC titer is observed; source yield, productivity, glucose-consumption summaries and OD-derived biomass retain calculation status. No new ratio or denominator accounting is invented.

### Explicit source comparison with operating differences

evidence: supported. Targets: ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer.

The three comparisons reference actual condition and endpoint IDs and the explicit source comparison. Changed duration and controls prevent claims of equal-time, statistical-equivalence or scale-only effects.

### Reported late agitation timing

consistency: supported. Targets: ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer.

The discrepancy is faithfully preserved in the 50-L condition and limitations rather than silently selecting one source statement.

### Boundaries of the observed scale-transfer claim

scope: supported. Targets: ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer.

Alternative result arms and future feed strategies remain separate; no external process or economic equivalence is inferred.

### Primary attribution and native CREATE history

provenance: supported. Targets: ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer.

CC BY 4.0 source attribution, DOI/PMCID identity and native ai_agent CREATE history are consistent. Source acquisition/publication status is not inferred from article availability.

### Closed shape and history integrity

schema: supported. Targets: ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer.

The fresh native validator passed for all six current records, including the reviewed 4H2 target and its sole CREATE history. This is deterministic evidence, separate from source support.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-identity | https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/; Materials and methods: Microorganisms | supports | The experimental strain is C. glabrata 4H2, a four-vitamin-auxotrophic mutant derived from parental CCTCC M202019. The parent accession is not assigned to the mutant. |
| source-volumes | https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/; Materials and methods: Scale-up biomass fermentation in a 5 L bioreactor and in a 50 L bioreactor | supports | Methods separately report 5 and 50 L bioreactors and working volumes of 3 and 30 L. Seed-flask medium and percentage inoculation are distinct contextual quantities. |
| source-medium | https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/; Methods: Medium and culture conditions; Preparation of spent yeast cell dry powder; Results: Optimization of the medium formula to promote the pyruvic acid production; Table 2 | supports | Powder supplies seed-medium nitrogen. The selected 5-L optimization uses the reported powder, vitamin and magnesium settings. The record preserves the salt/ion label ambiguity and does not claim a separately restated complete 50-L optimized recipe. |
| source-table3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/; Table 3, final two columns labelled spent yeast cell dry powder by 5 L bioreactor and by 50 L bioreactor | supports | The selected columns give 70/95 h; consumption 113/107 g/L; production 63.4/65.1 g/L; yield 0.59/0.61 g/g; productivity 0.91/0.69 g/L/h. Column identities and row units match the retained quantities. |
| source-analytical | https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/; Materials and methods: Analytical method; Table 3 row labels | supports | HPLC measures pyruvic acid and a biosensor measures glucose. DCW is calculated from OD660 with the stated conversion equation. Table 3 names glucose as yield substrate; its reported yields and consumption are separate entries without an explicit accounting formula. |
| source-biomass | https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/; Table 2, 1.2-g/L addition row; Results: Optimization of the medium formula, Mg2+ paragraph; Results: Scale-up of pyruvic acid production in a 50 L fermenter | supports | The 5-L optimized row reports 19.7 g/L DCW without a separately specified sampling instant. The 50-L prose explicitly reports 17.7 g/L at fermentation end. Both retain OD-derived calculation scope. |
| source-comparison | https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/; Results: Scale-up of pyruvic acid production in a 50 L fermenter, first paragraph; Table 3 | supports | The authors explicitly compare the 50-L result with 5 L, describing increased titer and yield and decreased productivity. Different durations and changed controls remain visible; the source does not establish an isolated scale effect. |
| source-agitation | https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/; Methods: Scale-up biomass fermentation, final sentence; Figure 5 caption; 50-L Results first paragraph | supports | Methods and Figure 5 place the late agitation transition at 60 h; the Results text says 72 h. The canonical condition and limitations preserve this discrepancy. |
| source-exclusions | https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/; Earlier Results shake-flask/soy-peptone comparisons; 50-L Discussion final paragraphs | supports | Earlier alternative nitrogen-source and unoptimized arms are distinct from the selected pair. Fed-batch strategies and powder feeding are future proposals here, not observations assigned to these conditions. |
| source-license | https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/; Article front matter, copyright and Creative Commons licence; XML article identifiers and permissions | supports | Primary metadata confirms DOI 10.1186/s40643-022-00593-5, PMCID PMC10991669, PMID 38647593, © The Author(s) 2022 and CC BY 4.0. |
| canonical-record | data/scale_transfers/candida-glabrata-4h2-pyruvic-acid-scale-transfer.yaml; Complete canonical record: both conditions, ten measurements, three comparisons, evidence, limitations, research gaps and curation_history | supports | All scientific fields exactly match the independently reviewed frozen draft ba6a628b69337d97c00d4913a286357ddc4323016ef1e58d4ad536577236654d. Native application only adds CREATE history. Canonical record SHA-256 is 688540589f044bd8e633af2d7dd44f41aa9a84600c7e79efe56ef213b3688a5e. |
| native-history | history/records/candida-glabrata-4h2-pyruvic-acid-scale-transfer/2026-12-13T085050Z-codex-discover-yeast-fungal-47e42b.yaml; Entire CREATE sidecar and canonical record link | supports | CREATE at 2026-12-13T08:50:50Z identifies codex-discover-yeast-fungal as ai_agent, GPT-Rosalind, using Codex, and points to the correct record. This reviewer did not author the record or history. |
| native-validation | .temp/oa-20261213/review-4h2-canonical-native.log; Complete reviewer-run command output | supports | UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate exited 0 and reported Validated 6 scale-transfer records, including the applied 4H2 record and its CREATE history. |
| full-suite-log | .temp/oa-20261213/check-batch2-final.log; Complete retained command output; terminal exit 0 observed by parent in sessions 36487/7379 and reported to reviewer | supports | Parent-run just check completed with exit 0: lint passed, six records validated, 231 tests passed, 3 skipped and 7 subtests passed in 22.12 s. The reviewer read the complete retained log. |
| vendored-log | .temp/oa-20261213/check-vendored-batch2-final.log; Complete retained command output; terminal exit 0 observed by parent in sessions 36487/7379 and reported to reviewer | supports | Parent-run just check-vendored completed with exit 0; the reviewer read the complete log confirming all 22 governed artifacts match the pinned revision. |

## Limits And Additional Notes

- This review checks source-faithful curation, not reproducibility of the underlying experiment, raw data, statistical testing or assay calibration.
- Source duration and operating controls differ between scales; yield denominator accounting, productivity formula, selected-value uncertainty and replicate counts are not fully specified. The target retains these limits.
- The source disagrees on the late agitation-transition time. The 5-L biomass summary lacks a separately stated sampling instant; the 50-L biomass is explicitly a final value.
- No figure digitization, new ratios, unit conversion or inferred working-volume calculation was performed.
- The residual-vitamin supplement and earlier cited publications were not read for this review; none of their additional results are imported.
- The current six-record native validation and parent-run full-suite/vendored passes are deterministic integration evidence, not independent scientific assessment of the other five records or certification of a future PR head.
- The primary XML was read from the parent-acquired external coordination cache. This report makes no claim of successful shared-library Drive publication.
- The full-suite and vendored exit codes were observed by the parent, while this reviewer inspected the complete logs. Three tests were skipped; the reviewer-run native validator is separately identified.
- The independently reviewed draft is retained at .temp/oa-20261213/candida-glabrata-4h2-pyruvic-acid-scale-transfer.json, with preliminary observations in review-4h2-draft-initial.json. Those scratch files are not immutable canonical review bundles.
- iModulonDB is not applicable to this strain-level cultivation record: no transcriptomic membership or regulator-mechanism claim is curated.
- HEAD remained ce512aba6bfe343166ab03f97a97f320c07b48c5 during capture. source.state working_tree binds the actual applied record bytes rather than claiming the prospective record was committed at that head.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T085316Z-4h2-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent source review of Candida glabrata 4H2 pyruvic-acid scale transfer
started_at: '2026-12-13T08:51:13Z'
finished_at: '2026-12-13T08:53:16Z'
reviewer:
  identity: Codex subagent /root/review_yanglinensis
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The reviewer did not author or edit this scientific record,
    draft, history or evidence ledger. It independently read publisher and PMC full
    text, Tables 2 and 3 and the analytical and scale-up context, then compared the
    applied record with the frozen draft and rechecked primary XML. The reviewer authors
    this review artifact; independent audit of the artifact is separate.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The canonical 4H2 record is source-supported with no confirmed findings.
  It preserves producer-versus-parent identity, nominal and working volumes, the seed-only
  role of spent-yeast powder, exact outcomes and source-calculated metrics. Different
  durations, yield accounting limits and the 60-versus-72-h agitation discrepancy
  remain explicit. Fresh native validation passed for six records. The parent-run
  full suite and vendored gate completed successfully and their logs were inspected.
source:
  git_revision: ce512aba6bfe343166ab03f97a97f320c07b48c5
  state: working_tree
  inputs:
  - path: data/scale_transfers/candida-glabrata-4h2-pyruvic-acid-scale-transfer.yaml
    sha256: 688540589f044bd8e633af2d7dd44f41aa9a84600c7e79efe56ef213b3688a5e
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/candida-glabrata-4h2-pyruvic-acid-scale-transfer/2026-12-13T085050Z-codex-discover-yeast-fungal-47e42b.yaml
    sha256: f8615b6e2de6b5c34923020cb2339a6b757a834bd55a7da3bbc3b81d4530d723
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: The complete canonical 4H2 record and its CREATE history, including
    two observed conditions, ten measurements, three comparisons, all unique evidence
    and scoped exclusions.
  selection: Exact requested record; every scientific field and native history entry
    reviewed, without sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  exclusions:
  - target: Other strains, earlier soy-peptone/unoptimized/shake-flask result arms
      and future feed proposals
    reason: Read to establish boundaries but not imported into the selected observed
      scale pair.
  - target: Supplementary residual-vitamin data and earlier cited method publications
    reason: No residual-vitamin quantities or new claims about those methods are curated
      in this record.
  - target: Other canonical records and the eventual pushed PR head
    reason: Full-corpus deterministic validation is not a scientific review of other
      records; exact-head PR review remains separate.
targets:
- target_id: ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  path: data/scale_transfers/candida-glabrata-4h2-pyruvic-acid-scale-transfer.yaml
  label: Candida glabrata 4H2 pyruvic acid production in 5- and 50-L bioreactors
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/candida-glabrata-4h2-pyruvic-acid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: native-validate
  name: Native closed schema, reference and history validation
  status: passed
  required: true
  summary: Reviewer-run native validation exited 0 and validated six current records,
    including 4H2 and its CREATE history.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  command: UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - native-validation
- check_id: draft-application
  name: Applied record versus frozen independently reviewed draft
  status: passed
  required: true
  summary: Parsed JSON equality for every field except curation_history passed. The
    only added content is the inspected native CREATE history; no scientific drift
    occurred during application.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  evidence_ids:
  - canonical-record
  - native-history
- check_id: full-suite
  name: Full native lint and test suite
  status: passed
  required: true
  summary: 'Parent-run just check completed with exit 0: lint passed, six records
    validated, 231 tests passed, 3 skipped and 7 subtests passed in 22.12 s. The reviewer
    read the complete retained log.'
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  command: just check
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - full-suite-log
  scope_note: Parent observed terminal exit; reviewer inspected retained output. A
    branch integration gate does not establish primary-source support.
- check_id: vendored
  name: Vendored governance integrity
  status: passed
  required: true
  summary: Parent-run just check-vendored completed with exit 0; the reviewer read
    the complete log confirming all 22 governed artifacts match the pinned revision.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - vendored-log
  scope_note: Parent observed terminal exit; reviewer inspected retained output. A
    branch integration gate does not establish primary-source support.
evidence:
- evidence_id: source-identity
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/
  locator: 'Materials and methods: Microorganisms'
  accessed_at: '2026-12-13T08:52:53Z'
  support: supports
  summary: The experimental strain is C. glabrata 4H2, a four-vitamin-auxotrophic
    mutant derived from parental CCTCC M202019. The parent accession is not assigned
    to the mutant.
  snapshot_sha256: 366a937febeab618cc25a120883112e73c2d808ffe339e44f4050fff3c184472
- evidence_id: source-volumes
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/
  locator: 'Materials and methods: Scale-up biomass fermentation in a 5 L bioreactor
    and in a 50 L bioreactor'
  accessed_at: '2026-12-13T08:52:53Z'
  support: supports
  summary: Methods separately report 5 and 50 L bioreactors and working volumes of
    3 and 30 L. Seed-flask medium and percentage inoculation are distinct contextual
    quantities.
  snapshot_sha256: 366a937febeab618cc25a120883112e73c2d808ffe339e44f4050fff3c184472
- evidence_id: source-medium
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/
  locator: 'Methods: Medium and culture conditions; Preparation of spent yeast cell
    dry powder; Results: Optimization of the medium formula to promote the pyruvic
    acid production; Table 2'
  accessed_at: '2026-12-13T08:52:53Z'
  support: supports
  summary: Powder supplies seed-medium nitrogen. The selected 5-L optimization uses
    the reported powder, vitamin and magnesium settings. The record preserves the
    salt/ion label ambiguity and does not claim a separately restated complete 50-L
    optimized recipe.
  snapshot_sha256: 366a937febeab618cc25a120883112e73c2d808ffe339e44f4050fff3c184472
- evidence_id: source-table3
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/
  locator: Table 3, final two columns labelled spent yeast cell dry powder by 5 L
    bioreactor and by 50 L bioreactor
  accessed_at: '2026-12-13T08:52:53Z'
  support: supports
  summary: The selected columns give 70/95 h; consumption 113/107 g/L; production
    63.4/65.1 g/L; yield 0.59/0.61 g/g; productivity 0.91/0.69 g/L/h. Column identities
    and row units match the retained quantities.
  snapshot_sha256: 366a937febeab618cc25a120883112e73c2d808ffe339e44f4050fff3c184472
- evidence_id: source-analytical
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/
  locator: 'Materials and methods: Analytical method; Table 3 row labels'
  accessed_at: '2026-12-13T08:52:53Z'
  support: supports
  summary: HPLC measures pyruvic acid and a biosensor measures glucose. DCW is calculated
    from OD660 with the stated conversion equation. Table 3 names glucose as yield
    substrate; its reported yields and consumption are separate entries without an
    explicit accounting formula.
  snapshot_sha256: 366a937febeab618cc25a120883112e73c2d808ffe339e44f4050fff3c184472
- evidence_id: source-biomass
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/
  locator: 'Table 2, 1.2-g/L addition row; Results: Optimization of the medium formula,
    Mg2+ paragraph; Results: Scale-up of pyruvic acid production in a 50 L fermenter'
  accessed_at: '2026-12-13T08:52:53Z'
  support: supports
  summary: The 5-L optimized row reports 19.7 g/L DCW without a separately specified
    sampling instant. The 50-L prose explicitly reports 17.7 g/L at fermentation end.
    Both retain OD-derived calculation scope.
  snapshot_sha256: 366a937febeab618cc25a120883112e73c2d808ffe339e44f4050fff3c184472
- evidence_id: source-comparison
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/
  locator: 'Results: Scale-up of pyruvic acid production in a 50 L fermenter, first
    paragraph; Table 3'
  accessed_at: '2026-12-13T08:52:53Z'
  support: supports
  summary: The authors explicitly compare the 50-L result with 5 L, describing increased
    titer and yield and decreased productivity. Different durations and changed controls
    remain visible; the source does not establish an isolated scale effect.
  snapshot_sha256: 366a937febeab618cc25a120883112e73c2d808ffe339e44f4050fff3c184472
- evidence_id: source-agitation
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/
  locator: 'Methods: Scale-up biomass fermentation, final sentence; Figure 5 caption;
    50-L Results first paragraph'
  accessed_at: '2026-12-13T08:52:53Z'
  support: supports
  summary: Methods and Figure 5 place the late agitation transition at 60 h; the Results
    text says 72 h. The canonical condition and limitations preserve this discrepancy.
  snapshot_sha256: 366a937febeab618cc25a120883112e73c2d808ffe339e44f4050fff3c184472
- evidence_id: source-exclusions
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/
  locator: Earlier Results shake-flask/soy-peptone comparisons; 50-L Discussion final
    paragraphs
  accessed_at: '2026-12-13T08:52:53Z'
  support: supports
  summary: Earlier alternative nitrogen-source and unoptimized arms are distinct from
    the selected pair. Fed-batch strategies and powder feeding are future proposals
    here, not observations assigned to these conditions.
  snapshot_sha256: 366a937febeab618cc25a120883112e73c2d808ffe339e44f4050fff3c184472
- evidence_id: source-license
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/
  locator: Article front matter, copyright and Creative Commons licence; XML article
    identifiers and permissions
  accessed_at: '2026-12-13T08:52:53Z'
  support: supports
  summary: Primary metadata confirms DOI 10.1186/s40643-022-00593-5, PMCID PMC10991669,
    PMID 38647593, © The Author(s) 2022 and CC BY 4.0.
  snapshot_sha256: 366a937febeab618cc25a120883112e73c2d808ffe339e44f4050fff3c184472
- evidence_id: canonical-record
  kind: record_content
  reference: data/scale_transfers/candida-glabrata-4h2-pyruvic-acid-scale-transfer.yaml
  locator: 'Complete canonical record: both conditions, ten measurements, three comparisons,
    evidence, limitations, research gaps and curation_history'
  accessed_at: '2026-12-13T08:52:53Z'
  support: supports
  summary: All scientific fields exactly match the independently reviewed frozen draft
    ba6a628b69337d97c00d4913a286357ddc4323016ef1e58d4ad536577236654d. Native application
    only adds CREATE history. Canonical record SHA-256 is 688540589f044bd8e633af2d7dd44f41aa9a84600c7e79efe56ef213b3688a5e.
  snapshot_sha256: 688540589f044bd8e633af2d7dd44f41aa9a84600c7e79efe56ef213b3688a5e
- evidence_id: native-history
  kind: record_content
  reference: history/records/candida-glabrata-4h2-pyruvic-acid-scale-transfer/2026-12-13T085050Z-codex-discover-yeast-fungal-47e42b.yaml
  locator: Entire CREATE sidecar and canonical record link
  accessed_at: '2026-12-13T08:52:53Z'
  support: supports
  summary: CREATE at 2026-12-13T08:50:50Z identifies codex-discover-yeast-fungal as
    ai_agent, GPT-Rosalind, using Codex, and points to the correct record. This reviewer
    did not author the record or history.
- evidence_id: native-validation
  kind: validation
  reference: .temp/oa-20261213/review-4h2-canonical-native.log
  locator: Complete reviewer-run command output
  accessed_at: '2026-12-13T08:52:53Z'
  support: supports
  summary: UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate exited
    0 and reported Validated 6 scale-transfer records, including the applied 4H2 record
    and its CREATE history.
  snapshot_sha256: 33650635e077d76ddfddb058665f258d61e2fbec5f45806c9bb45462219cfeb0
- evidence_id: full-suite-log
  kind: validation
  reference: .temp/oa-20261213/check-batch2-final.log
  locator: Complete retained command output; terminal exit 0 observed by parent in
    sessions 36487/7379 and reported to reviewer
  accessed_at: '2026-12-13T08:53:16Z'
  support: supports
  summary: 'Parent-run just check completed with exit 0: lint passed, six records
    validated, 231 tests passed, 3 skipped and 7 subtests passed in 22.12 s. The reviewer
    read the complete retained log.'
  snapshot_sha256: dfc72a0e441ac25748c2952b0e2bad8e92a5ff7cfcf3380f209431c2d630a65f
- evidence_id: vendored-log
  kind: validation
  reference: .temp/oa-20261213/check-vendored-batch2-final.log
  locator: Complete retained command output; terminal exit 0 observed by parent in
    sessions 36487/7379 and reported to reviewer
  accessed_at: '2026-12-13T08:53:16Z'
  support: supports
  summary: Parent-run just check-vendored completed with exit 0; the reviewer read
    the complete log confirming all 22 governed artifacts match the pinned revision.
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
assessments:
- assessment_id: identity
  area: identity
  topic: Producer strain versus parent accession
  outcome: supported
  summary: The source strain label is retained exactly. The parent collection identifier
    is neither assigned to 4H2 nor turned into an inferred taxonomy mapping.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  evidence_ids:
  - source-identity
  - canonical-record
- assessment_id: volumes
  area: quantity
  topic: Reported volume categories
  outcome: supported
  summary: Nominal capacity and explicit working volume are separate observations.
    No volume is manufactured from inoculation percentage or seed-flask medium.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  evidence_ids:
  - source-volumes
  - canonical-record
- assessment_id: media
  area: scope
  topic: Seed nitrogen and production-medium attribution
  outcome: supported
  summary: Powder is scoped to seed preparation; selected 5-L optimization and incomplete
    separate 50-L recipe reporting remain visible. Magnesium salt-versus-ion notation
    is not converted.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  evidence_ids:
  - source-medium
  - canonical-record
- assessment_id: quantities
  area: quantity
  topic: Exact endpoint values and periods
  outcome: supported
  summary: All selected Table 3 literals, units and 70/95-h contexts match. Biomass
    values use their separate exact locations and retain their distinct sampling limits.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  evidence_ids:
  - source-table3
  - source-biomass
  - canonical-record
- assessment_id: evidence-levels
  area: representation
  topic: Observed concentration versus calculated summaries
  outcome: supported
  summary: HPLC titer is observed; source yield, productivity, glucose-consumption
    summaries and OD-derived biomass retain calculation status. No new ratio or denominator
    accounting is invented.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  evidence_ids:
  - source-analytical
  - source-table3
  - source-biomass
  - canonical-record
- assessment_id: comparability
  area: evidence
  topic: Explicit source comparison with operating differences
  outcome: supported
  summary: The three comparisons reference actual condition and endpoint IDs and the
    explicit source comparison. Changed duration and controls prevent claims of equal-time,
    statistical-equivalence or scale-only effects.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  evidence_ids:
  - source-comparison
  - source-table3
  - canonical-record
- assessment_id: agitation-conflict
  area: consistency
  topic: Reported late agitation timing
  outcome: supported
  summary: The discrepancy is faithfully preserved in the 50-L condition and limitations
    rather than silently selecting one source statement.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  evidence_ids:
  - source-agitation
  - canonical-record
- assessment_id: exclusions
  area: scope
  topic: Boundaries of the observed scale-transfer claim
  outcome: supported
  summary: Alternative result arms and future feed strategies remain separate; no
    external process or economic equivalence is inferred.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  evidence_ids:
  - source-exclusions
  - canonical-record
- assessment_id: provenance
  area: provenance
  topic: Primary attribution and native CREATE history
  outcome: supported
  summary: CC BY 4.0 source attribution, DOI/PMCID identity and native ai_agent CREATE
    history are consistent. Source acquisition/publication status is not inferred
    from article availability.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  evidence_ids:
  - source-license
  - native-history
  - canonical-record
- assessment_id: validation
  area: schema
  topic: Closed shape and history integrity
  outcome: supported
  summary: The fresh native validator passed for all six current records, including
    the reviewed 4H2 target and its sole CREATE history. This is deterministic evidence,
    separate from source support.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  evidence_ids:
  - native-validation
  - native-history
  - canonical-record
findings: []
actions: []
limitations:
- This review checks source-faithful curation, not reproducibility of the underlying
  experiment, raw data, statistical testing or assay calibration.
- Source duration and operating controls differ between scales; yield denominator
  accounting, productivity formula, selected-value uncertainty and replicate counts
  are not fully specified. The target retains these limits.
- The source disagrees on the late agitation-transition time. The 5-L biomass summary
  lacks a separately stated sampling instant; the 50-L biomass is explicitly a final
  value.
- No figure digitization, new ratios, unit conversion or inferred working-volume calculation
  was performed.
- The residual-vitamin supplement and earlier cited publications were not read for
  this review; none of their additional results are imported.
- The current six-record native validation and parent-run full-suite/vendored passes
  are deterministic integration evidence, not independent scientific assessment of
  the other five records or certification of a future PR head.
- The primary XML was read from the parent-acquired external coordination cache. This
  report makes no claim of successful shared-library Drive publication.
- The full-suite and vendored exit codes were observed by the parent, while this reviewer
  inspected the complete logs. Three tests were skipped; the reviewer-run native validator
  is separately identified.
notes:
- The independently reviewed draft is retained at .temp/oa-20261213/candida-glabrata-4h2-pyruvic-acid-scale-transfer.json,
  with preliminary observations in review-4h2-draft-initial.json. Those scratch files
  are not immutable canonical review bundles.
- 'iModulonDB is not applicable to this strain-level cultivation record: no transcriptomic
  membership or regulator-mechanism claim is curated.'
- HEAD remained ce512aba6bfe343166ab03f97a97f320c07b48c5 during capture. source.state
  working_tree binds the actual applied record bytes rather than claiming the prospective
  record was committed at that head.
links:
- https://doi.org/10.1186/s40643-022-00593-5
- https://pmc.ncbi.nlm.nih.gov/articles/PMC10991669/
tags:
- independent-review
- scale-transfer
- seed-medium-scope
- source-calculations
```
