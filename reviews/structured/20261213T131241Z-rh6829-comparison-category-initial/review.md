# RH6829 cholesterol comparison category: bounded independent issue-31 finding

- Review: 20261213T131241Z-rh6829-comparison-category-initial
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T13:07:16.304007Z
- Finished UTC: 2026-12-13T13:12:41.470717Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One confirmed minor category inconsistency: the source explicitly reports a higher glucose-fed 50-L cholesterol titer, while the structured comparison selects SOURCE_REPORTED_COMPARABLE. Align only that selector with the source-reported directional outcome. Preserve the matched-condition basis and all source limitations; no significance test or causal scale inference is added.

## Scope And Provenance

Bounded scientific review of comparisons[0].comparability and the primary evidence needed to interpret its reported endpoint direction. The entire target was read for context, but no full-record reassessment is claimed.

Selection: Exact issue-31 target at canonical SHA-256 0dc97254f8e6decc1f0cb3e3e1fc5fae793e55baa9613058fc5bb4fa61472370, held base c2653d4db582cb0083f41f7622a02a12f54edd90.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base c2653d4db582cb0083f41f7622a02a12f54edd90.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml | maintained | RH6829 glucose-fed cholesterol comparison category, issue 31 |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent endpoint-direction source check | passed | True | ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | Primary sec15 and actual Figure 5 support the reported higher endpoint and preserve glucose-only/cofeed separation. F1 records the category inconsistency. |
| Fresh canonical category and corpus usage check | passed | True | ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | Current target and exact input hashes were read and verified; schema does not define a statistical threshold. No record edit was made. |
| Native closed schema, references and history validation | passed | True | ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | Reviewer execution validated 36 current records. |

## Scientific And Domain Assessments

### Source comparison basis versus endpoint direction

evidence: concern. Targets: ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol.

The source explicitly reports the directional increase; comparable experimental context does not mean similar endpoint values. The selector should follow the reported outcome under the existing corpus convention.

### No statistical or causal promotion

scope: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol.

Matched-condition attribution, medium-label uncertainty and the separate citric-acid cofeed arm remain important. The requested selector correction does not create a between-scale significance test, exact physical matching or volume-only causal conclusion.

## Findings

### F1: Comparison selector omits the source-reported higher cholesterol endpoint

minor / open / confirmed; issue key: rh6829-glucose-titer-comparison-category.

The current SOURCE_REPORTED_COMPARABLE selector conflicts with the comparison’s accurate source-reported higher-titer interpretation and the established use of SOURCE_REPORTED_DIFFERENT for directional endpoint differences. The Results statement about the same conditions supports comparison of the runs; it does not assert similar endpoints. Change only comparisons[0].comparability to SOURCE_REPORTED_DIFFERENT. This does not require or imply statistical significance.

## Recommended Actions And Acceptance Checks

### A1

Use the native writer for a one-selector EDIT, then obtain a scoped independent successor for this exact F1.

