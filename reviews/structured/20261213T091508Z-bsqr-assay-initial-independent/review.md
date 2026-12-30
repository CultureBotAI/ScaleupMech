# Independent reassessment of BS-QR-052 assay-fraction scope

- Review: 20261213T091508Z-bsqr-assay-initial-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T09:13:48Z
- Finished UTC: 2026-12-13T09:15:08Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One confirmed evidence-scope defect: the verification and 500-L results inherit a supernatant attribution documented only for basal and single-variable procedures. The same unqualified statement is repeated in process context, comparison evidence and record-level evidence. The three activity values, source volume limits, model/observation distinction and contextual classification remain supported. Fresh native validation passes for nine records.

## Scope And Provenance

Complete current BS-QR-052 record and sole CREATE history, with focused reassessment of assay fraction across every measurement, comparison, process summary and repeated evidence claim.

Selection: Exact existing record selected after issue 18 identified possible overextension of the basal assay procedure.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 6bc6b28dbe19d718ef2a9766664b9b8e4447ce4f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context | data/scale_transfers/bacillus-subtilis-bs-qr-052-protease-scale-context.yaml | maintained | Bacillus subtilis BS-QR-052 alkaline protease optimization and cultivation-scale context |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary-source reassessment | passed | True | ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context | Read identity, culture and assay Methods, relevant Results, Figure 1 and Figure 5 captions, Discussion 4.2, copyright and linked licence. Compared the whole canonical record and exact issue 18 fields; F1 records the confirmed scope defect. |
| Native schema, references and history validation | passed | True | ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context | Direct execution exited 0 and validated nine scale-transfer records, including the target and its CREATE history. |

## Scientific And Domain Assessments

### Assay fraction must remain specific to the documented procedure

evidence: concern. Targets: ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context.

F1 confirms unsupported transfer of the basal/single-variable supernatant attribution to verification and scale-up, including repeated evidence and the process summary. The common formula does not establish identical sample preparation.

### Observed activities, timing and normalization

quantity: supported. Targets: ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context.

All three observed activity values and units are supported, prediction remains separate, distinct sampling contexts remain explicit, and the mass-versus-volume normalization inconsistency is not silently repaired.

### Strain, volume boundaries, cultivation controls and contextual comparisons

scope: supported. Targets: ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context.

The source strain label, separate experimental stages, medium/control changes, unspecified verification volume and contextual classification are supported. Source-relative improvements do not become isolated scale effects.

### Source licence and historical review preservation

provenance: supported. Targets: ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context.

The primary licence and citation were verified; the current target and CREATE history are inspected. A new finding is recorded separately from the earlier clean review.

## Findings

### F1: Supernatant attribution is extended beyond its documented assay scope

minor / open / confirmed; issue key: bs-qr-052-assay-fraction-scope.

The verification and 500-L quantity bases state activity in fermentation supernatant, although Sections 2.3–2.4 explicitly describe this fraction only for basal and single-variable experiments. Section 2.6 samples fermentation broth and Sections 3.4–3.5 do not identify the processed fraction of the later runs. The unqualified assay assertion is also repeated under both later measurements, both comparisons and record-level evidence, while process_context.summary generalizes supernatant across the study. Scope supernatant to the documented procedures and identify the later run-specific fraction as unspecified. Preserve the observed activities, common calculation and unresolved u/g versus U/mL normalization.

## Recommended Actions And Acceptance Checks

### A1

Use the native writer to scope the assay-fraction wording across all repeated claims, then obtain independent corrected-record re-review.

