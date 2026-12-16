# SW5 lipid-comparison timing: scoped independent issue-28 finding

- Review: 20261213T121155Z-sw5-lipid-timing-initial
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T12:10:20Z
- Finished UTC: 2026-12-13T12:11:55Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One confirmed minor scope defect in the lipid comparison: uncertain growth-rate windows are carried into its basis and attached context despite both lipid observations explicitly being at week 6. Replace the generic claim/locator with lipid-specific timing and denominator support while retaining the separate statistical, nitrate and physical-control limits. No full-record verdict is assigned.

## Scope And Provenance

Bounded reassessment of comparisons[1].comparability_basis, comparisons[1].evidence[1].claim and comparisons[1].evidence[1].locator in the named SW5 record. The complete three-field issue scope was assessed; other record science was not re-reviewed.

Selection: Exact issue-28 lipid-comparison scope at canonical SHA256 a189439c38a64cf79f3f89cdb78de58a6921347bb216a6aded5324f63512695e and held HEAD 38510f56529b7530d4ea4e65c317e3b39363f2da.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 38510f56529b7530d4ea4e65c317e3b39363f2da.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context | data/scale_transfers/chlorella-sp-sw5-same-inoculum-scale-context.yaml | maintained | Chlorella sp. SW5 lipid-comparison timing scope |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent bounded primary-source assessment | passed | True | ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context | Actual Table1/2 header-footnote links, selected lipid cells, Equation3 and §2.6 plus retained-limit context read independently. F1 records the confirmed source-scope defect. |
| Fresh exact canonical field inspection | passed | True | ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context | Expected canonical hash and all three current affected fields verified after hold release; no record edit. |
| Native schema, references and history validation | passed | True | ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context | Reviewer execution passed for 30 current records. |

## Scientific And Domain Assessments

### Lipid timing versus growth-rate interval

scope: concern. Targets: ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context.

The selected lipid observations have a common explicit week 6, but current comparison basis and generic attached context cite growth-rate time windows. The evidence locator should specifically identify the lipid column footnotes and Equation3.

### Independent limits retained after timing correction

evidence: supported. Targets: ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context.

Common sampling week and dry-biomass denominator support accurate endpoint context. They do not establish between-scale statistical equivalence, resolve nitrate stock-versus-medium wording or prove complete matched physical controls. Those limits remain appropriate within this bounded assessment.

## Findings

### F1: Growth-rate timing uncertainty is misapplied to the week-6 lipid comparison

minor / open / confirmed; issue key: sw5-lipid-comparison-timing-scope.

The lipid comparability basis and its attached generic context evidence include uncertain growth-rate windows as a limit of this lipid comparison. The selected lipid values explicitly share week 6 and a dry-biomass denominator. The cited general locator also omits the specific lipid-assay and week-6 footnote anchors needed for that scope. State common week-6 sampling and the extracted-lipid/dry-biomass denominator in the comparison and its directly attached context. Retain nitrate ambiguity, incomplete physical controls and within-volume statistical limits; keep uncertain growth-rate intervals with the growth comparison.

## Recommended Actions And Acceptance Checks

### A1

Use the native writer for the three lipid-specific wording/locator corrections, then obtain an independent successor for this exact F1.

