# SC-Lager2 accession context: independently resolved successor

- Review: 20261213T123827Z-sc-lager2-accession-resolved
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T12:38:19.871648Z
- Finished UTC: 2026-12-13T12:38:27.758339Z
- Reviewer: Codex discover_yeast_fungal review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

SC-LAGER2-001 is resolved. The record now separates current NCBI PV582135.1 isolate LVB from paper SC-Lager2 and preserves uncertainty about their relationship. Two evidence appends and two context statements are the only scientific changes; all nine quantities and all cultivation conditions, measurements and comparisons remain unchanged. Original CREATE and initial review are preserved; reviewer native and attributed corrected root integration gates passed.

## Scope And Provenance

Bounded independent successor for the four affected accession-context areas of SC-LAGER2-001, with complete scientific equality outside that delta, authentic EDIT/CREATE and immutable review lineage.

Selection: Exact requested corrected record at held 295b4713e786766e9bffc297fa5fef9398051920, SHA256 96601dd0663eb3a5046f9066553472a7700daaaaa55d826736cc2712cab5138b; no sampling.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 295b4713e786766e9bffc297fa5fef9398051920.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer | data/scale_transfers/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.yaml | maintained | Saccharomyces cerevisiae SC-Lager2 dry biomass in laboratory and duplicate pilot validations |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent external-source scope and complete scientific delta | passed | True | ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer | The new NCBI metadata is accurately separated from paper identity; four exact scientific paths changed, nine quantities and all other scientific content preserved. |
| Reviewer native validation | passed | True | ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer | Reviewer actual exit 0; 34 corrected records. |
| Root corrected full integration gate | passed | True | ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer | Root actual exit 0; 231 passed, 3 skipped, 7 subtests passed in 20.36s. |
| Root corrected governed-artifact gate | passed | True | ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer | Root actual exit 0; 22 artifacts match. |

## Scientific And Domain Assessments

### Paper and database identity labels remain separately attributed

provenance: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.

NCBI LVB is documented without changing paper SC-Lager2; accession existence does not establish material identity or synonymy. No API licence is invented.

### All quantitative and cultivation science preserved

consistency: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.

Exactly four scientific paths change; all nine complete quantities, conditions, measurements, comparisons and prior paper evidence are unchanged.

### Exact first finding, authentic native EDIT and immutable history

provenance: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.

This resolves SC-LAGER2-001 from the exact initial review. That original bundle and CREATE remain unchanged; the initial canonical bytes are available at the specified Git commit.

### Fresh corrected-corpus validation

schema: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.

Reviewer native and attributed root corrected full/vendored checks completed actual exit 0.

## Findings

### SC-LAGER2-001: Current accession context preserves the separate NCBI isolate label

minor / resolved / confirmed; issue key: sc-lager2-accession-isolate-label.

The former unchecked-state wording now records that NCBI PV582135.1 identifies S. cerevisiae isolate LVB, separately from paper SC-Lager2. Matching evidence is appended at organism and record levels with exact ESummary field/source context. The label relationship remains unresolved; no synonym, culture-collection deposit or taxonomic reassignment is inferred. All retained cultivation quantities and comparisons remain unchanged.