- Later verification and 500-L measurement bases state that the run-specific processed fraction is unspecified.
- Process summary and every repeated assay claim scope supernatant to Sections 2.3–2.4 without implying the same preparation for later runs.
- The basal supernatant attribution, observed quantities, model boundary and normalization discrepancy remain intact.
- Native validation passes and a successor review explicitly resolves this exact F1 occurrence; root completes final integration gates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| assay-fraction | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1301065/full; Sections 2.3 and 2.4 centrifugation/supernatant sentences; Section 2.3 calculation introduction and equation definitions; Sections 2.5, 2.6, 3.4 final paragraph and 3.5 | partial | Sections 2.3 and 2.4 explicitly collect supernatant after centrifugation for basal and single-variable experiments. Section 2.6 instead describes broth sampling for scale-up, without identifying subsequent processing. Sections 3.4 and 3.5 report verification and 500-L activity without specifying their processed fraction. Section 2.3 applies a calculation formula to all samples; that statement supplies a common calculation, not a run-specific centrifugation or supernatant assertion. The record overextends the latter attribution. |
| quantities-time | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1301065/full; Sections 3.1, 3.4 final paragraph, 3.5; Abstract; Sections 2.1, 2.3 and 2.6; Figure 1 caption | supports | Observed activities are 598 U/mL at 96 h in the 120-h basal run, 1780.03 U/mL in verification and 1798.33 U/mL at 94 h in the 96-h scale-up run. The 1787.91-U/mL value is predicted. The verification paragraph leaves its sampling instant unstated despite the abstract 96-h optimization context. General three-biological-replicate wording and ambiguous Figure 1 error terminology are preserved without fabricated uncertainty. The activity definition and unresolved u/g equation versus U/mL result basis are retained. |
| conditions-scope | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1301065/full; Sections 2.1–2.6; Section 3.4 final paragraph; Section 3.5; Figures 1 and 5 captions; Discussion 4.2 | supports | The source label is Bacillus subtilis BS-QR-052, with genus-level identification described. Figure 1 names a 50-L laboratory fermenter; its broth wording is also retained. The single-variable 10-L vessel and 70% fill are not assigned to verification. The 500-L wording does not independently distinguish vessel and working volume. Medium, control and time differences support SCALE_CONTEXT with CONTEXT_ONLY comparisons; prediction, ambiguous cell/spore counts and prospective fed-batch use remain excluded. Basal and optimized ingredient/control transcriptions and source percentage/airflow notation match. |
| rights | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1301065/full; Publisher title, citation and Copyright block; Creative Commons hyperlink | supports | The publisher identifies Sun et al. (2023), DOI 10.3389/fmicb.2023.1301065, and attributes the article to its authors under CC BY. The inspected licence hyperlink resolves directly to https://creativecommons.org/licenses/by/4.0/. |
| current-record | data/scale_transfers/bacillus-subtilis-bs-qr-052-protease-scale-context.yaml | supports | All current scientific fields and the CREATE sidecar were read. Both later quantity bases assert fermentation supernatant; the same unqualified assay claim appears under their quantity evidence, both comparisons and top-level evidence. The process summary also describes all activity as culture-supernatant activity. The basal supernatant statement itself is supported. |
| prior-review | reviews/structured/20261213T090443Z-bs-qr-052-independent/review.yaml | context_only | The earlier independent review passed with limitations and did not identify this sample-fraction scope defect. Its bytes are preserved and included as context in the current inspection; this new observation does not rewrite it. |
| native-check | .temp/oa-20261213/review-bsqr-assay-native-initial.log | supports | Actual direct native validation exited 0 and reported nine validated scale-transfer records. |

## Limits And Additional Notes

- The source does not establish the later run-specific sample fractions. This review does not infer whole-broth assay or assert that centrifugation was omitted; it only identifies missing reporting.
- Volume wording, verification timing, percentage conventions, error-statistic definition and assay normalization retain their existing source limitations. No conversions, ratios, uncertainty reconstruction or figure digitization were performed.
- The main primary article was inspected through the public publisher page. No source snapshot hash, supplemental source acquisition or successful shared-library publication is claimed.
- This reviewer executed current native validation only. Final full native, vendored and hosted checks after correction remain integration work owned by root.
- The earlier clean review remains immutable and is not evidence that the newly identified fraction attribution is supported. No claim about other records or future Git heads is made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T091508Z-bsqr-assay-initial-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent reassessment of BS-QR-052 assay-fraction scope
started_at: '2026-12-13T09:13:48Z'
finished_at: '2026-12-13T09:15:08Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This reviewer did not author or edit the BS-QR-052 record, its
    history or the prior clean review. The fungal agent authored the record; a different
    review agent authored the prior assessment. Prompted by issue 18, this reviewer
    independently read the publisher primary text, checked all current scientific
    fields and repeated claims, and inspected the CREATE history. The prior clean
    review is retained as a historical observation.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: 'One confirmed evidence-scope defect: the verification and 500-L results
  inherit a supernatant attribution documented only for basal and single-variable
  procedures. The same unqualified statement is repeated in process context, comparison
  evidence and record-level evidence. The three activity values, source volume limits,
  model/observation distinction and contextual classification remain supported. Fresh
  native validation passes for nine records.'