- Both the lipid comparison basis and its attached context explicitly state week6 and extracted-lipid mass relative to dry biomass.
- The attached locator names the selected Table1/2 lipid headers and week6 footnotes, Equation3 and relevant statistical/context passages.
- All six complete quantity objects and every growth-comparison field remain unchanged; the unrelated growth-rate-window qualifier is removed only from the lipid-specific fields.
- Nitrate basis, physical-control and within-volume statistical limits remain explicit, with no new equivalence or causal assertion.
- Native correction/history validates and a successor preserves this exact issue key and F1 identity; root completes integration gates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| week-six | https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml; Tables 1/T1 and 2/T2: lipid content (% DW) headers, selected 10⁶ cells/mL rows, captions and linked table footnotes Tfn1/Tfn2 | refutes | Both lipid-content headers explicitly link to a footnote assigning those values to week 6. The growth-rate headers do not carry that footnote. Selected lipid entries are 42.27 ± 5.05 and 46.98 ± 5.30 % DW. Their common reported week contradicts applying uncertain growth-rate time windows as a limitation of this lipid comparison. |
| lipid-basis | https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml; Section 2.4 Lipid content and lipid productivity determination (s2-4), sole paragraph and actual MathML Equation 3 | supports | Weekly analytical samples are dried, lipids extracted and recovered extract weighed. Equation 3 expresses extracted lipid mass divided by dry biomass mass times 100%. Thus the selected lipid values share a reported dry-biomass mass-fraction basis; growth-rate denominator uncertainty is a separate endpoint issue. |
| limits | https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml; Section 2.6 Data analysis (s2-6), sole paragraph; Table 1/2 captions; Sections 2.1–2.2; Section 3 (s3), direct paragraphs 1, 4 and 6 | supports | Methods states triplicates and means/SD. Table captions and Results paragraph 4 test inoculum effects within each volume, not a matched 10⁶-row between-scale comparison. Nitrate is described as 5 g/L in medium in §2.2 versus 5 g/L NaNO3 nutrient stock in Results paragraph 6. Cultivation and aeration descriptions do not establish complete matched physical control. Common week 6 does not remove those independent limits or establish equivalence. |
| source-version | https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml; Original publisher XML and article-specific permissions | supports | Anonymous original XML read in memory: 93462 bytes, SHA256 982797f1f05621a4d23b06e9bae82815ad0fcaa97ee3c9b17fe6f746ece52704. Permissions credit Copyright 2024 Abdul-Sani, Chin, Yong and Misson and explicitly link CC BY 4.0. No source snapshot or shared-library claim is made. |
| current-fields | data/scale_transfers/chlorella-sp-sw5-same-inoculum-scale-context.yaml; comparisons[1].comparability_basis; comparisons[1].evidence[1].claim; comparisons[1].evidence[1].locator | supports | Fresh inspection at HEAD 38510f56529b7530d4ea4e65c317e3b39363f2da confirms canonical SHA256 a189439c38a64cf79f3f89cdb78de58a6921347bb216a6aded5324f63512695e. The lipid basis explicitly includes growth-rate time windows; its attached generic context repeats that interval issue and lacks the lipid-assay/week-6-specific locator. The record’s individual lipid sampling contexts already state week 6. No scientific field was edited. |
| issue-scope | https://github.com/CultureBotAI/ScaleupMech/issues/28; Issue body, as inspected in root-provided .temp/oa-20261213/issue-28-readback.json | context_only | Issue 28 requests common week-6 lipid sampling and dry-biomass basis while retaining within-volume statistics and unresolved physical controls. The reviewer independently verified the source rather than treating the issue as scientific proof. |
| native-check | .venv/bin/scaleupmech validate; Reviewer execution after fresh canonical inspect | supports | Direct reviewer execution exited 0 and validated 30 current scale-transfer records. Deterministic validation does not resolve the confirmed source-scope defect. |

## Limits And Additional Notes

- This is a partial scientific review confined to three named fields, not approval of the full record or source publication.
- No new figure reinspection is claimed; actual table links and Equation3 suffice for this finding.
- No scientific record/history, Git object, source snapshot or library entry was created or changed by this reviewer. The prior clean review remains an immutable earlier observation.
- The private preparation is not a canonical predecessor. This new open finding contains no previous_occurrences or fabricated disposition.
- Only native validation was directly rerun. Full/vendored/hosted checks following the future correction are integration work owned by root.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T121155Z-sw5-lipid-timing-initial
kind: record
repository: CultureBotAI/ScaleupMech
title: 'SW5 lipid-comparison timing: scoped independent issue-28 finding'
started_at: '2026-12-13T12:10:20Z'
finished_at: '2026-12-13T12:11:55Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This reviewer did not author the SW5 scientific record, its
    earlier clean canonical review or root’s proposed correction. It independently
    read the actual publisher table headers/footnotes, Equation 3, statistics and
    relevant context, then freshly inspected the current three canonical fields. This
    is a bounded source-scope assessment, not a new full-record review.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: 'One confirmed minor scope defect in the lipid comparison: uncertain growth-rate
  windows are carried into its basis and attached context despite both lipid observations
  explicitly being at week 6. Replace the generic claim/locator with lipid-specific
  timing and denominator support while retaining the separate statistical, nitrate
  and physical-control limits. No full-record verdict is assigned.'
source:
  git_revision: 38510f56529b7530d4ea4e65c317e3b39363f2da
  state: working_tree
  inputs:
  - path: data/scale_transfers/chlorella-sp-sw5-same-inoculum-scale-context.yaml
    sha256: a189439c38a64cf79f3f89cdb78de58a6921347bb216a6aded5324f63512695e
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Bounded reassessment of comparisons[1].comparability_basis, comparisons[1].evidence[1].claim
    and comparisons[1].evidence[1].locator in the named SW5 record. The complete three-field
    issue scope was assessed; other record science was not re-reviewed.
  selection: Exact issue-28 lipid-comparison scope at canonical SHA256 a189439c38a64cf79f3f89cdb78de58a6921347bb216a6aded5324f63512695e
    and held HEAD 38510f56529b7530d4ea4e65c317e3b39363f2da.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  exclusions:
  - target: Remaining SW5 scientific fields and all other records
    reason: No new full-record or corpus-level scientific assessment is requested.
      Native validation is deterministic only.
  - target: Growth-rate comparison, complete original figure assessment, raw data
      and external strain accession
    reason: The timing/denominator issue is established by actual primary tables and
      Methods; these broader areas are outside the bounded review.
