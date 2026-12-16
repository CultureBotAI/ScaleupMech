# Independent re-review of corrected BS-QR-052 assay-fraction scope

- Review: 20261213T091723Z-bsqr-assay-corrected-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T09:16:01Z
- Finished UTC: 2026-12-13T09:17:23Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

F1 is resolved: verification and 500-L measurement bases now state that their processed fractions are unspecified, and all repeated assay claims and the process summary restrict explicit supernatant collection to basal and single-variable procedures. The basal attribution, three observed activities, prediction boundary, normalization discrepancy and contextual classification remain intact. No new defect was confirmed; current native validation passes for nine records.

## Scope And Provenance

Complete corrected BS-QR-052 record and append-only CREATE/EDIT history, with focused reassessment of all assay-fraction claims and preservation of unchanged quantitative and contextual content.

Selection: Independent re-review after the native EDIT at 2026-12-13T09:15:36Z addressing issue 18 and exact prior finding F1.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 6bc6b28dbe19d718ef2a9766664b9b8e4447ce4f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context | data/scale_transfers/bacillus-subtilis-bs-qr-052-protease-scale-context.yaml | maintained | Bacillus subtilis BS-QR-052 alkaline protease optimization and cultivation-scale context |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary-source reassessment | passed | True | ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context | Re-read the primary assay Methods and verified the corrected fraction statements against Sections 2.3–2.6 and 3.4–3.5. Inspected every changed scalar, all repeated assay evidence, new condition-specific gaps and limitation, and the EDIT sidecar. A full parsed diff confirms the remaining scientific fields are unchanged from the already reviewed source-supported content. |
| Native schema, references and history validation | passed | True | ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context | Direct execution after the assay-fraction correction exited 0 and validated nine scale-transfer records, including the corrected target and its append-only history. |
| Completed corrected-corpus integration gate: just check | passed | True | ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context | Root observed terminal exit 0; this reviewer independently inspected the completed retained log. Lint passed; nine records validated; 231 tests passed, three skipped and seven subtests passed in 17.94 s. |
| Completed corrected-corpus integration gate: just check-vendored | passed | True | ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context | Root observed terminal exit 0; this reviewer independently inspected the completed retained log. All 22 governed artifacts match the pinned claw revision. |

## Scientific And Domain Assessments

### Assay fraction must remain specific to the documented procedure

evidence: supported. Targets: ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context.

Every affected field now limits explicit supernatant collection to the documented basal/single-variable procedures and identifies later run-specific processed fractions as unspecified. Condition-specific gaps and the new limitation preserve the reporting boundary. F1 is resolved without changing observed activities or asserting a different preparation method.

### Observed activities, timing and normalization

quantity: supported. Targets: ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context.

All three observed activity values and units are supported, prediction remains separate, distinct sampling contexts remain explicit, and the mass-versus-volume normalization inconsistency is not silently repaired.

### Strain, volume boundaries, cultivation controls and contextual comparisons

scope: supported. Targets: ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context.

The source strain label, separate experimental stages, medium/control changes, unspecified verification volume and contextual classification are supported. Source-relative improvements do not become isolated scale effects.

### Source licence and historical review preservation

provenance: supported. Targets: ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context.

The source attribution and licence remain verified. Both immutable prior observations are retained, the root-applied native EDIT is inspected with its CREATE predecessor, and exact F1 lineage is preserved in this successor.

## Findings

### F1: Supernatant attribution is extended beyond its documented assay scope

minor / resolved / confirmed; issue key: bs-qr-052-assay-fraction-scope.

The initial record attributed supernatant to verification and 500-L assays without run-specific source support and repeated that attribution in broader evidence/context. The corrected record now states that those later processed fractions are unspecified and scopes documented supernatant collection to basal and single-variable procedures. The source calculation and normalization limits remain explicit.

