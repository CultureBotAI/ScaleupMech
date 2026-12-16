# NCYC 4331 concentration comparison categories: bounded independent issue-33 finding

- Review: 20261213T132217Z-ncyc4331-comparison-categories-initial
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T13:20:37.419520Z
- Finished UTC: 2026-12-13T13:22:17.869190Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One confirmed minor finding affects two selectors: source-reported higher maximum biomass and slightly higher maximum lipid concentration at 50 L are encoded as SOURCE_REPORTED_COMPARABLE. Change only those two categories to SOURCE_REPORTED_DIFFERENT while retaining broader source similarity, the unchanged productivity comparison and all source quantities and limitations.

## Scope And Provenance

Bounded scientific review of the three existing endpoint selectors, with a confirmed finding limited to the first two concentration-maxima categories. The full target was read for context; no new full-record or full-publication verdict is claimed.

Selection: Exact NCYC 4331 target at SHA-256 95f7d9cc0eac32d459cae6d572f1b9766892989888e3a1292b1afe1581564fe3 on held base c2653d4db582cb0083f41f7622a02a12f54edd90.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base c2653d4db582cb0083f41f7622a02a12f54edd90.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml | maintained | NCYC 4331 batch concentration maxima categories, issue 33 |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary comparison-scope assessment | passed | True | ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | Read complete retained sections and Table 1; confirmed F1 while retaining broader similarity and the PL/rL,max distinction. |
| Fresh exact target and provenance inspection | passed | True | ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | Input hashes are unchanged between successful initial and final inspections. Earlier reviewer involvement is disclosed; no scientific record edit was made. |
| Native closed schema, reference and history validation | passed | True | ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer | Own actual execution validated 36 records. |

## Scientific And Domain Assessments

### Endpoint direction and structured categories

evidence: concern. Targets: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.

Primary prose explicitly reports the selected maxima as higher at 50 L; their categories should preserve that direction under the native outcome-category convention.

### Similar profiles and distinct productivity

scope: supported. Targets: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.

Overall performance and lipid profiles remain source-reported similar. No directional finding is newly asserted for PL, and the rL,max narrative is not substituted for PL. The first two selector changes leave all three comparison bases and interpretations intact.

## Findings

### F1: Two concentration-maxima selectors omit source-reported endpoint differences

minor / open / confirmed; issue key: ncyc4331-batch-concentration-comparison-categories.

SOURCE_REPORTED_COMPARABLE in comparisons[0] and comparisons[1] does not retain the explicit greater-DCW and slightly-higher-lipid-concentration judgments for the selected maxima. Set these two selectors to SOURCE_REPORTED_DIFFERENT. The broader similarity judgment remains in source evidence and comparison prose; comparisons[2] concerns a distinct calculated PL endpoint and is unchanged. No significance test or isolated causal scale effect is implied.

## Recommended Actions And Acceptance Checks

### A1

Apply a native EDIT changing only the two concentration-maxima selectors, then obtain an independently saved scoped successor for this exact F1.