- Only comparisons[0].comparability changes scientifically, from SOURCE_REPORTED_COMPARABLE to SOURCE_REPORTED_DIFFERENT.
- All five complete quantity objects, conditions, measurements, comparison links, comparability_basis, interpretation, source evidence and medium/cofeed limits remain unchanged.
- No new significance, equivalence, causal scale effect, ratio or converted quantity is introduced.
- Native history appends an authentic EDIT; native/full/vendored checks pass and the successor preserves this exact F1, stable key and issue 31.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-direction | https://doi.org/10.4014/jmb.2106.06026; Results and Discussion, Batch and Fed-Batch Fermentation in 5-L &amp; 50-L Bioreactors, PMC9628975 sec15, first direct paragraph: Figure 5C and Figure 5E sentences | refutes | The authors report 302.72 mg/l for glucose-fed 5 L and 330.11 mg/l for glucose-fed 50 L, explicitly describing the latter as 9.05% higher under the same conditions. Their favorable assessment of the process supplies a basis for comparison; the reported endpoint direction is higher. No new percentage is calculated and no significance or volume-only causation is inferred. |
| actual-figure | https://pmc-oa-opendata.s3.amazonaws.com/PMC9628975.1/jmb-32-9-1178-f5.jpg; Actual Figure 5, especially panel E legend and glucose-fed 5-L/50-L trajectories; panels C/D and source F5 caption for glucose-only versus citric-acid cofeed scope | supports | Actual source Figure 5 was viewed in memory: 151320 source bytes, SHA-256 b79e740f84af0a0232ba98d162e5d997f1e153b19edbed051192d830bb9ef016. Panel E identifies separate batch 5-L, fed-batch 5-L and fed-batch 50-L trajectories and supports the stated direction. Caption C/E specifies glucose feeding; D is the separate glucose-plus-citric-acid intervention. No point, time or uncertainty was digitized. |
| primary-version | https://pmc.ncbi.nlm.nih.gov/articles/PMC9628975/; Article title/DOI, permissions block with CC BY 4.0 link, Strain and Media sec3, reactor Methods sec7–sec8, sec15 and F5 caption | context_only | Existing original XML read directly outside the repository: 54889 bytes, SHA-256 d6109ae02ef68e6227cde84eb063686e48bca2f012cacb0c1810b9843dd1f76d. It identifies RH6829 and distinguishes the cofeed intervention. Medium-label and physical-control limits remain; this bounded review does not reapprove every source or record claim. Article permissions explicitly link CC BY 4.0. |
| current-selector | data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml; comparisons[0].comparability, comparability_basis and interpretation; measurements[0:3]; retained conditions and limitations read as context | supports | Fresh canonical inspection at held c2653d4 confirms SHA-256 0dc97254f8e6decc1f0cb3e3e1fc5fae793e55baa9613058fc5bb4fa61472370. SOURCE_REPORTED_COMPARABLE coexists with accurate prose describing the higher titer. Only the selector is implicated. Existing matched-condition attribution, unresolved M10/M11 label, source literals and cofeed separation should remain unchanged. |
| native-convention | data/scale_transfers/chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.yaml; comparisons[0].comparability, comparability_basis and interpretation; src/scaleupmech/schema/scaleupmech.yaml, Comparability permissible values | context_only | The current HS2 record uses SOURCE_REPORTED_DIFFERENT for an explicitly source-reported directional endpoint difference while saying the selected pair lacks a significance test. The schema enumerates the two values without a prose definition or statistical threshold. This supports a corpus-consistency interpretation, not an automatic schema or statistical finding; HS2 science was not independently reviewed here. |
| issue-scope | https://github.com/CultureBotAI/ScaleupMech/issues/31; Live issue 31 body, captured in .temp/oa-20261213/issue-31-readback.json | context_only | Issue 31 requests only the comparison-category alignment, with existing quantities, links, matched-condition basis and cofeed separation retained. The reviewer independently checked primary evidence rather than relying on the issue as scientific proof. |
| native-check | .temp/oa-20261213/rh6829-category-initial-native.log; Reviewer execution of .venv/bin/scaleupmech validate after initial inspect | supports | Actual reviewer execution exited 0 and validated 36 current scale-transfer records. This deterministic gate cannot establish the source meaning of the category and does not remove F1. |

## Limits And Additional Notes