targets:
- target_id: ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  path: data/scale_transfers/chlorella-sp-sw5-same-inoculum-scale-context.yaml
  label: Chlorella sp. SW5 lipid-comparison timing scope
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/chlorella-sp-sw5-same-inoculum-scale-context.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-source
  name: Independent bounded primary-source assessment
  status: passed
  required: true
  summary: Actual Table1/2 header-footnote links, selected lipid cells, Equation3
    and §2.6 plus retained-limit context read independently. F1 records the confirmed
    source-scope defect.
  target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  evidence_ids:
  - week-six
  - lipid-basis
  - limits
  - source-version
- check_id: canonical-fields
  name: Fresh exact canonical field inspection
  status: passed
  required: true
  summary: Expected canonical hash and all three current affected fields verified
    after hold release; no record edit.
  target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  evidence_ids:
  - current-fields
- check_id: native-validation
  name: Native schema, references and history validation
  status: passed
  required: true
  command: .venv/bin/scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: Reviewer execution passed for 30 current records.
  scope_note: Full/vendored integration checks after correction remain root work;
    this native result does not certify scientific support.
  target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  evidence_ids:
  - native-check
evidence:
- evidence_id: week-six
  kind: primary_source
  reference: https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml
  locator: 'Tables 1/T1 and 2/T2: lipid content (% DW) headers, selected 10⁶ cells/mL
    rows, captions and linked table footnotes Tfn1/Tfn2'
  accessed_at: '2026-12-13T12:02:38Z'
  support: refutes
  summary: Both lipid-content headers explicitly link to a footnote assigning those
    values to week 6. The growth-rate headers do not carry that footnote. Selected
    lipid entries are 42.27 ± 5.05 and 46.98 ± 5.30 % DW. Their common reported week
    contradicts applying uncertain growth-rate time windows as a limitation of this
    lipid comparison.
- evidence_id: lipid-basis
  kind: primary_source
  reference: https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml
  locator: Section 2.4 Lipid content and lipid productivity determination (s2-4),
    sole paragraph and actual MathML Equation 3
  accessed_at: '2026-12-13T12:02:38Z'
  support: supports
  summary: Weekly analytical samples are dried, lipids extracted and recovered extract
    weighed. Equation 3 expresses extracted lipid mass divided by dry biomass mass
    times 100%. Thus the selected lipid values share a reported dry-biomass mass-fraction
    basis; growth-rate denominator uncertainty is a separate endpoint issue.
- evidence_id: limits
  kind: primary_source
  reference: https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml
  locator: Section 2.6 Data analysis (s2-6), sole paragraph; Table 1/2 captions; Sections
    2.1–2.2; Section 3 (s3), direct paragraphs 1, 4 and 6
  accessed_at: '2026-12-13T12:02:38Z'
  support: supports
  summary: Methods states triplicates and means/SD. Table captions and Results paragraph
    4 test inoculum effects within each volume, not a matched 10⁶-row between-scale
    comparison. Nitrate is described as 5 g/L in medium in §2.2 versus 5 g/L NaNO3
    nutrient stock in Results paragraph 6. Cultivation and aeration descriptions do
    not establish complete matched physical control. Common week 6 does not remove
    those independent limits or establish equivalence.
- evidence_id: source-version
  kind: primary_source
  reference: https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml
  locator: Original publisher XML and article-specific permissions
  accessed_at: '2026-12-13T12:02:38Z'
  support: supports
  summary: 'Anonymous original XML read in memory: 93462 bytes, SHA256 982797f1f05621a4d23b06e9bae82815ad0fcaa97ee3c9b17fe6f746ece52704.
    Permissions credit Copyright 2024 Abdul-Sani, Chin, Yong and Misson and explicitly
    link CC BY 4.0. No source snapshot or shared-library claim is made.'
- evidence_id: current-fields
  kind: record_content
  reference: data/scale_transfers/chlorella-sp-sw5-same-inoculum-scale-context.yaml
  locator: comparisons[1].comparability_basis; comparisons[1].evidence[1].claim; comparisons[1].evidence[1].locator
  accessed_at: '2026-12-13T12:11:55Z'
  support: supports
  summary: Fresh inspection at HEAD 38510f56529b7530d4ea4e65c317e3b39363f2da confirms
    canonical SHA256 a189439c38a64cf79f3f89cdb78de58a6921347bb216a6aded5324f63512695e.
    The lipid basis explicitly includes growth-rate time windows; its attached generic
    context repeats that interval issue and lacks the lipid-assay/week-6-specific
    locator. The record’s individual lipid sampling contexts already state week 6.
    No scientific field was edited.