- Only comparisons[0].comparability and comparisons[1].comparability change scientifically, from SOURCE_REPORTED_COMPARABLE to SOURCE_REPORTED_DIFFERENT.
- All ten complete quantity objects, all condition and measurement fields, all comparison links and evidence, and all limitations remain unchanged.
- The complete comparisons[2] productivity object and the broad kinetic/yield and lipid-profile similarity context are preserved. No rL,max value is substituted for PL.
- No significance, equivalence, new ratio, percentage or volume-only causation is introduced.
- History appends one authentic EDIT, required native/full/vendored gates pass, and the successor resolves this exact F1 with the stable key and issue 33.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| maxima-direction | https://doi.org/10.1186/s13068-020-01756-2; Results and discussion / Maltooligosaccharide uptake by M. pulcherrima, Sec3 / Par37, first sentence; actual Table 1 phosphoric-acid batch rows | refutes | The source explicitly describes greater DCW and a slightly higher lipid concentration at 50 L. Table 1 binds the selected phosphoric-acid maxima to 37.8 ± 0.2 and 46.3 g L−1 DCW, and 14.0 ± 0.2 and 15.8 g L−1 lipid. The evidence supports a reported direction, not a newly calculated difference or a significance test. |
| broader-similarity | https://doi.org/10.1186/s13068-020-01756-2; Results and discussion / Scale comparison and productivity, Sec6 / Par46–Par48, especially Par47; Figure 6 caption as text | supports | The authors judge overall kinetic and yield behavior similar across scales and explicitly describe similar lipid concentration profiles. That broader statement remains valid source context alongside the directional maxima. It is not discarded or transformed into an equivalence test. |
| productivity-boundary | https://doi.org/10.1186/s13068-020-01756-2; Actual Table 1 full headers and footnotes, PL and rL,max columns; Par37 rate sentence; Analytical methods / Par66; Replication / Par69 | supports | The curated PL values are 0.11 ± 0.00 and 0.10 g L−1 h−1, calculated using total produced lipids and the source-defined batch tf at maximum DCW. Par37 calls maximum lipid production rates similar, but rL,max is a distinct Table 1 column. The selected concentration finding does not authorize changing the PL selector. Two-liter batches are duplicates with mean ± SE, while 50 L is a singlicate; no significance or equivalence is inferred. |
| primary-version | https://pmc.ncbi.nlm.nih.gov/articles/PMC7367368/; Existing original PMC7367368.1.xml: DOI and permissions; Sec3, Sec6, Table 1, Par66 and Par69 | context_only | Cached original read outside the repository: 119220 bytes, SHA-256 360a1955004bdd2d45cfb52258d807a4177048a22fa2150ef32bd61cdcecbc46. Article-specific permissions identify CC BY 4.0, copyright The Author(s) 2020, with the stated third-party exception. Complete named sections, table headers/rows/footnotes and calculation/replication passages were read. No new graphical inspection or numerical digitization is claimed. |
| current-categories | data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml; comparisons[0:3] in full; measurements and all other target fields read as context | supports | The first two selectors are SOURCE_REPORTED_COMPARABLE despite comparison prose preserving higher biomass and slightly higher lipid concentration. The third comparison addresses source-calculated PL and remains separately scoped. Exact current target SHA-256 is 95f7d9cc0eac32d459cae6d572f1b9766892989888e3a1292b1afe1581564fe3. |
| prior-review-context | reviews/structured/20261213T103536Z-ncyc4331-independent/review.yaml; Reviewer identity, independence statement, declared scope and original verdict; SHA-256 d76d64bfafb5d4249e3e0c53b004d2dc4bca1c57802184007a3ae85962d715d9 | context_only | This reviewer authored the earlier independent full scientific assessment and missed the two selector inconsistencies. The earlier artifact is preserved unchanged. It is historical context, not a previous occurrence of this newly identified finding. |
| author-and-issue-context | https://github.com/CultureBotAI/ScaleupMech/issues/33; Live issue readback and private ncyc4331-selector-author-source-check.json; these are context, not scientific authority for the verdict | context_only | The fungal author disclosed the selector concern, root independently checked it, and lead filed issue 33. This reviewer independently read the primary sections and table before confirming the bounded finding. Original scientific authorship belongs to the fungal agent; root made the prior locator edit. |
| native-validation | .temp/oa-20261213/ncyc4331-category-initial-native.log; Reviewer execution of .venv/bin/scaleupmech validate after successful canonical inspect | supports | Actual reviewer execution exited 0 and validated 36 current scale-transfer records. The deterministic gate does not adjudicate the reported scientific meaning of either category. Fresh combined full/vendored checks after the upcoming correction remain root-owned. |

## Limits And Additional Notes

- This is a partial selector review, not a renewed full scientific review of the publication or record.
- Explicit prose and actual JATS table values support the finding; no new source graphics or raw replicate data were inspected.
- The schema accepts both enum values and does not specify a statistical threshold. The endpoint-specific source narrative supports the correction; unequal numeric values alone would not.
- Earlier clean reviews remain unchanged. No previous_occurrences is assigned to those reviews because this is a new canonical finding occurrence.
- Native validation passed for 36 records. Root owns the upcoming combined full/vendored integration run; those checks are not presumed complete.
- No record/history, existing review, source file, library entry or Git state was altered by this reviewer.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T132217Z-ncyc4331-comparison-categories-initial
kind: record
repository: CultureBotAI/ScaleupMech
title: 'NCYC 4331 concentration comparison categories: bounded independent issue-33
  finding'