- This is a partial scientific review of one category selector, not full approval of the record or publication.
- Figure 5 was visually inspected, but no points, times or error bars were numerically extracted. The exact titers and relative difference come from prose.
- The schema enumerates categories without a prose definition. This finding uses primary endpoint direction and current corpus convention, not an invented schema threshold.
- No scientific record/history, original review, Git object or library entry was altered. Native validation passed; future full/vendored integration checks are owned by root.
- No previous_occurrences is assigned to an earlier clean report; this is a newly identified canonical finding with its own issue key.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T131241Z-rh6829-comparison-category-initial
kind: record
repository: CultureBotAI/ScaleupMech
title: 'RH6829 cholesterol comparison category: bounded independent issue-31 finding'
started_at: '2026-12-13T13:07:16.304007Z'
finished_at: '2026-12-13T13:12:41.470717Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The fungal agent authored the RH6829 scientific record and root
    made its earlier medium-scope edit. This reviewer authored earlier independent
    RH6829 observations but did not author or edit the scientific record. It freshly
    read the current entire record, relevant primary prose and actual Figure 5, and
    independently assessed this one-field category issue. Earlier reviews remain immutable;
    this is not a repeated full-record scientific verdict.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: 'One confirmed minor category inconsistency: the source explicitly reports
  a higher glucose-fed 50-L cholesterol titer, while the structured comparison selects
  SOURCE_REPORTED_COMPARABLE. Align only that selector with the source-reported directional
  outcome. Preserve the matched-condition basis and all source limitations; no significance
  test or causal scale inference is added.'
source:
  git_revision: c2653d4db582cb0083f41f7622a02a12f54edd90
  state: working_tree
  inputs:
  - path: .temp/oa-20261213/issue-31-readback.json
    sha256: 589fa9118aba1b122f2653e7f2cf0b904609f5fb43912fb17870ec154d07e953
    role: context
  - path: .temp/oa-20261213/rh6829-category-initial-native.log
    sha256: 070e6a167201d513a9ecd77a4356f4b240a19eedee97444e821bac58ac624ac9
    role: context
  - path: .temp/oa-20261213/rh6829-category-primary-preparation.json
    sha256: af78bec1202736344a24adf241db8c6389b8922d34208107c784f5e12be38fe0
    role: context
  - path: data/scale_transfers/chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.yaml
    sha256: ef8e5f238df13c9698ac6d82384d47f552b989d7df0b1060abeef549bd6671b8
    role: context
  - path: data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml
    sha256: 0dc97254f8e6decc1f0cb3e3e1fc5fae793e55baa9613058fc5bb4fa61472370
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Bounded scientific review of comparisons[0].comparability and the primary
    evidence needed to interpret its reported endpoint direction. The entire target
    was read for context, but no full-record reassessment is claimed.
  selection: Exact issue-31 target at canonical SHA-256 0dc97254f8e6decc1f0cb3e3e1fc5fae793e55baa9613058fc5bb4fa61472370,
    held base c2653d4db582cb0083f41f7622a02a12f54edd90.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  exclusions:
  - target: Remaining RH6829 scientific claims and all other records
    reason: Read where needed as context; not a new full-record or corpus scientific
      review.
  - target: HS2 source science, external taxonomy, new statistical calculations and
      causal scale analysis
    reason: HS2 is only a current corpus usage example; no new endpoint significance,
      ratio or mechanism is inferred.
targets:
- target_id: ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  path: data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml
  label: RH6829 glucose-fed cholesterol comparison category, issue 31
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-direction
  name: Independent endpoint-direction source check
  status: passed
  required: true
  summary: Primary sec15 and actual Figure 5 support the reported higher endpoint
    and preserve glucose-only/cofeed separation. F1 records the category inconsistency.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - source-direction
  - actual-figure
  - primary-version
- check_id: canonical-category
  name: Fresh canonical category and corpus usage check
  status: passed
  required: true
  summary: Current target and exact input hashes were read and verified; schema does
    not define a statistical threshold. No record edit was made.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - current-selector
  - native-convention
- check_id: native-validation
  name: Native closed schema, references and history validation
  status: passed
  required: true
  command: .venv/bin/scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: Reviewer execution validated 36 current records.
  scope_note: Fresh full/vendored integration gates after any future correction remain
    root work.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - native-check
evidence:
- evidence_id: source-direction
  kind: primary_source
  reference: https://doi.org/10.4014/jmb.2106.06026
  locator: 'Results and Discussion, Batch and Fed-Batch Fermentation in 5-L & 50-L
    Bioreactors, PMC9628975 sec15, first direct paragraph: Figure 5C and Figure 5E
    sentences'
  accessed_at: '2026-12-13T13:07:31.099618Z'
  support: refutes
  summary: The authors report 302.72 mg/l for glucose-fed 5 L and 330.11 mg/l for
    glucose-fed 50 L, explicitly describing the latter as 9.05% higher under the same
    conditions. Their favorable assessment of the process supplies a basis for comparison;
    the reported endpoint direction is higher. No new percentage is calculated and
    no significance or volume-only causation is inferred.