Disposition: The exact four-path correction implements the bounded source-context request. Independent whole-record equality proves all nine quantities and existing cultivation science unchanged; CREATE and initial review are preserved, EDIT is authentic and fresh native/full/vendored gates pass.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-1 | https://doi.org/10.3390/fermentation11120688; Sections 2.1-2.2, pp.2-3; Section 3.2, pp.6-7 | supports | The source explicitly calls the cultivated strain Saccharomyces cerevisiae SC-Lager2 from the UDLA institutional collection. The ITS similarity/placement near S. bayanus/pastorianus and source accession PV582135 are preserved without remapping the species or treating a sequence accession as a culture-collection identifier. Unseen Figure S2 is not claimed verified. |
| ncbi-accession | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=nuccore&amp;id=2966092226&amp;retmode=json; ESummary result UID 2966092226: accessionversion, organism, title, subtype and subname | partial | Independently retrieved and read the complete anonymous NCBI ESummary response in memory: 823 bytes, SHA256 dc2d6944665511f4c360d7f44e0f55a4a94829ba93c9553e4548847e55b67802. It identifies accession version PV582135.1 and Saccharomyces cerevisiae; title and isolate qualifier give LVB. This confirms external sequence-record identity and a different isolate label from the paper, without proving that SC-Lager2 and LVB are synonyms, that the sequence derives from the cultivated material, or that a culture-collection deposit exists. No alignment, phylogeny reconstruction or sequence-content verification was performed. |
| corrected-context | data/scale_transfers/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.yaml; organism.evidence[1], evidence[14], limitations[0] and research_gaps[0].reason; entire parsed scientific record | supports | Corrected canonical SHA256 96601dd0663eb3a5046f9066553472a7700daaaaa55d826736cc2712cab5138b equals independently checked input 9947a5fdd2d35efa7f503eac1a1bc9d8b4e19166977459200b443bc6da8886fe except native history. Exactly four scientific paths differ from the original canonical revision: two matching NCBI evidence appends and the two context statements. All nine complete quantities, full conditions/measurements/comparisons and existing paper evidence are unchanged. NCBI LVB is separately attributed; paper SC-Lager2 and PV582135 are preserved with unresolved label correspondence and no synonym/deposit/taxonomy inference. |
| history | history/records/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer/2026-12-13T123637Z-codex-researcher-263e19.yaml; Sole appended EDIT and corresponding second inline event; original CREATE history/records/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer/2026-12-13T122508Z-codex-review-yanglinensis-770c3e.yaml | supports | The native EDIT timestamp 2026-12-13T12:36:37Z and author codex-researcher agree with the inline event and exact target. Original CREATE inline event and sidecar are byte-preserved. The original canonical c60bff90 bytes are independently recovered from Git commit 295b4713e786766e9bffc297fa5fef9398051920; the reviewed correction is the current held working tree, not a claim that it was already committed. |
| prior-finding | reviews/structured/20261213T123344Z-sc-lager2-accession-initial/review.yaml; SC-LAGER2-001 / sc-lager2-accession-isolate-label; issue 29 | supports | The first canonical review and its Markdown retain their exact saved hashes. It introduced the minor new-source accession-context finding while supporting all nine quantities. This successor resolves that exact occurrence; the earlier private pass remains historical context and no canonical clean predecessor is invented. |
| native | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/sc-lager2-accession-resolved-native.log | supports | Reviewer directly ran .venv/bin/scaleupmech validate after fresh corrected-record helper inspection; actual exit 0, 34 records validated, including appended history and the new source evidence without an invented licence. |
| full-suite | .temp/oa-20261213/check-thirty-four-initial.log | supports | Root directly executed the corrected 34-record full gate and confirmed actual exit 0; reviewer independently read the log and verified its fingerprint against the captured terminal receipt. 231 passed, 3 skipped, 7 subtests passed in 20.36s. This is attributed root execution, not a reviewer-run full suite. |
| vendored | .temp/oa-20261213/check-vendored-thirty-four-initial.log | supports | Root directly executed the corrected governed-artifact gate and confirmed actual exit 0; reviewer independently read the complete log and verified its fingerprint against the terminal receipt. All 22 artifacts match the pinned revision. |

## Limits And Additional Notes

- This is a bounded correction review, not a new full-publication or independent raw-data assessment.
- The external check is ESummary metadata only. It confirms current accession/title/isolate fields, not molecular sequence identity, phylogeny, cultured-material correspondence, strain synonymy or a deposit.
- Main-article pilot working volume, 58/83-L wording, final recipe, replication/uncertainty and uninspected supplementary material remain unchanged limits from the original review.
- Primary paper, actual Figures 2–4/Table 3 and current NCBI metadata were independently inspected earlier in this same session. This successor uses that preserved source evidence and newly inspected canonical bytes, with no new source download, library transport or Git mutation.
- The corrected record is assessed as held working-tree data. No future publication, hosted check, issue closure or merge is asserted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T123827Z-sc-lager2-accession-resolved
kind: record
repository: CultureBotAI/ScaleupMech
title: 'SC-Lager2 accession context: independently resolved successor'
started_at: '2026-12-13T12:38:19.871648Z'
finished_at: '2026-12-13T12:38:27.758339Z'
reviewer:
  identity: Codex discover_yeast_fungal review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: Yang authored the original scientific input and root authored/applied
    the bounded NCBI-context correction. This reviewer authored neither record version
    nor history. It independently read the primary paper and relevant graphics, checked
    the current NCBI response for the initial finding and now verifies exact corrected
    canonical bytes, unchanged science and append-only history.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: SC-LAGER2-001 is resolved. The record now separates current NCBI PV582135.1
  isolate LVB from paper SC-Lager2 and preserves uncertainty about their relationship.
  Two evidence appends and two context statements are the only scientific changes;
  all nine quantities and all cultivation conditions, measurements and comparisons
  remain unchanged. Original CREATE and initial review are preserved; reviewer native
  and attributed corrected root integration gates passed.