Disposition: Independent inspection confirms corrected later quantity bases, scoped wording in every repeated assay claim/locator and the process summary, and explicit condition-specific reporting gaps. The basal supernatant basis, all observed activity values, source volume/time limits and SCALE_CONTEXT/CONTEXT_ONLY classification remain unchanged. The append-only native EDIT is present and nine-record validation passes.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| assay-fraction | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1301065/full; Sections 2.3 and 2.4 centrifugation/supernatant sentences; Section 2.3 calculation introduction and equation definitions; Sections 2.5, 2.6, 3.4 final paragraph and 3.5 | supports | Sections 2.3–2.4 document collecting supernatant for basal and single-variable experiments. Section 2.6 reports broth sampling; Sections 3.4–3.5 leave the later processed fractions unspecified. The common formula does not establish common preparation. The correction now preserves exactly those boundaries in both later quantity bases, all six repeated assay claims/locators, the process summary, the new limitation and two condition-specific gaps. It does not infer that the later assays used whole broth or that centrifugation was omitted. |
| quantities-time | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1301065/full; Sections 3.1, 3.4 final paragraph, 3.5; Abstract; Sections 2.1, 2.3 and 2.6; Figure 1 caption | supports | Observed activities are 598 U/mL at 96 h in the 120-h basal run, 1780.03 U/mL in verification and 1798.33 U/mL at 94 h in the 96-h scale-up run. The 1787.91-U/mL value is predicted. The verification paragraph leaves its sampling instant unstated despite the abstract 96-h optimization context. General three-biological-replicate wording and ambiguous Figure 1 error terminology are preserved without fabricated uncertainty. The activity definition and unresolved u/g equation versus U/mL result basis are retained. |
| conditions-scope | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1301065/full; Sections 2.1–2.6; Section 3.4 final paragraph; Section 3.5; Figures 1 and 5 captions; Discussion 4.2 | supports | The source label is Bacillus subtilis BS-QR-052, with genus-level identification described. Figure 1 names a 50-L laboratory fermenter; its broth wording is also retained. The single-variable 10-L vessel and 70% fill are not assigned to verification. The 500-L wording does not independently distinguish vessel and working volume. Medium, control and time differences support SCALE_CONTEXT with CONTEXT_ONLY comparisons; prediction, ambiguous cell/spore counts and prospective fed-batch use remain excluded. Basal and optimized ingredient/control transcriptions and source percentage/airflow notation match. |
| rights | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1301065/full; Publisher title, citation and Copyright block; Creative Commons hyperlink | supports | The publisher identifies Sun et al. (2023), DOI 10.3389/fmicb.2023.1301065, and attributes the article to its authors under CC BY. The inspected licence hyperlink resolves directly to https://creativecommons.org/licenses/by/4.0/. |
| current-record | data/scale_transfers/bacillus-subtilis-bs-qr-052-protease-scale-context.yaml | supports | The full parsed diff against held revision 6bc6b28 changes only the two later quantity bases, six assay claim/locator pairs, process summary, one limitation, two condition-specific gaps and the appended native EDIT history. All three activity literals/numeric transcriptions/units, basal measurement basis, condition definitions, volumes, sampling contexts and comparison classification remain unchanged. The CREATE sidecar is preserved; the new EDIT identifies codex-researcher as an AI actor and documents the scoped correction. |
| prior-review | reviews/structured/20261213T090443Z-bs-qr-052-independent/review.yaml | context_only | The earlier independent review passed with limitations and did not identify this sample-fraction scope defect. Its bytes are preserved and included as context in the current inspection; this new observation does not rewrite it. |
| native-check | .temp/oa-20261213/review-bsqr-assay-native-corrected.log | supports | Direct native validation after correction exited 0 and reported nine validated scale-transfer records. |
| previous-finding | reviews/structured/20261213T091508Z-bsqr-assay-initial-independent/review.yaml; F1; bs-qr-052-assay-fraction-scope | context_only | The immutable immediately preceding review records the unsupported later-run supernatant attribution and its repeated claims. This successor retains its exact issue key, target and repository/review/finding identity. |
| full-suite-log | .temp/oa-20261213/check-batch3-corrected.log; Complete retained command output | supports | Root reported actual terminal exit 0 after the canonical correction, and this reviewer read the complete log. Lint passed; nine records validated; 231 tests passed, three skipped and seven subtests passed in 17.94 s. |
| vendored-integrity-log | .temp/oa-20261213/check-vendored-batch3-corrected.log; Complete retained command output | supports | Root reported actual terminal exit 0 after the canonical correction, and this reviewer read the complete log. All 22 governed artifacts match the pinned claw revision. |