- evidence_id: actual-figure
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC9628975.1/jmb-32-9-1178-f5.jpg
  locator: Actual Figure 5, especially panel E legend and glucose-fed 5-L/50-L trajectories;
    panels C/D and source F5 caption for glucose-only versus citric-acid cofeed scope
  accessed_at: '2026-12-13T13:07:47.816535Z'
  support: supports
  summary: 'Actual source Figure 5 was viewed in memory: 151320 source bytes, SHA-256
    b79e740f84af0a0232ba98d162e5d997f1e153b19edbed051192d830bb9ef016. Panel E identifies
    separate batch 5-L, fed-batch 5-L and fed-batch 50-L trajectories and supports
    the stated direction. Caption C/E specifies glucose feeding; D is the separate
    glucose-plus-citric-acid intervention. No point, time or uncertainty was digitized.'
- evidence_id: primary-version
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC9628975/
  locator: Article title/DOI, permissions block with CC BY 4.0 link, Strain and Media
    sec3, reactor Methods sec7–sec8, sec15 and F5 caption
  accessed_at: '2026-12-13T13:07:31.099618Z'
  support: context_only
  summary: 'Existing original XML read directly outside the repository: 54889 bytes,
    SHA-256 d6109ae02ef68e6227cde84eb063686e48bca2f012cacb0c1810b9843dd1f76d. It identifies
    RH6829 and distinguishes the cofeed intervention. Medium-label and physical-control
    limits remain; this bounded review does not reapprove every source or record claim.
    Article permissions explicitly link CC BY 4.0.'
- evidence_id: current-selector
  kind: record_content
  reference: data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml
  locator: comparisons[0].comparability, comparability_basis and interpretation; measurements[0:3];
    retained conditions and limitations read as context
  accessed_at: '2026-12-13T13:09:36.428134Z'
  support: supports
  summary: Fresh canonical inspection at held c2653d4 confirms SHA-256 0dc97254f8e6decc1f0cb3e3e1fc5fae793e55baa9613058fc5bb4fa61472370.
    SOURCE_REPORTED_COMPARABLE coexists with accurate prose describing the higher
    titer. Only the selector is implicated. Existing matched-condition attribution,
    unresolved M10/M11 label, source literals and cofeed separation should remain
    unchanged.
- evidence_id: native-convention
  kind: record_content
  reference: data/scale_transfers/chlorella-sp-hs2-optimized-batch-biomass-scale-transfer.yaml
  locator: comparisons[0].comparability, comparability_basis and interpretation; src/scaleupmech/schema/scaleupmech.yaml,
    Comparability permissible values
  accessed_at: '2026-12-13T13:09:36.428134Z'
  support: context_only
  summary: The current HS2 record uses SOURCE_REPORTED_DIFFERENT for an explicitly
    source-reported directional endpoint difference while saying the selected pair
    lacks a significance test. The schema enumerates the two values without a prose
    definition or statistical threshold. This supports a corpus-consistency interpretation,
    not an automatic schema or statistical finding; HS2 science was not independently
    reviewed here.
- evidence_id: issue-scope
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/31
  locator: Live issue 31 body, captured in .temp/oa-20261213/issue-31-readback.json
  accessed_at: '2026-12-13T13:09:36.428134Z'
  support: context_only
  summary: Issue 31 requests only the comparison-category alignment, with existing
    quantities, links, matched-condition basis and cofeed separation retained. The
    reviewer independently checked primary evidence rather than relying on the issue
    as scientific proof.