source:
  git_revision: 6bc6b28dbe19d718ef2a9766664b9b8e4447ce4f
  state: working_tree
  inputs:
  - path: data/scale_transfers/bacillus-subtilis-bs-qr-052-protease-scale-context.yaml
    sha256: dc9cf6f852136cb78c281f5e0f8e55714554a460cbf717ea575b9300d95617af
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/bacillus-subtilis-bs-qr-052-protease-scale-context/2026-12-13T090227Z-codex-discover-yeast-fungal-a97c43.yaml
    sha256: bf9b42123b034e178f69124937ca33527e4404c22365955a38606862afce20c3
    role: context
  - path: reviews/structured/20261213T090443Z-bs-qr-052-independent/review.yaml
    sha256: 8c7f54d6775d381e85dc8c3bbf73328724c40fdaab319039c1765b44bf5918d6
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Complete current BS-QR-052 record and sole CREATE history, with focused
    reassessment of assay fraction across every measurement, comparison, process summary
    and repeated evidence claim.
  selection: Exact existing record selected after issue 18 identified possible overextension
    of the basal assay procedure.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context
  exclusions:
  - target: Other records
    reason: The nine-record native validator does not independently assess their science.
  - target: Supplemental optimization tables, raw data, figure digitization and earlier
      cited publications
    reason: No retained quantity or sample-fraction claim requires importing these;
      the conclusion is bounded to the primary main text and its captions.
targets:
- target_id: ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context
  path: data/scale_transfers/bacillus-subtilis-bs-qr-052-protease-scale-context.yaml
  label: Bacillus subtilis BS-QR-052 alkaline protease optimization and cultivation-scale
    context
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/bacillus-subtilis-bs-qr-052-protease-scale-context.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-source
  name: Independent primary-source reassessment
  status: passed
  required: true
  summary: Read identity, culture and assay Methods, relevant Results, Figure 1 and
    Figure 5 captions, Discussion 4.2, copyright and linked licence. Compared the
    whole canonical record and exact issue 18 fields; F1 records the confirmed scope
    defect.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context
  evidence_ids:
  - assay-fraction
  - quantities-time
  - conditions-scope
  - rights
- check_id: native-validation
  name: Native schema, references and history validation
  status: passed
  required: true
  command: .venv/bin/scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: Direct execution exited 0 and validated nine scale-transfer records, including
    the target and its CREATE history.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context
  evidence_ids:
  - native-check
  scope_note: Deterministic validation cannot establish primary-source support. Final
    full native, vendored and hosted checks after correction remain root integration
    gates.
evidence:
- evidence_id: assay-fraction
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1301065/full
  locator: Sections 2.3 and 2.4 centrifugation/supernatant sentences; Section 2.3
    calculation introduction and equation definitions; Sections 2.5, 2.6, 3.4 final
    paragraph and 3.5
  accessed_at: '2026-12-13T09:15:08Z'
  support: partial
  summary: Sections 2.3 and 2.4 explicitly collect supernatant after centrifugation
    for basal and single-variable experiments. Section 2.6 instead describes broth
    sampling for scale-up, without identifying subsequent processing. Sections 3.4
    and 3.5 report verification and 500-L activity without specifying their processed
    fraction. Section 2.3 applies a calculation formula to all samples; that statement
    supplies a common calculation, not a run-specific centrifugation or supernatant
    assertion. The record overextends the latter attribution.
