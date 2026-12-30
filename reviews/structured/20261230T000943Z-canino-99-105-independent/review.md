# Independent verification of the Canino rights correction and earlier endpoint fixes

- Review: 20261230T000943Z-canino-99-105-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-30T00:06:33Z
- Finished UTC: 2026-12-30T00:09:43Z
- Reviewer: Codex independent Canino reviewer (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

The Canino EDIT removes 338 unverified licence fields. The full notice remains at limitation index 14. All source references, reported values, scoped gaps, endpoint corrections and earlier history remain intact. The sole new event is the verified EDIT.

## Scope And Provenance

Technical verification of the Canino rights correction, preservation of the issue 105 fixes, and the complete applied delta including history.

Selection: The one maintained Canino record matching the earlier expanded review and the two issue descriptions.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 93b891984e7b9aff35adea0fd91d3871cc7ad98c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer | data/scale_transfers/olea-europaea-canino-benelli2018-shoot-length-scale-transfer.yaml | maintained | olea-europaea-canino-benelli2018-shoot-length-scale-transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Inspect the actual record, both history events and repository inputs | passed | True | ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer | The review helper captured the actual working tree at 93b8919. All 15 input hashes were checked again. |
| Verify exact changes and source identity | passed | True | ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer | The verified proposal contains exactly 338 removals. The applied bytes add exactly one EDIT. |
| Challenge the applied delta and transaction evidence | passed | True | ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer | The actual case passed and each of 27 mutations failed with the expected diagnostic. |
| Check native consistency and the issue 105 controls | passed | True | ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer | Both valid native versions passed. Nine negative cases independently reproduced the earlier validation boundaries. |

## Scientific And Domain Assessments

### Retain attribution outside the optional licence field

provenance: supported. Targets: ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer.

The 36 root and 302 nested occurrences all repeated the same unverified note. The full copyright credit, public reading status, uncertainty and external-source boundary remain unchanged at limitation index 14. All 338 titles, URLs, claims and locators are identical to the reviewed content.

### Check the six condition-specific gaps

completeness: supported. Targets: ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer.

The maintenance condition retains its measurements gap. Each marginal condition at indices 7 through 11 retains a distinct volumes gap. The complete list of 20 gaps is unchanged.

### Check endpoint and comparison preservation

consistency: supported. Targets: ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer.

All 45 measurement quantities and seven volume quantities are unchanged apart from the reviewed nested licence omissions. Each comparison refers to a single endpoint name. Comparison 12 retains the two shoot-length identifiers and a separate explanation of paragraph 18. All 13 comparison objects otherwise match the reviewed revision.

### Preserve prior history and verify the new event

provenance: supported. Targets: ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer.

Both live issue receipts match the recorded inventory. The dry run and application use the same input and EDIT details. The prior CREATE is intact, and the appended event agrees with the new sidecar.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| schema | src/scaleupmech/schema/scaleupmech.yaml; EvidenceItem.source_license | supports | The optional field is reserved for a verified licence for the cited source. |
| issue99 | https://github.com/CultureBotAI/ScaleupMech/issues/99; Issue body including the draft fingerprints. No comments in the recorded inventory. | supports | The 62 original Canino entries must be rechecked in any regenerated record, including new references. The source credit and access qualifications must remain. |
| issue105 | https://github.com/CultureBotAI/ScaleupMech/issues/105; Issue body including the draft fingerprints. No comments in the recorded inventory. | supports | The expanded revision requires six condition-specific gaps and single-endpoint comparisons. Comparison 12 links two length results and retains the wider interpretation separately. |
| source | https://pmc.ncbi.nlm.nih.gov/articles/PMC6045978/; Copyright and License information panel clp_a, authors and DOI metadata, Tables 1 and 2 and paragraph 18. | supports | The retained PMC reading copy matches the catalogue digest, title, both authors, DOI 10.1007/s13205-018-1346-4 and PMID 30023149. Its rights panel credits Springer-Verlag GmbH Germany in 2018 and links to general PMC copyright information. It supplies no verified article-specific reuse grant. |
| short | Earlier Canino draft identified in issue 99; Original draft e98794bfdf38, starting at /organism/evidence/0/source_license | supports | This earlier version has 62 unverified notices. I used the later expanded record to determine the full scope of the correction. |
| earlier | Original expanded candidate from issue 105; Reversing 36 entries in the retained endpoint and gap change log | supports | The reconstructed bytes match c7ce88979e86. The expanded revision preserves the original 45 measurement quantities and citation content. A fresh validation rejected the original representation. |
| reviewed | reviews/structured/20261227T135053Z-canino2018-complete-attribution-corrected/review.yaml; Reviewed target digest for expanded-candidate.json and source digest for PMC6045978 | supports | The earlier scientific review identifies the 99c704a5b405 revision and the same primary HTML. The revised record matches the original Git payload before its CREATE event. |
| candidate | Original reviewed expansion; Expanded candidate 99c704a5b405, all conditions, comparisons, gaps and citations | supports | This version contains 338 citations, 45 measurements, 7 volume observations, 13 comparisons and 20 research gaps. The complete rights and access qualification already occurs at /limitations/14. |
| prior | https://github.com/CultureBotAI/ScaleupMech/blob/93b891984e7b9aff35adea0fd91d3871cc7ad98c/data/scale_transfers/olea-europaea-canino-benelli2018-shoot-length-scale-transfer.yaml; Original native record and /curation_history/0 | supports | The record at the application base is identical to the 02df605 Git version. The prior CREATE sidecar is unchanged at both revisions and in the worktree. |
| applied | data/scale_transfers/olea-europaea-canino-benelli2018-shoot-length-scale-transfer.yaml; /limitations/14, /evidence, all nested EvidenceItem paths and /curation_history/1 | supports | Only the 338 optional fields carrying the unverified rights note were omitted. The complete original notice, all earlier history and every other content field were preserved. |
| event | history/records/olea-europaea-canino-benelli2018-shoot-length-scale-transfer/2026-12-30T000558Z-codex-scaleup-lead-6d7654.yaml; Session, target and EDIT event | supports | The new event targets this Canino record. The actor, timestamp, changed outcome, summary and details match the inline entry and helper arguments. |
| recheck | Pre-application issue receipt; preapply-0050f154d223.json | supports | The recorded final query covered 169 open issues and matched the frozen inventory. I replayed the terms and verified the dispositions for issues 99 and 105. The query ended before the EDIT command began. |
| audit | Independent comparison of the complete applied record; audit.json, ordered licence paths, parent and candidate hashes, earlier correction evidence, dry run and applied receipts | supports | I verified the 12 source files referenced by the earlier curator check, the reviewed revision, the pre-edit path list, the applied result and both history files. Reversing the changes accounts for every byte of the parent. |
| native | Fresh-process native validation; native-controls.json, two positive and nine negative inputs | supports | The current record and prior native version both pass the native checks. The validator rejected the original expansion, each missing scoped gap, a row-specific endpoint name and a mixed endpoint list. The schema alone accepts the old rights prose. |
| controls | Independent fresh-process delta tests; delta-controls.json, one positive control and 27 isolated mutations | supports | The audit rejected restored or invented licences, removed or shortened attribution, changes to citation fields, quantities, comparisons, gaps, history, unrelated text, preview flags and issue receipts. |

## Limits And Additional Notes

- The scientific literature support for experimental claims was not reassessed. The primary check concerned identity and the article rights notice. The original scientific assessment remains separately recorded.
- This review determines field placement from the inspected notice. It makes no legal determination about other permissions. Other drafts, branch-wide checks and issue dispositions are outside scope.
- The issue comparison uses the dated live query receipts and matched inventory. The original failing expansion was recovered from its reversible change log and verified against its recorded digest.
- Indices are zero-based. The original issue 99 count of 62 applies to the earlier draft. The expanded record contains 338 occurrences. The 52 quantities comprise 45 measurement quantities and seven recorded volumes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261230T000943Z-canino-99-105-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent verification of the Canino rights correction and earlier endpoint
  fixes
started_at: '2026-12-30T00:06:33Z'
finished_at: '2026-12-30T00:09:43Z'
reviewer:
  identity: Codex independent Canino reviewer
  kind: agent
  independence: independent
  independence_basis: I did not author the record, its earlier correction or this
    EDIT. I independently reconstructed the earlier draft, checked the retained primary
    rights statement, compared the two Git versions and tested the applied bytes and
    history.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: false
summary: The Canino EDIT removes 338 unverified licence fields. The full notice remains
  at limitation index 14. All source references, reported values, scoped gaps, endpoint
  corrections and earlier history remain intact. The sole new event is the verified
  EDIT.
source:
  git_revision: 93b891984e7b9aff35adea0fd91d3871cc7ad98c
  state: working_tree
  inputs:
  - path: .claude/skills/review-yaml-record/SKILL.md
    sha256: dc0617b3fffe86dd0307c7bfe001d289fe534075395392ba3224ca83048e5e31
    role: context
  - path: AGENTS.md
    sha256: 121383a325204eccff91e11e7f7ee309f8fdfb78c106050c498ff88a0fb911f2
    role: context
  - path: data/scale_transfers/olea-europaea-canino-benelli2018-shoot-length-scale-transfer.yaml
    sha256: e0effdbed9c9530b59a92910261b4eee3162b8e1caafce4bcc575d7ac0f35a9c
    role: target
  - path: docs/record-review-profile.md
    sha256: 8c2d2584aca031281216a2e20ead677dca21c24896681b6cfe33553ae493ca49
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: history/records/olea-europaea-canino-benelli2018-shoot-length-scale-transfer/2026-12-27T135749Z-gpt-rosalind-codex-root-cc8ba7.yaml
    sha256: 08dd0a63655a65e9660ac739e5dcbf97a35aad82589a803f8b5cf0d3359f679e
    role: context
  - path: history/records/olea-europaea-canino-benelli2018-shoot-length-scale-transfer/2026-12-30T000558Z-codex-scaleup-lead-6d7654.yaml
    sha256: 7ffe9e5488c35cdeb893abaf64ba37ddda5569eafa9a36345dfcd7caf559d2e3
    role: context
  - path: justfile
    sha256: 32dbaefb92028101a0f0cf33abc3be0d7fe6ea125ea055f056519045210c25d8
    role: context
  - path: reviews/structured/20261227T135053Z-canino2018-complete-attribution-corrected/review.yaml
    sha256: c30559b6ba2cff666c2a99555f4987221524d9e7ee21442e8cee7b78cbc0aad0
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/scaleupmech/cli.py
    sha256: c935e44745c551991550bc8e2f4e73576ffa9774e40b983a2781b36a8fef1511
    role: context
  - path: src/scaleupmech/prose.py
    sha256: bc726d640b16ef985fc09bcf524bb8df9aa5ad9d3432c0566908c551dd83dafa
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
  - path: src/scaleupmech/validate.py
    sha256: 6ef14b056ac9b00a0b550ddc582681fe27b7341e51023f090ff15d43dc45d67d
    role: context
targets:
- target_id: ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer
  path: data/scale_transfers/olea-europaea-canino-benelli2018-shoot-length-scale-transfer.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: olea-europaea-canino-benelli2018-shoot-length-scale-transfer
  ownership_note: ScaleupMech maintains this record and its linked history. Review
    covers Canino licence placement, prior corrections, content preservation and the
    edit transaction.
scope:
  description: Technical verification of the Canino rights correction, preservation
    of the issue 105 fixes, and the complete applied delta including history.
  selection: The one maintained Canino record matching the earlier expanded review
    and the two issue descriptions.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer
checks:
- check_id: inspect
  name: Inspect the actual record, both history events and repository inputs
  command: .venv/bin/python -B .temp/review-canino/capture.py
  exit_code: 0
  status: passed
  required: true
  summary: The review helper captured the actual working tree at 93b8919. All 15 input
    hashes were checked again.
  target_ids:
  - ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer
  evidence_ids:
  - prior
  - applied
  - event
  - reviewed
- check_id: compare
  name: Verify exact changes and source identity
  command: .venv/bin/python -B .temp/review-canino/canino.py
  exit_code: 0
  status: passed
  required: true
  summary: The verified proposal contains exactly 338 removals. The applied bytes
    add exactly one EDIT.
  target_ids:
  - ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer
  evidence_ids:
  - schema
  - source
  - candidate
  - applied
  - event
  - recheck
  - audit
- check_id: history
  name: Challenge the applied delta and transaction evidence
  command: .venv/bin/python -B .temp/review-canino/controls.py delta
  exit_code: 0
  status: passed
  required: true
  summary: The actual case passed and each of 27 mutations failed with the expected
    diagnostic.
  target_ids:
  - ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer
  evidence_ids:
  - controls
- check_id: compatibility
  name: Check native consistency and the issue 105 controls
  command: PYTHONPATH=src .venv/bin/python -B .temp/review-canino/controls.py native
  exit_code: 0
  status: passed
  required: true
  summary: Both valid native versions passed. Nine negative cases independently reproduced
    the earlier validation boundaries.
  target_ids:
  - ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer
  evidence_ids:
  - native
  - earlier
evidence:
- evidence_id: schema
  kind: authority
  reference: src/scaleupmech/schema/scaleupmech.yaml
  locator: EvidenceItem.source_license
  summary: The optional field is reserved for a verified licence for the cited source.
  accessed_at: '2026-12-30T00:09:43Z'
  support: supports
  snapshot_sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
- evidence_id: issue99
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/99
  locator: Issue body including the draft fingerprints. No comments in the recorded
    inventory.
  summary: The 62 original Canino entries must be rechecked in any regenerated record,
    including new references. The source credit and access qualifications must remain.
  accessed_at: '2026-12-30T00:09:43Z'
  support: supports
  snapshot_sha256: 9a4591cd97652de9988c97a56fbb92dd66511aa4435a007f7b0c9780de573762
- evidence_id: issue105
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/105
  locator: Issue body including the draft fingerprints. No comments in the recorded
    inventory.
  summary: The expanded revision requires six condition-specific gaps and single-endpoint
    comparisons. Comparison 12 links two length results and retains the wider interpretation
    separately.
  accessed_at: '2026-12-30T00:09:43Z'
  support: supports
  snapshot_sha256: 7c1296c72112f97f16ebf48af2764ff24aee23025c2f0f1c9c063b6266f9d239
- evidence_id: source
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC6045978/
  locator: Copyright and License information panel clp_a, authors and DOI metadata,
    Tables 1 and 2 and paragraph 18.
  summary: The retained PMC reading copy matches the catalogue digest, title, both
    authors, DOI 10.1007/s13205-018-1346-4 and PMID 30023149. Its rights panel credits
    Springer-Verlag GmbH Germany in 2018 and links to general PMC copyright information.
    It supplies no verified article-specific reuse grant.
  accessed_at: '2026-12-30T00:08:38Z'
  support: supports
  snapshot_sha256: 3a1171a7d4618249025896850d10e7c70bfce95c72a4bccc57b7cd64987101a8
- evidence_id: short
  kind: record_content
  reference: Earlier Canino draft identified in issue 99
  locator: Original draft e98794bfdf38, starting at /organism/evidence/0/source_license
  summary: This earlier version has 62 unverified notices. I used the later expanded
    record to determine the full scope of the correction.
  accessed_at: '2026-12-30T00:09:43Z'
  support: supports
  snapshot_sha256: e98794bfdf38173aa932387065eebaeea79e9336bfa35369a682c54250721692
- evidence_id: earlier
  kind: record_content
  reference: Original expanded candidate from issue 105
  locator: Reversing 36 entries in the retained endpoint and gap change log
  summary: The reconstructed bytes match c7ce88979e86. The expanded revision preserves
    the original 45 measurement quantities and citation content. A fresh validation
    rejected the original representation.
  accessed_at: '2026-12-30T00:09:43Z'
  support: supports
  snapshot_sha256: c7ce88979e861df46a805a56b245702c89fd932f20ce7647eedb326485a4681b
- evidence_id: reviewed
  kind: prior_review
  reference: reviews/structured/20261227T135053Z-canino2018-complete-attribution-corrected/review.yaml
  locator: Reviewed target digest for expanded-candidate.json and source digest for
    PMC6045978
  summary: The earlier scientific review identifies the 99c704a5b405 revision and
    the same primary HTML. The revised record matches the original Git payload before
    its CREATE event.
  accessed_at: '2026-12-30T00:09:43Z'
  support: supports
  snapshot_sha256: c30559b6ba2cff666c2a99555f4987221524d9e7ee21442e8cee7b78cbc0aad0
- evidence_id: candidate
  kind: record_content
  reference: Original reviewed expansion
  locator: Expanded candidate 99c704a5b405, all conditions, comparisons, gaps and
    citations
  summary: This version contains 338 citations, 45 measurements, 7 volume observations,
    13 comparisons and 20 research gaps. The complete rights and access qualification
    already occurs at /limitations/14.
  accessed_at: '2026-12-30T00:09:43Z'
  support: supports
  snapshot_sha256: 99c704a5b4058f11c988556b2a535310bc22b0b531e0e29ec7095aaecb0e5fd4
- evidence_id: prior
  kind: record_content
  reference: https://github.com/CultureBotAI/ScaleupMech/blob/93b891984e7b9aff35adea0fd91d3871cc7ad98c/data/scale_transfers/olea-europaea-canino-benelli2018-shoot-length-scale-transfer.yaml
  locator: Original native record and /curation_history/0
  summary: The record at the application base is identical to the 02df605 Git version.
    The prior CREATE sidecar is unchanged at both revisions and in the worktree.
  accessed_at: '2026-12-30T00:09:43Z'
  support: supports
  snapshot_sha256: 1b5640a73a5ab727efc06f5714670679668c14c914f4d44e3080416815e80c5c
- evidence_id: applied
  kind: record_content
  reference: data/scale_transfers/olea-europaea-canino-benelli2018-shoot-length-scale-transfer.yaml
  locator: /limitations/14, /evidence, all nested EvidenceItem paths and /curation_history/1
  summary: Only the 338 optional fields carrying the unverified rights note were omitted.
    The complete original notice, all earlier history and every other content field
    were preserved.
  accessed_at: '2026-12-30T00:09:43Z'
  support: supports
  snapshot_sha256: e0effdbed9c9530b59a92910261b4eee3162b8e1caafce4bcc575d7ac0f35a9c
- evidence_id: event
  kind: record_content
  reference: history/records/olea-europaea-canino-benelli2018-shoot-length-scale-transfer/2026-12-30T000558Z-codex-scaleup-lead-6d7654.yaml
  locator: Session, target and EDIT event
  summary: The new event targets this Canino record. The actor, timestamp, changed
    outcome, summary and details match the inline entry and helper arguments.
  accessed_at: '2026-12-30T00:09:43Z'
  support: supports
  snapshot_sha256: 7ffe9e5488c35cdeb893abaf64ba37ddda5569eafa9a36345dfcd7caf559d2e3
- evidence_id: recheck
  kind: validation
  reference: Pre-application issue receipt
  locator: preapply-0050f154d223.json
  summary: The recorded final query covered 169 open issues and matched the frozen
    inventory. I replayed the terms and verified the dispositions for issues 99 and
    105. The query ended before the EDIT command began.
  accessed_at: '2026-12-30T00:09:43Z'
  support: supports
  snapshot_sha256: 0050f154d2234b2706a9646ca884e10b9f3f9a2203f52de4984fb9a7c02f02f9
- evidence_id: audit
  kind: validation
  reference: Independent comparison of the complete applied record
  locator: audit.json, ordered licence paths, parent and candidate hashes, earlier
    correction evidence, dry run and applied receipts
  summary: I verified the 12 source files referenced by the earlier curator check,
    the reviewed revision, the pre-edit path list, the applied result and both history
    files. Reversing the changes accounts for every byte of the parent.
  accessed_at: '2026-12-30T00:08:38Z'
  support: supports
  snapshot_sha256: 9d1aa8496fa430d1c51888bc98e70b81e89bc0f0ae310cd8c700c8cbc7c66b15
- evidence_id: native
  kind: validation
  reference: Fresh-process native validation
  locator: native-controls.json, two positive and nine negative inputs
  summary: The current record and prior native version both pass the native checks.
    The validator rejected the original expansion, each missing scoped gap, a row-specific
    endpoint name and a mixed endpoint list. The schema alone accepts the old rights
    prose.
  accessed_at: '2026-12-30T00:08:53Z'
  support: supports
  snapshot_sha256: b3fb29d341c8beafbac04e23d950eca3dcc9858deb71b6b0f14fbbb8c6a54ae1
- evidence_id: controls
  kind: validation
  reference: Independent fresh-process delta tests
  locator: delta-controls.json, one positive control and 27 isolated mutations
  summary: The audit rejected restored or invented licences, removed or shortened
    attribution, changes to citation fields, quantities, comparisons, gaps, history,
    unrelated text, preview flags and issue receipts.
  accessed_at: '2026-12-30T00:08:42Z'
  support: supports
  snapshot_sha256: 933da5d1cfe948844b45252e4fc55ceacd86c198aa9c70b74a588269bc070b7d
assessments:
- assessment_id: rights
  area: provenance
  topic: Retain attribution outside the optional licence field
  outcome: supported
  summary: The 36 root and 302 nested occurrences all repeated the same unverified
    note. The full copyright credit, public reading status, uncertainty and external-source
    boundary remain unchanged at limitation index 14. All 338 titles, URLs, claims
    and locators are identical to the reviewed content.
  target_ids:
  - ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer
  evidence_ids:
  - schema
  - issue99
  - short
  - source
  - candidate
  - applied
  - audit
- assessment_id: gaps
  area: completeness
  topic: Check the six condition-specific gaps
  outcome: supported
  summary: The maintenance condition retains its measurements gap. Each marginal condition
    at indices 7 through 11 retains a distinct volumes gap. The complete list of 20
    gaps is unchanged.
  target_ids:
  - ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer
  evidence_ids:
  - issue105
  - candidate
  - applied
  - native
- assessment_id: endpoints
  area: consistency
  topic: Check endpoint and comparison preservation
  outcome: supported
  summary: All 45 measurement quantities and seven volume quantities are unchanged
    apart from the reviewed nested licence omissions. Each comparison refers to a
    single endpoint name. Comparison 12 retains the two shoot-length identifiers and
    a separate explanation of paragraph 18. All 13 comparison objects otherwise match
    the reviewed revision.
  target_ids:
  - ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer
  evidence_ids:
  - issue105
  - earlier
  - reviewed
  - candidate
  - audit
  - native
- assessment_id: transaction
  area: provenance
  topic: Preserve prior history and verify the new event
  outcome: supported
  summary: Both live issue receipts match the recorded inventory. The dry run and
    application use the same input and EDIT details. The prior CREATE is intact, and
    the appended event agrees with the new sidecar.
  target_ids:
  - ScaleupMech:olea-europaea-canino-benelli2018-shoot-length-scale-transfer
  evidence_ids:
  - prior
  - event
  - recheck
  - audit
  - controls
findings: []
actions: []
limitations:
- The scientific literature support for experimental claims was not reassessed. The
  primary check concerned identity and the article rights notice. The original scientific
  assessment remains separately recorded.
- This review determines field placement from the inspected notice. It makes no legal
  determination about other permissions. Other drafts, branch-wide checks and issue
  dispositions are outside scope.
- The issue comparison uses the dated live query receipts and matched inventory. The
  original failing expansion was recovered from its reversible change log and verified
  against its recorded digest.
notes:
- Indices are zero-based. The original issue 99 count of 62 applies to the earlier
  draft. The expanded record contains 338 occurrences. The 52 quantities comprise
  45 measurement quantities and seven recorded volumes.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261227T135053Z-canino2018-complete-attribution-corrected
  relationship: Earlier scientific review of the corrected expanded record. This review
    checks rights placement and preservation of that revision.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/99
- https://github.com/CultureBotAI/ScaleupMech/issues/105
tags:
- provenance
- licensing
- independent
```