- evidence_id: issue-scope
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/28
  locator: Issue body, as inspected in root-provided .temp/oa-20261213/issue-28-readback.json
  accessed_at: '2026-12-13T12:11:55Z'
  support: context_only
  summary: Issue 28 requests common week-6 lipid sampling and dry-biomass basis while
    retaining within-volume statistics and unresolved physical controls. The reviewer
    independently verified the source rather than treating the issue as scientific
    proof.
- evidence_id: native-check
  kind: validation
  reference: .venv/bin/scaleupmech validate
  locator: Reviewer execution after fresh canonical inspect
  accessed_at: '2026-12-13T12:11:55Z'
  support: supports
  summary: Direct reviewer execution exited 0 and validated 30 current scale-transfer
    records. Deterministic validation does not resolve the confirmed source-scope
    defect.
assessments:
- assessment_id: timing-scope
  area: scope
  topic: Lipid timing versus growth-rate interval
  outcome: concern
  summary: The selected lipid observations have a common explicit week 6, but current
    comparison basis and generic attached context cite growth-rate time windows. The
    evidence locator should specifically identify the lipid column footnotes and Equation3.
  target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  evidence_ids:
  - week-six
  - lipid-basis
  - current-fields
- assessment_id: remaining-limits
  area: evidence
  topic: Independent limits retained after timing correction
  outcome: supported
  summary: Common sampling week and dry-biomass denominator support accurate endpoint
    context. They do not establish between-scale statistical equivalence, resolve
    nitrate stock-versus-medium wording or prove complete matched physical controls.
    Those limits remain appropriate within this bounded assessment.
  target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  evidence_ids:
  - lipid-basis
  - limits
findings:
- finding_id: F1
  issue_key: sw5-lipid-comparison-timing-scope
  category: scope
  severity: minor
  status: open
  certainty: confirmed
  title: Growth-rate timing uncertainty is misapplied to the week-6 lipid comparison
  description: The lipid comparability basis and its attached generic context evidence
    include uncertain growth-rate windows as a limit of this lipid comparison. The
    selected lipid values explicitly share week 6 and a dry-biomass denominator. The
    cited general locator also omits the specific lipid-assay and week-6 footnote
    anchors needed for that scope. State common week-6 sampling and the extracted-lipid/dry-biomass
    denominator in the comparison and its directly attached context. Retain nitrate
    ambiguity, incomplete physical controls and within-volume statistical limits;
    keep uncertain growth-rate intervals with the growth comparison.
  target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  field_paths:
  - comparisons[1].comparability_basis
  - comparisons[1].evidence[1].claim
  - comparisons[1].evidence[1].locator
  evidence_ids:
  - week-six
  - lipid-basis
  - limits
  - current-fields
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/chlorella-sp-sw5-same-inoculum-scale-context.yaml
    role: Native scientific record maintained through just new-history
  rule_id: 'docs/record-review-profile.md: bind sampling context, endpoint basis and
    comparison scope to primary evidence'
  native_severity: minor
  normalization_reason: Bounded wording and evidence-scope error; the endpoint literals,
    context-only classification and existing individual lipid sampling contexts are
    already correct.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/28
actions:
- action_id: A1
  description: Use the native writer for the three lipid-specific wording/locator
    corrections, then obtain an independent successor for this exact F1.
  finding_ids:
  - F1
  target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/chlorella-sp-sw5-same-inoculum-scale-context.yaml
    role: Native scientific record maintained through just new-history
  acceptance_checks:
  - Both the lipid comparison basis and its attached context explicitly state week6
    and extracted-lipid mass relative to dry biomass.
  - The attached locator names the selected Table1/2 lipid headers and week6 footnotes,
    Equation3 and relevant statistical/context passages.
  - All six complete quantity objects and every growth-comparison field remain unchanged;
    the unrelated growth-rate-window qualifier is removed only from the lipid-specific
    fields.
  - Nitrate basis, physical-control and within-volume statistical limits remain explicit,
    with no new equivalence or causal assertion.
  - Native correction/history validates and a successor preserves this exact issue
    key and F1 identity; root completes integration gates.
limitations:
- This is a partial scientific review confined to three named fields, not approval
  of the full record or source publication.
- No new figure reinspection is claimed; actual table links and Equation3 suffice
  for this finding.
- No scientific record/history, Git object, source snapshot or library entry was created
  or changed by this reviewer. The prior clean review remains an immutable earlier
  observation.
- The private preparation is not a canonical predecessor. This new open finding contains
  no previous_occurrences or fabricated disposition.
- Only native validation was directly rerun. Full/vendored/hosted checks following
  the future correction are integration work owned by root.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/28
- https://doi.org/10.3389/fenrg.2024.1490421
- https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml
tags:
- independent
- scientific-review
- partial-review
- issue-28
- sampling-scope
```