source:
  git_revision: 295b4713e786766e9bffc297fa5fef9398051920
  state: working_tree
  inputs:
  - path: .temp/oa-20261213/check-thirty-four-initial.log
    sha256: 1b1212b26ed3ae347aac621974dc3e1a4e4d286e9b798beaa13931b12d01b34b
    role: context
  - path: .temp/oa-20261213/check-vendored-thirty-four-initial.log
    sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
    role: context
  - path: .temp/oa-20261213/sc-lager2-accession-corrected.json
    sha256: 9947a5fdd2d35efa7f503eac1a1bc9d8b4e19166977459200b443bc6da8886fe
    role: context
  - path: .temp/oa-20261213/sc-lager2-accession-resolved-context.json
    sha256: 57471b10c342d630a755177106f9ce8183bf50706e4b450bfb03fc221313baff
    role: context
  - path: .temp/oa-20261213/sc-lager2-reviewer-ncbi-access.json
    sha256: 4e7bfd7e52e6f6e5464a4dbda3dded291a9b3985fdeab1c8aa343780deae67e3
    role: context
  - path: .temp/oa-20261213/thirty-four-gates-terminal-receipt.json
    sha256: ddf6c39eaafa43bca5f0287797dc6bd598d304c34a6aa5ccfb7ae319d49e40cd
    role: context
  - path: .temp/oa-20261213/thirty-four-native-apply-receipts.json
    sha256: 1f9a4ba3cba0eb189b9665c2f8c918ae0725041002fe0df51f5e489de1169b17
    role: context
  - path: data/scale_transfers/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.yaml
    sha256: 96601dd0663eb3a5046f9066553472a7700daaaaa55d826736cc2712cab5138b
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer/2026-12-13T122508Z-codex-review-yanglinensis-770c3e.yaml
    sha256: cd08f594df158ace436e4ba955001b9b5f45426c2e954deb531978dafb72f7f6
    role: context
  - path: history/records/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer/2026-12-13T123637Z-codex-researcher-263e19.yaml
    sha256: 6e18fa7fa99e492432e454410a1e1976bef9cb31beb1872990b707c3eda58578
    role: context
  - path: reviews/structured/20261213T123344Z-sc-lager2-accession-initial/review.md
    sha256: 3b1bb6d9572f424e3ceabfce272e5dbe8578f2aeb82a84620a28ccbc5a112732
    role: context
  - path: reviews/structured/20261213T123344Z-sc-lager2-accession-initial/review.yaml
    sha256: 9aafc31083acc523a4050cdd79c51eb3d8cf05a06081392901f4a041dcc3d7de
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Bounded independent successor for the four affected accession-context
    areas of SC-LAGER2-001, with complete scientific equality outside that delta,
    authentic EDIT/CREATE and immutable review lineage.
  selection: Exact requested corrected record at held 295b4713e786766e9bffc297fa5fef9398051920,
    SHA256 96601dd0663eb3a5046f9066553472a7700daaaaa55d826736cc2712cab5138b; no sampling.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  exclusions:
  - target: A new full source review of every SC-Lager2 claim or other records
    reason: Initial canonical review and independent private source assessment retain
      that coverage. This successor checks the exact accession-context correction
      and full content continuity.
  - target: Sequence alignment, taxonomic reassignment, strain synonymy, collection
      deposits and future publication
    reason: The inspected ESummary metadata and current held record do not establish
      these claims.
targets:
- target_id: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  path: data/scale_transfers/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.yaml
  label: Saccharomyces cerevisiae SC-Lager2 dry biomass in laboratory and duplicate
    pilot validations
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: source-and-delta
  name: Independent external-source scope and complete scientific delta
  status: passed
  required: true
  summary: The new NCBI metadata is accurately separated from paper identity; four
    exact scientific paths changed, nine quantities and all other scientific content
    preserved.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - primary-1
  - ncbi-accession
  - corrected-context
  - history
  - prior-finding
- check_id: native
  name: Reviewer native validation
  command: .venv/bin/scaleupmech validate
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Reviewer actual exit 0; 34 corrected records.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - native
  scope_note: Reviewer native and root integration executions are separately attributed;
    deterministic checks do not extend the scientific review scope.
- check_id: full-suite
  name: Root corrected full integration gate
  command: just check
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit 0; 231 passed, 3 skipped, 7 subtests passed in 20.36s.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - full-suite
  scope_note: Reviewer native and root integration executions are separately attributed;
    deterministic checks do not extend the scientific review scope.
- check_id: vendored
  name: Root corrected governed-artifact gate
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit 0; 22 artifacts match.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - vendored
  scope_note: Reviewer native and root integration executions are separately attributed;
    deterministic checks do not extend the scientific review scope.
