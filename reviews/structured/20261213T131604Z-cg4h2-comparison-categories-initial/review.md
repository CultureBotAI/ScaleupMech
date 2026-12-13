# Initial scientific finding on4H2 directional scale-comparison categories

- Review: 20261213T131604Z-cg4h2-comparison-categories-initial
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T13:14:28.704616Z
- Finished UTC: 2026-12-13T13:16:04.827058Z
- Reviewer: Codex review_yanglinensis independent review agent (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One confirmed minor scientific category-consistency finding covers all three4H2 comparison selectors. The primary explicitly reports increased titer and yield and decreased productivity, whereas the selectors currently say SOURCE_REPORTED_COMPARABLE. Change only the three comparability leaves to SOURCE_REPORTED_DIFFERENT while preserving every quantity, source limit and comparison rationale. No significance, equal-time or causal inference follows.

## Scope And Provenance

Bounded scientific reassessment of comparisons[0].comparability, comparisons[1].comparability and comparisons[2].comparability, supported by the selected primary Results/Table3/Methods and existing interpretation/measurement links. Entire target read for context; no new full-record source verdict.

Selection: Exact issue32 target at canonical SHA256 688540589f044bd8e633af2d7dd44f41aa9a84600c7e79efe56ef213b3688a5e and held base c2653d4db582cb0083f41f7622a02a12f54edd90; all three affected fields, no sampling.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base c2653d4db582cb0083f41f7622a02a12f54edd90.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer | data/scale_transfers/candida-glabrata-4h2-pyruvic-acid-scale-transfer.yaml | maintained | Candida glabrata 4H2 pyruvic acid production in 5- and 50-L bioreactors |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary direction and field-scope check | passed | True | ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer | Fresh Sec13/Table3/Sec5 reading confirms increase/increase/decrease and supports exactly the three-field finding. Complete native target and explicit prior reviewer involvement were inspected. |
| Native record/reference/quantity/history validation | passed | True | ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer | Direct reviewer native validator returned actual exit0 for36 records; source-selector consistency is outside this structural check. |

## Scientific And Domain Assessments

### Three endpoint-direction selectors

consistency: concern. Targets: ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer.

All three selectors understate the explicit directional outcomes already present in their source evidence and interpretations. They should use SOURCE_REPORTED_DIFFERENT under the existing corpus convention, irrespective of whether source methods support comparing runs.

### Preserved quantities, duration, seed context and source limits

scope: supported. Targets: ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer.

Selected source values and directions are already faithfully represented in the comparison prose and linked measurements. A three-selector-only correction preserves all14 quantities,70/95h contexts, seed-medium scope,60/72h timing conflict and calculation/control limitations without new significance or causal claims.

### New finding and earlier reviewer involvement

provenance: supported. Targets: ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer.

The same reviewer’s earlier clean observation missed the categories and remains historical. An ignored-inclusive search of reviews/structured found no previous canonical occurrence of this issue key before this save. The new finding therefore has no previous_occurrences; record authorship remains independent of this reviewer.

## Findings

### F1: Three4H2 selectors omit the source-reported outcome differences

minor / open / confirmed; issue key: cg4h2-scale-comparison-categories.

The titer, yield and productivity comparisons all use SOURCE_REPORTED_COMPARABLE, although Sec13 explicitly says titer/yield increased and productivity decreased and the interpretations already retain those directions. Change only comparisons[0..2].comparability to SOURCE_REPORTED_DIFFERENT under the existing corpus outcome convention. This is not a claim of significance, common-time comparability or volume-only causality.

## Recommended Actions And Acceptance Checks

### A1

Use the native writer to change only the three comparability selectors to SOURCE_REPORTED_DIFFERENT and append the authentic EDIT history, then obtain an exact-linked successor review.

- Only comparisons[0].comparability, comparisons[1].comparability and comparisons[2].comparability change in scientific content.
- All14 complete quantities, conditions, measurement IDs/links, comparison basis/interpretation/evidence, limitations and gaps remain unchanged; no significance, common-time or causal claim is introduced.
- Original CREATE and all earlier reviews remain byte-identical. Native dry-run/apply and applicable validation/integration gates pass.
- Successor retains this exact repository/review/F1 predecessor, stable key, all three fields and issue32.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-directions | https://doi.org/10.1186/s40643-022-00593-5; Results and discussion, Scale-up of pyruvic acid production in a 50 L fermenter (JATS Sec13), first paragraph; complete Table3 last two spent-yeast-cell-dry-powder seed columns | supports | The Results explicitly state that the 50-L culture has increased titer and yield and decreased productivity relative to5L. Complete Table3 headers and rows bind the selected spent-yeast-seed columns to70h and95h, titers63.4 and65.1g/L, yields0.59 and0.61g/g and productivities0.91 and0.69g/L/h. These are source literals and directions, not newly calculated differences, equal-time observations or significance tests. |
| source-scope | https://doi.org/10.1186/s40643-022-00593-5; Complete Methods Scale-up biomass fermentation in a5L bioreactor and in a50L bioreactor (Sec5); Sec13; Figure5 caption; Table3 headings | supports | The source distinguishes5/50L vessels and3/30L working amounts, shared temperature/pH setup, changed pressure and agitation/aeration, and spent yeast powder as seed nitrogen. Methods/caption stage the final agitation transition at60h while Results says72h. The three selector corrections do not change these limits, the unequal batch periods, yield-accounting uncertainty or distinction between seed medium and production broth. |
| source-provenance | .temp/oa-20261213/cg4h2-category-source-recheck.json; Local registered original PMC10991669.xml, exact SHA256 and bounded reread scope | supports | Freshly read the existing original XML at /Users/marcin/agent-work/ScaleupMech/coordination-20261213/sources/PMC10991669.xml:99705 bytes, SHA256366a937febeab618cc25a120883112e73c2d808ffe339e44f4050fff3c184472. No new acquisition, source copy or library operation occurred. Actual Figure5 artwork and unrelated source sections were not newly reviewed. |
| current-selectors | data/scale_transfers/candida-glabrata-4h2-pyruvic-acid-scale-transfer.yaml; comparisons[0..2].comparability, interpretation, comparability_basis, measurement_ids and source evidence; linked six outcome measurements | supports | All three current selectors are SOURCE_REPORTED_COMPARABLE, while their accurate interpretations already say increased titer, increased glucose-based yield and decreased productivity. Their condition/measurement links and caveats agree with the source comparison. The entire record was read for context; only these three selector fields are judged here. |
| native-convention | src/scaleupmech/schema/scaleupmech.yaml; Comparability enum; contextual native example data/scale_transfers/chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.yaml, comparisons[0] | supports | The schema enumerates SOURCE_REPORTED_COMPARABLE, SOURCE_REPORTED_DIFFERENT and NOT_ESTABLISHED without prose definitions or a significance threshold. Existing native directional-outcome comparisons, including HS2, use SOURCE_REPORTED_DIFFERENT despite timing/control limits. Under that corpus convention the source’s three explicit outcome directions belong to DIFFERENT. Methodological basis for comparing runs does not assert similar endpoints. |
| earlier-observation | reviews/structured/20261213T085316Z-4h2-independent/review.yaml; reviewer, summary, assessments and findings; original Markdown sibling and separately attributed root artifact audit | context_only | This same reviewer authored the earlier independent4H2 review, which reported a qualified pass with no findings and missed these selector categories. That observation and root’s historical artifact audit remain unchanged. The scientific record was authored by the fungal agent. The earlier clean review is context, not a previous occurrence of this newly identified issue32 finding, and this report does not independently audit its own earlier artifact. |
| native-validation | .temp/oa-20261213/cg4h2-category-initial-native.json | supports | Direct reviewer execution of .venv/bin/scaleupmech validate returned actual exit0 for36 records. Both selector enum values are structurally valid, so this deterministic pass cannot detect the source/category inconsistency. |

## Limits And Additional Notes

- Partial scientific review of three outcome categories only, not renewed full-record approval.
- The source explicitly gives the three directions; no new arithmetic, hypothesis test or graphical digitization was performed. Actual Figure5 artwork was not re-viewed in this bounded pass.
- The schema enumerates terms without defining them in prose. The finding uses primary endpoint direction and observed native corpus convention, not an invented schema significance threshold.
- This reviewer authored the earlier4H2 review and missed the selectors. That history and the earlier root artifact audit remain unchanged; this report does not independently certify its own older artifact.
- No scientific record/history, prior review, Git, source file or library state was altered. Future native correction and fresh full/vendored integration gates remain root responsibilities.
- Earlier clean reviews are context only and cannot be invented as previous occurrences of this new finding.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T131604Z-cg4h2-comparison-categories-initial
kind: record
repository: CultureBotAI/ScaleupMech
title: Initial scientific finding on4H2 directional scale-comparison categories
started_at: '2026-12-13T13:14:28.704616Z'
finished_at: '2026-12-13T13:16:04.827058Z'
reviewer:
  identity: Codex review_yanglinensis independent review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The fungal agent authored the scientific record and root executed
    its CREATE. This reviewer authored the earlier independent4H2 review but did not
    author or edit the scientific input or history. It now freshly reads the relevant
    primary source and complete record context for this bounded three-selector finding.
    The earlier missed issue is disclosed and its review remains immutable; this is
    not independent review of the reviewer’s own earlier report artifact.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: One confirmed minor scientific category-consistency finding covers all three4H2
  comparison selectors. The primary explicitly reports increased titer and yield and
  decreased productivity, whereas the selectors currently say SOURCE_REPORTED_COMPARABLE.
  Change only the three comparability leaves to SOURCE_REPORTED_DIFFERENT while preserving
  every quantity, source limit and comparison rationale. No significance, equal-time
  or causal inference follows.
source:
  git_revision: c2653d4db582cb0083f41f7622a02a12f54edd90
  state: working_tree
  inputs:
  - path: .temp/oa-20261213/4h2-root-review-artifact-audit.json
    sha256: ac8b70373cbdd955b537cec0e398c856c25a1a4fbdb703304ab03796e0cf7f51
    role: context
  - path: .temp/oa-20261213/cg4h2-category-initial-native.json
    sha256: 5801703fe9af270d9bbec4fd3d79cc9f11b4e0ad9a45d98aa5e447531b95aa77
    role: context
  - path: .temp/oa-20261213/cg4h2-category-source-recheck.json
    sha256: 990f3bb93caf2176a257c1345e837df7da37c85f1839f42cddb5f4ce6f994d03
    role: context
  - path: data/scale_transfers/candida-glabrata-4h2-pyruvic-acid-scale-transfer.yaml
    sha256: 688540589f044bd8e633af2d7dd44f41aa9a84600c7e79efe56ef213b3688a5e
    role: target
  - path: data/scale_transfers/chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.yaml
    sha256: ef8e5f238df13c9698ac6d82384d47f552b989d7df0b1060abeef549bd6671b8
    role: context
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: history/records/candida-glabrata-4h2-pyruvic-acid-scale-transfer/2026-12-13T085050Z-codex-discover-yeast-fungal-47e42b.yaml
    sha256: f8615b6e2de6b5c34923020cb2339a6b757a834bd55a7da3bbc3b81d4530d723
    role: context
  - path: reviews/structured/20261213T085316Z-4h2-independent/review.md
    sha256: 415d939bc200acdf4a6ce91b9464af9038f222c6a5049c97dd2afdd28f78d880
    role: context
  - path: reviews/structured/20261213T085316Z-4h2-independent/review.yaml
    sha256: 313d26cccb1942baab6fce145495833c03c8f18fa4f65f4d7ad029d1e4007331
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Bounded scientific reassessment of comparisons[0].comparability, comparisons[1].comparability
    and comparisons[2].comparability, supported by the selected primary Results/Table3/Methods
    and existing interpretation/measurement links. Entire target read for context;
    no new full-record source verdict.
  selection: Exact issue32 target at canonical SHA256 688540589f044bd8e633af2d7dd44f41aa9a84600c7e79efe56ef213b3688a5e
    and held base c2653d4db582cb0083f41f7622a02a12f54edd90; all three affected fields,
    no sampling.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  exclusions:
  - target: Remaining4H2 scientific claims, actual figure artwork and other records
    reason: Only the three selectors and evidence needed for their directional meaning
      are reassessed. No renewed full-record or corpus scientific clearance is claimed.
  - target: Earlier own review artifact correctness, HS2 source science, new statistics
      or causal scale analysis
    reason: Earlier4H2 report is historical context and HS2 only a native usage example.
      No independent self-audit, source threshold or new calculated result is asserted.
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
- check_id: primary-direction
  name: Independent primary direction and field-scope check
  status: passed
  required: true
  summary: Fresh Sec13/Table3/Sec5 reading confirms increase/increase/decrease and
    supports exactly the three-field finding. Complete native target and explicit
    prior reviewer involvement were inspected.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  evidence_ids:
  - source-directions
  - source-scope
  - current-selectors
  - earlier-observation
- check_id: native
  name: Native record/reference/quantity/history validation
  command: .venv/bin/scaleupmech validate
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Direct reviewer native validator returned actual exit0 for36 records; source-selector
    consistency is outside this structural check.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  evidence_ids:
  - native-validation
evidence:
- evidence_id: source-directions
  kind: primary_source
  reference: https://doi.org/10.1186/s40643-022-00593-5
  locator: Results and discussion, Scale-up of pyruvic acid production in a 50 L fermenter
    (JATS Sec13), first paragraph; complete Table3 last two spent-yeast-cell-dry-powder
    seed columns
  accessed_at: '2026-12-13T13:14:28.704616Z'
  support: supports
  summary: The Results explicitly state that the 50-L culture has increased titer
    and yield and decreased productivity relative to5L. Complete Table3 headers and
    rows bind the selected spent-yeast-seed columns to70h and95h, titers63.4 and65.1g/L,
    yields0.59 and0.61g/g and productivities0.91 and0.69g/L/h. These are source literals
    and directions, not newly calculated differences, equal-time observations or significance
    tests.
- evidence_id: source-scope
  kind: primary_source
  reference: https://doi.org/10.1186/s40643-022-00593-5
  locator: Complete Methods Scale-up biomass fermentation in a5L bioreactor and in
    a50L bioreactor (Sec5); Sec13; Figure5 caption; Table3 headings
  accessed_at: '2026-12-13T13:14:28.704616Z'
  support: supports
  summary: The source distinguishes5/50L vessels and3/30L working amounts, shared
    temperature/pH setup, changed pressure and agitation/aeration, and spent yeast
    powder as seed nitrogen. Methods/caption stage the final agitation transition
    at60h while Results says72h. The three selector corrections do not change these
    limits, the unequal batch periods, yield-accounting uncertainty or distinction
    between seed medium and production broth.
- evidence_id: source-provenance
  kind: validation
  reference: .temp/oa-20261213/cg4h2-category-source-recheck.json
  locator: Local registered original PMC10991669.xml, exact SHA256 and bounded reread
    scope
  accessed_at: '2026-12-13T13:16:04.827058Z'
  support: supports
  summary: Freshly read the existing original XML at /Users/marcin/agent-work/ScaleupMech/coordination-20261213/sources/PMC10991669.xml:99705
    bytes, SHA256366a937febeab618cc25a120883112e73c2d808ffe339e44f4050fff3c184472.
    No new acquisition, source copy or library operation occurred. Actual Figure5
    artwork and unrelated source sections were not newly reviewed.
- evidence_id: current-selectors
  kind: record_content
  reference: data/scale_transfers/candida-glabrata-4h2-pyruvic-acid-scale-transfer.yaml
  locator: comparisons[0..2].comparability, interpretation, comparability_basis, measurement_ids
    and source evidence; linked six outcome measurements
  accessed_at: '2026-12-13T13:16:04.827058Z'
  support: supports
  summary: All three current selectors are SOURCE_REPORTED_COMPARABLE, while their
    accurate interpretations already say increased titer, increased glucose-based
    yield and decreased productivity. Their condition/measurement links and caveats
    agree with the source comparison. The entire record was read for context; only
    these three selector fields are judged here.
- evidence_id: native-convention
  kind: authority
  reference: src/scaleupmech/schema/scaleupmech.yaml
  locator: Comparability enum; contextual native example data/scale_transfers/chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.yaml,
    comparisons[0]
  accessed_at: '2026-12-13T13:16:04.827058Z'
  support: supports
  summary: The schema enumerates SOURCE_REPORTED_COMPARABLE, SOURCE_REPORTED_DIFFERENT
    and NOT_ESTABLISHED without prose definitions or a significance threshold. Existing
    native directional-outcome comparisons, including HS2, use SOURCE_REPORTED_DIFFERENT
    despite timing/control limits. Under that corpus convention the source’s three
    explicit outcome directions belong to DIFFERENT. Methodological basis for comparing
    runs does not assert similar endpoints.
- evidence_id: earlier-observation
  kind: prior_review
  reference: reviews/structured/20261213T085316Z-4h2-independent/review.yaml
  locator: reviewer, summary, assessments and findings; original Markdown sibling
    and separately attributed root artifact audit
  accessed_at: '2026-12-13T13:16:04.827058Z'
  support: context_only
  summary: This same reviewer authored the earlier independent4H2 review, which reported
    a qualified pass with no findings and missed these selector categories. That observation
    and root’s historical artifact audit remain unchanged. The scientific record was
    authored by the fungal agent. The earlier clean review is context, not a previous
    occurrence of this newly identified issue32 finding, and this report does not
    independently audit its own earlier artifact.
- evidence_id: native-validation
  kind: validation
  reference: .temp/oa-20261213/cg4h2-category-initial-native.json
  accessed_at: '2026-12-13T13:16:04.827058Z'
  support: supports
  summary: Direct reviewer execution of .venv/bin/scaleupmech validate returned actual
    exit0 for36 records. Both selector enum values are structurally valid, so this
    deterministic pass cannot detect the source/category inconsistency.
assessments:
- assessment_id: directional-categories
  area: consistency
  topic: Three endpoint-direction selectors
  outcome: concern
  summary: All three selectors understate the explicit directional outcomes already
    present in their source evidence and interpretations. They should use SOURCE_REPORTED_DIFFERENT
    under the existing corpus convention, irrespective of whether source methods support
    comparing runs.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  evidence_ids:
  - source-directions
  - current-selectors
  - native-convention
- assessment_id: bounded-scope
  area: scope
  topic: Preserved quantities, duration, seed context and source limits
  outcome: supported
  summary: Selected source values and directions are already faithfully represented
    in the comparison prose and linked measurements. A three-selector-only correction
    preserves all14 quantities,70/95h contexts, seed-medium scope,60/72h timing conflict
    and calculation/control limitations without new significance or causal claims.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  evidence_ids:
  - source-directions
  - source-scope
  - current-selectors
- assessment_id: prior-review-provenance
  area: provenance
  topic: New finding and earlier reviewer involvement
  outcome: supported
  summary: The same reviewer’s earlier clean observation missed the categories and
    remains historical. An ignored-inclusive search of reviews/structured found no
    previous canonical occurrence of this issue key before this save. The new finding
    therefore has no previous_occurrences; record authorship remains independent of
    this reviewer.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  evidence_ids:
  - earlier-observation
  - current-selectors
findings:
- finding_id: F1
  issue_key: cg4h2-scale-comparison-categories
  category: consistency
  severity: minor
  status: open
  certainty: confirmed
  title: Three4H2 selectors omit the source-reported outcome differences
  description: The titer, yield and productivity comparisons all use SOURCE_REPORTED_COMPARABLE,
    although Sec13 explicitly says titer/yield increased and productivity decreased
    and the interpretations already retain those directions. Change only comparisons[0..2].comparability
    to SOURCE_REPORTED_DIFFERENT under the existing corpus outcome convention. This
    is not a claim of significance, common-time comparability or volume-only causality.
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  field_paths:
  - comparisons[0].comparability
  - comparisons[1].comparability
  - comparisons[2].comparability
  evidence_ids:
  - source-directions
  - source-scope
  - current-selectors
  - native-convention
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/candida-glabrata-4h2-pyruvic-acid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  rule_id: 'docs/record-review-profile.md: preserve source-supported endpoint/comparison
    scope; existing native outcome-category convention'
  native_severity: minor
  normalization_reason: Bounded non-blocking semantic inconsistency in three enum
    selectors. Reported outcomes, source interpretations, identifiers and scientific
    limits are already preserved; both enum values pass the schema.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/32
actions:
- action_id: A1
  description: Use the native writer to change only the three comparability selectors
    to SOURCE_REPORTED_DIFFERENT and append the authentic EDIT history, then obtain
    an exact-linked successor review.
  finding_ids:
  - F1
  target_ids:
  - ScaleupMech:candida-glabrata-4h2-pyruvic-acid-scale-transfer
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/candida-glabrata-4h2-pyruvic-acid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  acceptance_checks:
  - Only comparisons[0].comparability, comparisons[1].comparability and comparisons[2].comparability
    change in scientific content.
  - All14 complete quantities, conditions, measurement IDs/links, comparison basis/interpretation/evidence,
    limitations and gaps remain unchanged; no significance, common-time or causal
    claim is introduced.
  - Original CREATE and all earlier reviews remain byte-identical. Native dry-run/apply
    and applicable validation/integration gates pass.
  - Successor retains this exact repository/review/F1 predecessor, stable key, all
    three fields and issue32.
limitations:
- Partial scientific review of three outcome categories only, not renewed full-record
  approval.
- The source explicitly gives the three directions; no new arithmetic, hypothesis
  test or graphical digitization was performed. Actual Figure5 artwork was not re-viewed
  in this bounded pass.
- The schema enumerates terms without defining them in prose. The finding uses primary
  endpoint direction and observed native corpus convention, not an invented schema
  significance threshold.
- This reviewer authored the earlier4H2 review and missed the selectors. That history
  and the earlier root artifact audit remain unchanged; this report does not independently
  certify its own older artifact.
- No scientific record/history, prior review, Git, source file or library state was
  altered. Future native correction and fresh full/vendored integration gates remain
  root responsibilities.
- Earlier clean reviews are context only and cannot be invented as previous occurrences
  of this new finding.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T085316Z-4h2-independent
  relationship: Earlier qualified-pass scientific observation authored by this same
    reviewer, which missed the category inconsistency. Preserved as historical context
    only, not predecessor finding ancestry.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/32
tags:
- independent-scientific-review
- partial-reassessment
- comparison-category
- prior-review-miss-disclosed
```