- evidence_id: quantities-time
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1301065/full
  locator: Sections 3.1, 3.4 final paragraph, 3.5; Abstract; Sections 2.1, 2.3 and
    2.6; Figure 1 caption
  accessed_at: '2026-12-13T09:15:08Z'
  support: supports
  summary: Observed activities are 598 U/mL at 96 h in the 120-h basal run, 1780.03
    U/mL in verification and 1798.33 U/mL at 94 h in the 96-h scale-up run. The 1787.91-U/mL
    value is predicted. The verification paragraph leaves its sampling instant unstated
    despite the abstract 96-h optimization context. General three-biological-replicate
    wording and ambiguous Figure 1 error terminology are preserved without fabricated
    uncertainty. The activity definition and unresolved u/g equation versus U/mL result
    basis are retained.
- evidence_id: conditions-scope
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1301065/full
  locator: Sections 2.1–2.6; Section 3.4 final paragraph; Section 3.5; Figures 1 and
    5 captions; Discussion 4.2
  accessed_at: '2026-12-13T09:15:08Z'
  support: supports
  summary: The source label is Bacillus subtilis BS-QR-052, with genus-level identification
    described. Figure 1 names a 50-L laboratory fermenter; its broth wording is also
    retained. The single-variable 10-L vessel and 70% fill are not assigned to verification.
    The 500-L wording does not independently distinguish vessel and working volume.
    Medium, control and time differences support SCALE_CONTEXT with CONTEXT_ONLY comparisons;
    prediction, ambiguous cell/spore counts and prospective fed-batch use remain excluded.
    Basal and optimized ingredient/control transcriptions and source percentage/airflow
    notation match.
- evidence_id: rights
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1301065/full
  locator: Publisher title, citation and Copyright block; Creative Commons hyperlink
  accessed_at: '2026-12-13T09:15:08Z'
  support: supports
  summary: The publisher identifies Sun et al. (2023), DOI 10.3389/fmicb.2023.1301065,
    and attributes the article to its authors under CC BY. The inspected licence hyperlink
    resolves directly to https://creativecommons.org/licenses/by/4.0/.
- evidence_id: current-record
  kind: record_content
  reference: data/scale_transfers/bacillus-subtilis-bs-qr-052-protease-scale-context.yaml
  accessed_at: '2026-12-13T09:15:08Z'
  support: supports
  summary: All current scientific fields and the CREATE sidecar were read. Both later
    quantity bases assert fermentation supernatant; the same unqualified assay claim
    appears under their quantity evidence, both comparisons and top-level evidence.
    The process summary also describes all activity as culture-supernatant activity.
    The basal supernatant statement itself is supported.
- evidence_id: prior-review
  kind: record_content
  reference: reviews/structured/20261213T090443Z-bs-qr-052-independent/review.yaml
  accessed_at: '2026-12-13T09:15:08Z'
  support: context_only
  summary: The earlier independent review passed with limitations and did not identify
    this sample-fraction scope defect. Its bytes are preserved and included as context
    in the current inspection; this new observation does not rewrite it.
- evidence_id: native-check
  kind: validation
  reference: .temp/oa-20261213/review-bsqr-assay-native-initial.log
  accessed_at: '2026-12-13T09:15:08Z'
  support: supports
  summary: Actual direct native validation exited 0 and reported nine validated scale-transfer
    records.
assessments:
- assessment_id: sample-fraction
  area: evidence
  topic: Assay fraction must remain specific to the documented procedure
  outcome: concern
  summary: F1 confirms unsupported transfer of the basal/single-variable supernatant
    attribution to verification and scale-up, including repeated evidence and the
    process summary. The common formula does not establish identical sample preparation.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context
  evidence_ids:
  - assay-fraction
  - current-record
- assessment_id: quantity-time
  area: quantity
  topic: Observed activities, timing and normalization
  outcome: supported
  summary: All three observed activity values and units are supported, prediction
    remains separate, distinct sampling contexts remain explicit, and the mass-versus-volume
    normalization inconsistency is not silently repaired.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context
  evidence_ids:
  - quantities-time