evidence:
- evidence_id: primary-1
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation11120688
  locator: Sections 2.1-2.2, pp.2-3; Section 3.2, pp.6-7
  accessed_at: '2026-12-13T12:22:27.694169Z'
  support: supports
  summary: The source explicitly calls the cultivated strain Saccharomyces cerevisiae
    SC-Lager2 from the UDLA institutional collection. The ITS similarity/placement
    near S. bayanus/pastorianus and source accession PV582135 are preserved without
    remapping the species or treating a sequence accession as a culture-collection
    identifier. Unseen Figure S2 is not claimed verified.
- evidence_id: ncbi-accession
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=nuccore&id=2966092226&retmode=json
  locator: 'ESummary result UID 2966092226: accessionversion, organism, title, subtype
    and subname'
  accessed_at: '2026-12-13T12:32:03.770297Z'
  support: partial
  summary: 'Independently retrieved and read the complete anonymous NCBI ESummary
    response in memory: 823 bytes, SHA256 dc2d6944665511f4c360d7f44e0f55a4a94829ba93c9553e4548847e55b67802.
    It identifies accession version PV582135.1 and Saccharomyces cerevisiae; title
    and isolate qualifier give LVB. This confirms external sequence-record identity
    and a different isolate label from the paper, without proving that SC-Lager2 and
    LVB are synonyms, that the sequence derives from the cultivated material, or that
    a culture-collection deposit exists. No alignment, phylogeny reconstruction or
    sequence-content verification was performed.'
- evidence_id: corrected-context
  kind: record_content
  reference: data/scale_transfers/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.yaml
  locator: organism.evidence[1], evidence[14], limitations[0] and research_gaps[0].reason;
    entire parsed scientific record
  accessed_at: '2026-12-13T12:38:27.758339Z'
  support: supports
  summary: 'Corrected canonical SHA256 96601dd0663eb3a5046f9066553472a7700daaaaa55d826736cc2712cab5138b
    equals independently checked input 9947a5fdd2d35efa7f503eac1a1bc9d8b4e19166977459200b443bc6da8886fe
    except native history. Exactly four scientific paths differ from the original
    canonical revision: two matching NCBI evidence appends and the two context statements.
    All nine complete quantities, full conditions/measurements/comparisons and existing
    paper evidence are unchanged. NCBI LVB is separately attributed; paper SC-Lager2
    and PV582135 are preserved with unresolved label correspondence and no synonym/deposit/taxonomy
    inference.'
- evidence_id: history
  kind: record_content
  reference: history/records/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer/2026-12-13T123637Z-codex-researcher-263e19.yaml
  locator: Sole appended EDIT and corresponding second inline event; original CREATE
    history/records/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer/2026-12-13T122508Z-codex-review-yanglinensis-770c3e.yaml
  accessed_at: '2026-12-13T12:38:27.758339Z'
  support: supports
  summary: The native EDIT timestamp 2026-12-13T12:36:37Z and author codex-researcher
    agree with the inline event and exact target. Original CREATE inline event and
    sidecar are byte-preserved. The original canonical c60bff90 bytes are independently
    recovered from Git commit 295b4713e786766e9bffc297fa5fef9398051920; the reviewed
    correction is the current held working tree, not a claim that it was already committed.
- evidence_id: prior-finding
  kind: prior_review
  reference: reviews/structured/20261213T123344Z-sc-lager2-accession-initial/review.yaml
  locator: SC-LAGER2-001 / sc-lager2-accession-isolate-label; issue 29
  accessed_at: '2026-12-13T12:38:27.758339Z'
  support: supports
  summary: The first canonical review and its Markdown retain their exact saved hashes.
    It introduced the minor new-source accession-context finding while supporting
    all nine quantities. This successor resolves that exact occurrence; the earlier
    private pass remains historical context and no canonical clean predecessor is
    invented.
- evidence_id: native
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/sc-lager2-accession-resolved-native.log
  accessed_at: '2026-12-13T12:38:27.758339Z'
  support: supports
  summary: Reviewer directly ran .venv/bin/scaleupmech validate after fresh corrected-record
    helper inspection; actual exit 0, 34 records validated, including appended history
    and the new source evidence without an invented licence.
- evidence_id: full-suite
  kind: validation
  reference: .temp/oa-20261213/check-thirty-four-initial.log
  accessed_at: '2026-12-13T12:38:27.758339Z'
  support: supports
  summary: Root directly executed the corrected 34-record full gate and confirmed
    actual exit 0; reviewer independently read the log and verified its fingerprint
    against the captured terminal receipt. 231 passed, 3 skipped, 7 subtests passed
    in 20.36s. This is attributed root execution, not a reviewer-run full suite.