- evidence_id: native-check
  kind: validation
  reference: .temp/oa-20261213/rh6829-category-initial-native.log
  locator: Reviewer execution of .venv/bin/scaleupmech validate after initial inspect
  accessed_at: '2026-12-13T13:09:36.428134Z'
  support: supports
  summary: Actual reviewer execution exited 0 and validated 36 current scale-transfer
    records. This deterministic gate cannot establish the source meaning of the category
    and does not remove F1.
assessments:
- assessment_id: reported-direction
  area: evidence
  topic: Source comparison basis versus endpoint direction
  outcome: concern
  summary: The source explicitly reports the directional increase; comparable experimental
    context does not mean similar endpoint values. The selector should follow the
    reported outcome under the existing corpus convention.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - source-direction
  - current-selector
  - native-convention
- assessment_id: scope-preservation
  area: scope
  topic: No statistical or causal promotion
  outcome: supported
  summary: Matched-condition attribution, medium-label uncertainty and the separate
    citric-acid cofeed arm remain important. The requested selector correction does
    not create a between-scale significance test, exact physical matching or volume-only
    causal conclusion.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - source-direction
  - actual-figure
  - primary-version
  - current-selector
findings:
- finding_id: F1
  issue_key: rh6829-glucose-titer-comparison-category
  category: consistency
  severity: minor
  status: open
  certainty: confirmed
  title: Comparison selector omits the source-reported higher cholesterol endpoint
  description: The current SOURCE_REPORTED_COMPARABLE selector conflicts with the
    comparison’s accurate source-reported higher-titer interpretation and the established
    use of SOURCE_REPORTED_DIFFERENT for directional endpoint differences. The Results
    statement about the same conditions supports comparison of the runs; it does not
    assert similar endpoints. Change only comparisons[0].comparability to SOURCE_REPORTED_DIFFERENT.
    This does not require or imply statistical significance.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  field_paths:
  - comparisons[0].comparability
  evidence_ids:
  - source-direction
  - actual-figure
  - current-selector
  - native-convention
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml
    role: Native scientific record maintained through just new-history
  rule_id: 'docs/record-review-profile.md: preserve the source-supported endpoint
    and comparability statement; current native corpus outcome-category convention'
  native_severity: minor
  normalization_reason: Non-blocking semantic/category inconsistency in one selector.
    Identity, reported numeric outcomes and comparison prose are already accurate
    within the inspected scope; the schema accepts both enumerated values.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/31
actions:
- action_id: A1
  description: Use the native writer for a one-selector EDIT, then obtain a scoped
    independent successor for this exact F1.
  finding_ids:
  - F1
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml
    role: Native scientific record maintained through just new-history
  acceptance_checks:
  - Only comparisons[0].comparability changes scientifically, from SOURCE_REPORTED_COMPARABLE
    to SOURCE_REPORTED_DIFFERENT.
  - All five complete quantity objects, conditions, measurements, comparison links,
    comparability_basis, interpretation, source evidence and medium/cofeed limits
    remain unchanged.
  - No new significance, equivalence, causal scale effect, ratio or converted quantity
    is introduced.
  - Native history appends an authentic EDIT; native/full/vendored checks pass and
    the successor preserves this exact F1, stable key and issue 31.
limitations:
- This is a partial scientific review of one category selector, not full approval
  of the record or publication.
- Figure 5 was visually inspected, but no points, times or error bars were numerically
  extracted. The exact titers and relative difference come from prose.
- The schema enumerates categories without a prose definition. This finding uses primary
  endpoint direction and current corpus convention, not an invented schema threshold.
- No scientific record/history, original review, Git object or library entry was altered.
  Native validation passed; future full/vendored integration checks are owned by root.
- No previous_occurrences is assigned to an earlier clean report; this is a newly
  identified canonical finding with its own issue key.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/31
- https://doi.org/10.4014/jmb.2106.06026
- https://pmc-oa-opendata.s3.amazonaws.com/PMC9628975.1/jmb-32-9-1178-f5.jpg
tags:
- independent
- scientific-review
- partial-review
- issue-31
- comparison-category
```
