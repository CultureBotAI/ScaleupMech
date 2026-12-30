# Original independent technical review of native exponent quantity parsing

- Review: 20261215T192456Z-native-exponent-original-fungal
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-15T19:23:43.625352Z
- Finished UTC: 2026-12-15T19:24:56.238995Z
- Reviewer: codex-scaleup-fungal-independent-reviewer (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: false

## Summary

One confirmed major native-reader defect blocks valid exponent-valued quantities. Independent full-record reproduction and the actual maintained native dry run agree. Legacy YAML compatibility remains an acceptance requirement; no unadopted prototype findings are asserted.

## Scope And Provenance

Current native reader, its exact numeric schema paths and CLI serialization/staging interface; one confirmed exponent-reading defect.

Selection: Maintained src/scaleupmech/validate.py at heldHEAD9e5b574d, exact baseline71b133b9; related schema/CLI/tests and bounded actual failure evidence.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 9e5b574da74f6c54eba519e24626c01ec9d88fe2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| scaleupmech-native-quantity-reader | src/scaleupmech/validate.py | maintained | Native quantity exponent reader |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Complete synthetic numeric JSON roundtrip | failed | True | scaleupmech-native-quantity-reader | Valid numeric quantities become strings on native reload and fail schema validation. This is the expected reproduction of the uncorrected defect, not an unrelated test-construction failure. |
| Actual maintained native admission dry run | failed | True | scaleupmech-native-quantity-reader | The root-executed, correctly quoted just new-history command on exact Lambert input6d26c94f exits1 at measurements[173].quantity.value. No native/history writes. |
| Current code/schema ownership and path inventory | passed | True | scaleupmech-native-quantity-reader | Complete current validator/CLI and relevant schemas read. Generated native schema has exactly six float path families; HistoryRecord has only integer history_version. Maintained inspect captured these current bytes before the formal judgment. |
| Legacy scalar and loader boundary baseline | passed | True | scaleupmech-native-quantity-reader | Current18parser probes retain valid plain/flow1e5,NaN,Infinity labels, quoted/!!str quantity strings, explicit floats, ordinary aliases, timestamps and strict key behavior. These are future repair requirements, not defects in an uninspected proposal. |
| Preserved first operational attempt | failed | False | scaleupmech-native-quantity-reader | uv-cache sandbox denial occurred before reader execution. Retained as operational history only. |
| Preserved second operational attempt | failed | False | scaleupmech-native-quantity-reader | Unquoted just expansion caused argparse rejection before reader execution. Retained separately from the true exponent reproduction. |

## Scientific And Domain Assessments

### Numeric schema versus current native scalar parsing

representation: concern. Targets: scaleupmech-native-quantity-reader.

The current reader changes valid exponent numbers into strings and blocks native admission; F1 is confirmed.

### Bounded repair and compatibility contract

scope: supported. Targets: scaleupmech-native-quantity-reader.

Exact numeric paths and legacy scalar/tag/alias/finite boundaries are independently frozen; compatibility risks of unadopted approaches are requirements, not new confirmed findings.

No alternative loader implementation has been inspected or approved. The authentic old-reader failure is distinct from prior uv-cache and argparse failures.

## Findings

### F1: Native reader rejects valid exponent-valued quantities

major / open / confirmed; issue key: native-quantity-exponent-reader.

The current StrictLoader retains unquoted JSON scientific-notation tokens9e-05 and-1e-05 as strings. ReportedQuantity numeric slots require numbers, so valid numeric records become schema-invalid on load or native JSON reload. The actual maintained Lambert dry run confirms blocked admission at measurements[173].quantity.value. This is a systemic native-reader representation defect, not a defect in the scientific values. No proposed patch is assessed here.

## Recommended Actions And Acceptance Checks

### A1

Repair only native quantity-path parsing so implicit unquoted exponent numbers retain numeric type without changing valid legacy YAML string semantics. Root owns maintained changes; independently re-review the exact candidate and resolved native behavior.

- Apply the frozen pre-candidate criteria at acceptance-criteria.json d8cec94a, including all six numeric path families and complete numeric JSON roundtrip.
- Preserve quoted/!!str text, explicit !!float behavior, text identity1e5/NaN/Infinity, legal aliases and mixed-context limits; do not use global coercion or JSON-first dispatch.
- Preserve duplicate/non-string key guards, finite-number validation, positive volumes, range semantics, timestamp strings and global SafeLoader isolation.
- Fresh old/fixed/reverted and genuine same-fixture predicate-removal evidence must show sensitivity to the exact repair, without copied corpus/fixture trees.
- Root performs an actual maintained dry run on the exact accepted Lambert input, then separately authorized native apply and full scientific-payload/history equality checks; no draft waiver substitutes for native validation.
- Retain this genuine F1 review identity when resolving; do not rewrite this report, source literals or earlier operational failures.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | src/scaleupmech/validate.py; StrictLoader resolver table, load, validator, _nonempty and validate_quantity | supports | Current maintained reader preserves timestamp strings and strict mappings but does not recognize dotless scientific notation at quantity numeric paths. |
| E2 | src/scaleupmech/cli.py; new_history input load, record validation, json.dumps staging, validate_staged callback and transaction commit | supports | Actual native authoring reloads deterministic JSON and validates it before writes. The same native reader is used for input, existing native records and staged output. |
| E3 | src/scaleupmech/schema/scaleupmech.yaml; ReportedQuantity value/lower_bound/upper_bound; VolumeObservation.quantity and ScaleMeasurement.quantity | supports | All six reachable quantity numeric path families require numbers. reported_value and organism/strain text remain string fields. |
| E4 | .temp/oa-20261213/exponent-reader-fungal-review-v1/original-reproduction.json; Both complete synthetic record outcomes and ordinary numeric control | supports | The in-memory numeric records validate, then json.dumps/load yields strings for9e-05 and-1e-05 and fails number validation. Ordinary numeric control passes. Actual reproduction process exited1/417b87. |
| E5 | .temp/oa-20261213/exponent-reader-fungal-review-v1/prepatch-observations.json; All18 current-reader parser probes | supports | Independent observations cover current numeric defect, string/tag/alias behavior, duplicate/non-string guards, merge rejection and SafeLoader isolation; preparation before candidate inspection. |
| E6 | .temp/oa-20261213/lambert2025-old-reader-native-dryrun-v1/quoted-receipt.json; Actual quoted just new-history command, input/reader hashes, exit1 and no-write inventory | supports | Root actual native dry run reached measurements[173].quantity.value and rejected9e-05 as string. All270 existing native/history files remained unchanged; no apply or new record/history. |
| E7 | .temp/oa-20261213/lambert2025-old-reader-native-dryrun-v1/quoted.stderr.txt; Schema error at measurements[173].quantity.value | supports | Authentic maintained native reader error:9e-05 is not of type number. |
| E8 | .temp/oa-20261213/exponent-reader-fungal-review-v1/acceptance-criteria.json; All ten frozen pre-candidate criteria | context_only | Independent acceptance requirements preserve six numeric paths, explicit scalar intent, aliases, key/finite guards, SafeLoader isolation, exact roundtrip and real native writer checks. This is not a candidate verdict. |
| E9 | .temp/oa-20261213/lambert2025-old-reader-native-dryrun-v1/receipt.json; First command/exit2 plus separately inspected stderr.txt | context_only | Initial native attempt failed opening the existing uv cache before the reader; not exponent reproduction. |
| E10 | .temp/oa-20261213/lambert2025-old-reader-native-dryrun-v1/retry-receipt.json; Second command/exit2 plus separately inspected retry.stderr.txt | context_only | Cache-enabled retry reached argparse but failed on just argument expansion; the reader was not reached. The third attempt used the existing shlex.join adapter without changing intended native arguments. |

## Limits And Additional Notes

- Technical-only:scientific_review is false; no source reading, scientific-value correction or target review is claimed.
- Baseline criteria and parser observations preceded this formal maintained inspect. The current exact reader bytes were reassessed at inspection before this report judgment; earlier observations are not retimestamped.
- The root executed the actual dry run; this reviewer read its receipt/stderr and exact input hash. No real apply or new native/history state is claimed.
- Initial root exit2uv-cache denial and second exit2argparse rejection are operational history, not numeric-defect evidence.
- No proposed patch, new candidate test, broad suite or SafeLoader repair is approved by this original report.
- All inputs are direct hashes; no source/corpus/checkouts/fixture trees or packet copies were created.
- Root alone saves this validated private report canonically before maintained changes. Completed Xiao source artifacts and five shared renders remain untouched.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T192456Z-native-exponent-original-fungal
kind: repository
repository: CultureBotAI/ScaleupMech
title: Original independent technical review of native exponent quantity parsing
started_at: '2026-12-15T19:23:43.625352Z'
finished_at: '2026-12-15T19:24:56.238995Z'
reviewer:
  identity: codex-scaleup-fungal-independent-reviewer
  kind: agent
  independence: independent
  independence_basis: I did not author or edit the maintained reader/CLI or the proposed
    repair. I independently read current code/schema and reproduced the failure before
    opening any candidate body. Root native dry-run evidence is attributed as root
    execution; this is not a scientific review.
skill: docs/record-reviews.md (bounded technical repository review)
completion: completed
verdict: needs_curation
scientific_review: false
summary: One confirmed major native-reader defect blocks valid exponent-valued quantities.
  Independent full-record reproduction and the actual maintained native dry run agree.
  Legacy YAML compatibility remains an acceptance requirement; no unadopted prototype
  findings are asserted.
source:
  git_revision: 9e5b574da74f6c54eba519e24626c01ec9d88fe2
  state: working_tree
  inputs:
  - path: .temp/oa-20261213/exponent-reader-fungal-review-v1/acceptance-criteria.json
    sha256: d8cec94aa416c25a5e8b5b5a91eed107bccd7fbcfa5f3c9d6590023843388f71
    role: context
  - path: .temp/oa-20261213/exponent-reader-fungal-review-v1/direct-manifest.json
    sha256: ee073a7fe759bb606d6c6439250b72b6de5063cb2d274eea41f68fe726373635
    role: context
  - path: .temp/oa-20261213/exponent-reader-fungal-review-v1/original-reproduction-observation.json
    sha256: ac79e57593d587b11f427ce35d1392a902b39446b90e4f208828bb5a66d9e5ff
    role: context
  - path: .temp/oa-20261213/exponent-reader-fungal-review-v1/original-reproduction.json
    sha256: 7a2499f0785697623ae015e57665ca4feb56cd42324bc3a3a0ef34517668a9b9
    role: context
  - path: .temp/oa-20261213/exponent-reader-fungal-review-v1/prepatch-observations.json
    sha256: 2e01b2b3e402be60093294559d4c61e25f577b26058cb9c24dd12253cd8edd1b
    role: context
  - path: .temp/oa-20261213/exponent-reader-fungal-review-v1/reproduce-original.py
    sha256: 60a07dac48b1ed16c3701b42d8a60515021fe034bdca6858e147d40b27afc7db
    role: context
  - path: .temp/oa-20261213/lambert2025-old-reader-native-dryrun-v1/quoted-receipt.json
    sha256: b2914bf15d897726fb7dfa947e1324c7fe9625ce5641ce76416149d259ee3318
    role: context
  - path: .temp/oa-20261213/lambert2025-old-reader-native-dryrun-v1/quoted.stderr.txt
    sha256: e18f167a59214b4b2fcbde7691a16f2ba6f68aa3ae66a8159d884ea2c9f3e553
    role: context
  - path: .temp/oa-20261213/lambert2025-old-reader-native-dryrun-v1/receipt.json
    sha256: 433cc67fdf6a3e1a41f44c6c958a4d7cd8a2465242ae4de0a32d492b4ed05464
    role: context
  - path: .temp/oa-20261213/lambert2025-old-reader-native-dryrun-v1/retry-receipt.json
    sha256: f2678676368c8448f35a613691af0ddf90c9ec84864a89ef9cafb47a2cf78fc0
    role: context
  - path: .temp/oa-20261213/lambert2025-old-reader-native-dryrun-v1/retry.stderr.txt
    sha256: 3fc919f823ad7cb697c6206b6aa63bd2ef96523b0071dde7e2ea71a13c739aac
    role: context
  - path: .temp/oa-20261213/lambert2025-old-reader-native-dryrun-v1/stderr.txt
    sha256: e006ee663dba0e5442f88dfa308458b5892b9945d4d3e59be58d639ead6c3ac4
    role: context
  - path: .temp/oa-20261213/lemna-japonica-6580-lambert2025-pig-manure-scale-context-corrected.json
    sha256: 6d26c94f5eaf888a3fa6fa95916938b30b68bf02a80133bf5ed1e4e5a063d2af
    role: context
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/scaleupmech/cli.py
    sha256: 1dc9a8410e37c9f90cdda69ddb99320562a92d6a08c0f53cee898e493f8bed37
    role: context
  - path: src/scaleupmech/schema/history.yaml
    sha256: b01b06f1b9a37db205c26c31ec0fd910690848507c7e1bfb73b424ac0829c52d
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
  - path: src/scaleupmech/validate.py
    sha256: 71b133b9f817b0bccfcd0130176e84beee2e3d87f49329e9116cee2429c2f009
    role: target
  - path: tests/test_native.py
    sha256: 132413c9314fc9c61a828e3b162cd90363914d3fcc51219a2782f990a5d1aece
    role: context
scope:
  description: Current native reader, its exact numeric schema paths and CLI serialization/staging
    interface; one confirmed exponent-reading defect.
  selection: Maintained src/scaleupmech/validate.py at heldHEAD9e5b574d, exact baseline71b133b9;
    related schema/CLI/tests and bounded actual failure evidence.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - scaleupmech-native-quantity-reader
  exclusions:
  - target: Scientific source/value validity and complete Lambert scientific record
      review
    reason: The exact input hash and failed numeric path are technical evidence only;
      independent scientific review belongs to the assigned source reviewer.
  - target: Private candidate patches, implementation, real apply and broader repository
      test suite
    reason: Candidate remains unopened until this original is canonically saved. No
      maintained edits, native/canonical writes or broad replay were authorized for
      this report.
targets:
- target_id: scaleupmech-native-quantity-reader
  path: src/scaleupmech/validate.py
  label: Native quantity exponent reader
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: src/scaleupmech/validate.py
    role: Maintained native YAML/JSON reader and validators
  - repository: CultureBotAI/ScaleupMech
    path: tests/test_native.py
    role: Maintained native regression coverage
checks:
- check_id: C1
  name: Complete synthetic numeric JSON roundtrip
  status: failed
  required: true
  summary: Valid numeric quantities become strings on native reload and fail schema
    validation. This is the expected reproduction of the uncorrected defect, not an
    unrelated test-construction failure.
  target_ids:
  - scaleupmech-native-quantity-reader
  command: .venv/bin/python -B .temp/oa-20261213/exponent-reader-fungal-review-v1/reproduce-original.py
  exit_code: 1
  expected_exit_code: 0
  evidence_ids:
  - E1
  - E3
  - E4
  scope_note: In-memory synthetic complete native-shaped records; no source science
    or actual history-link validation claimed.
- check_id: C2
  name: Actual maintained native admission dry run
  status: failed
  required: true
  summary: The root-executed, correctly quoted just new-history command on exact Lambert
    input6d26c94f exits1 at measurements[173].quantity.value. No native/history writes.
  target_ids:
  - scaleupmech-native-quantity-reader
  command: Root actual just new-history dry run exactly recorded in lambert2025-old-reader-native-dryrun-v1/quoted-receipt.json;
    no --apply
  exit_code: 1
  expected_exit_code: 0
  evidence_ids:
  - E2
  - E6
  - E7
  scope_note: I read and hashed the actual root receipt and stderr; I did not execute
    this native command or independently reassess Lambert science.
- check_id: C3
  name: Current code/schema ownership and path inventory
  status: passed
  required: true
  summary: Complete current validator/CLI and relevant schemas read. Generated native
    schema has exactly six float path families; HistoryRecord has only integer history_version.
    Maintained inspect captured these current bytes before the formal judgment.
  target_ids:
  - scaleupmech-native-quantity-reader
  evidence_ids:
  - E1
  - E2
  - E3
  - E8
- check_id: C4
  name: Legacy scalar and loader boundary baseline
  status: passed
  required: true
  summary: Current18parser probes retain valid plain/flow1e5,NaN,Infinity labels,
    quoted/!!str quantity strings, explicit floats, ordinary aliases, timestamps and
    strict key behavior. These are future repair requirements, not defects in an uninspected
    proposal.
  target_ids:
  - scaleupmech-native-quantity-reader
  exit_code: 0
  evidence_ids:
  - E5
  - E8
- check_id: C5
  name: Preserved first operational attempt
  status: failed
  required: false
  summary: uv-cache sandbox denial occurred before reader execution. Retained as operational
    history only.
  target_ids:
  - scaleupmech-native-quantity-reader
  exit_code: 2
  expected_exit_code: 0
  evidence_ids:
  - E9
- check_id: C6
  name: Preserved second operational attempt
  status: failed
  required: false
  summary: Unquoted just expansion caused argparse rejection before reader execution.
    Retained separately from the true exponent reproduction.
  target_ids:
  - scaleupmech-native-quantity-reader
  exit_code: 2
  expected_exit_code: 0
  evidence_ids:
  - E10
evidence:
- evidence_id: E1
  kind: record_content
  reference: src/scaleupmech/validate.py
  locator: StrictLoader resolver table, load, validator, _nonempty and validate_quantity
  accessed_at: '2026-12-15T19:24:56.238995Z'
  support: supports
  summary: Current maintained reader preserves timestamp strings and strict mappings
    but does not recognize dotless scientific notation at quantity numeric paths.
  snapshot_sha256: 71b133b9f817b0bccfcd0130176e84beee2e3d87f49329e9116cee2429c2f009
- evidence_id: E2
  kind: record_content
  reference: src/scaleupmech/cli.py
  locator: new_history input load, record validation, json.dumps staging, validate_staged
    callback and transaction commit
  accessed_at: '2026-12-15T19:24:56.238995Z'
  support: supports
  summary: Actual native authoring reloads deterministic JSON and validates it before
    writes. The same native reader is used for input, existing native records and
    staged output.
  snapshot_sha256: 1dc9a8410e37c9f90cdda69ddb99320562a92d6a08c0f53cee898e493f8bed37
- evidence_id: E3
  kind: record_content
  reference: src/scaleupmech/schema/scaleupmech.yaml
  locator: ReportedQuantity value/lower_bound/upper_bound; VolumeObservation.quantity
    and ScaleMeasurement.quantity
  accessed_at: '2026-12-15T19:24:56.238995Z'
  support: supports
  summary: All six reachable quantity numeric path families require numbers. reported_value
    and organism/strain text remain string fields.
  snapshot_sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
- evidence_id: E4
  kind: validation
  reference: .temp/oa-20261213/exponent-reader-fungal-review-v1/original-reproduction.json
  locator: Both complete synthetic record outcomes and ordinary numeric control
  accessed_at: '2026-12-15T19:24:56.238995Z'
  support: supports
  summary: The in-memory numeric records validate, then json.dumps/load yields strings
    for9e-05 and-1e-05 and fails number validation. Ordinary numeric control passes.
    Actual reproduction process exited1/417b87.
  snapshot_sha256: 7a2499f0785697623ae015e57665ca4feb56cd42324bc3a3a0ef34517668a9b9
- evidence_id: E5
  kind: validation
  reference: .temp/oa-20261213/exponent-reader-fungal-review-v1/prepatch-observations.json
  locator: All18 current-reader parser probes
  accessed_at: '2026-12-15T19:24:56.238995Z'
  support: supports
  summary: Independent observations cover current numeric defect, string/tag/alias
    behavior, duplicate/non-string guards, merge rejection and SafeLoader isolation;
    preparation before candidate inspection.
  snapshot_sha256: 2e01b2b3e402be60093294559d4c61e25f577b26058cb9c24dd12253cd8edd1b
- evidence_id: E6
  kind: validation
  reference: .temp/oa-20261213/lambert2025-old-reader-native-dryrun-v1/quoted-receipt.json
  locator: Actual quoted just new-history command, input/reader hashes, exit1 and
    no-write inventory
  accessed_at: '2026-12-15T19:24:56.238995Z'
  support: supports
  summary: Root actual native dry run reached measurements[173].quantity.value and
    rejected9e-05 as string. All270 existing native/history files remained unchanged;
    no apply or new record/history.
  snapshot_sha256: b2914bf15d897726fb7dfa947e1324c7fe9625ce5641ce76416149d259ee3318
- evidence_id: E7
  kind: validation
  reference: .temp/oa-20261213/lambert2025-old-reader-native-dryrun-v1/quoted.stderr.txt
  locator: Schema error at measurements[173].quantity.value
  accessed_at: '2026-12-15T19:24:56.238995Z'
  support: supports
  summary: Authentic maintained native reader error:9e-05 is not of type number.
  snapshot_sha256: e18f167a59214b4b2fcbde7691a16f2ba6f68aa3ae66a8159d884ea2c9f3e553
- evidence_id: E8
  kind: authority
  reference: .temp/oa-20261213/exponent-reader-fungal-review-v1/acceptance-criteria.json
  locator: All ten frozen pre-candidate criteria
  accessed_at: '2026-12-15T19:24:56.238995Z'
  support: context_only
  summary: Independent acceptance requirements preserve six numeric paths, explicit
    scalar intent, aliases, key/finite guards, SafeLoader isolation, exact roundtrip
    and real native writer checks. This is not a candidate verdict.
  snapshot_sha256: d8cec94aa416c25a5e8b5b5a91eed107bccd7fbcfa5f3c9d6590023843388f71
- evidence_id: E9
  kind: validation
  reference: .temp/oa-20261213/lambert2025-old-reader-native-dryrun-v1/receipt.json
  locator: First command/exit2 plus separately inspected stderr.txt
  accessed_at: '2026-12-15T19:24:56.238995Z'
  support: context_only
  summary: Initial native attempt failed opening the existing uv cache before the
    reader; not exponent reproduction.
  snapshot_sha256: 433cc67fdf6a3e1a41f44c6c958a4d7cd8a2465242ae4de0a32d492b4ed05464
- evidence_id: E10
  kind: validation
  reference: .temp/oa-20261213/lambert2025-old-reader-native-dryrun-v1/retry-receipt.json
  locator: Second command/exit2 plus separately inspected retry.stderr.txt
  accessed_at: '2026-12-15T19:24:56.238995Z'
  support: context_only
  summary: Cache-enabled retry reached argparse but failed on just argument expansion;
    the reader was not reached. The third attempt used the existing shlex.join adapter
    without changing intended native arguments.
  snapshot_sha256: f2678676368c8448f35a613691af0ddf90c9ec84864a89ef9cafb47a2cf78fc0
assessments:
- assessment_id: A1
  area: representation
  topic: Numeric schema versus current native scalar parsing
  outcome: concern
  summary: The current reader changes valid exponent numbers into strings and blocks
    native admission; F1 is confirmed.
  target_ids:
  - scaleupmech-native-quantity-reader
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  - E7
- assessment_id: A2
  area: scope
  topic: Bounded repair and compatibility contract
  outcome: supported
  summary: Exact numeric paths and legacy scalar/tag/alias/finite boundaries are independently
    frozen; compatibility risks of unadopted approaches are requirements, not new
    confirmed findings.
  target_ids:
  - scaleupmech-native-quantity-reader
  evidence_ids:
  - E5
  - E8
  details: No alternative loader implementation has been inspected or approved. The
    authentic old-reader failure is distinct from prior uv-cache and argparse failures.
findings:
- finding_id: F1
  issue_key: native-quantity-exponent-reader
  category: representation
  severity: major
  status: open
  certainty: confirmed
  title: Native reader rejects valid exponent-valued quantities
  description: The current StrictLoader retains unquoted JSON scientific-notation
    tokens9e-05 and-1e-05 as strings. ReportedQuantity numeric slots require numbers,
    so valid numeric records become schema-invalid on load or native JSON reload.
    The actual maintained Lambert dry run confirms blocked admission at measurements[173].quantity.value.
    This is a systemic native-reader representation defect, not a defect in the scientific
    values. No proposed patch is assessed here.
  target_ids:
  - scaleupmech-native-quantity-reader
  field_paths:
  - StrictLoader.yaml_implicit_resolvers
  - load
  - conditions/*/volumes/*/quantity/{value,lower_bound,upper_bound}
  - measurements/*/quantity/{value,lower_bound,upper_bound}
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: src/scaleupmech/validate.py
    role: Maintained native YAML/JSON reader and validators
  - repository: CultureBotAI/ScaleupMech
    path: tests/test_native.py
    role: Maintained native regression coverage
  rule_id: Native numeric schema and deterministic JSON writer roundtrip
  normalization_reason: Major because a valid, independently scientifically reviewed
    private record cannot enter the native writer. It does not change organism identity
    or falsify the source quantity.
actions:
- action_id: A1
  description: Repair only native quantity-path parsing so implicit unquoted exponent
    numbers retain numeric type without changing valid legacy YAML string semantics.
    Root owns maintained changes; independently re-review the exact candidate and
    resolved native behavior.
  finding_ids:
  - F1
  target_ids:
  - scaleupmech-native-quantity-reader
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: src/scaleupmech/validate.py
    role: Maintained native YAML/JSON reader and validators
  - repository: CultureBotAI/ScaleupMech
    path: tests/test_native.py
    role: Maintained native regression coverage
  acceptance_checks:
  - Apply the frozen pre-candidate criteria at acceptance-criteria.json d8cec94a,
    including all six numeric path families and complete numeric JSON roundtrip.
  - Preserve quoted/!!str text, explicit !!float behavior, text identity1e5/NaN/Infinity,
    legal aliases and mixed-context limits; do not use global coercion or JSON-first
    dispatch.
  - Preserve duplicate/non-string key guards, finite-number validation, positive volumes,
    range semantics, timestamp strings and global SafeLoader isolation.
  - Fresh old/fixed/reverted and genuine same-fixture predicate-removal evidence must
    show sensitivity to the exact repair, without copied corpus/fixture trees.
  - Root performs an actual maintained dry run on the exact accepted Lambert input,
    then separately authorized native apply and full scientific-payload/history equality
    checks; no draft waiver substitutes for native validation.
  - Retain this genuine F1 review identity when resolving; do not rewrite this report,
    source literals or earlier operational failures.
limitations:
- Technical-only:scientific_review is false; no source reading, scientific-value correction
  or target review is claimed.
- Baseline criteria and parser observations preceded this formal maintained inspect.
  The current exact reader bytes were reassessed at inspection before this report
  judgment; earlier observations are not retimestamped.
- The root executed the actual dry run; this reviewer read its receipt/stderr and
  exact input hash. No real apply or new native/history state is claimed.
- Initial root exit2uv-cache denial and second exit2argparse rejection are operational
  history, not numeric-defect evidence.
- No proposed patch, new candidate test, broad suite or SafeLoader repair is approved
  by this original report.
notes:
- All inputs are direct hashes; no source/corpus/checkouts/fixture trees or packet
  copies were created.
- Root alone saves this validated private report canonically before maintained changes.
  Completed Xiao source artifacts and five shared renders remain untouched.
tags:
- technical-only
- native-reader
- exponent
- original-finding
```