- assessment_id: identity-context
  area: scope
  topic: Strain, volume boundaries, cultivation controls and contextual comparisons
  outcome: supported
  summary: The source strain label, separate experimental stages, medium/control changes,
    unspecified verification volume and contextual classification are supported. Source-relative
    improvements do not become isolated scale effects.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context
  evidence_ids:
  - conditions-scope
- assessment_id: provenance
  area: provenance
  topic: Source licence and historical review preservation
  outcome: supported
  summary: The primary licence and citation were verified; the current target and
    CREATE history are inspected. A new finding is recorded separately from the earlier
    clean review.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context
  evidence_ids:
  - rights
  - current-record
  - prior-review
  - native-check
findings:
- finding_id: F1
  issue_key: bs-qr-052-assay-fraction-scope
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Supernatant attribution is extended beyond its documented assay scope
  description: The verification and 500-L quantity bases state activity in fermentation
    supernatant, although Sections 2.3–2.4 explicitly describe this fraction only
    for basal and single-variable experiments. Section 2.6 samples fermentation broth
    and Sections 3.4–3.5 do not identify the processed fraction of the later runs.
    The unqualified assay assertion is also repeated under both later measurements,
    both comparisons and record-level evidence, while process_context.summary generalizes
    supernatant across the study. Scope supernatant to the documented procedures and
    identify the later run-specific fraction as unspecified. Preserve the observed
    activities, common calculation and unresolved u/g versus U/mL normalization.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context
  field_paths:
  - process_context.summary
  - measurements[1].quantity.basis
  - measurements[2].quantity.basis
  - measurements[1].quantity.evidence[1]
  - measurements[2].quantity.evidence[1]
  - comparisons[0].evidence[3]
  - comparisons[1].evidence[3]
  - evidence[4]
  evidence_ids:
  - assay-fraction
  - current-record
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/bacillus-subtilis-bs-qr-052-protease-scale-context.yaml
    role: Native scientific record maintained through just new-history
  rule_id: 'docs/record-review-profile.md: bind conditions, quantities and measurement
    basis to exact source locations'
  native_severity: minor
  normalization_reason: Bounded unsupported sample-fraction specificity; numerical
    activities, strain identity, observed evidence level and the explicitly contextual
    comparison classification are unaffected. It still requires correction before
    a clean scientific disposition.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/18
actions:
- action_id: A1
  description: Use the native writer to scope the assay-fraction wording across all
    repeated claims, then obtain independent corrected-record re-review.
  finding_ids:
  - F1
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/bacillus-subtilis-bs-qr-052-protease-scale-context.yaml
    role: Native scientific record maintained through just new-history
  acceptance_checks:
  - Later verification and 500-L measurement bases state that the run-specific processed
    fraction is unspecified.
  - Process summary and every repeated assay claim scope supernatant to Sections 2.3–2.4
    without implying the same preparation for later runs.
  - The basal supernatant attribution, observed quantities, model boundary and normalization
    discrepancy remain intact.
  - Native validation passes and a successor review explicitly resolves this exact
    F1 occurrence; root completes final integration gates.
limitations:
- The source does not establish the later run-specific sample fractions. This review
  does not infer whole-broth assay or assert that centrifugation was omitted; it only
  identifies missing reporting.
- Volume wording, verification timing, percentage conventions, error-statistic definition
  and assay normalization retain their existing source limitations. No conversions,
  ratios, uncertainty reconstruction or figure digitization were performed.
- The main primary article was inspected through the public publisher page. No source
  snapshot hash, supplemental source acquisition or successful shared-library publication
  is claimed.
- This reviewer executed current native validation only. Final full native, vendored
  and hosted checks after correction remain integration work owned by root.
- The earlier clean review remains immutable and is not evidence that the newly identified
  fraction attribution is supported. No claim about other records or future Git heads
  is made.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T090443Z-bs-qr-052-independent
  relationship: New independent source reassessment records a previously missed scope
    defect while retaining the earlier clean observation unchanged.
links:
- https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1301065/full
- https://doi.org/10.3389/fmicb.2023.1301065
- https://github.com/CultureBotAI/ScaleupMech/issues/18
- https://creativecommons.org/licenses/by/4.0/
tags:
- independent
- scale-context
- assay-fraction
- source-scope
```