## Limits And Additional Notes

- The source does not establish the later run-specific sample fractions. This review does not infer whole-broth assay or assert that centrifugation was omitted; it only identifies missing reporting.
- Volume wording, verification timing, percentage conventions, error-statistic definition and assay normalization retain their existing source limitations. No conversions, ratios, uncertainty reconstruction or figure digitization were performed.
- The main primary article was inspected through the public publisher page. No source snapshot hash, supplemental source acquisition or successful shared-library publication is claimed.
- The direct native validator passed. Root observed the full native and vendored terminal exits; this reviewer read both completed logs. Three tests were skipped. Hosted checks and any future Git-head certificate remain separate.
- The earlier clean review and initial open-F1 review remain immutable. This successor explicitly resolves only the identified sample-fraction finding; it makes no scientific claim about other records.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T091723Z-bsqr-assay-corrected-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent re-review of corrected BS-QR-052 assay-fraction scope
started_at: '2026-12-13T09:16:01Z'
finished_at: '2026-12-13T09:17:23Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This reviewer did not author or edit the BS-QR-052 record or
    its native history. It authored the immediately preceding independent F1 finding,
    then independently reassessed the root-applied correction against primary Sections
    2.3–2.6 and 3.4–3.5. All changed fields and repeated claims were inspected, and
    a complete parsed comparison with the held pre-correction revision confirmed that
    activity values, condition definitions and contextual classification remain unchanged.
    The older clean assessment and the open-F1 observation remain immutable.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: 'F1 is resolved: verification and 500-L measurement bases now state that
  their processed fractions are unspecified, and all repeated assay claims and the
  process summary restrict explicit supernatant collection to basal and single-variable
  procedures. The basal attribution, three observed activities, prediction boundary,
  normalization discrepancy and contextual classification remain intact. No new defect
  was confirmed; current native validation passes for nine records.'
source:
  git_revision: 6bc6b28dbe19d718ef2a9766664b9b8e4447ce4f
  state: working_tree
  inputs:
  - path: data/scale_transfers/bacillus-subtilis-bs-qr-052-protease-scale-context.yaml
    sha256: e4a8f0a59d5c9e4c319de7655cc19b43bcca65ff151b7588271b387a51084bae
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/bacillus-subtilis-bs-qr-052-protease-scale-context/2026-12-13T090227Z-codex-discover-yeast-fungal-a97c43.yaml
    sha256: bf9b42123b034e178f69124937ca33527e4404c22365955a38606862afce20c3
    role: context
  - path: history/records/bacillus-subtilis-bs-qr-052-protease-scale-context/2026-12-13T091536Z-codex-researcher-048774.yaml
    sha256: 5d0e1a1af642cf4eb029604f89325da644d3b5d914625273ebc84d2703de9580
    role: context
  - path: reviews/structured/20261213T090443Z-bs-qr-052-independent/review.yaml
    sha256: 8c7f54d6775d381e85dc8c3bbf73328724c40fdaab319039c1765b44bf5918d6
    role: context
  - path: reviews/structured/20261213T091508Z-bsqr-assay-initial-independent/review.yaml
    sha256: fd44838e0b19f89731d9b775ced597df388cb5cf8d82b130082ef6de8110ca2f
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Complete corrected BS-QR-052 record and append-only CREATE/EDIT history,
    with focused reassessment of all assay-fraction claims and preservation of unchanged
    quantitative and contextual content.
  selection: Independent re-review after the native EDIT at 2026-12-13T09:15:36Z addressing
    issue 18 and exact prior finding F1.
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
  summary: Re-read the primary assay Methods and verified the corrected fraction statements
    against Sections 2.3–2.6 and 3.4–3.5. Inspected every changed scalar, all repeated
    assay evidence, new condition-specific gaps and limitation, and the EDIT sidecar.
    A full parsed diff confirms the remaining scientific fields are unchanged from
    the already reviewed source-supported content.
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
  summary: Direct execution after the assay-fraction correction exited 0 and validated
    nine scale-transfer records, including the corrected target and its append-only
    history.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context
  evidence_ids:
  - native-check
  scope_note: Direct native execution is separate from parent-run integration gates
    and primary-source assessment.