started_at: '2026-12-13T13:20:37.419520Z'
finished_at: '2026-12-13T13:22:17.869190Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The fungal agent authored the prospective science and root performed
    native creation and the later source-locator correction. This reviewer did not
    author or edit the scientific record. It authored the earlier private and canonical
    independent assessments and missed these selectors; those reviews remain immutable.
    It now independently reads the exact current record and primary prose/table for
    this bounded finding, with root, author and lead checks disclosed as contextual
    leads.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: 'One confirmed minor finding affects two selectors: source-reported higher
  maximum biomass and slightly higher maximum lipid concentration at 50 L are encoded
  as SOURCE_REPORTED_COMPARABLE. Change only those two categories to SOURCE_REPORTED_DIFFERENT
  while retaining broader source similarity, the unchanged productivity comparison
  and all source quantities and limitations.'
source:
  git_revision: c2653d4db582cb0083f41f7622a02a12f54edd90
  state: working_tree
  inputs:
  - path: .temp/oa-20261213/issue33-initial-readback.json
    sha256: 827df039b2ad3ea68165bffeb52e158bb378deff431ba2c1c58120926487f979
    role: context
  - path: .temp/oa-20261213/ncyc4331-category-initial-native.log
    sha256: 070e6a167201d513a9ecd77a4356f4b240a19eedee97444e821bac58ac624ac9
    role: context
  - path: .temp/oa-20261213/ncyc4331-selector-author-source-check.json
    sha256: 4b94851469135cbdf9162a40774c4c26353df79a549da96cd908b8fd947ea5ad
    role: context
  - path: data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml
    sha256: 95f7d9cc0eac32d459cae6d572f1b9766892989888e3a1292b1afe1581564fe3
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: reviews/structured/20261213T103536Z-ncyc4331-independent/review.yaml
    sha256: d76d64bfafb5d4249e3e0c53b004d2dc4bca1c57802184007a3ae85962d715d9
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Bounded scientific review of the three existing endpoint selectors,
    with a confirmed finding limited to the first two concentration-maxima categories.
    The full target was read for context; no new full-record or full-publication verdict
    is claimed.
  selection: Exact NCYC 4331 target at SHA-256 95f7d9cc0eac32d459cae6d572f1b9766892989888e3a1292b1afe1581564fe3
    on held base c2653d4db582cb0083f41f7622a02a12f54edd90.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  exclusions:
  - target: All other scientific record claims and other corpus records
    reason: Context read does not constitute renewed scientific approval of those
      claims.
  - target: New graphic digitization, significance/equivalence analysis, ratios and
      semi-continuous or nitric-acid comparisons
    reason: The finding is grounded in explicit primary prose and the matched phosphoric-acid
      Table 1 rows.
targets:
- target_id: ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  path: data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml
  label: NCYC 4331 batch concentration maxima categories, issue 33
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: source-selector-scope
  name: Independent primary comparison-scope assessment
  status: passed
  required: true
  summary: Read complete retained sections and Table 1; confirmed F1 while retaining
    broader similarity and the PL/rL,max distinction.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - maxima-direction
  - broader-similarity
  - productivity-boundary
  - primary-version
- check_id: canonical-inputs
  name: Fresh exact target and provenance inspection
  status: passed
  required: true
  summary: Input hashes are unchanged between successful initial and final inspections.
    Earlier reviewer involvement is disclosed; no scientific record edit was made.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - current-categories
  - prior-review-context
  - author-and-issue-context
- check_id: native-validation
  name: Native closed schema, reference and history validation
  status: passed
  required: true
  command: .venv/bin/scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: Own actual execution validated 36 records.
  scope_note: Future combined full/vendored integration gates are not yet claimed
    passed in this initial finding.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - native-validation
evidence:
- evidence_id: maxima-direction
  kind: primary_source
  reference: https://doi.org/10.1186/s13068-020-01756-2
  locator: Results and discussion / Maltooligosaccharide uptake by M. pulcherrima,
    Sec3 / Par37, first sentence; actual Table 1 phosphoric-acid batch rows
  accessed_at: '2026-12-13T13:20:59.958051Z'
  support: refutes
  summary: The source explicitly describes greater DCW and a slightly higher lipid
    concentration at 50 L. Table 1 binds the selected phosphoric-acid maxima to 37.8
    ± 0.2 and 46.3 g L−1 DCW, and 14.0 ± 0.2 and 15.8 g L−1 lipid. The evidence supports
    a reported direction, not a newly calculated difference or a significance test.
