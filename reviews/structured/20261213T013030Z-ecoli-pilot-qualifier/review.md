# Corrective independent review of the BL21 pilot oxygen observation

- Review: 20261213T013030Z-ecoli-pilot-qualifier
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T01:30:07Z
- Finished UTC: 2026-12-13T01:30:30Z
- Reviewer: Codex subagent /root/discover_yeast_fungal (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One confirmed minor qualifier omission corrects the earlier clean assessment. The pilot condition turns apparent oxygen depletion into an unqualified observation. The paired Pmax results remain supported.

## Scope And Provenance

Complete canonical BL21 two-vector isoprene record, its native history, both culture conditions, both retained Pmax measurements, comparison and excluded source claims.

Selection: Exact single-record independent review requested by the curator; no sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 24f2f1c3bdc3c5204cd04cb1f583965a528a742a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:ecoli-bl21-isoprene-2020 | data/scale_transfers/ecoli-bl21-isoprene-2020.yaml | maintained | Escherichia coli BL21 two-vector isoprene production at 5-L and 300-L fermentor scales |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native closed schema, references and history validation | passed | True | ScaleupMech:ecoli-bl21-isoprene-2020 | Command exited 0 and reported Validated 3 scale-transfer records, including the unchanged E. coli target. |
| Full native lint and test suite | skipped | False | ScaleupMech:ecoli-bl21-isoprene-2020 | The parent curator is running the full branch gate after the remaining record corrections. This scientific review does not claim that a prior run covered the newly added E. coli record. |
| Vendored governance verification | skipped | False | ScaleupMech:ecoli-bl21-isoprene-2020 | Deferred to the parent final branch gate; no governed files are modified by this record or review. |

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

scope: concern. Targets: ScaleupMech:ecoli-bl21-isoprene-2020.

The source qualifies the depletion observation as apparent; retaining the timing without this qualifier overstates certainty in a noncentral condition description.

## Findings

### ECOLI-001: Preserve the apparent pilot oxygen-depletion qualifier

minor / open / confirmed; issue key: bl21-isoprene-pilot-oxygen-qualifier.

The 300-L condition says that the source reports a dissolved-oxygen depletion interval from 11.5 to 28 h. The Results paragraph immediately before Figure 3 instead says depletion appeared to occur, and flags the accompanying low-productivity observation as data not shown. Preserve that uncertainty and add a condition-level evidence item locating the paragraph. The paired Table 3 Pmax data are unaffected.

## Recommended Actions And Acceptance Checks

### preserve-oxygen-qualifier

Use native just new-history dry-run then apply to describe apparent DO depletion and cite the exact Results paragraph at the 300-L condition. Preserve the associated data-not-shown scope without implying the Table 3 Pmax values are unpublished.

- The 300-L condition preserves the appeared/apparent qualifier and an exact Results locator.
- No change to the source-supported Table 3 Pmax values, strain, comparison or earlier history.
- Native validation, final full checks and independent successor review pass; successor retains this issue key and previous_occurrences.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-identity | https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/; Materials and methods: Bacterial strains and plasmids; Table 1; Table 3 BL21 two-vector rows | supports | BL21 is distinct from BL21 (DE3), and the selected 5-L and 300-L rows both carry pTS-sPT-MVA and pS-NA. The prose spelling pTS-sPt-MVA is preserved as a source variant. |
| primary-quantities | https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/; Table 3, BL21 harboring pTS-sPT-MVA and pS-NA, 5 L and 300 L rows, Pmax and Culture time columns; footnote a | supports | The source reports 22.29 ± 0.24 g·L−1 for 54 h and 25.2 ± 0.15 g·L−1 for 72 h. Footnote a states mean ± SD and n = 3 per strain; it does not specify three independent 300-L batches. |
| primary-volume-medium | https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/; Materials and methods: Culture conditions | supports | The initial-medium sentence names a 5-L or 300-L fermentor before one 100-L value. The record preserves that ambiguity and nominal sizes without supplying working or final volumes. Initial glycerol has both 10 g·L−1 recipe and up-to-50 g·L−1 optimization wording. The 800 g·L−1 glycerol and 80 g·L−1 yeast-extract feed is explicit. |
| primary-oxygen-comparison | https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/; Materials and methods: Culture conditions; Results: Escherichia coli BL21 in 300-L fed-batch cultivation for isoprene production using the two-vector system; Discussion final two paragraphs | supports | The authors explicitly advance the two-vector BL21 condition from 5-L to 300-L cultivation. They report oxygen supplementation and state that DO appeared to become depleted from 11.5 to 28 h; low productivity in that period is labelled data not shown. The source qualification was omitted in the canonical condition and was missed by the previous review. |
| primary-assay | https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/; Materials and methods: Analytical methods; Table 3 Pmax column | supports | Isoprene is quantified by online gas chromatography. Pmax is reported in g·L−1, supporting a source-labelled product-titer endpoint while leaving the normalization volume unspecified. The record does not call it a measured liquid-broth concentration. |
| primary-exclusions | https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/; Table 3 Qp and yield columns; Results 5-L two-vector BL21 paragraph and 300-L subsection | supports | Table 3 gives 412.77 mg·L−1·h−1 for the two-vector BL21 5-L condition, while prose gives 714. Table 3 gives 350 for 300 L despite prose calling its Qp highest. Yield prose also differs from the table. The record excludes these disputed endpoints and retains explicit gaps. |
| primary-license | https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/; Article notes: copyright and linked licence | supports | The article identifies © 2020 The Authors, FEBS Press and John Wiley &amp; Sons Ltd, and links to Creative Commons Attribution 4.0. |
| record | data/scale_transfers/ecoli-bl21-isoprene-2020.yaml; Complete canonical record and linked CREATE history | supports | Complete unchanged canonical target and CREATE history rechecked; the 300-L description lacks the apparent qualifier for oxygen depletion. SHA-256 remains b03977acf3f70b5adcba2666549d624d891d0f9ec5b5448cb182bb5c0fa2b76b. |
| native-validation | UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate; Observed command output on the canonical 3-record worktree | supports | Exit 0; Validated 3 scale-transfer records. Structural validity does not resolve the wording finding. |
| xml-confirmation | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7193156/fullTextXML; article-id DOI; Table 3 (feb412829-tbl-0003); article permissions | supports | Independent anonymous XML retrieval confirms the DOI, Table 3 row values and footnote, and CC BY 4.0 licence link. It was read transiently; no source snapshot was saved by this reviewer. |
| oxygen-qualifier | https://pmc.ncbi.nlm.nih.gov/articles/PMC7193156/; Results: Escherichia coli BL21 in 300-L fed-batch cultivation for isoprene production using the two-vector system, paragraph immediately before Figure 3 | refutes | Cached primary XML states that DO appeared to become depleted from 11.5 to 28 h, with low productivity during that interval marked data not shown. The canonical 300-L condition instead asserts a depletion interval without qualification. |

## Limits And Additional Notes

- This is a source-faithfulness review, not independent validation of the underlying experimental data, statistical replication, or gas-quantification method.
- The paper leaves ambiguous the initial/working volume and the volume normalizing online-GC-derived g·L−1 production. The target explicitly retains these gaps.
- Source productivity/yield inconsistencies are recorded but not resolved by recalculation. Other strains and vector systems remain outside the curated transfer.
- The scientific record review is separate from the final branch-head adversarial PR review and does not authorize merge.
- Fresh just check and just check-vendored branch gates remain with the parent curator. Neither earlier full-check outputs nor this scoped scientific verdict establish final PR readiness.
- The primary XML is now cached outside the repository at coordination-20261213/sources/PMC7193156.xml; this review does not certify shared-library publication.
- An iModulonDB expression-module lookup is not applicable to this constructed-strain cultivation comparison: the record makes no transcriptomic membership or regulator-mechanism claim.
- The reviewer acknowledges that the earlier pass_with_limitations review missed this qualifier. This new observation preserves that earlier report and records the newly confirmed issue.
- The Git base advanced during initial save; a fresh inspect confirmed all reviewed record, history, profile and schema hashes unchanged. The same source assessment and finding were retained against the new base.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T013030Z-ecoli-pilot-qualifier
kind: record
repository: CultureBotAI/ScaleupMech
title: Corrective independent review of the BL21 pilot oxygen observation
started_at: '2026-12-13T01:30:07Z'
finished_at: '2026-12-13T01:30:30Z'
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
verdict: needs_curation
scientific_review: true
summary: One confirmed minor qualifier omission corrects the earlier clean assessment.
  The pilot condition turns apparent oxygen depletion into an unqualified observation.
  The paired Pmax results remain supported.
source:
  git_revision: 24f2f1c3bdc3c5204cd04cb1f583965a528a742a
  state: working_tree
  inputs:
  - path: data/scale_transfers/ecoli-bl21-isoprene-2020.yaml
    sha256: b03977acf3f70b5adcba2666549d624d891d0f9ec5b5448cb182bb5c0fa2b76b
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/ecoli-bl21-isoprene-2020/2026-12-13T012422Z-codex-discover-bacterial-bd5ab2.yaml
    sha256: 07ee6811f07816c3c515a2d7455f275c1900a8ac1545ad2a1700afd49c8de176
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
  status: skipped
  required: false
  summary: The parent curator is running the full branch gate after the remaining
    record corrections. This scientific review does not claim that a prior run covered
    the newly added E. coli record.
  target_ids:
  - ScaleupMech:ecoli-bl21-isoprene-2020
  scope_note: Still required for PR readiness under AGENTS.md; not represented as
    passed by this scoped review.
- check_id: vendored
  name: Vendored governance verification
  status: skipped
  required: false
  summary: Deferred to the parent final branch gate; no governed files are modified
    by this record or review.
  target_ids:
  - ScaleupMech:ecoli-bl21-isoprene-2020
  scope_note: Still required for PR readiness under AGENTS.md; not represented as
    passed by this scoped review.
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
  accessed_at: '2026-12-13T01:25:35Z'
  support: supports
  summary: The authors explicitly advance the two-vector BL21 condition from 5-L to
    300-L cultivation. They report oxygen supplementation and state that DO appeared
    to become depleted from 11.5 to 28 h; low productivity in that period is labelled
    data not shown. The source qualification was omitted in the canonical condition
    and was missed by the previous review.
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
  accessed_at: '2026-12-13T01:30:07Z'
  support: supports
  summary: Complete unchanged canonical target and CREATE history rechecked; the 300-L
    description lacks the apparent qualifier for oxygen depletion. SHA-256 remains
    b03977acf3f70b5adcba2666549d624d891d0f9ec5b5448cb182bb5c0fa2b76b.
- evidence_id: native-validation
  kind: validation
  reference: UV_CACHE_DIR=.temp/uv-cache uv run --locked scaleupmech validate
  locator: Observed command output on the canonical 3-record worktree
  accessed_at: '2026-12-13T01:30:07Z'
  support: supports
  summary: Exit 0; Validated 3 scale-transfer records. Structural validity does not
    resolve the wording finding.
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
  accessed_at: '2026-12-13T01:30:07Z'
  support: refutes
  summary: Cached primary XML states that DO appeared to become depleted from 11.5
    to 28 h, with low productivity during that interval marked data not shown. The
    canonical 300-L condition instead asserts a depletion interval without qualification.
  snapshot_sha256: a3490e3160658e7095accebb68450cae40885ae48684b02cdcb006b1b21b3843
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
  outcome: concern
  summary: The source qualifies the depletion observation as apparent; retaining the
    timing without this qualifier overstates certainty in a noncentral condition description.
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
  status: open
  certainty: confirmed
  title: Preserve the apparent pilot oxygen-depletion qualifier
  description: The 300-L condition says that the source reports a dissolved-oxygen
    depletion interval from 11.5 to 28 h. The Results paragraph immediately before
    Figure 3 instead says depletion appeared to occur, and flags the accompanying
    low-productivity observation as data not shown. Preserve that uncertainty and
    add a condition-level evidence item locating the paragraph. The paired Table 3
    Pmax data are unaffected.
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
actions:
- action_id: preserve-oxygen-qualifier
  description: Use native just new-history dry-run then apply to describe apparent
    DO depletion and cite the exact Results paragraph at the 300-L condition. Preserve
    the associated data-not-shown scope without implying the Table 3 Pmax values are
    unpublished.
  finding_ids:
  - ECOLI-001
  target_ids:
  - ScaleupMech:ecoli-bl21-isoprene-2020
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/ecoli-bl21-isoprene-2020.yaml
    role: Native scientific record maintained through just new-history
  acceptance_checks:
  - The 300-L condition preserves the appeared/apparent qualifier and an exact Results
    locator.
  - No change to the source-supported Table 3 Pmax values, strain, comparison or earlier
    history.
  - Native validation, final full checks and independent successor review pass; successor
    retains this issue key and previous_occurrences.
limitations:
- This is a source-faithfulness review, not independent validation of the underlying
  experimental data, statistical replication, or gas-quantification method.
- The paper leaves ambiguous the initial/working volume and the volume normalizing
  online-GC-derived g·L−1 production. The target explicitly retains these gaps.
- Source productivity/yield inconsistencies are recorded but not resolved by recalculation.
  Other strains and vector systems remain outside the curated transfer.
- The scientific record review is separate from the final branch-head adversarial
  PR review and does not authorize merge.
- Fresh just check and just check-vendored branch gates remain with the parent curator.
  Neither earlier full-check outputs nor this scoped scientific verdict establish
  final PR readiness.
- The primary XML is now cached outside the repository at coordination-20261213/sources/PMC7193156.xml;
  this review does not certify shared-library publication.
notes:
- 'An iModulonDB expression-module lookup is not applicable to this constructed-strain
  cultivation comparison: the record makes no transcriptomic membership or regulator-mechanism
  claim.'
- The reviewer acknowledges that the earlier pass_with_limitations review missed this
  qualifier. This new observation preserves that earlier report and records the newly
  confirmed issue.
- The Git base advanced during initial save; a fresh inspect confirmed all reviewed
  record, history, profile and schema hashes unchanged. The same source assessment
  and finding were retained against the new base.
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
  review_id: 20261213T012535Z-ecoli-bl21-independent
  relationship: Corrects the earlier clean assessment of the same bytes after independently
    confirming the lead-identified missing oxygen qualifier; earlier review remains
    immutable.
```