- check_id: full-suite
  name: 'Completed corrected-corpus integration gate: just check'
  status: passed
  required: true
  command: just check
  exit_code: 0
  expected_exit_code: 0
  summary: Root observed terminal exit 0; this reviewer independently inspected the
    completed retained log. Lint passed; nine records validated; 231 tests passed,
    three skipped and seven subtests passed in 17.94 s.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context
  evidence_ids:
  - full-suite-log
  scope_note: Parent-observed execution and reviewer-inspected log. Deterministic
    checks cover nine current records; this scientific verdict covers only BS-QR-052.
- check_id: vendored-integrity
  name: 'Completed corrected-corpus integration gate: just check-vendored'
  status: passed
  required: true
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  summary: Root observed terminal exit 0; this reviewer independently inspected the
    completed retained log. All 22 governed artifacts match the pinned claw revision.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context
  evidence_ids:
  - vendored-integrity-log
  scope_note: Parent-observed execution and reviewer-inspected log. Deterministic
    checks cover nine current records; this scientific verdict covers only BS-QR-052.
evidence:
- evidence_id: assay-fraction
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1301065/full
  locator: Sections 2.3 and 2.4 centrifugation/supernatant sentences; Section 2.3
    calculation introduction and equation definitions; Sections 2.5, 2.6, 3.4 final
    paragraph and 3.5
  accessed_at: '2026-12-13T09:17:23Z'
  support: supports
  summary: Sections 2.3–2.4 document collecting supernatant for basal and single-variable
    experiments. Section 2.6 reports broth sampling; Sections 3.4–3.5 leave the later
    processed fractions unspecified. The common formula does not establish common
    preparation. The correction now preserves exactly those boundaries in both later
    quantity bases, all six repeated assay claims/locators, the process summary, the
    new limitation and two condition-specific gaps. It does not infer that the later
    assays used whole broth or that centrifugation was omitted.
- evidence_id: quantities-time
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1301065/full
  locator: Sections 3.1, 3.4 final paragraph, 3.5; Abstract; Sections 2.1, 2.3 and
    2.6; Figure 1 caption
  accessed_at: '2026-12-13T09:17:23Z'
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
  accessed_at: '2026-12-13T09:17:23Z'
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
  accessed_at: '2026-12-13T09:17:23Z'
  support: supports
  summary: The publisher identifies Sun et al. (2023), DOI 10.3389/fmicb.2023.1301065,
    and attributes the article to its authors under CC BY. The inspected licence hyperlink
    resolves directly to https://creativecommons.org/licenses/by/4.0/.
- evidence_id: current-record
  kind: record_content
  reference: data/scale_transfers/bacillus-subtilis-bs-qr-052-protease-scale-context.yaml
  accessed_at: '2026-12-13T09:17:23Z'
  support: supports
  summary: The full parsed diff against held revision 6bc6b28 changes only the two
    later quantity bases, six assay claim/locator pairs, process summary, one limitation,
    two condition-specific gaps and the appended native EDIT history. All three activity
    literals/numeric transcriptions/units, basal measurement basis, condition definitions,
    volumes, sampling contexts and comparison classification remain unchanged. The
    CREATE sidecar is preserved; the new EDIT identifies codex-researcher as an AI
    actor and documents the scoped correction.
- evidence_id: prior-review
  kind: record_content
  reference: reviews/structured/20261213T090443Z-bs-qr-052-independent/review.yaml
  accessed_at: '2026-12-13T09:17:23Z'
  support: context_only
  summary: The earlier independent review passed with limitations and did not identify
    this sample-fraction scope defect. Its bytes are preserved and included as context
    in the current inspection; this new observation does not rewrite it.