- evidence_id: broader-similarity
  kind: primary_source
  reference: https://doi.org/10.1186/s13068-020-01756-2
  locator: Results and discussion / Scale comparison and productivity, Sec6 / Par46–Par48,
    especially Par47; Figure 6 caption as text
  accessed_at: '2026-12-13T13:20:59.958051Z'
  support: supports
  summary: The authors judge overall kinetic and yield behavior similar across scales
    and explicitly describe similar lipid concentration profiles. That broader statement
    remains valid source context alongside the directional maxima. It is not discarded
    or transformed into an equivalence test.
- evidence_id: productivity-boundary
  kind: primary_source
  reference: https://doi.org/10.1186/s13068-020-01756-2
  locator: Actual Table 1 full headers and footnotes, PL and rL,max columns; Par37
    rate sentence; Analytical methods / Par66; Replication / Par69
  accessed_at: '2026-12-13T13:20:59.958051Z'
  support: supports
  summary: The curated PL values are 0.11 ± 0.00 and 0.10 g L−1 h−1, calculated using
    total produced lipids and the source-defined batch tf at maximum DCW. Par37 calls
    maximum lipid production rates similar, but rL,max is a distinct Table 1 column.
    The selected concentration finding does not authorize changing the PL selector.
    Two-liter batches are duplicates with mean ± SE, while 50 L is a singlicate; no
    significance or equivalence is inferred.
- evidence_id: primary-version
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7367368/
  locator: 'Existing original PMC7367368.1.xml: DOI and permissions; Sec3, Sec6, Table
    1, Par66 and Par69'
  accessed_at: '2026-12-13T13:20:59.958051Z'
  support: context_only
  summary: 'Cached original read outside the repository: 119220 bytes, SHA-256 360a1955004bdd2d45cfb52258d807a4177048a22fa2150ef32bd61cdcecbc46.
    Article-specific permissions identify CC BY 4.0, copyright The Author(s) 2020,
    with the stated third-party exception. Complete named sections, table headers/rows/footnotes
    and calculation/replication passages were read. No new graphical inspection or
    numerical digitization is claimed.'
- evidence_id: current-categories
  kind: record_content
  reference: data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml
  locator: comparisons[0:3] in full; measurements and all other target fields read
    as context
  accessed_at: '2026-12-13T13:22:17.869190Z'
  support: supports
  summary: The first two selectors are SOURCE_REPORTED_COMPARABLE despite comparison
    prose preserving higher biomass and slightly higher lipid concentration. The third
    comparison addresses source-calculated PL and remains separately scoped. Exact
    current target SHA-256 is 95f7d9cc0eac32d459cae6d572f1b9766892989888e3a1292b1afe1581564fe3.
- evidence_id: prior-review-context
  kind: record_content
  reference: reviews/structured/20261213T103536Z-ncyc4331-independent/review.yaml
  locator: Reviewer identity, independence statement, declared scope and original
    verdict; SHA-256 d76d64bfafb5d4249e3e0c53b004d2dc4bca1c57802184007a3ae85962d715d9
  accessed_at: '2026-12-13T13:22:17.869190Z'
  support: context_only
  summary: This reviewer authored the earlier independent full scientific assessment
    and missed the two selector inconsistencies. The earlier artifact is preserved
    unchanged. It is historical context, not a previous occurrence of this newly identified
    finding.
- evidence_id: author-and-issue-context
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/33
  locator: Live issue readback and private ncyc4331-selector-author-source-check.json;
    these are context, not scientific authority for the verdict
  accessed_at: '2026-12-13T13:22:17.869190Z'
  support: context_only
  summary: The fungal author disclosed the selector concern, root independently checked
    it, and lead filed issue 33. This reviewer independently read the primary sections
    and table before confirming the bounded finding. Original scientific authorship
    belongs to the fungal agent; root made the prior locator edit.
