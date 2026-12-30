# Final checked independent review of BL21 isoprene scale transfer

- Review: 20261213T013339Z-ecoli-final-checks
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T01:33:39Z
- Finished UTC: 2026-12-13T01:33:39Z
- Reviewer: Codex subagent /root/discover_yeast_fungal (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The corrected BL21 two-vector scale-transfer record passes independent source review with explicit limitations. ECOLI-001 remains resolved, and fresh full native and vendored checks passed after the correction.

## Scope And Provenance

Complete canonical BL21 two-vector isoprene record, its native history, both culture conditions, both retained Pmax measurements, comparison and excluded source claims.

Selection: Exact single-record independent review requested by the curator; no sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ce512aba6bfe343166ab03f97a97f320c07b48c5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:ecoli-bl21-isoprene-2020 | data/scale_transfers/ecoli-bl21-isoprene-2020.yaml | maintained | Escherichia coli BL21 two-vector isoprene production at 5-L and 300-L fermentor scales |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native closed schema, references and history validation | passed | True | ScaleupMech:ecoli-bl21-isoprene-2020 | Command exited 0 and reported Validated 3 scale-transfer records, including the unchanged E. coli target. |
| Full native lint and test suite | passed | True | ScaleupMech:ecoli-bl21-isoprene-2020 | Parent-executed just check completed after the qualifier EDIT: lint passed, 3 records validated, 231 tests passed, 3 skipped, 7 subtests passed. Parent confirmed process exit 0; reviewer inspected the retained log. |
| Vendored governance verification | passed | True | ScaleupMech:ecoli-bl21-isoprene-2020 | Parent-executed just check-vendored completed after the qualifier EDIT, exit 0; reviewer inspected the log confirming 22 governed artifacts match the pinned claw revision. |

## Scientific And Domain Assessments

### BL21 and plasmid-condition identity

identity: supported. Targets: ScaleupMech:ecoli-bl21-isoprene-2020.

The source-reported strain and two-vector condition are preserved without conflating BL21 (DE3), MG1655 or the single-vector experiments. No taxonomic or collection identifier is invented.

### Pmax literals, uncertainty and culture durations

quantity: supported. Targets: ScaleupMech:ecoli-bl21-isoprene-2020.

Both means, SD literals, units, source footnote and different culture durations match Table 3. The record avoids asserting matched timepoints or independent pilot-batch replication.

### Volume categories and medium reporting limits

representation: supported. Targets: ScaleupMech:ecoli-bl21-isoprene-2020.

Nominal reactor volumes remain distinct from unresolved initial and working volumes; the contradictory 100-L syntax and starting glycerol descriptions are preserved. Reported feed composition matches Methods.

### Observed transfer versus causal scale effect

evidence: supported. Targets: ScaleupMech:ecoli-bl21-isoprene-2020.

The paper explicitly compares the same two-vector BL21 condition across actual 5-L and 300-L runs. The record retains changed duration and oxygen strategy and avoids attributing the result to scale alone.

### Volatile-product titer semantics

quantity: supported. Targets: ScaleupMech:ecoli-bl21-isoprene-2020.

TITER is a faithful representation of the reported Pmax mass-per-volume endpoint when read with its gas-chromatographic basis and explicit unknown normalization volume; no liquid concentration or conversion is inferred.

### Disputed productivity and yield values

scope: supported. Targets: ScaleupMech:ecoli-bl21-isoprene-2020.

The limitations accurately identify table–prose conflicts. Omitting these disputed endpoints is explicit and does not imply improved productivity or yields at scale.

### Licence, history and external-link boundaries

provenance: supported. Targets: ScaleupMech:ecoli-bl21-isoprene-2020.

The source licence is CC BY 4.0; native CREATE history records agent authorship. No verified PISCES match is asserted and no external process payload is included.

### Closed schema and native history links

schema: supported. Targets: ScaleupMech:ecoli-bl21-isoprene-2020.

The full native validator passed for both current records including the reviewed E. coli record and its CREATE history.

### Qualification of the source-reported pilot oxygen observation

scope: supported. Targets: ScaleupMech:ecoli-bl21-isoprene-2020.

The revised 300-L description now preserves the source apparent-depletion qualification and correctly locates the associated data-not-shown observation; the Table 3 product data remain separate.

## Findings

### ECOLI-001: Preserve the apparent pilot oxygen-depletion qualifier

minor / resolved / confirmed; issue key: bl21-isoprene-pilot-oxygen-qualifier.

The preceding review found that the 300-L condition omitted the apparent qualifier from the source oxygen-depletion observation and lacked an exact evidence item. This review verifies the correction: source uncertainty and the accompanying productivity data-not-shown scope are retained, while the paired Table 3 Pmax data are unchanged.

Disposition: Inspected the revised canonical record and appended EDIT at 2026-12-13T01:31:21Z against the cached primary Results paragraph. The description and condition-level evidence now retain appeared and the data-not-shown limitation, with no change to the paired Pmax data. Fresh native validation passed. The final full native suite and vendored checks were subsequently inspected and passed; the record hash remains unchanged.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-identity | https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/; Materials and methods: Bacterial strains and plasmids; Table 1; Table 3 BL21 two-vector rows | supports | BL21 is distinct from BL21 (DE3), and the selected 5-L and 300-L rows both carry pTS-sPT-MVA and pS-NA. The prose spelling pTS-sPt-MVA is preserved as a source variant. |
| primary-quantities | https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/; Table 3, BL21 harboring pTS-sPT-MVA and pS-NA, 5 L and 300 L rows, Pmax and Culture time columns; footnote a | supports | The source reports 22.29 ± 0.24 g·L−1 for 54 h and 25.2 ± 0.15 g·L−1 for 72 h. Footnote a states mean ± SD and n = 3 per strain; it does not specify three independent 300-L batches. |
| primary-volume-medium | https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/; Materials and methods: Culture conditions | supports | The initial-medium sentence names a 5-L or 300-L fermentor before one 100-L value. The record preserves that ambiguity and nominal sizes without supplying working or final volumes. Initial glycerol has both 10 g·L−1 recipe and up-to-50 g·L−1 optimization wording. The 800 g·L−1 glycerol and 80 g·L−1 yeast-extract feed is explicit. |
| primary-oxygen-comparison | https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/; Materials and methods: Culture conditions; Results: Escherichia coli BL21 in 300-L fed-batch cultivation for isoprene production using the two-vector system; Discussion final two paragraphs | supports | The source explicitly advances the two-vector BL21 condition from 5 L to 300 L and describes oxygen supplementation. Its apparent depletion interval of 11.5–28 h and accompanying data-not-shown productivity observation are now retained in the canonical condition with a direct paragraph locator. |
| primary-assay | https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/; Materials and methods: Analytical methods; Table 3 Pmax column | supports | Isoprene is quantified by online gas chromatography. Pmax is reported in g·L−1, supporting a source-labelled product-titer endpoint while leaving the normalization volume unspecified. The record does not call it a measured liquid-broth concentration. |
| primary-exclusions | https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/; Table 3 Qp and yield columns; Results 5-L two-vector BL21 paragraph and 300-L subsection | supports | Table 3 gives 412.77 mg·L−1·h−1 for the two-vector BL21 5-L condition, while prose gives 714. Table 3 gives 350 for 300 L despite prose calling its Qp highest. Yield prose also differs from the table. The record excludes these disputed endpoints and retains explicit gaps. |
| primary-license | https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/; Article notes: copyright and linked licence | supports | The article identifies © 2020 The Authors, FEBS Press and John Wiley &amp; Sons Ltd, and links to Creative Commons Attribution 4.0. |
| record | data/scale_transfers/ecoli-bl21-isoprene-2020.yaml; Complete canonical record and linked CREATE history | supports | The full target was compared with the previously reviewed draft. Scientific changes are confined to the 300-L oxygen-description wording and its new exact evidence item; an ai_agent EDIT was appended. Both measurements, comparison and earlier CREATE history are unchanged. Current record SHA-256: 901aa31ec78c73e5ac0029ab29b7e128151b06ad30cea698f56a8082aa60c330. |
| native-validation | UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate; Observed command output on the canonical 3-record worktree | supports | Fresh native validation exited 0 and reported Validated 3 scale-transfer records after the oxygen-qualifier correction. |
| xml-confirmation | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7193156/fullTextXML; article-id DOI; Table 3 (feb412829-tbl-0003); article permissions | supports | Independent anonymous XML retrieval confirms the DOI, Table 3 row values and footnote, and CC BY 4.0 licence link. It was read transiently; no source snapshot was saved by this reviewer. |
| oxygen-qualifier | https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/; Results: Escherichia coli BL21 in 300-L fed-batch cultivation for isoprene production using the two-vector system, paragraph immediately before Figure 3 | supports | The cached primary XML says DO appeared to become depleted from 11.5 to 28 h, with low productivity during that interval marked data not shown. The revised canonical description and new condition evidence now preserve both the qualifier and its scope. |
| full-suite-log | .temp/oa-20261213/check-batch1-final.log; Complete parent-retained command output; process exit 0 independently reported by parent | supports | Fresh full check after the correction: lint passed, Validated 3 scale-transfer records, 231 passed, 3 skipped, 7 subtests passed in 43.96s. |
| vendored-log | .temp/oa-20261213/check-vendored-batch1-final.log; Complete parent-retained command output; process exit 0 independently reported by parent | supports | Fresh governance check after the correction: 22 governed artifacts match the pinned claw revision. |

## Limits And Additional Notes

- This is a source-faithfulness review, not independent validation of the underlying experimental data, statistical replication, or gas-quantification method.
- The paper leaves ambiguous the initial/working volume and the volume normalizing online-GC-derived g·L−1 production. The target explicitly retains these gaps.
- Source productivity/yield inconsistencies are recorded but not resolved by recalculation. Other strains and vector systems remain outside the curated transfer.
- The scientific record review is separate from the final branch-head adversarial PR review and does not authorize merge.
- The primary XML is now cached outside the repository at coordination-20261213/sources/PMC7193156.xml; this review does not certify shared-library publication.
- Three tests are reported skipped by the full native suite; this review retains that outcome rather than claiming every test executed.
- An iModulonDB expression-module lookup is not applicable to this constructed-strain cultivation comparison: the record makes no transcriptomic membership or regulator-mechanism claim.
- The reviewer acknowledges that the earlier pass_with_limitations review missed this qualifier. This new observation preserves that earlier report and records the newly confirmed issue.
- The parent held Git base 24f2f1c3bdc3c5204cd04cb1f583965a528a742a during re-review capture. This successor records a scoped finding resolution; it does not edit the prior reviews or close the GitHub issue.
- The reviewer read both fresh check logs after the prior immutable resolution report had already saved. This additional successor preserves that timing and adds successful check evidence without rewriting the earlier reports.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T013339Z-ecoli-final-checks
kind: record
repository: CultureBotAI/ScaleupMech
title: Final checked independent review of BL21 isoprene scale transfer
started_at: '2026-12-13T01:33:39Z'
finished_at: '2026-12-13T01:33:39Z'
reviewer:
  identity: Codex subagent /root/discover_yeast_fungal
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The reviewer did not author, edit or curate the E. coli record
    or its draft. It independently read the full target, primary article and Table
    3, and compared the retained claims and exclusions. Its earlier unrelated yeast
    draft does not overlap this target.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The corrected BL21 two-vector scale-transfer record passes independent source
  review with explicit limitations. ECOLI-001 remains resolved, and fresh full native
  and vendored checks passed after the correction.
source:
  git_revision: ce512aba6bfe343166ab03f97a97f320c07b48c5
  state: working_tree
  inputs:
  - path: data/scale_transfers/ecoli-bl21-isoprene-2020.yaml
    sha256: 901aa31ec78c73e5ac0029ab29b7e128151b06ad30cea698f56a8082aa60c330
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/ecoli-bl21-isoprene-2020/2026-12-13T012422Z-codex-discover-bacterial-bd5ab2.yaml
    sha256: 07ee6811f07816c3c515a2d7455f275c1900a8ac1545ad2a1700afd49c8de176
    role: context
  - path: history/records/ecoli-bl21-isoprene-2020/2026-12-13T013121Z-codex-ee3c39.yaml
    sha256: fb4803210face1d987f8ef4df174b71f775ee73e6fd6c4209753e1b3541f222e
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Complete canonical BL21 two-vector isoprene record, its native history,
    both culture conditions, both retained Pmax measurements, comparison and excluded
    source claims.
  selection: Exact single-record independent review requested by the curator; no sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:ecoli-bl21-isoprene-2020
  exclusions:
  - target: Other E. coli strains and single-vector production conditions in the source
    reason: Different biological conditions, not the BL21 two-vector scale-transfer
      target. Their separate Table 3 rows were inspected to verify boundary separation.
  - target: New calculations or numeric digitization of Figures 2 and 3
    reason: The review verifies source-reported Table 3 and prose quantities; it does
      not calculate yields, convert gas results, or infer missing volumes.
  - target: Prior online-GC method publication and raw experimental data
    reason: Not needed to verify faithful transcription of this study; exact normalization
      and pilot-replication details remain unresolved limitations.
targets:
- target_id: ScaleupMech:ecoli-bl21-isoprene-2020
  path: data/scale_transfers/ecoli-bl21-isoprene-2020.yaml
  label: Escherichia coli BL21 two-vector isoprene production at 5-L and 300-L fermentor
    scales
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/ecoli-bl21-isoprene-2020.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: native-validate
  name: Native closed schema, references and history validation
  status: passed
  required: true
  summary: Command exited 0 and reported Validated 3 scale-transfer records, including
    the unchanged E. coli target.
  target_ids:
  - ScaleupMech:ecoli-bl21-isoprene-2020
  command: UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - native-validation
- check_id: full-suite
  name: Full native lint and test suite
  status: passed
  required: true
  summary: 'Parent-executed just check completed after the qualifier EDIT: lint passed,
    3 records validated, 231 tests passed, 3 skipped, 7 subtests passed. Parent confirmed
    process exit 0; reviewer inspected the retained log.'
  target_ids:
  - ScaleupMech:ecoli-bl21-isoprene-2020
  scope_note: Full native branch check after the reviewed record correction; scientific
    support assessed separately.
  command: just check
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - full-suite-log
- check_id: vendored
  name: Vendored governance verification
  status: passed
  required: true
  summary: Parent-executed just check-vendored completed after the qualifier EDIT,
    exit 0; reviewer inspected the log confirming 22 governed artifacts match the
    pinned claw revision.
  target_ids:
  - ScaleupMech:ecoli-bl21-isoprene-2020
  scope_note: Governed artifacts only; this does not establish biological source support.
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - vendored-log
evidence:
- evidence_id: primary-identity
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/
  locator: 'Materials and methods: Bacterial strains and plasmids; Table 1; Table
    3 BL21 two-vector rows'
  accessed_at: '2026-12-13T01:25:35Z'
  support: supports
  summary: BL21 is distinct from BL21 (DE3), and the selected 5-L and 300-L rows both
    carry pTS-sPT-MVA and pS-NA. The prose spelling pTS-sPt-MVA is preserved as a
    source variant.
- evidence_id: primary-quantities
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/
  locator: Table 3, BL21 harboring pTS-sPT-MVA and pS-NA, 5 L and 300 L rows, Pmax
    and Culture time columns; footnote a
  accessed_at: '2026-12-13T01:25:35Z'
  support: supports
  summary: The source reports 22.29 ± 0.24 g·L−1 for 54 h and 25.2 ± 0.15 g·L−1 for
    72 h. Footnote a states mean ± SD and n = 3 per strain; it does not specify three
    independent 300-L batches.
- evidence_id: primary-volume-medium
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/
  locator: 'Materials and methods: Culture conditions'
  accessed_at: '2026-12-13T01:25:35Z'
  support: supports
  summary: The initial-medium sentence names a 5-L or 300-L fermentor before one 100-L
    value. The record preserves that ambiguity and nominal sizes without supplying
    working or final volumes. Initial glycerol has both 10 g·L−1 recipe and up-to-50
    g·L−1 optimization wording. The 800 g·L−1 glycerol and 80 g·L−1 yeast-extract
    feed is explicit.
- evidence_id: primary-oxygen-comparison
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/
  locator: 'Materials and methods: Culture conditions; Results: Escherichia coli BL21
    in 300-L fed-batch cultivation for isoprene production using the two-vector system;
    Discussion final two paragraphs'
  accessed_at: '2026-12-13T01:32:50Z'
  support: supports
  summary: The source explicitly advances the two-vector BL21 condition from 5 L to
    300 L and describes oxygen supplementation. Its apparent depletion interval of
    11.5–28 h and accompanying data-not-shown productivity observation are now retained
    in the canonical condition with a direct paragraph locator.
- evidence_id: primary-assay
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/
  locator: 'Materials and methods: Analytical methods; Table 3 Pmax column'
  accessed_at: '2026-12-13T01:25:35Z'
  support: supports
  summary: Isoprene is quantified by online gas chromatography. Pmax is reported in
    g·L−1, supporting a source-labelled product-titer endpoint while leaving the normalization
    volume unspecified. The record does not call it a measured liquid-broth concentration.
- evidence_id: primary-exclusions
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/
  locator: Table 3 Qp and yield columns; Results 5-L two-vector BL21 paragraph and
    300-L subsection
  accessed_at: '2026-12-13T01:25:35Z'
  support: supports
  summary: Table 3 gives 412.77 mg·L−1·h−1 for the two-vector BL21 5-L condition,
    while prose gives 714. Table 3 gives 350 for 300 L despite prose calling its Qp
    highest. Yield prose also differs from the table. The record excludes these disputed
    endpoints and retains explicit gaps.
- evidence_id: primary-license
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/
  locator: 'Article notes: copyright and linked licence'
  accessed_at: '2026-12-13T01:25:35Z'
  support: supports
  summary: The article identifies © 2020 The Authors, FEBS Press and John Wiley &
    Sons Ltd, and links to Creative Commons Attribution 4.0.
- evidence_id: record
  kind: record_content
  reference: data/scale_transfers/ecoli-bl21-isoprene-2020.yaml
  locator: Complete canonical record and linked CREATE history
  accessed_at: '2026-12-13T01:32:50Z'
  support: supports
  summary: 'The full target was compared with the previously reviewed draft. Scientific
    changes are confined to the 300-L oxygen-description wording and its new exact
    evidence item; an ai_agent EDIT was appended. Both measurements, comparison and
    earlier CREATE history are unchanged. Current record SHA-256: 901aa31ec78c73e5ac0029ab29b7e128151b06ad30cea698f56a8082aa60c330.'
- evidence_id: native-validation
  kind: validation
  reference: UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate
  locator: Observed command output on the canonical 3-record worktree
  accessed_at: '2026-12-13T01:32:50Z'
  support: supports
  summary: Fresh native validation exited 0 and reported Validated 3 scale-transfer
    records after the oxygen-qualifier correction.
- evidence_id: xml-confirmation
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7193156/fullTextXML
  locator: article-id DOI; Table 3 (feb412829-tbl-0003); article permissions
  accessed_at: '2026-12-13T01:25:35Z'
  support: supports
  summary: Independent anonymous XML retrieval confirms the DOI, Table 3 row values
    and footnote, and CC BY 4.0 licence link. It was read transiently; no source snapshot
    was saved by this reviewer.
- evidence_id: oxygen-qualifier
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/
  locator: 'Results: Escherichia coli BL21 in 300-L fed-batch cultivation for isoprene
    production using the two-vector system, paragraph immediately before Figure 3'
  accessed_at: '2026-12-13T01:32:50Z'
  support: supports
  summary: The cached primary XML says DO appeared to become depleted from 11.5 to
    28 h, with low productivity during that interval marked data not shown. The revised
    canonical description and new condition evidence now preserve both the qualifier
    and its scope.
  snapshot_sha256: a3490e3160658e7095accebb68450cae40885ae48684b02cdcb006b1b21b3843
- evidence_id: full-suite-log
  kind: validation
  reference: .temp/oa-20261213/check-batch1-final.log
  locator: Complete parent-retained command output; process exit 0 independently reported
    by parent
  accessed_at: '2026-12-13T01:33:39Z'
  support: supports
  summary: 'Fresh full check after the correction: lint passed, Validated 3 scale-transfer
    records, 231 passed, 3 skipped, 7 subtests passed in 43.96s.'
  snapshot_sha256: 5456969dc842e50ddd3c2543676484699285e7d1ab39524dc3652ac0f78b01be
- evidence_id: vendored-log
  kind: validation
  reference: .temp/oa-20261213/check-vendored-batch1-final.log
  locator: Complete parent-retained command output; process exit 0 independently reported
    by parent
  accessed_at: '2026-12-13T01:33:39Z'
  support: supports
  summary: 'Fresh governance check after the correction: 22 governed artifacts match
    the pinned claw revision.'
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
assessments:
- assessment_id: identity
  area: identity
  topic: BL21 and plasmid-condition identity
  outcome: supported
  summary: The source-reported strain and two-vector condition are preserved without
    conflating BL21 (DE3), MG1655 or the single-vector experiments. No taxonomic or
    collection identifier is invented.
  target_ids:
  - ScaleupMech:ecoli-bl21-isoprene-2020
  evidence_ids:
  - primary-identity
  - record
- assessment_id: quantities
  area: quantity
  topic: Pmax literals, uncertainty and culture durations
  outcome: supported
  summary: Both means, SD literals, units, source footnote and different culture durations
    match Table 3. The record avoids asserting matched timepoints or independent pilot-batch
    replication.
  target_ids:
  - ScaleupMech:ecoli-bl21-isoprene-2020
  evidence_ids:
  - primary-quantities
  - record
- assessment_id: volumes-medium
  area: representation
  topic: Volume categories and medium reporting limits
  outcome: supported
  summary: Nominal reactor volumes remain distinct from unresolved initial and working
    volumes; the contradictory 100-L syntax and starting glycerol descriptions are
    preserved. Reported feed composition matches Methods.
  target_ids:
  - ScaleupMech:ecoli-bl21-isoprene-2020
  evidence_ids:
  - primary-volume-medium
  - record
- assessment_id: comparison
  area: evidence
  topic: Observed transfer versus causal scale effect
  outcome: supported
  summary: The paper explicitly compares the same two-vector BL21 condition across
    actual 5-L and 300-L runs. The record retains changed duration and oxygen strategy
    and avoids attributing the result to scale alone.
  target_ids:
  - ScaleupMech:ecoli-bl21-isoprene-2020
  evidence_ids:
  - primary-identity
  - primary-oxygen-comparison
  - primary-quantities
  - record
- assessment_id: assay-basis
  area: quantity
  topic: Volatile-product titer semantics
  outcome: supported
  summary: TITER is a faithful representation of the reported Pmax mass-per-volume
    endpoint when read with its gas-chromatographic basis and explicit unknown normalization
    volume; no liquid concentration or conversion is inferred.
  target_ids:
  - ScaleupMech:ecoli-bl21-isoprene-2020
  evidence_ids:
  - primary-assay
  - record
- assessment_id: exclusions
  area: scope
  topic: Disputed productivity and yield values
  outcome: supported
  summary: The limitations accurately identify table–prose conflicts. Omitting these
    disputed endpoints is explicit and does not imply improved productivity or yields
    at scale.
  target_ids:
  - ScaleupMech:ecoli-bl21-isoprene-2020
  evidence_ids:
  - primary-exclusions
  - record
- assessment_id: provenance
  area: provenance
  topic: Licence, history and external-link boundaries
  outcome: supported
  summary: The source licence is CC BY 4.0; native CREATE history records agent authorship.
    No verified PISCES match is asserted and no external process payload is included.
  target_ids:
  - ScaleupMech:ecoli-bl21-isoprene-2020
  evidence_ids:
  - primary-license
  - record
- assessment_id: native-validation
  area: schema
  topic: Closed schema and native history links
  outcome: supported
  summary: The full native validator passed for both current records including the
    reviewed E. coli record and its CREATE history.
  target_ids:
  - ScaleupMech:ecoli-bl21-isoprene-2020
  evidence_ids:
  - native-validation
  - record
- assessment_id: oxygen-qualifier
  area: scope
  topic: Qualification of the source-reported pilot oxygen observation
  outcome: supported
  summary: The revised 300-L description now preserves the source apparent-depletion
    qualification and correctly locates the associated data-not-shown observation;
    the Table 3 product data remain separate.
  target_ids:
  - ScaleupMech:ecoli-bl21-isoprene-2020
  evidence_ids:
  - oxygen-qualifier
  - record
findings:
- finding_id: ECOLI-001
  issue_key: bl21-isoprene-pilot-oxygen-qualifier
  category: scope
  severity: minor
  status: resolved
  certainty: confirmed
  title: Preserve the apparent pilot oxygen-depletion qualifier
  description: 'The preceding review found that the 300-L condition omitted the apparent
    qualifier from the source oxygen-depletion observation and lacked an exact evidence
    item. This review verifies the correction: source uncertainty and the accompanying
    productivity data-not-shown scope are retained, while the paired Table 3 Pmax
    data are unchanged.'
  target_ids:
  - ScaleupMech:ecoli-bl21-isoprene-2020
  field_paths:
  - conditions[condition_id=bl21-two-vector-300l-fed-batch].description
  - conditions[condition_id=bl21-two-vector-300l-fed-batch].evidence
  evidence_ids:
  - oxygen-qualifier
  - record
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/ecoli-bl21-isoprene-2020.yaml
    role: Native scientific record maintained through just new-history
  native_severity: minor
  normalization_reason: Bounded certainty wording and evidence-location defect in
    a contextual observation; it does not change the retained product quantities or
    organism identity.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/13
  disposition_reason: Inspected the revised canonical record and appended EDIT at
    2026-12-13T01:31:21Z against the cached primary Results paragraph. The description
    and condition-level evidence now retain appeared and the data-not-shown limitation,
    with no change to the paired Pmax data. Fresh native validation passed. The final
    full native suite and vendored checks were subsequently inspected and passed;
    the record hash remains unchanged.
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T013250Z-ecoli-qualifier-resolved
    finding_id: ECOLI-001
actions: []
limitations:
- This is a source-faithfulness review, not independent validation of the underlying
  experimental data, statistical replication, or gas-quantification method.
- The paper leaves ambiguous the initial/working volume and the volume normalizing
  online-GC-derived g·L−1 production. The target explicitly retains these gaps.
- Source productivity/yield inconsistencies are recorded but not resolved by recalculation.
  Other strains and vector systems remain outside the curated transfer.
- The scientific record review is separate from the final branch-head adversarial
  PR review and does not authorize merge.
- The primary XML is now cached outside the repository at coordination-20261213/sources/PMC7193156.xml;
  this review does not certify shared-library publication.
- Three tests are reported skipped by the full native suite; this review retains that
  outcome rather than claiming every test executed.
notes:
- 'An iModulonDB expression-module lookup is not applicable to this constructed-strain
  cultivation comparison: the record makes no transcriptomic membership or regulator-mechanism
  claim.'
- The reviewer acknowledges that the earlier pass_with_limitations review missed this
  qualifier. This new observation preserves that earlier report and records the newly
  confirmed issue.
- The parent held Git base 24f2f1c3bdc3c5204cd04cb1f583965a528a742a during re-review
  capture. This successor records a scoped finding resolution; it does not edit the
  prior reviews or close the GitHub issue.
- The reviewer read both fresh check logs after the prior immutable resolution report
  had already saved. This additional successor preserves that timing and adds successful
  check evidence without rewriting the earlier reports.
links:
- https://doi.org/10.1002/2211-5463.12829
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/
- https://github.com/CultureBotAI/ScaleupMech/issues/13
tags:
- independent-review
- scale-transfer
- gas-measurement-basis
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T013250Z-ecoli-qualifier-resolved
  relationship: Adds observed successful final branch-check evidence to the unchanged
    scientifically reviewed record; retains the resolved finding disposition.
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T013030Z-ecoli-pilot-qualifier
  relationship: Resolves ECOLI-001 after independent inspection of the native EDIT
    and primary source.
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T012535Z-ecoli-bl21-independent
  relationship: Retains context for the initial clean assessment that overlooked the
    qualifier; the intervening finding review remains the disposition predecessor.
```