- evidence_id: native-check
  kind: validation
  reference: .temp/oa-20261213/review-bsqr-assay-native-corrected.log
  accessed_at: '2026-12-13T09:17:23Z'
  support: supports
  summary: Direct native validation after correction exited 0 and reported nine validated
    scale-transfer records.
- evidence_id: previous-finding
  kind: prior_review
  reference: reviews/structured/20261213T091508Z-bsqr-assay-initial-independent/review.yaml
  locator: F1; bs-qr-052-assay-fraction-scope
  accessed_at: '2026-12-13T09:17:23Z'
  support: context_only
  summary: The immutable immediately preceding review records the unsupported later-run
    supernatant attribution and its repeated claims. This successor retains its exact
    issue key, target and repository/review/finding identity.
- evidence_id: full-suite-log
  kind: validation
  reference: .temp/oa-20261213/check-batch3-corrected.log
  locator: Complete retained command output
  accessed_at: '2026-12-13T09:17:23Z'
  support: supports
  snapshot_sha256: a782bd25c7e1c2ace20bff2c4e7852993540ffc544f528e5fb695d4ca17b4bae
  summary: Root reported actual terminal exit 0 after the canonical correction, and
    this reviewer read the complete log. Lint passed; nine records validated; 231
    tests passed, three skipped and seven subtests passed in 17.94 s.
- evidence_id: vendored-integrity-log
  kind: validation
  reference: .temp/oa-20261213/check-vendored-batch3-corrected.log
  locator: Complete retained command output
  accessed_at: '2026-12-13T09:17:23Z'
  support: supports
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
  summary: Root reported actual terminal exit 0 after the canonical correction, and
    this reviewer read the complete log. All 22 governed artifacts match the pinned
    claw revision.
assessments:
- assessment_id: sample-fraction
  area: evidence
  topic: Assay fraction must remain specific to the documented procedure
  outcome: supported
  summary: Every affected field now limits explicit supernatant collection to the
    documented basal/single-variable procedures and identifies later run-specific
    processed fractions as unspecified. Condition-specific gaps and the new limitation
    preserve the reporting boundary. F1 is resolved without changing observed activities
    or asserting a different preparation method.
  target_ids:
  - ScaleupMech:bacillus-subtilis-bs-qr-052-protease-scale-context
  evidence_ids:
  - assay-fraction
  - current-record
  - previous-finding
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
  summary: The source attribution and licence remain verified. Both immutable prior
    observations are retained, the root-applied native EDIT is inspected with its
    CREATE predecessor, and exact F1 lineage is preserved in this successor.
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
  status: resolved
  certainty: confirmed
  title: Supernatant attribution is extended beyond its documented assay scope
  description: The initial record attributed supernatant to verification and 500-L
    assays without run-specific source support and repeated that attribution in broader
    evidence/context. The corrected record now states that those later processed fractions
    are unspecified and scopes documented supernatant collection to basal and single-variable
    procedures. The source calculation and normalization limits remain explicit.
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
  - previous-finding
  - native-check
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
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T091508Z-bsqr-assay-initial-independent
    finding_id: F1
  disposition_reason: Independent inspection confirms corrected later quantity bases,
    scoped wording in every repeated assay claim/locator and the process summary,
    and explicit condition-specific reporting gaps. The basal supernatant basis, all
    observed activity values, source volume/time limits and SCALE_CONTEXT/CONTEXT_ONLY
    classification remain unchanged. The append-only native EDIT is present and nine-record
    validation passes.
actions: []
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
- The direct native validator passed. Root observed the full native and vendored terminal
  exits; this reviewer read both completed logs. Three tests were skipped. Hosted
  checks and any future Git-head certificate remain separate.
- The earlier clean review and initial open-F1 review remain immutable. This successor
  explicitly resolves only the identified sample-fraction finding; it makes no scientific
  claim about other records.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T090443Z-bs-qr-052-independent
  relationship: New independent source reassessment records a previously missed scope
    defect while retaining the earlier clean observation unchanged.
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T091508Z-bsqr-assay-initial-independent
  relationship: Resolves exact F1 after independently inspecting the native correction;
    the initial finding remains immutable.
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
