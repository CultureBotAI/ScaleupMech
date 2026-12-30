# Independent review of spacing-cause trace, prevention and four local record corrections

- Review: 20261230T200622Z-spacing-cause-independent-recheck
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-30T19:58:28.525342Z
- Finished UTC: 2026-12-30T20:06:22Z
- Reviewer: codex-independent-review-three-findings (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

The exact local result at f00edb44971f5c5de9cdc0741625ba694f45c3bb passes this bounded review: cause traces support already-joined authored prose, the guard detects the six observed numeral joins, and four records gain 122 spaces plus four EDITs. The review-discovered metadata/URL boundary fault was reproduced and corrected before this final observation. All 596 records pass the guard; three excluded raw placements remain unchanged. No terminal issue disposition or publication is implied.

## Scope And Provenance

Complete review of four native record deltas, their histories, the prose guard, regression tests, README and cause report. Full-corpus scanning concerns this prose guard only.

Selection: Eight maintained targets changed after accepted base 171f2b90e1370b45854dec85c91fdc1fc42fc602; corresponding four history sidecars and review/schema/governance instructions are context inputs.
Coverage: full; 8 reviewed / 8 in the declared population.
Source: git_commit at Git base f00edb44971f5c5de9cdc0741625ba694f45c3bb.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| file:README.md | README.md | maintained | README.md |
| ScaleupMech:hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context | data/scale_transfers/hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context.yaml | maintained | Çakıldak hazelnut: establishment, multiplication, rooting and thermotherapy context |
| ScaleupMech:hazelnut-fosa-elcicek2020-establishment-rooting-scale-context | data/scale_transfers/hazelnut-fosa-elcicek2020-establishment-rooting-scale-context.yaml | maintained | Foşa hazelnut: establishment, multiplication, rooting and thermotherapy context |
| ScaleupMech:hazelnut-tombul-elcicek2020-establishment-rooting-scale-context | data/scale_transfers/hazelnut-tombul-elcicek2020-establishment-rooting-scale-context.yaml | maintained | Tombul hazelnut: establishment, multiplication, rooting and thermotherapy context |
| ScaleupMech:porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context | data/scale_transfers/porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context.yaml | maintained | Porphyridium purpureum UTEX LB 2757 cultivation contexts in Schoepp2013 |
| file:docs/prose-spacing-cause.md | docs/prose-spacing-cause.md | maintained | docs/prose-spacing-cause.md |
| file:src/scaleupmech/prose.py | src/scaleupmech/prose.py | maintained | src/scaleupmech/prose.py |
| file:tests/test_native.py | tests/test_native.py | maintained | tests/test_native.py |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent immutable-revision acceptance audit | passed | True | file:README.md, ScaleupMech:hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context, ScaleupMech:hazelnut-fosa-elcicek2020-establishment-rooting-scale-context, ScaleupMech:hazelnut-tombul-elcicek2020-establishment-rooting-scale-context, ScaleupMech:porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context, file:docs/prose-spacing-cause.md, file:src/scaleupmech/prose.py, file:tests/test_native.py | Four exact spacing/history deltas, three causal lineages, original-check preservation, JSON/URL boundary probes and all 596 prose guards pass. |
| Focused regression tests | passed | True | file:README.md, ScaleupMech:hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context, ScaleupMech:hazelnut-fosa-elcicek2020-establishment-rooting-scale-context, ScaleupMech:hazelnut-tombul-elcicek2020-establishment-rooting-scale-context, ScaleupMech:porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context, file:docs/prose-spacing-cause.md, file:src/scaleupmech/prose.py, file:tests/test_native.py | 31 focused tests pass after the locally observed boundary failure was corrected. |
| Fresh-process negative controls | passed | True | file:README.md, ScaleupMech:hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context, ScaleupMech:hazelnut-fosa-elcicek2020-establishment-rooting-scale-context, ScaleupMech:hazelnut-tombul-elcicek2020-establishment-rooting-scale-context, ScaleupMech:porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context, file:docs/prose-spacing-cause.md, file:src/scaleupmech/prose.py, file:tests/test_native.py | Five isolated mutants each produce expected test failures; final maintained source unchanged. |
| Required native lint, validation and tests | passed | True | file:README.md, ScaleupMech:hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context, ScaleupMech:hazelnut-fosa-elcicek2020-establishment-rooting-scale-context, ScaleupMech:hazelnut-tombul-elcicek2020-establishment-rooting-scale-context, ScaleupMech:porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context, file:docs/prose-spacing-cause.md, file:src/scaleupmech/prose.py, file:tests/test_native.py | All checks passed!<br>Validated 596 scale-transfer records<br>........................................................................ [ 20%]<br>........................................................................ [ 40%]<br>........................................................................ [ 60%]<br>................................................................. [ 78%]<br>........................................................................ [ 98%]<br>.sss                                                                     [100%]<br>354 passed, 3 skipped, 7 subtests passed in 115.84s (0:01:55) |
| Required immutable vendored artifact check without downloads | passed | True | file:README.md, ScaleupMech:hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context, ScaleupMech:hazelnut-fosa-elcicek2020-establishment-rooting-scale-context, ScaleupMech:hazelnut-tombul-elcicek2020-establishment-rooting-scale-context, ScaleupMech:porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context, file:docs/prose-spacing-cause.md, file:src/scaleupmech/prose.py, file:tests/test_native.py | 22 artifacts match the exact pinned upstream Git revision using the unchanged governed checker API. |

## Scientific And Domain Assessments

### Authorized prose-space correction with append-only native history

representation: supported. Targets: ScaleupMech:hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context.

39 word-to-numeral spaces inserted, with one native EDIT. Existing quantities, units, labels, citations, licences, all other fields and prior history remain exact.

### Authorized prose-space correction with append-only native history

representation: supported. Targets: ScaleupMech:hazelnut-fosa-elcicek2020-establishment-rooting-scale-context.

39 word-to-numeral spaces inserted, with one native EDIT. Existing quantities, units, labels, citations, licences, all other fields and prior history remain exact.

### Authorized prose-space correction with append-only native history

representation: supported. Targets: ScaleupMech:hazelnut-tombul-elcicek2020-establishment-rooting-scale-context.

39 word-to-numeral spaces inserted, with one native EDIT. Existing quantities, units, labels, citations, licences, all other fields and prior history remain exact.

### Authorized prose-space correction with append-only native history

representation: supported. Targets: ScaleupMech:porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context.

5 word-to-numeral spaces inserted, with one native EDIT. Existing quantities, units, labels, citations, licences, all other fields and prior history remain exact.

### Bounded numeral-join guard and preserved existing rules

schema: supported. Targets: file:src/scaleupmech/prose.py.

The six observed case-insensitive word/number patterns are rejected in curator prose. Names and complete embedded JSON are excluded only from this added rule; earlier punctuation and fused-word checks remain exact. JSON masking preserves offsets and surrounding prose, then URL masking preserves external labels. Validation never rewrites the record.

### Local review observation: metadata/URL prefilter failure corrected

consistency: supported. Targets: file:src/scaleupmech/prose.py, file:tests/test_native.py.

The reviewer identified that an early URL mask could hide printed49 or approximately20days immediately after an object/array containing a URL. Two regression cases reproduced the failure. The final guard searches the raw text before masking JSON and URLs; both cases now fail validation as required, and restoring the prior prefilter fails the regression tests.

### Meaningful regression and transaction-boundary coverage

schema: supported. Targets: file:tests/test_native.py.

Tests exercise nested diagnostics, all observed numeral words, source/URL/name/metadata exclusions, surrounding prose, rejection before history staging for preview/apply, immutable input values and repair of existing invalid prose. Five fresh-process mutants establish that the corresponding controls are active.

### Author-facing guard scope and manual-review limits

scope: supported. Targets: file:README.md.

README accurately explains the six-word vocabulary, path/passage diagnostics, name/metadata exclusions, preserved source labels and the need for full manual prose review. It does not claim universal detection or scientific acceptance.

### First retained definitions and unchanged propagation

provenance: supported. Targets: file:docs/prose-spacing-cause.md.

The Celosia, Daucus and Porphyridium examples begin in directly authored joined literals/notes. AST values, retained outputs and earliest tracked occurrences agree. Daucus concatenates fields using spaces; hazelnut sampling strings pass unchanged from the retained ledger. The small round-trip reproduction preserves the input, shows the prior guard gap and the new rejection. The report correctly limits its conclusion to these inspected lineages.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| audit | .temp/oa-20261213/spacing-cause-local-20261230/independent-review/audit.json; Independent immutable-revision comparison, lineage checks, parser probes and full corpus prose scan | supports | The four records have exactly 122 added spaces plus four EDITs; all other native content and previous commits are unchanged. All 596 records pass the extended prose guard. Three excluded raw matches remain. New changed files contain no home-directory paths. |
| cause-doc | docs/prose-spacing-cause.md; Three retained causal lineages, additional hazelnut ledger, small reproduction and limits | supports | The bounded cause report correctly identifies already-joined authored literals. Serialization and field concatenation preserve rather than delete spaces. It does not generalize these traced examples to every historical defect. |
| lineage-1 | .temp/oa-20261213/ramlall2025-fungal-author-v1/author.py; Literal definition at line 109; first native occurrence ae8ea050b41b1a2f450f5bafe68622a335a0fe85 in data/scale_transfers/celosia-argentea-ramlall2025-bioreactor-scale-context.yaml | supports | AST inspection found the already-joined literal; its private output and first tracked native occurrence preserve the joined value. The historical producer was not executed. |
| lineage-2 | .temp/oa-20261213/saad2021-atomic-red-complete-root-v1/read_supplement.py; Literal definition at line 102; first native occurrence 96de4ebfdb2d69ff9377aff4a93d6a1b7569b11d in data/scale_transfers/daucus-carota-atomic-red-anthocyanin-scale-transfer.yaml | supports | AST inspection found the already-joined literal; its private output and first tracked native occurrence preserve the joined value. The historical producer was not executed. |
| lineage-3 | .temp/oa-20261213/schoepp2013-complete-root-v1/author_complete.py; Literal definition at line 184; first native occurrence b0de4f7af74d2e070a06d2744bd92b1df706758f in data/scale_transfers/porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context.yaml | supports | AST inspection found the already-joined literal; its private output and first tracked native occurrence preserve the joined value. The historical producer was not executed. |
| source-hazelnut | https://libratez.cu.edu.tr/tezler/12972.pdf; Existing cached primary, PDF pages 67,88 | supports | The hazelnut numerals are printed page references introduced by curator prose. |
| source-porphyridium | https://escholarship.org/uc/item/1pj2t5kk; Existing cached primary, PDF pages 27 | supports | The primary stock-pond passage separates the approximate qualifier from 20 days. Only the curator word boundary is corrected. |
| initial-boundary | .temp/oa-20261213/spacing-cause-local-20261230/reviewer-boundary-regression-before-fix.json; Two review-proposed URL/object and URL/array boundary fixtures before the final prefilter correction | supports | Two tests failed because the preliminary URL mask hid joined prose immediately after complete embedded metadata; four other metadata-boundary cases passed. This is the initial local review observation, not an issue mutation. |
| focused | .temp/oa-20261213/spacing-cause-local-20261230/focused-tests-final.json; Final focused prose tests | supports | All 31 focused tests pass, including the two review-proposed boundary regressions and exact record preservation. |
| mutations | .temp/oa-20261213/spacing-cause-local-20261230/mutations-final/completion.json; Five fresh Python-process in-memory mutants; maintained source unchanged | supports | All five mutants cause the intended tests to fail: remove the numeral rule, remove the name exclusion, remove JSON masking, mask the whole passage, or restore the premature URL-mask prefilter. The final source is preserved. |
| native | .temp/oa-20261213/spacing-cause-local-20261230/final-checks/just-check.json; Root-executed just check with UV_OFFLINE=1; independently inspected receipt | supports | All checks passed!<br>Validated 596 scale-transfer records<br>........................................................................ [ 20%]<br>........................................................................ [ 40%]<br>........................................................................ [ 60%]<br>................................................................. [ 78%]<br>........................................................................ [ 98%]<br>.sss                                                                     [100%]<br>354 passed, 3 skipped, 7 subtests passed in 115.84s (0:01:55) |
| vendored | .temp/oa-20261213/spacing-cause-local-20261230/final-checks/vendored-offline-result.json; Unchanged check_repository API with supported fetch callback from existing immutable Git objects | supports | All 22 governed artifacts match the exact pinned claw revision 88e719d5480d0008d6ce082510dcd066775f232b. The supported callback supplies bytes from existing Git objects; no download or governed-checker patch is used. |
| offline-driver | .temp/oa-20261213/spacing-cause-local-20261230/check_vendored_offline.py; Read-only adapter reviewed alongside scripts/check_vendored_sync.py:565–630 | supports | The adapter restricts requested URLs to the exact immutable pin, prevents Git lazy fetching and replacement objects, and invokes the unchanged checker including identity, manifest hash, byte and mode checks. |

## Limits And Additional Notes

- This is a technical and editorial source-context review, not a new full scientific review of cultivation evidence or promotion of record status.
- The finite vocabulary can miss other joins. Names and complete embedded metadata require separate manual review. Three raw matches remain excluded and unchanged.
- The initial metadata/URL boundary finding is retained as a local review observation and passing re-review assessment. No GitHub issue was opened, commented on, closed or otherwise mutated.
- Vendored verification used existing immutable Git bytes with the unchanged supported checker API, because downloads are prohibited. No live upstream fetch is claimed.
- The native suite retains its reported skipped tests. Local passing checks do not constitute hosted checks or permission to publish, merge, change the draft PR, or admit records.
- The accepted four prior commits remain intact. All new committed review content uses repository-relative paths or source URLs and hashes; no home-directory paths or email addresses are included.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261230T200622Z-spacing-cause-independent-recheck
kind: batch
repository: CultureBotAI/ScaleupMech
title: Independent review of spacing-cause trace, prevention and four local record
  corrections
started_at: '2026-12-30T19:58:28.525342Z'
finished_at: '2026-12-30T20:06:22Z'
reviewer:
  identity: codex-independent-review-three-findings
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: Separate agent read source pages, original producer literals
    and propagation, proposed and checked a boundary regression, independently audited
    the final commit, and inspected serial native/mutation check receipts. It did
    not write implementation, tests, record content or history.
skill: Direct user-requested independent review under docs/record-reviews.md and docs/record-review-profile.md
completion: completed
verdict: pass_with_limitations
scientific_review: false
summary: 'The exact local result at f00edb44971f5c5de9cdc0741625ba694f45c3bb passes
  this bounded review: cause traces support already-joined authored prose, the guard
  detects the six observed numeral joins, and four records gain 122 spaces plus four
  EDITs. The review-discovered metadata/URL boundary fault was reproduced and corrected
  before this final observation. All 596 records pass the guard; three excluded raw
  placements remain unchanged. No terminal issue disposition or publication is implied.'
source:
  git_revision: f00edb44971f5c5de9cdc0741625ba694f45c3bb
  state: git_commit
  inputs:
  - path: AGENTS.md
    sha256: 121383a325204eccff91e11e7f7ee309f8fdfb78c106050c498ff88a0fb911f2
    role: context
  - path: README.md
    sha256: f7839a8c1699be959ae7fe35df780be28d86d8e37e1010a7bd49886570beaa64
    role: target
  - path: data/scale_transfers/hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context.yaml
    sha256: 8c5e9495d2a94ee2fdc8fe75ee4941fb881676ab1a5dae9f35f21504b4e05cea
    role: target
  - path: data/scale_transfers/hazelnut-fosa-elcicek2020-establishment-rooting-scale-context.yaml
    sha256: 2de1ac69741b0317175e082e39a9641e63929bfb591f0f4fc06263710fc91266
    role: target
  - path: data/scale_transfers/hazelnut-tombul-elcicek2020-establishment-rooting-scale-context.yaml
    sha256: 047f3e6dde525114df6c3fb996b87ee64da6ae0a58928792063995985793bbaa
    role: target
  - path: data/scale_transfers/porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context.yaml
    sha256: 5292486b9914c70cc5a32c1f8dee29bca3881345ac88a870816deb81691a0db5
    role: target
  - path: docs/prose-spacing-cause.md
    sha256: acb84e1088e0f70ed3a4fdc90cad81a743a16ad669b5e3ff01d1f56747ee04ae
    role: target
  - path: docs/record-review-profile.md
    sha256: 8c2d2584aca031281216a2e20ead677dca21c24896681b6cfe33553ae493ca49
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: history/records/hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context/2026-12-30T195256Z-codex-scaleup-researcher-9640a6.yaml
    sha256: a15ec9694a86b8a3f1aead9c17bd967a019014c64987941d78be428c4943cbc6
    role: context
  - path: history/records/hazelnut-fosa-elcicek2020-establishment-rooting-scale-context/2026-12-30T195302Z-codex-scaleup-researcher-6ff234.yaml
    sha256: 73aa9e7af90ce92911515ba390fc4270b5f1770223578ba904e65dbff257c2fc
    role: context
  - path: history/records/hazelnut-tombul-elcicek2020-establishment-rooting-scale-context/2026-12-30T195307Z-codex-scaleup-researcher-7aecf7.yaml
    sha256: 1f2b1d5643b05f650e9cd4e38132f4ef92e4d202573ccebf8aa84590f13a9e9b
    role: context
  - path: history/records/porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context/2026-12-30T195311Z-codex-scaleup-researcher-feb159.yaml
    sha256: 5b38ed00441ccb99fa4fe8a2c5393ef980f3554c74b1cf8a0aced68a9c6644f4
    role: context
  - path: justfile
    sha256: 32dbaefb92028101a0f0cf33abc3be0d7fe6ea125ea055f056519045210c25d8
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 8e48289d61ed8cc42fe6e19eb3e083aa21359928898e3d09c0f7e33751aa7465
    role: context
  - path: scripts/check_vendored_sync.py
    sha256: 673ecd7ea0b34a29ebef8d1068d8d8973a460680e956237c8e09d97a8a22deb3
    role: context
  - path: src/scaleupmech/prose.py
    sha256: 3d85bb4cfeb42337f16508b061fc91f2ae021d1a8f94437eb594440b564d7829
    role: target
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
  - path: tests/test_native.py
    sha256: 05659f47bb7c5725daa61d38dd899773f612eb4040f64ba3ea25e1a690ee4152
    role: target
  snapshot_id: local-spacing-cause-f00edb44971f5c5de9cdc0741625ba694f45c3bb
scope:
  description: Complete review of four native record deltas, their histories, the
    prose guard, regression tests, README and cause report. Full-corpus scanning concerns
    this prose guard only.
  selection: Eight maintained targets changed after accepted base 171f2b90e1370b45854dec85c91fdc1fc42fc602;
    corresponding four history sidecars and review/schema/governance instructions
    are context inputs.
  coverage: full
  population_size: 8
  reviewed_target_ids:
  - file:README.md
  - ScaleupMech:hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:hazelnut-fosa-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:hazelnut-tombul-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context
  - file:docs/prose-spacing-cause.md
  - file:src/scaleupmech/prose.py
  - file:tests/test_native.py
  exclusions:
  - target: All other native record content
    reason: Byte/value preservation and prose scanning are checked; full scientific
      re-review and new record admission are outside this task.
  - target: Three remaining raw numeral matches
    reason: Cyberlindnera evidence metadata, Lachancea evidence metadata and a Vaccinium
      condition name remain untouched and excluded from the new rule; the report lists
      them without certifying their wording.
  - target: All historical spacing defects
    reason: Cause conclusions concern one retained lineage per round and the additional
      hazelnut ledger; no global attribution of every historical defect is made.
targets:
- target_id: file:README.md
  path: README.md
  label: README.md
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: README.md
    role: Maintained record, code, tests or documentation
- target_id: ScaleupMech:hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context
  path: data/scale_transfers/hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context.yaml
  label: 'Çakıldak hazelnut: establishment, multiplication, rooting and thermotherapy
    context'
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context.yaml
    role: Maintained record, code, tests or documentation
- target_id: ScaleupMech:hazelnut-fosa-elcicek2020-establishment-rooting-scale-context
  path: data/scale_transfers/hazelnut-fosa-elcicek2020-establishment-rooting-scale-context.yaml
  label: 'Foşa hazelnut: establishment, multiplication, rooting and thermotherapy
    context'
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/hazelnut-fosa-elcicek2020-establishment-rooting-scale-context.yaml
    role: Maintained record, code, tests or documentation
- target_id: ScaleupMech:hazelnut-tombul-elcicek2020-establishment-rooting-scale-context
  path: data/scale_transfers/hazelnut-tombul-elcicek2020-establishment-rooting-scale-context.yaml
  label: 'Tombul hazelnut: establishment, multiplication, rooting and thermotherapy
    context'
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/hazelnut-tombul-elcicek2020-establishment-rooting-scale-context.yaml
    role: Maintained record, code, tests or documentation
- target_id: ScaleupMech:porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context
  path: data/scale_transfers/porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context.yaml
  label: Porphyridium purpureum UTEX LB 2757 cultivation contexts in Schoepp2013
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context.yaml
    role: Maintained record, code, tests or documentation
- target_id: file:docs/prose-spacing-cause.md
  path: docs/prose-spacing-cause.md
  label: docs/prose-spacing-cause.md
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: docs/prose-spacing-cause.md
    role: Maintained record, code, tests or documentation
- target_id: file:src/scaleupmech/prose.py
  path: src/scaleupmech/prose.py
  label: src/scaleupmech/prose.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: src/scaleupmech/prose.py
    role: Maintained record, code, tests or documentation
- target_id: file:tests/test_native.py
  path: tests/test_native.py
  label: tests/test_native.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: tests/test_native.py
    role: Maintained record, code, tests or documentation
checks:
- check_id: independent-audit
  name: Independent immutable-revision acceptance audit
  status: passed
  required: true
  summary: Four exact spacing/history deltas, three causal lineages, original-check
    preservation, JSON/URL boundary probes and all 596 prose guards pass.
  target_ids:
  - file:README.md
  - ScaleupMech:hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:hazelnut-fosa-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:hazelnut-tombul-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context
  - file:docs/prose-spacing-cause.md
  - file:src/scaleupmech/prose.py
  - file:tests/test_native.py
  command: .venv/bin/python .temp/oa-20261213/spacing-cause-local-20261230/independent-review/audit_result.py
    f00edb44971f5c5de9cdc0741625ba694f45c3bb
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - audit
- check_id: focused-tests
  name: Focused regression tests
  status: passed
  required: true
  summary: 31 focused tests pass after the locally observed boundary failure was corrected.
  target_ids:
  - file:README.md
  - ScaleupMech:hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:hazelnut-fosa-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:hazelnut-tombul-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context
  - file:docs/prose-spacing-cause.md
  - file:src/scaleupmech/prose.py
  - file:tests/test_native.py
  command: .venv/bin/python -m pytest -q tests/test_native.py -k "prose or number_join"
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - focused
  - initial-boundary
  scope_note: Root executed serially; reviewer inspected both before-fix and final
    receipts.
- check_id: mutation-controls
  name: Fresh-process negative controls
  status: passed
  required: true
  summary: Five isolated mutants each produce expected test failures; final maintained
    source unchanged.
  target_ids:
  - file:README.md
  - ScaleupMech:hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:hazelnut-fosa-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:hazelnut-tombul-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context
  - file:docs/prose-spacing-cause.md
  - file:src/scaleupmech/prose.py
  - file:tests/test_native.py
  command: .venv/bin/python .temp/oa-20261213/spacing-cause-local-20261230/mutation_checks.py
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - mutations
  scope_note: Root executed the private control driver; individual mutant pytest exits
    are expected nonzero results, not final suite failures.
- check_id: native-full
  name: Required native lint, validation and tests
  status: passed
  required: true
  summary: 'All checks passed!

    Validated 596 scale-transfer records

    ........................................................................ [ 20%]

    ........................................................................ [ 40%]

    ........................................................................ [ 60%]

    ................................................................. [ 78%]

    ........................................................................ [ 98%]

    .sss                                                                     [100%]

    354 passed, 3 skipped, 7 subtests passed in 115.84s (0:01:55)'
  target_ids:
  - file:README.md
  - ScaleupMech:hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:hazelnut-fosa-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:hazelnut-tombul-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context
  - file:docs/prose-spacing-cause.md
  - file:src/scaleupmech/prose.py
  - file:tests/test_native.py
  command: UV_OFFLINE=1 just check
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - native
  scope_note: Root ran serially against the frozen final inputs; reviewer checked
    the receipt and exact commit bytes.
- check_id: vendored-offline
  name: Required immutable vendored artifact check without downloads
  status: passed
  required: true
  summary: 22 artifacts match the exact pinned upstream Git revision using the unchanged
    governed checker API.
  target_ids:
  - file:README.md
  - ScaleupMech:hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:hazelnut-fosa-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:hazelnut-tombul-elcicek2020-establishment-rooting-scale-context
  - ScaleupMech:porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context
  - file:docs/prose-spacing-cause.md
  - file:src/scaleupmech/prose.py
  - file:tests/test_native.py
  command: .venv/bin/python .temp/oa-20261213/spacing-cause-local-20261230/check_vendored_offline.py
  exit_code: 0
  expected_exit_code: 0
  evidence_ids:
  - vendored
  - offline-driver
  scope_note: The user prohibits downloads. The standard launcher fetches upstream;
    the same supported check_repository function instead received exact pinned cached
    bytes. No governed payload or gate was changed.
evidence:
- evidence_id: audit
  kind: validation
  reference: .temp/oa-20261213/spacing-cause-local-20261230/independent-review/audit.json
  locator: Independent immutable-revision comparison, lineage checks, parser probes
    and full corpus prose scan
  accessed_at: '2026-12-30T20:06:22Z'
  support: supports
  summary: The four records have exactly 122 added spaces plus four EDITs; all other
    native content and previous commits are unchanged. All 596 records pass the extended
    prose guard. Three excluded raw matches remain. New changed files contain no home-directory
    paths.
  snapshot_sha256: 114e284f4927fed0c1323cd8c2579a8b9f3378ee37734c717a4da7c7774c9b70
- evidence_id: cause-doc
  kind: record_content
  reference: docs/prose-spacing-cause.md
  locator: Three retained causal lineages, additional hazelnut ledger, small reproduction
    and limits
  accessed_at: '2026-12-30T20:06:22Z'
  support: supports
  summary: The bounded cause report correctly identifies already-joined authored literals.
    Serialization and field concatenation preserve rather than delete spaces. It does
    not generalize these traced examples to every historical defect.
  snapshot_sha256: acb84e1088e0f70ed3a4fdc90cad81a743a16ad669b5e3ff01d1f56747ee04ae
- evidence_id: lineage-1
  kind: record_content
  reference: .temp/oa-20261213/ramlall2025-fungal-author-v1/author.py
  locator: Literal definition at line 109; first native occurrence ae8ea050b41b1a2f450f5bafe68622a335a0fe85
    in data/scale_transfers/celosia-argentea-ramlall2025-bioreactor-scale-context.yaml
  accessed_at: '2026-12-30T20:06:22Z'
  support: supports
  summary: AST inspection found the already-joined literal; its private output and
    first tracked native occurrence preserve the joined value. The historical producer
    was not executed.
  snapshot_sha256: c0c225f599198ec3a173406bb36b96566e276da3966939d99e85e98bd43cd4aa
- evidence_id: lineage-2
  kind: record_content
  reference: .temp/oa-20261213/saad2021-atomic-red-complete-root-v1/read_supplement.py
  locator: Literal definition at line 102; first native occurrence 96de4ebfdb2d69ff9377aff4a93d6a1b7569b11d
    in data/scale_transfers/daucus-carota-atomic-red-anthocyanin-scale-transfer.yaml
  accessed_at: '2026-12-30T20:06:22Z'
  support: supports
  summary: AST inspection found the already-joined literal; its private output and
    first tracked native occurrence preserve the joined value. The historical producer
    was not executed.
  snapshot_sha256: 46157a9d0eb9e5bd3ccf9824b62db9efa91e7507d2f6987e3464e72827e827a3
- evidence_id: lineage-3
  kind: record_content
  reference: .temp/oa-20261213/schoepp2013-complete-root-v1/author_complete.py
  locator: Literal definition at line 184; first native occurrence b0de4f7af74d2e070a06d2744bd92b1df706758f
    in data/scale_transfers/porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context.yaml
  accessed_at: '2026-12-30T20:06:22Z'
  support: supports
  summary: AST inspection found the already-joined literal; its private output and
    first tracked native occurrence preserve the joined value. The historical producer
    was not executed.
  snapshot_sha256: d58834a8a87f51792e72cdb6730a2c96d079157303e2f6ea9e5ae329348a13b5
- evidence_id: source-hazelnut
  kind: primary_source
  reference: https://libratez.cu.edu.tr/tezler/12972.pdf
  locator: Existing cached primary, PDF pages 67,88
  accessed_at: '2026-12-30T19:58:56.460150Z'
  support: supports
  summary: The hazelnut numerals are printed page references introduced by curator
    prose.
  snapshot_sha256: 104283001abd8dc6ba9048bd606acfaf22504b059111388643e0bc837cfb02d6
- evidence_id: source-porphyridium
  kind: primary_source
  reference: https://escholarship.org/uc/item/1pj2t5kk
  locator: Existing cached primary, PDF pages 27
  accessed_at: '2026-12-30T19:58:56.478080Z'
  support: supports
  summary: The primary stock-pond passage separates the approximate qualifier from
    20 days. Only the curator word boundary is corrected.
  snapshot_sha256: 499ed4efad04e1bad9df32ce43902eccdca383abc34acf0376837ef6efb2d222
- evidence_id: initial-boundary
  kind: validation
  reference: .temp/oa-20261213/spacing-cause-local-20261230/reviewer-boundary-regression-before-fix.json
  locator: Two review-proposed URL/object and URL/array boundary fixtures before the
    final prefilter correction
  accessed_at: '2026-12-30T20:06:22Z'
  support: supports
  summary: Two tests failed because the preliminary URL mask hid joined prose immediately
    after complete embedded metadata; four other metadata-boundary cases passed. This
    is the initial local review observation, not an issue mutation.
  snapshot_sha256: dc20c801aab27e80f31000d5425fa9053dfd6e962d263548f6b452fcc5776548
- evidence_id: focused
  kind: validation
  reference: .temp/oa-20261213/spacing-cause-local-20261230/focused-tests-final.json
  locator: Final focused prose tests
  accessed_at: '2026-12-30T20:06:22Z'
  support: supports
  summary: All 31 focused tests pass, including the two review-proposed boundary regressions
    and exact record preservation.
  snapshot_sha256: d57c9fe3a00a50b37323aa34aeb9b3b4d1252233972e105b9767e6e4c829033e
- evidence_id: mutations
  kind: validation
  reference: .temp/oa-20261213/spacing-cause-local-20261230/mutations-final/completion.json
  locator: Five fresh Python-process in-memory mutants; maintained source unchanged
  accessed_at: '2026-12-30T20:06:22Z'
  support: supports
  summary: 'All five mutants cause the intended tests to fail: remove the numeral
    rule, remove the name exclusion, remove JSON masking, mask the whole passage,
    or restore the premature URL-mask prefilter. The final source is preserved.'
  snapshot_sha256: ba271d3c8d5fd80d29155a4f39722f4c7f5c32627ffc6d29dcbc4b4661303aae
- evidence_id: native
  kind: validation
  reference: .temp/oa-20261213/spacing-cause-local-20261230/final-checks/just-check.json
  locator: Root-executed just check with UV_OFFLINE=1; independently inspected receipt
  accessed_at: '2026-12-30T20:06:22Z'
  support: supports
  summary: 'All checks passed!

    Validated 596 scale-transfer records

    ........................................................................ [ 20%]

    ........................................................................ [ 40%]

    ........................................................................ [ 60%]

    ................................................................. [ 78%]

    ........................................................................ [ 98%]

    .sss                                                                     [100%]

    354 passed, 3 skipped, 7 subtests passed in 115.84s (0:01:55)'
  snapshot_sha256: 49e3b5a91f7d5293160c723a31c16b1a0d7c09b66c38688cf028529d903f6531
- evidence_id: vendored
  kind: validation
  reference: .temp/oa-20261213/spacing-cause-local-20261230/final-checks/vendored-offline-result.json
  locator: Unchanged check_repository API with supported fetch callback from existing
    immutable Git objects
  accessed_at: '2026-12-30T20:06:22Z'
  support: supports
  summary: All 22 governed artifacts match the exact pinned claw revision 88e719d5480d0008d6ce082510dcd066775f232b.
    The supported callback supplies bytes from existing Git objects; no download or
    governed-checker patch is used.
  snapshot_sha256: 59c6a888947dd7887eb5fce9af8038260ea0015655dd988587a2eaba0dcedc2b
- evidence_id: offline-driver
  kind: record_content
  reference: .temp/oa-20261213/spacing-cause-local-20261230/check_vendored_offline.py
  locator: Read-only adapter reviewed alongside scripts/check_vendored_sync.py:565–630
  accessed_at: '2026-12-30T20:06:22Z'
  support: supports
  summary: The adapter restricts requested URLs to the exact immutable pin, prevents
    Git lazy fetching and replacement objects, and invokes the unchanged checker including
    identity, manifest hash, byte and mode checks.
  snapshot_sha256: 9334ac5a9df86cebcf57e4f36e491b12593be776fb840aa9c0822e7022cc4ffa
assessments:
- assessment_id: record-1
  area: representation
  topic: Authorized prose-space correction with append-only native history
  outcome: supported
  summary: 39 word-to-numeral spaces inserted, with one native EDIT. Existing quantities,
    units, labels, citations, licences, all other fields and prior history remain
    exact.
  target_ids:
  - ScaleupMech:hazelnut-cakildak-elcicek2020-establishment-rooting-scale-context
  evidence_ids:
  - audit
  - source-hazelnut
- assessment_id: record-2
  area: representation
  topic: Authorized prose-space correction with append-only native history
  outcome: supported
  summary: 39 word-to-numeral spaces inserted, with one native EDIT. Existing quantities,
    units, labels, citations, licences, all other fields and prior history remain
    exact.
  target_ids:
  - ScaleupMech:hazelnut-fosa-elcicek2020-establishment-rooting-scale-context
  evidence_ids:
  - audit
  - source-hazelnut
- assessment_id: record-3
  area: representation
  topic: Authorized prose-space correction with append-only native history
  outcome: supported
  summary: 39 word-to-numeral spaces inserted, with one native EDIT. Existing quantities,
    units, labels, citations, licences, all other fields and prior history remain
    exact.
  target_ids:
  - ScaleupMech:hazelnut-tombul-elcicek2020-establishment-rooting-scale-context
  evidence_ids:
  - audit
  - source-hazelnut
- assessment_id: record-4
  area: representation
  topic: Authorized prose-space correction with append-only native history
  outcome: supported
  summary: 5 word-to-numeral spaces inserted, with one native EDIT. Existing quantities,
    units, labels, citations, licences, all other fields and prior history remain
    exact.
  target_ids:
  - ScaleupMech:porphyridium-purpureum-utexlb2757-schoepp2013-biomass-productivity-scale-context
  evidence_ids:
  - audit
  - source-porphyridium
- assessment_id: guard
  area: schema
  topic: Bounded numeral-join guard and preserved existing rules
  outcome: supported
  summary: The six observed case-insensitive word/number patterns are rejected in
    curator prose. Names and complete embedded JSON are excluded only from this added
    rule; earlier punctuation and fused-word checks remain exact. JSON masking preserves
    offsets and surrounding prose, then URL masking preserves external labels. Validation
    never rewrites the record.
  target_ids:
  - file:src/scaleupmech/prose.py
  evidence_ids:
  - audit
  - focused
- assessment_id: review-boundary-correction
  area: consistency
  topic: 'Local review observation: metadata/URL prefilter failure corrected'
  outcome: supported
  summary: The reviewer identified that an early URL mask could hide printed49 or
    approximately20days immediately after an object/array containing a URL. Two regression
    cases reproduced the failure. The final guard searches the raw text before masking
    JSON and URLs; both cases now fail validation as required, and restoring the prior
    prefilter fails the regression tests.
  target_ids:
  - file:src/scaleupmech/prose.py
  - file:tests/test_native.py
  evidence_ids:
  - initial-boundary
  - focused
  - mutations
  - audit
- assessment_id: tests
  area: schema
  topic: Meaningful regression and transaction-boundary coverage
  outcome: supported
  summary: Tests exercise nested diagnostics, all observed numeral words, source/URL/name/metadata
    exclusions, surrounding prose, rejection before history staging for preview/apply,
    immutable input values and repair of existing invalid prose. Five fresh-process
    mutants establish that the corresponding controls are active.
  target_ids:
  - file:tests/test_native.py
  evidence_ids:
  - focused
  - mutations
  - audit
- assessment_id: readme
  area: scope
  topic: Author-facing guard scope and manual-review limits
  outcome: supported
  summary: README accurately explains the six-word vocabulary, path/passage diagnostics,
    name/metadata exclusions, preserved source labels and the need for full manual
    prose review. It does not claim universal detection or scientific acceptance.
  target_ids:
  - file:README.md
  evidence_ids:
  - audit
  - cause-doc
- assessment_id: cause
  area: provenance
  topic: First retained definitions and unchanged propagation
  outcome: supported
  summary: The Celosia, Daucus and Porphyridium examples begin in directly authored
    joined literals/notes. AST values, retained outputs and earliest tracked occurrences
    agree. Daucus concatenates fields using spaces; hazelnut sampling strings pass
    unchanged from the retained ledger. The small round-trip reproduction preserves
    the input, shows the prior guard gap and the new rejection. The report correctly
    limits its conclusion to these inspected lineages.
  target_ids:
  - file:docs/prose-spacing-cause.md
  evidence_ids:
  - lineage-1
  - lineage-2
  - lineage-3
  - audit
  - cause-doc
findings: []
actions: []
limitations:
- This is a technical and editorial source-context review, not a new full scientific
  review of cultivation evidence or promotion of record status.
- The finite vocabulary can miss other joins. Names and complete embedded metadata
  require separate manual review. Three raw matches remain excluded and unchanged.
- The initial metadata/URL boundary finding is retained as a local review observation
  and passing re-review assessment. No GitHub issue was opened, commented on, closed
  or otherwise mutated.
- Vendored verification used existing immutable Git bytes with the unchanged supported
  checker API, because downloads are prohibited. No live upstream fetch is claimed.
- The native suite retains its reported skipped tests. Local passing checks do not
  constitute hosted checks or permission to publish, merge, change the draft PR, or
  admit records.
notes:
- The accepted four prior commits remain intact. All new committed review content
  uses repository-relative paths or source URLs and hashes; no home-directory paths
  or email addresses are included.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/98
- https://github.com/CultureBotAI/ScaleupMech/issues/184
tags:
- independent
- local-only
- editorial
- prose-guard
- cause-trace
```