- evidence_id: vendored
  kind: validation
  reference: .temp/oa-20261213/check-vendored-thirty-four-initial.log
  accessed_at: '2026-12-13T12:38:27.758339Z'
  support: supports
  summary: Root directly executed the corrected governed-artifact gate and confirmed
    actual exit 0; reviewer independently read the complete log and verified its fingerprint
    against the terminal receipt. All 22 artifacts match the pinned revision.
assessments:
- assessment_id: source-context
  area: provenance
  topic: Paper and database identity labels remain separately attributed
  outcome: supported
  summary: NCBI LVB is documented without changing paper SC-Lager2; accession existence
    does not establish material identity or synonymy. No API licence is invented.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - primary-1
  - ncbi-accession
  - corrected-context
- assessment_id: continuity
  area: consistency
  topic: All quantitative and cultivation science preserved
  outcome: supported
  summary: Exactly four scientific paths change; all nine complete quantities, conditions,
    measurements, comparisons and prior paper evidence are unchanged.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - corrected-context
  - history
- assessment_id: lineage
  area: provenance
  topic: Exact first finding, authentic native EDIT and immutable history
  outcome: supported
  summary: This resolves SC-LAGER2-001 from the exact initial review. That original
    bundle and CREATE remain unchanged; the initial canonical bytes are available
    at the specified Git commit.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - prior-finding
  - history
- assessment_id: gates
  area: schema
  topic: Fresh corrected-corpus validation
  outcome: supported
  summary: Reviewer native and attributed root corrected full/vendored checks completed
    actual exit 0.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - native
  - full-suite
  - vendored
findings:
- finding_id: SC-LAGER2-001
  issue_key: sc-lager2-accession-isolate-label
  category: provenance
  severity: minor
  status: resolved
  certainty: confirmed
  title: Current accession context preserves the separate NCBI isolate label
  description: The former unchecked-state wording now records that NCBI PV582135.1
    identifies S. cerevisiae isolate LVB, separately from paper SC-Lager2. Matching
    evidence is appended at organism and record levels with exact ESummary field/source
    context. The label relationship remains unresolved; no synonym, culture-collection
    deposit or taxonomic reassignment is inferred. All retained cultivation quantities
    and comparisons remain unchanged.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  field_paths:
  - organism.evidence
  - limitations[0]
  - research_gaps[0].reason
  - evidence
  evidence_ids:
  - primary-1
  - ncbi-accession
  - corrected-context
  - history
  - prior-finding
  - native
  - full-suite
  - vendored
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  rule_id: 'docs/record-review-profile.md and review-yaml-record: verify relied-on
    stable source identifiers and preserve source-specific identity conflicts'
  native_severity: minor
  normalization_reason: Bounded source-context/provenance update. The paper-attributed
    organism and strain, all nine quantities and their cultivation scope remain supported.
    No taxonomy reassignment, synonym inference or quantitative correction follows.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/29
  disposition_reason: The exact four-path correction implements the bounded source-context
    request. Independent whole-record equality proves all nine quantities and existing
    cultivation science unchanged; CREATE and initial review are preserved, EDIT is
    authentic and fresh native/full/vendored gates pass.
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T123344Z-sc-lager2-accession-initial
    finding_id: SC-LAGER2-001
actions: []
limitations:
- This is a bounded correction review, not a new full-publication or independent raw-data
  assessment.
- The external check is ESummary metadata only. It confirms current accession/title/isolate
  fields, not molecular sequence identity, phylogeny, cultured-material correspondence,
  strain synonymy or a deposit.
- Main-article pilot working volume, 58/83-L wording, final recipe, replication/uncertainty
  and uninspected supplementary material remain unchanged limits from the original
  review.
- Primary paper, actual Figures 2–4/Table 3 and current NCBI metadata were independently
  inspected earlier in this same session. This successor uses that preserved source
  evidence and newly inspected canonical bytes, with no new source download, library
  transport or Git mutation.
- The corrected record is assessed as held working-tree data. No future publication,
  hosted check, issue closure or merge is asserted.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T123344Z-sc-lager2-accession-initial
  relationship: Exact first canonical occurrence of SC-LAGER2-001. This successor
    resolves that bounded new-source context finding after native EDIT while preserving
    the original report.
links:
- https://doi.org/10.3390/fermentation11120688
- https://www.ncbi.nlm.nih.gov/nuccore/PV582135.1
- https://github.com/CultureBotAI/ScaleupMech/issues/29
tags:
- independent
- scientific-review
- accession-context
- resolved-successor
```