- evidence_id: native-validation
  kind: validation
  reference: .temp/oa-20261213/ncyc4331-category-initial-native.log
  locator: Reviewer execution of .venv/bin/scaleupmech validate after successful canonical
    inspect
  accessed_at: '2026-12-13T13:22:17.869190Z'
  support: supports
  summary: Actual reviewer execution exited 0 and validated 36 current scale-transfer
    records. The deterministic gate does not adjudicate the reported scientific meaning
    of either category. Fresh combined full/vendored checks after the upcoming correction
    remain root-owned.
assessments:
- assessment_id: concentration-maxima
  area: evidence
  topic: Endpoint direction and structured categories
  outcome: concern
  summary: Primary prose explicitly reports the selected maxima as higher at 50 L;
    their categories should preserve that direction under the native outcome-category
    convention.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - maxima-direction
  - current-categories
- assessment_id: broader-context
  area: scope
  topic: Similar profiles and distinct productivity
  outcome: supported
  summary: Overall performance and lipid profiles remain source-reported similar.
    No directional finding is newly asserted for PL, and the rL,max narrative is not
    substituted for PL. The first two selector changes leave all three comparison
    bases and interpretations intact.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  evidence_ids:
  - broader-similarity
  - productivity-boundary
  - current-categories
findings:
- finding_id: F1
  issue_key: ncyc4331-batch-concentration-comparison-categories
  category: consistency
  severity: minor
  status: open
  certainty: confirmed
  title: Two concentration-maxima selectors omit source-reported endpoint differences
  description: SOURCE_REPORTED_COMPARABLE in comparisons[0] and comparisons[1] does
    not retain the explicit greater-DCW and slightly-higher-lipid-concentration judgments
    for the selected maxima. Set these two selectors to SOURCE_REPORTED_DIFFERENT.
    The broader similarity judgment remains in source evidence and comparison prose;
    comparisons[2] concerns a distinct calculated PL endpoint and is unchanged. No
    significance test or isolated causal scale effect is implied.
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  field_paths:
  - comparisons[0].comparability
  - comparisons[1].comparability
  evidence_ids:
  - maxima-direction
  - broader-similarity
  - productivity-boundary
  - current-categories
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  rule_id: 'docs/record-review-profile.md: preserve the source-supported endpoint
    and comparison scope; native source-outcome category convention'
  native_severity: minor
  normalization_reason: A bounded semantic inconsistency in two valid enum selectors.
    Source quantities, identities, condition links and the broader comparison prose
    remain accurate within this inspected scope.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/33
actions:
- action_id: A1
  description: Apply a native EDIT changing only the two concentration-maxima selectors,
    then obtain an independently saved scoped successor for this exact F1.
  finding_ids:
  - F1
  target_ids:
  - ScaleupMech:metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/metschnikowia-pulcherrima-ncyc4331-batch-lipid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  acceptance_checks:
  - Only comparisons[0].comparability and comparisons[1].comparability change scientifically,
    from SOURCE_REPORTED_COMPARABLE to SOURCE_REPORTED_DIFFERENT.
  - All ten complete quantity objects, all condition and measurement fields, all comparison
    links and evidence, and all limitations remain unchanged.
  - The complete comparisons[2] productivity object and the broad kinetic/yield and
    lipid-profile similarity context are preserved. No rL,max value is substituted
    for PL.
  - No significance, equivalence, new ratio, percentage or volume-only causation is
    introduced.
  - History appends one authentic EDIT, required native/full/vendored gates pass,
    and the successor resolves this exact F1 with the stable key and issue 33.
limitations:
- This is a partial selector review, not a renewed full scientific review of the publication
  or record.
- Explicit prose and actual JATS table values support the finding; no new source graphics
  or raw replicate data were inspected.
- The schema accepts both enum values and does not specify a statistical threshold.
  The endpoint-specific source narrative supports the correction; unequal numeric
  values alone would not.
- Earlier clean reviews remain unchanged. No previous_occurrences is assigned to those
  reviews because this is a new canonical finding occurrence.
- Native validation passed for 36 records. Root owns the upcoming combined full/vendored
  integration run; those checks are not presumed complete.
- No record/history, existing review, source file, library entry or Git state was
  altered by this reviewer.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/33
- https://doi.org/10.1186/s13068-020-01756-2
tags:
- independent
- scientific-review
- partial-review
- issue-33
- comparison-category
```
