# Independent review of Kiferle 2011 Dark Opal and Superbo corrections

- Review: 20261230T002038Z-kiferle2011-independent-prose-and-locators
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-30T00:16:12Z
- Finished UTC: 2026-12-30T00:20:38Z
- Reviewer: Codex independent prose and provenance reviewer (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

Both records restore four repeated statements in 19 places each. All eight Dark Opal identity locators now include the red-leaf descriptions on pages 950 and 951, alongside the original purple-leaf references. The earlier Superbo corrections and prior events are intact. Each record gained one EDIT.

## Scope And Provenance

Technical review of the full changes in two maintained records, with direct primary-source inspection for cultivar terminology and the cited Results pages.

Selection: The two applied Kiferle 2011 corrections identified by the earlier Dark Opal and Superbo reviews. The Genovese record served only as a lookup control and is outside the assessed population.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: working_tree at Git base c066a59361c021cebf106f54cdcdd27a52271819.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context | data/scale_transfers/ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context.yaml | maintained | Ocimum basilicum Dark Opal: BA response and hydroponic growth |
| ScaleupMech:ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context | data/scale_transfers/ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context.yaml | maintained | Ocimum basilicum Superbo: BA response and hydroponic growth |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Validate the two records and inspect the complete history | passed | True | ScaleupMech:ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context, ScaleupMech:ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context | Both native record and history checks passed. The helper captured two records, four history files, the schema and the validator. |
| Reconstruct the applications and compare every original and current field | passed | True | ScaleupMech:ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context, ScaleupMech:ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context | Both corrected records match independent reconstructions byte for byte. Each retains its previous CREATE and adds exactly one EDIT. The two new page references occur at all eight required locations in Dark Opal. |
| Verify the corrected preface lookup | passed | True | ScaleupMech:ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context, ScaleupMech:ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context | The corrected prefix identifies one matching claim per cultivar and in the current exemplar. The original compact prefix no longer matches those claims. |
| Challenge the comparison with isolated in-memory mutations | passed | True | ScaleupMech:ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context, ScaleupMech:ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context | All 100 independent negative cases were rejected for their expected reason. The control runner exited successfully. |

## Scientific And Domain Assessments

### Kiferle 2011, Dark Opal

provenance: supported. Targets: ScaleupMech:ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context.

All 19 prose positions reproduce the four corrected passages with 188 inserted spaces. All 18 reported value, unit and qualifier triples and six comparisons remain unchanged. The record retains all earlier references and now identifies both red-leaf Results passages in the organism evidence, six strain-context copies and the root evidence. The cultivar label is unchanged.

### Kiferle 2011, Superbo

provenance: supported. Targets: ScaleupMech:ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context.

All 19 prose positions reproduce the four corrected passages with 188 inserted spaces. All 18 reported value, unit and qualifier triples and six comparisons remain unchanged. The eight identity citations retain the Superbo wording. Both comparison locators, seven donor statements and five cohort placements match the original. The general observation remains separate from cultivar-specific quantitative results.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries

- retain: ScaleupMech:ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context, ScaleupMech:ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context. The two cultivars share documentary passages but have distinct identities. The red-leaf Results references belong to Dark Opal only. No biological record or measurement is merged.

## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| issue98 | https://github.com/CultureBotAI/ScaleupMech/issues/98; Issue body, requested correction and affected paths in the retained queue | supports | The requested change restores word boundaries through the history helper while preserving labels, values, units and identifiers. |
| issue104 | https://github.com/CultureBotAI/ScaleupMech/issues/104; Issue body, requested correction and affected paths in the retained queue | supports | The shared Dark Opal identity citation requires two Results locations, one at each of the specified pages. |
| issue102 | https://github.com/CultureBotAI/ScaleupMech/issues/102; Issue body, requested correction and affected paths in the retained queue | supports | The check concerns the two Superbo system citations and their coverage of harvesting, biomass and cost caveats. |
| issue103 | https://github.com/CultureBotAI/ScaleupMech/issues/103; Issue body, requested correction and affected paths in the retained queue | supports | Donor background and the scope of the shared observation must remain intact. |
| prior0 | Private lead review 20261227T130641Z-lead-dark-opal2011-committed; F1 leaf-colour citations and F2 word boundaries in the separate prior review archive | supports | Eight identity locators and 19 prose placements were identified. I matched the archived target hash to the original record in this branch. |
| prior1 | Private lead review 20261227T122434Z-lead-superbo2011-committed-evidence; F2 word boundaries, plus previously corrected F1 and F3 in the separate prior review archive | supports | The comparison references and completeness findings had already been corrected. The private report identified 19 prose placements for repair. I matched the archived target hash to the original record in this branch. |
| identity | https://doi.org/10.2478/s11535-011-0057-1; Printed pages 946–947, abstract, introduction and §2.1. Page 952, Figure 6 and Table 2 | supports | The article distinguishes green-leaved Superbo from purple-leaved Dark Opal. The Figure 6 caption identifies each cultivar separately. These references still support the original description. |
| opal | https://doi.org/10.2478/s11535-011-0057-1; Printed page 950, lower left, continuation of §3.2. Page 951, below Figure 4, continuation of §3.3 | supports | The Results describe Dark Opal as red-leaf in both places. Section 3.2 starts on page 949. Section 3.3 begins in the right column of page 950. I checked the column order in the rendered journal. |
| context | https://doi.org/10.2478/s11535-011-0057-1; Printed pages 947–949, §§2.1–2.4 and §3.1, and page 950, §3.3 | supports | The page context supports the boundaries between words and quantities in the shared evidence passages. The hydroponic Results describe a cohort observation. The cultivar-specific scope remains limited. |
| comparison | https://doi.org/10.2478/s11535-011-0057-1; Printed page 947, introduction and page 954, §§4.3–4.4 | supports | The cost qualification and root-harvest discussion are in the locations retained by both Superbo citations. |
| filecheck | .temp/review-basil-pair/native.json; Both records, two creation sidecars, two EDIT sidecars and the canonical inspection command | supports | The native record and history validators passed. I enumerated both history directories directly, including hidden and ignored files, and checked all eight canonical input hashes. |
| delta | .temp/review-basil-pair/verified-pair.json; Two complete record replays with the independent spacing maps, journal page checks and event digests | supports | The original bytes match 02df605, c066a593 and the private review targets. I matched the four passages and all their copies, then reconstructed the exact proposed and applied bytes, including the permitted Dark Opal locator addition. I checked dry runs, admission and immediate pre-application issue receipts, successful applications, earlier history and the new sidecars. |
| prefix | .temp/review-basil-pair/lookup.json; Chapter prefix matches in the two applied records and the current Genovese exemplar | supports | The corrected Chapter 2 prefix selected one matching preface claim per record. Its text digest is identical in all three. The earlier run-specific generator references the original compact spelling. |
| mutations | .temp/review-basil-pair/negative-pair.json; All 100 fresh processes and their rejection reasons | supports | Each of the 38 prose placements and eight required locator additions was reverted separately in memory. Other tests introduced wrong sections, removed an earlier correction, changed labels or protected data, crossed cultivar boundaries or affected history. Each process rejected the intended change. |
| record0 | data/scale_transfers/ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context.yaml; Root evidence items 6, 7, 8 and 14 and their repeated copies. Linked edit history/records/ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context/2026-12-30T001543Z-codex-scaleup-lead-d2c31d.yaml | supports | The record retains all earlier references and now identifies both red-leaf Results passages in the organism evidence, six strain-context copies and the root evidence. The cultivar label is unchanged. |
| record1 | data/scale_transfers/ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context.yaml; Root evidence items 6, 7, 8 and 14 and their repeated copies. Linked edit history/records/ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context/2026-12-30T001550Z-codex-scaleup-lead-4b3a3a.yaml | supports | The eight identity citations retain the Superbo wording. Both comparison locators, seven donor statements and five cohort placements match the original. The general observation remains separate from cultivar-specific quantitative results. |

## Limits And Additional Notes

- This scoped review did not reassess every scientific claim or thesis result. I inspected the archived journal pages directly and verified their file digest against the archive and library receipts. I make no claim about library publication.
- The earlier lead reports reside in a separate private archive. Their target hashes establish the comparison baseline. They are outside the canonical registry for this branch.
- The earlier generator is pinned to an older exemplar and still has the compact chapter prefix. I verified the corrected lookup without running or changing that historical generator. Three parallel Genovese passages differ in spacing alone. They are outside this review.
- The repository-wide test and vendored checks belong to the separate change-set validation. This review does not decide issue closure.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261230T002038Z-kiferle2011-independent-prose-and-locators
kind: category
repository: CultureBotAI/ScaleupMech
title: Independent review of Kiferle 2011 Dark Opal and Superbo corrections
started_at: '2026-12-30T00:16:12Z'
finished_at: '2026-12-30T00:20:38Z'
reviewer:
  identity: Codex independent prose and provenance reviewer
  kind: agent
  independence: independent
  independence_basis: I did not author the two candidate records or apply their edits.
    I read the journal pages, reconstructed the corrected strings and citations independently,
    then compared the proposals, applications and history receipts.
skill: .claude/skills/review-yaml-category/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: false
summary: Both records restore four repeated statements in 19 places each. All eight
  Dark Opal identity locators now include the red-leaf descriptions on pages 950 and
  951, alongside the original purple-leaf references. The earlier Superbo corrections
  and prior events are intact. Each record gained one EDIT.
source:
  git_revision: c066a59361c021cebf106f54cdcdd27a52271819
  state: working_tree
  inputs:
  - path: data/scale_transfers/ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context.yaml
    sha256: a7f4c6eb860fcff07451d80f85bc97838a6caf1937f60832b8a4c83a6baa3891
    role: target
  - path: data/scale_transfers/ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context.yaml
    sha256: f2aa90917648290f00d55816867056b55f7211573f35fd0e79facb8910356423
    role: target
  - path: history/records/ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context/2026-12-27T130231Z-gpt-rosalind-codex-root-088bf3.yaml
    sha256: 936aa0c2f95d8b14e72804613de0972cfeb208eb77d4aad88ec4dd9c0941db9a
    role: context
  - path: history/records/ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context/2026-12-30T001543Z-codex-scaleup-lead-d2c31d.yaml
    sha256: a2ff92a578d33a761369e72f1c294e3522167329d001d327a80b52bdc40a30c1
    role: context
  - path: history/records/ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context/2026-12-27T121858Z-gpt-rosalind-codex-root-b263e0.yaml
    sha256: 4d2877c93c2d4370f80b690ff05bf472f50868f23460f376dfdcd3701ed082aa
    role: context
  - path: history/records/ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context/2026-12-30T001550Z-codex-scaleup-lead-4b3a3a.yaml
    sha256: 021495d7a81e9bcdc25846a5d37f1f3d299c690d66cf9957081b9fa60339b75e
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
  - path: src/scaleupmech/validate.py
    sha256: 6ef14b056ac9b00a0b550ddc582681fe27b7341e51023f090ff15d43dc45d67d
    role: context
targets:
- target_id: ScaleupMech:ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context
  path: data/scale_transfers/ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: 'Ocimum basilicum Dark Opal: BA response and hydroponic growth'
  ownership_note: ScaleupMech maintains this record and its linked history. Scope
    covers the Kiferle 2011 prose and cultivar references.
- target_id: ScaleupMech:ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context
  path: data/scale_transfers/ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: 'Ocimum basilicum Superbo: BA response and hydroponic growth'
  ownership_note: ScaleupMech maintains this record and its linked history. Scope
    covers the Kiferle 2011 prose and cultivar references.
scope:
  description: Technical review of the full changes in two maintained records, with
    direct primary-source inspection for cultivar terminology and the cited Results
    pages.
  selection: The two applied Kiferle 2011 corrections identified by the earlier Dark
    Opal and Superbo reviews. The Genovese record served only as a lookup control
    and is outside the assessed population.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ScaleupMech:ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context
  - ScaleupMech:ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context
checks:
- check_id: native
  name: Validate the two records and inspect the complete history
  command: .venv/bin/python -B .temp/review-basil-pair/native.py
  exit_code: 0
  status: passed
  required: true
  target_ids:
  - ScaleupMech:ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context
  - ScaleupMech:ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context
  summary: Both native record and history checks passed. The helper captured two records,
    four history files, the schema and the validator.
  evidence_ids:
  - filecheck
- check_id: replay
  name: Reconstruct the applications and compare every original and current field
  command: .venv/bin/python -B .temp/review-basil-pair/replay.py
  exit_code: 0
  status: passed
  required: true
  target_ids:
  - ScaleupMech:ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context
  - ScaleupMech:ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context
  summary: Both corrected records match independent reconstructions byte for byte.
    Each retains its previous CREATE and adds exactly one EDIT. The two new page references
    occur at all eight required locations in Dark Opal.
  evidence_ids:
  - delta
  - prior0
  - prior1
  - identity
  - opal
  - context
  - comparison
- check_id: lookup
  name: Verify the corrected preface lookup
  command: .venv/bin/python -B .temp/review-basil-pair/lookup.py
  exit_code: 0
  status: passed
  required: true
  target_ids:
  - ScaleupMech:ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context
  - ScaleupMech:ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context
  summary: The corrected prefix identifies one matching claim per cultivar and in
    the current exemplar. The original compact prefix no longer matches those claims.
  evidence_ids:
  - prefix
- check_id: tests
  name: Challenge the comparison with isolated in-memory mutations
  command: .venv/bin/python -B .temp/review-basil-pair/controls.py
  exit_code: 0
  status: passed
  required: true
  target_ids:
  - ScaleupMech:ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context
  - ScaleupMech:ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context
  summary: All 100 independent negative cases were rejected for their expected reason.
    The control runner exited successfully.
  evidence_ids:
  - mutations
evidence:
- evidence_id: issue98
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/98
  locator: Issue body, requested correction and affected paths in the retained queue
  summary: The requested change restores word boundaries through the history helper
    while preserving labels, values, units and identifiers.
  accessed_at: '2026-12-30T00:19:53Z'
  support: supports
  snapshot_sha256: 42b9aef7ab030ea1c57ffa0df6805b7fa2711a7ec5f6d8a3c9ee43ed42dd74a6
- evidence_id: issue104
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/104
  locator: Issue body, requested correction and affected paths in the retained queue
  summary: The shared Dark Opal identity citation requires two Results locations,
    one at each of the specified pages.
  accessed_at: '2026-12-30T00:19:53Z'
  support: supports
  snapshot_sha256: bc0cf271ba74d39bca40d316b95dc85ad73f5a18a5ad7edbbdc0b4769a2e39f5
- evidence_id: issue102
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/102
  locator: Issue body, requested correction and affected paths in the retained queue
  summary: The check concerns the two Superbo system citations and their coverage
    of harvesting, biomass and cost caveats.
  accessed_at: '2026-12-30T00:19:53Z'
  support: supports
  snapshot_sha256: 961a1dd9f7ad6430e416267ea4ccdef566d53d0992a6b6ff4164e12790e13b0c
- evidence_id: issue103
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/103
  locator: Issue body, requested correction and affected paths in the retained queue
  summary: Donor background and the scope of the shared observation must remain intact.
  accessed_at: '2026-12-30T00:19:53Z'
  support: supports
  snapshot_sha256: 5296c06b95ec26c9ce80ad7e5bb4683d0e94174dd9b808bf4078ce84e4df5e4e
- evidence_id: prior0
  kind: authority
  reference: Private lead review 20261227T130641Z-lead-dark-opal2011-committed
  locator: F1 leaf-colour citations and F2 word boundaries in the separate prior review
    archive
  summary: Eight identity locators and 19 prose placements were identified. I matched
    the archived target hash to the original record in this branch.
  accessed_at: '2026-12-30T00:18:50Z'
  support: supports
  snapshot_sha256: fac0437aea7e8f28381c0c891c144506cd540b895ab554156b54bba3ff2d772a
- evidence_id: prior1
  kind: authority
  reference: Private lead review 20261227T122434Z-lead-superbo2011-committed-evidence
  locator: F2 word boundaries, plus previously corrected F1 and F3 in the separate
    prior review archive
  summary: The comparison references and completeness findings had already been corrected.
    The private report identified 19 prose placements for repair. I matched the archived
    target hash to the original record in this branch.
  accessed_at: '2026-12-30T00:18:50Z'
  support: supports
  snapshot_sha256: 0583c8a9680fe47e4c07e2c5922bf67c64e37ae35a7be9cb4dfcecf096d14b71
- evidence_id: identity
  kind: primary_source
  reference: https://doi.org/10.2478/s11535-011-0057-1
  locator: Printed pages 946–947, abstract, introduction and §2.1. Page 952, Figure
    6 and Table 2
  summary: The article distinguishes green-leaved Superbo from purple-leaved Dark
    Opal. The Figure 6 caption identifies each cultivar separately. These references
    still support the original description.
  accessed_at: '2026-12-30T00:18:50Z'
  support: supports
  snapshot_sha256: c022083f42b4498669cd7e5207b6b9188107790f656aee3b76ff3fe965e81bb1
- evidence_id: opal
  kind: primary_source
  reference: https://doi.org/10.2478/s11535-011-0057-1
  locator: Printed page 950, lower left, continuation of §3.2. Page 951, below Figure
    4, continuation of §3.3
  summary: The Results describe Dark Opal as red-leaf in both places. Section 3.2
    starts on page 949. Section 3.3 begins in the right column of page 950. I checked
    the column order in the rendered journal.
  accessed_at: '2026-12-30T00:18:50Z'
  support: supports
  snapshot_sha256: c022083f42b4498669cd7e5207b6b9188107790f656aee3b76ff3fe965e81bb1
- evidence_id: context
  kind: primary_source
  reference: https://doi.org/10.2478/s11535-011-0057-1
  locator: Printed pages 947–949, §§2.1–2.4 and §3.1, and page 950, §3.3
  summary: The page context supports the boundaries between words and quantities in
    the shared evidence passages. The hydroponic Results describe a cohort observation.
    The cultivar-specific scope remains limited.
  accessed_at: '2026-12-30T00:18:50Z'
  support: supports
  snapshot_sha256: c022083f42b4498669cd7e5207b6b9188107790f656aee3b76ff3fe965e81bb1
- evidence_id: comparison
  kind: primary_source
  reference: https://doi.org/10.2478/s11535-011-0057-1
  locator: Printed page 947, introduction and page 954, §§4.3–4.4
  summary: The cost qualification and root-harvest discussion are in the locations
    retained by both Superbo citations.
  accessed_at: '2026-12-30T00:18:50Z'
  support: supports
  snapshot_sha256: c022083f42b4498669cd7e5207b6b9188107790f656aee3b76ff3fe965e81bb1
- evidence_id: filecheck
  kind: validation
  reference: .temp/review-basil-pair/native.json
  locator: Both records, two creation sidecars, two EDIT sidecars and the canonical
    inspection command
  summary: The native record and history validators passed. I enumerated both history
    directories directly, including hidden and ignored files, and checked all eight
    canonical input hashes.
  accessed_at: '2026-12-30T00:17:37Z'
  support: supports
  snapshot_sha256: 7eb6c6eceeca56ca255ff844c8f3ded46a6fd50500d87ea60f1ba5bfcc7e1d87
- evidence_id: delta
  kind: validation
  reference: .temp/review-basil-pair/verified-pair.json
  locator: Two complete record replays with the independent spacing maps, journal
    page checks and event digests
  summary: The original bytes match 02df605, c066a593 and the private review targets.
    I matched the four passages and all their copies, then reconstructed the exact
    proposed and applied bytes, including the permitted Dark Opal locator addition.
    I checked dry runs, admission and immediate pre-application issue receipts, successful
    applications, earlier history and the new sidecars.
  accessed_at: '2026-12-30T00:18:50Z'
  support: supports
  snapshot_sha256: 72e940f2804ea7f8ce0fd57195f48d910a09aca69d83c0da5f741672891a013a
- evidence_id: prefix
  kind: validation
  reference: .temp/review-basil-pair/lookup.json
  locator: Chapter prefix matches in the two applied records and the current Genovese
    exemplar
  summary: The corrected Chapter 2 prefix selected one matching preface claim per
    record. Its text digest is identical in all three. The earlier run-specific generator
    references the original compact spelling.
  accessed_at: '2026-12-30T00:19:44Z'
  support: supports
  snapshot_sha256: e34cc64690e0603fe8f74aa544a43546934f597d2ac421e73eead82f730938cb
- evidence_id: mutations
  kind: validation
  reference: .temp/review-basil-pair/negative-pair.json
  locator: All 100 fresh processes and their rejection reasons
  summary: Each of the 38 prose placements and eight required locator additions was
    reverted separately in memory. Other tests introduced wrong sections, removed
    an earlier correction, changed labels or protected data, crossed cultivar boundaries
    or affected history. Each process rejected the intended change.
  accessed_at: '2026-12-30T00:19:13Z'
  support: supports
  snapshot_sha256: ac123e57db16a46fced4a170820a2fe6c796d312ae7490c268c3b045c803685c
- evidence_id: record0
  kind: record_content
  reference: data/scale_transfers/ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context.yaml
  locator: Root evidence items 6, 7, 8 and 14 and their repeated copies. Linked edit
    history/records/ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context/2026-12-30T001543Z-codex-scaleup-lead-d2c31d.yaml
  summary: The record retains all earlier references and now identifies both red-leaf
    Results passages in the organism evidence, six strain-context copies and the root
    evidence. The cultivar label is unchanged.
  accessed_at: '2026-12-30T00:18:50Z'
  support: supports
  snapshot_sha256: a7f4c6eb860fcff07451d80f85bc97838a6caf1937f60832b8a4c83a6baa3891
- evidence_id: record1
  kind: record_content
  reference: data/scale_transfers/ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context.yaml
  locator: Root evidence items 6, 7, 8 and 14 and their repeated copies. Linked edit
    history/records/ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context/2026-12-30T001550Z-codex-scaleup-lead-4b3a3a.yaml
  summary: The eight identity citations retain the Superbo wording. Both comparison
    locators, seven donor statements and five cohort placements match the original.
    The general observation remains separate from cultivar-specific quantitative results.
  accessed_at: '2026-12-30T00:18:50Z'
  support: supports
  snapshot_sha256: f2aa90917648290f00d55816867056b55f7211573f35fd0e79facb8910356423
assessments:
- assessment_id: applied0
  area: provenance
  topic: Kiferle 2011, Dark Opal
  target_ids:
  - ScaleupMech:ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context
  outcome: supported
  summary: All 19 prose positions reproduce the four corrected passages with 188 inserted
    spaces. All 18 reported value, unit and qualifier triples and six comparisons
    remain unchanged. The record retains all earlier references and now identifies
    both red-leaf Results passages in the organism evidence, six strain-context copies
    and the root evidence. The cultivar label is unchanged.
  evidence_ids:
  - record0
  - prior0
  - filecheck
  - delta
  - issue98
  - prefix
  - identity
  - context
  - mutations
  - issue104
  - opal
- assessment_id: applied1
  area: provenance
  topic: Kiferle 2011, Superbo
  target_ids:
  - ScaleupMech:ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context
  outcome: supported
  summary: All 19 prose positions reproduce the four corrected passages with 188 inserted
    spaces. All 18 reported value, unit and qualifier triples and six comparisons
    remain unchanged. The eight identity citations retain the Superbo wording. Both
    comparison locators, seven donor statements and five cohort placements match the
    original. The general observation remains separate from cultivar-specific quantitative
    results.
  evidence_ids:
  - record1
  - prior1
  - filecheck
  - delta
  - issue98
  - prefix
  - identity
  - context
  - mutations
  - issue102
  - issue103
  - comparison
findings: []
actions: []
boundary_decisions:
- action: retain
  target_ids:
  - ScaleupMech:ocimum-basilicum-dark-opal-kiferle2011-ba-hydroponic-scale-context
  - ScaleupMech:ocimum-basilicum-superbo-kiferle2011-ba-hydroponic-scale-context
  evidence_ids:
  - identity
  - opal
  - record0
  - record1
  rationale: The two cultivars share documentary passages but have distinct identities.
    The red-leaf Results references belong to Dark Opal only. No biological record
    or measurement is merged.
limitations:
- This scoped review did not reassess every scientific claim or thesis result. I inspected
  the archived journal pages directly and verified their file digest against the archive
  and library receipts. I make no claim about library publication.
- The earlier lead reports reside in a separate private archive. Their target hashes
  establish the comparison baseline. They are outside the canonical registry for this
  branch.
- The earlier generator is pinned to an older exemplar and still has the compact chapter
  prefix. I verified the corrected lookup without running or changing that historical
  generator. Three parallel Genovese passages differ in spacing alone. They are outside
  this review.
- The repository-wide test and vendored checks belong to the separate change-set validation.
  This review does not decide issue closure.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/98
- https://github.com/CultureBotAI/ScaleupMech/issues/104
- https://github.com/CultureBotAI/ScaleupMech/issues/102
- https://github.com/CultureBotAI/ScaleupMech/issues/103
- https://doi.org/10.2478/s11535-011-0057-1
tags:
- prose
- history
- provenance
```
