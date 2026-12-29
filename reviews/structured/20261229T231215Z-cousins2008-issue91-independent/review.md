# Independent verification of the Cousins 2008 history correction

- Review: 20261229T231215Z-cousins2008-issue91-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-29T23:11:22Z
- Finished UTC: 2026-12-29T23:12:15Z
- Reviewer: Codex independent provenance reviewer (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

The applied correction resolves the minor provenance defect in issue 91. It removes one obsolete sentence and adds one EDIT. All scientific content and the original history are unchanged.

## Scope And Provenance

Technical verification of the single history correction, the old and new sidecars, and preservation of the remaining record.

Selection: The single maintained L35-1 record identified by issue 91 and prior finding F1.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 02df6052ffa64edf6d2d292ad8bd3149f997817f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:curcuma-longa-l35-1-cousins2008-microrhizome-scale-context | data/scale_transfers/curcuma-longa-l35-1-cousins2008-microrhizome-scale-context.yaml | maintained | Cousins et al. (2008), Curcuma longa L35-1, current history statement |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Inspect the maintained record and both linked events | passed | True | ScaleupMech:curcuma-longa-l35-1-cousins2008-microrhizome-scale-context | The inspected record, CREATE and EDIT hashes match the working tree. |
| Compare the complete Git parent, corrected candidate and applied record | passed | True | ScaleupMech:curcuma-longa-l35-1-cousins2008-microrhizome-scale-context | The record and history validators passed. Reversing the requested correction and appended history reproduces the parent bytes. The dry run and apply receipts identify the same input. |
| Challenge the provenance and preservation checks | passed | True | ScaleupMech:curcuma-longa-l35-1-cousins2008-microrhizome-scale-context | Each of eight fresh processes rejected a distinct fault. Cases covered stale or clipped wording, a changed quantity, another limitation, the CREATE sidecar, the prior history entry, the EDIT pointer and the event type. |

## Scientific And Domain Assessments

### Identity and limits of the correction

scope: supported. Targets: ScaleupMech:curcuma-longa-l35-1-cousins2008-microrhizome-scale-context.

The maintained Curcuma longa L35-1 record and both events share one path. The issue, prior assessment and checked baseline identify the same limitation.

### Scientific and editorial preservation

consistency: supported. Targets: ScaleupMech:curcuma-longa-l35-1-cousins2008-microrhizome-scale-context.

The corrected limit retains the taxon and PISCES sentence exactly. All other limitations, all 17 conditions, 461 measurements and the complete evidence inventory remain byte-identical after reversing only the two authorized differences.

### Append-only event chain

provenance: supported. Targets: ScaleupMech:curcuma-longa-l35-1-cousins2008-microrhizome-scale-context.

The unchanged CREATE and new EDIT each match the linked session, target, timestamp, curator, action and summary. The writer appended one event after a successful dry run.

## Findings

### F1: The history statement now matches the maintained record

minor / resolved / confirmed; issue key: scaleupmech.cousins2008-native-history-contradiction.

The obsolete empty-history claim was removed. The preceding limitation remains intact.

Disposition: An exact inverse comparison confirms that the only differences are the deletion requested in issue 91 and one linked EDIT. The original CREATE and its sidecar are unchanged.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| before | https://github.com/CultureBotAI/ScaleupMech/blob/02df6052ffa64edf6d2d292ad8bd3149f997817f/data/scale_transfers/curcuma-longa-l35-1-cousins2008-microrhizome-scale-context.yaml; Sixteenth limitation and original history entry. | supports | The original second sentence incorrectly described the record as a private draft with empty history. The creation event was already present. |
| finding | 20261225T125413Z-lead-cousins2008-native-history; Prior independent lead assessment, F1. | supports | The prior assessment identifies the contradiction and requests that the taxon and PISCES statement be retained. |
| request | https://github.com/CultureBotAI/ScaleupMech/issues/91; Issue 91 body. The snapshot shows zero comments. | supports | The issue requests removal of the second sentence only and preservation of the prior event and all scientific fields. |
| refresh | Issue 91 pre-application receipt; preapply-c9c39ca5b965.json | supports | The intake and final issue checks covered 169 open issues. Only issue 91 matched the target. The final check finished before the EDIT started. |
| after | data/scale_transfers/curcuma-longa-l35-1-cousins2008-microrhizome-scale-context.yaml; Limitations at index 15 and curation_history entries 0 and 1. | supports | The first sentence remains verbatim. The obsolete sentence is gone and the record now links to both the CREATE and EDIT events. |
| create | history/records/curcuma-longa-l35-1-cousins2008-microrhizome-scale-context/2026-12-25T123740Z-gpt-rosalind-codex-root-7f0605.yaml; Original target, session metadata and CREATE event. | supports | The original history file matches the parent commit byte for byte. |
| edit | history/records/curcuma-longa-l35-1-cousins2008-microrhizome-scale-context/2026-12-29T231058Z-codex-scaleup-lead-51b85a.yaml; Target, session metadata and EDIT event. | supports | The new history file links to this record, identifies the correcting agent and explains the requested deletion. |
| journal | Local record history transaction; write-8t191ffa.json | supports | The completed transaction names one changed record and one new history file. Its stored previous record is identical to the Git parent. |
| checks | Independent review observations; Original result and eight fresh-process controls. | supports | The candidate differs only by the obsolete sentence. Removing the EDIT restores that candidate. Restoring the sentence reproduces the original Git bytes. The controls failed as expected. |

## Limits And Additional Notes

- Literature support was not reassessed. This review covers the provenance edit and preservation of existing scientific content.
- The input hashes describe the working tree. Repository-wide gates and publication checks are separate. The owner decides on issue closure.
- The predecessor is a privately retained lead review. Issue 91 independently records the correction requested for this record.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261229T231215Z-cousins2008-issue91-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent verification of the Cousins 2008 history correction
started_at: '2026-12-29T23:11:22Z'
finished_at: '2026-12-29T23:12:15Z'
reviewer:
  identity: Codex independent provenance reviewer
  kind: agent
  independence: independent
  independence_basis: I did not author the record, the proposed correction or its
    history event. I independently compared both Git snapshots, the final candidate,
    the applied bytes and the transaction evidence.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: false
summary: The applied correction resolves the minor provenance defect in issue 91.
  It removes one obsolete sentence and adds one EDIT. All scientific content and the
  original history are unchanged.
source:
  git_revision: 02df6052ffa64edf6d2d292ad8bd3149f997817f
  state: working_tree
  inputs:
  - path: .claude/skills/curate-scale-transfer/SKILL.md
    sha256: b1f05114e3fb9930c1b7d58407135471ee7055e4ac0fa510f19181cc28fd71a8
    role: context
  - path: .claude/skills/review-yaml-record/SKILL.md
    sha256: dc0617b3fffe86dd0307c7bfe001d289fe534075395392ba3224ca83048e5e31
    role: context
  - path: AGENTS.md
    sha256: 121383a325204eccff91e11e7f7ee309f8fdfb78c106050c498ff88a0fb911f2
    role: context
  - path: data/scale_transfers/curcuma-longa-l35-1-cousins2008-microrhizome-scale-context.yaml
    sha256: 864ff4c2029f792154086c5623358deae89dafcfd74ee0ae262d24c6a314191d
    role: target
  - path: docs/record-review-profile.md
    sha256: 8c2d2584aca031281216a2e20ead677dca21c24896681b6cfe33553ae493ca49
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: history/records/curcuma-longa-l35-1-cousins2008-microrhizome-scale-context/2026-12-25T123740Z-gpt-rosalind-codex-root-7f0605.yaml
    sha256: 143a3ce3e53c188ab5695d1f457f7075699b64a6f0f479119685d49692f6229e
    role: context
  - path: history/records/curcuma-longa-l35-1-cousins2008-microrhizome-scale-context/2026-12-29T231058Z-codex-scaleup-lead-51b85a.yaml
    sha256: 1d1dc0f692a5058b0d35392cc9420880d499c088f1601d2e9ca5042eafd6a97e
    role: context
  - path: justfile
    sha256: 32dbaefb92028101a0f0cf33abc3be0d7fe6ea125ea055f056519045210c25d8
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
  - path: src/scaleupmech/validate.py
    sha256: 429b74dbbe4aac82e1adf31f60f00e7c5c0cccbe6730d42bb93c9e6bfb3dbd3e
    role: context
targets:
- target_id: ScaleupMech:curcuma-longa-l35-1-cousins2008-microrhizome-scale-context
  path: data/scale_transfers/curcuma-longa-l35-1-cousins2008-microrhizome-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: Cousins et al. (2008), Curcuma longa L35-1, current history statement
  ownership_note: ScaleupMech maintains the native record and its append-only history.
    The scope is the correction to limitation 16 and the new edit event.
scope:
  description: Technical verification of the single history correction, the old and
    new sidecars, and preservation of the remaining record.
  selection: The single maintained L35-1 record identified by issue 91 and prior finding
    F1.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:curcuma-longa-l35-1-cousins2008-microrhizome-scale-context
checks:
- check_id: capture
  name: Inspect the maintained record and both linked events
  command: uv run --no-sync python scripts/record_review.py inspect --targets .temp/review-91/targets.json
    --input history/records/curcuma-longa-l35-1-cousins2008-microrhizome-scale-context/2026-12-25T123740Z-gpt-rosalind-codex-root-7f0605.yaml
    --input history/records/curcuma-longa-l35-1-cousins2008-microrhizome-scale-context/2026-12-29T231058Z-codex-scaleup-lead-51b85a.yaml
    --input AGENTS.md --input docs/record-review-profile.md --input docs/record-reviews.md
    --input src/scaleupmech/cli.py --input src/scaleupmech/validate.py --input schema/record_review.yaml
    --input scripts/record_review.py --input .claude/skills/review-yaml-record/SKILL.md
    --input .claude/skills/curate-scale-transfer/SKILL.md --input justfile
  exit_code: 0
  status: passed
  required: true
  summary: The inspected record, CREATE and EDIT hashes match the working tree.
  target_ids:
  - ScaleupMech:curcuma-longa-l35-1-cousins2008-microrhizome-scale-context
  evidence_ids:
  - after
  - create
  - edit
- check_id: delta
  name: Compare the complete Git parent, corrected candidate and applied record
  command: .venv/bin/python -B .temp/review-91/verify_fresh_91.py ../checked-91/curcuma-longa-l35-1-cousins2008-microrhizome-scale-context
  exit_code: 0
  status: passed
  required: true
  summary: The record and history validators passed. Reversing the requested correction
    and appended history reproduces the parent bytes. The dry run and apply receipts
    identify the same input.
  target_ids:
  - ScaleupMech:curcuma-longa-l35-1-cousins2008-microrhizome-scale-context
  evidence_ids:
  - before
  - after
  - create
  - edit
  - journal
  - checks
- check_id: controls
  name: Challenge the provenance and preservation checks
  command: .venv/bin/python -B .temp/review-91/independent_checks.py
  exit_code: 0
  status: passed
  required: true
  summary: Each of eight fresh processes rejected a distinct fault. Cases covered
    stale or clipped wording, a changed quantity, another limitation, the CREATE sidecar,
    the prior history entry, the EDIT pointer and the event type.
  target_ids:
  - ScaleupMech:curcuma-longa-l35-1-cousins2008-microrhizome-scale-context
  evidence_ids:
  - checks
evidence:
- evidence_id: before
  kind: record_content
  reference: https://github.com/CultureBotAI/ScaleupMech/blob/02df6052ffa64edf6d2d292ad8bd3149f997817f/data/scale_transfers/curcuma-longa-l35-1-cousins2008-microrhizome-scale-context.yaml
  locator: Sixteenth limitation and original history entry.
  summary: The original second sentence incorrectly described the record as a private
    draft with empty history. The creation event was already present.
  snapshot_sha256: cb77b4c7bc822444e7df23ce6ce6c2d4101ad5c85218307561ef42f85bffe972
  accessed_at: '2026-12-29T23:12:15Z'
  support: supports
- evidence_id: finding
  kind: prior_review
  reference: 20261225T125413Z-lead-cousins2008-native-history
  locator: Prior independent lead assessment, F1.
  summary: The prior assessment identifies the contradiction and requests that the
    taxon and PISCES statement be retained.
  snapshot_sha256: ee1711995b429f9c46248c757a18705b0be984aa5ed60502c758258c2a11847d
  accessed_at: '2026-12-29T23:12:15Z'
  support: supports
- evidence_id: request
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/91
  locator: Issue 91 body. The snapshot shows zero comments.
  summary: The issue requests removal of the second sentence only and preservation
    of the prior event and all scientific fields.
  snapshot_sha256: 1ac32168236decb08932a8dce47473d0b9695f9194791db7cd8c7d7a9c847bcb
  accessed_at: '2026-12-29T23:12:15Z'
  support: supports
- evidence_id: refresh
  kind: validation
  reference: Issue 91 pre-application receipt
  locator: preapply-c9c39ca5b965.json
  summary: The intake and final issue checks covered 169 open issues. Only issue 91
    matched the target. The final check finished before the EDIT started.
  snapshot_sha256: c9c39ca5b965eca0911430a8021c6670baaeccc8e647c3f797211555a47ed932
  accessed_at: '2026-12-29T23:12:15Z'
  support: supports
- evidence_id: after
  kind: record_content
  reference: data/scale_transfers/curcuma-longa-l35-1-cousins2008-microrhizome-scale-context.yaml
  locator: Limitations at index 15 and curation_history entries 0 and 1.
  summary: The first sentence remains verbatim. The obsolete sentence is gone and
    the record now links to both the CREATE and EDIT events.
  snapshot_sha256: 864ff4c2029f792154086c5623358deae89dafcfd74ee0ae262d24c6a314191d
  accessed_at: '2026-12-29T23:12:15Z'
  support: supports
- evidence_id: create
  kind: record_content
  reference: history/records/curcuma-longa-l35-1-cousins2008-microrhizome-scale-context/2026-12-25T123740Z-gpt-rosalind-codex-root-7f0605.yaml
  locator: Original target, session metadata and CREATE event.
  summary: The original history file matches the parent commit byte for byte.
  snapshot_sha256: 143a3ce3e53c188ab5695d1f457f7075699b64a6f0f479119685d49692f6229e
  accessed_at: '2026-12-29T23:12:15Z'
  support: supports
- evidence_id: edit
  kind: record_content
  reference: history/records/curcuma-longa-l35-1-cousins2008-microrhizome-scale-context/2026-12-29T231058Z-codex-scaleup-lead-51b85a.yaml
  locator: Target, session metadata and EDIT event.
  summary: The new history file links to this record, identifies the correcting agent
    and explains the requested deletion.
  snapshot_sha256: 1d1dc0f692a5058b0d35392cc9420880d499c088f1601d2e9ca5042eafd6a97e
  accessed_at: '2026-12-29T23:12:15Z'
  support: supports
- evidence_id: journal
  kind: validation
  reference: Local record history transaction
  locator: write-8t191ffa.json
  summary: The completed transaction names one changed record and one new history
    file. Its stored previous record is identical to the Git parent.
  snapshot_sha256: f9b667383aef0f91b00d6d4c4bd1ab3654304763772ca43014d733893f0ec211
  accessed_at: '2026-12-29T23:12:15Z'
  support: supports
- evidence_id: checks
  kind: validation
  reference: Independent review observations
  locator: Original result and eight fresh-process controls.
  summary: The candidate differs only by the obsolete sentence. Removing the EDIT
    restores that candidate. Restoring the sentence reproduces the original Git bytes.
    The controls failed as expected.
  snapshot_sha256: 34add04692357a5ec58374c9e40ec5fa5a412358fe99f083d3d439e5fcfaa7e7
  accessed_at: '2026-12-29T23:12:15Z'
  support: supports
assessments:
- assessment_id: scope
  area: scope
  topic: Identity and limits of the correction
  outcome: supported
  summary: The maintained Curcuma longa L35-1 record and both events share one path.
    The issue, prior assessment and checked baseline identify the same limitation.
  target_ids:
  - ScaleupMech:curcuma-longa-l35-1-cousins2008-microrhizome-scale-context
  evidence_ids:
  - before
  - finding
  - request
  - refresh
  - after
  - create
  - edit
- assessment_id: content
  area: consistency
  topic: Scientific and editorial preservation
  outcome: supported
  summary: The corrected limit retains the taxon and PISCES sentence exactly. All
    other limitations, all 17 conditions, 461 measurements and the complete evidence
    inventory remain byte-identical after reversing only the two authorized differences.
  target_ids:
  - ScaleupMech:curcuma-longa-l35-1-cousins2008-microrhizome-scale-context
  evidence_ids:
  - before
  - after
  - checks
- assessment_id: history
  area: provenance
  topic: Append-only event chain
  outcome: supported
  summary: The unchanged CREATE and new EDIT each match the linked session, target,
    timestamp, curator, action and summary. The writer appended one event after a
    successful dry run.
  target_ids:
  - ScaleupMech:curcuma-longa-l35-1-cousins2008-microrhizome-scale-context
  evidence_ids:
  - create
  - edit
  - journal
  - refresh
  - checks
findings:
- finding_id: F1
  issue_key: scaleupmech.cousins2008-native-history-contradiction
  severity: minor
  category: provenance
  status: resolved
  certainty: confirmed
  title: The history statement now matches the maintained record
  description: The obsolete empty-history claim was removed. The preceding limitation
    remains intact.
  target_ids:
  - ScaleupMech:curcuma-longa-l35-1-cousins2008-microrhizome-scale-context
  field_paths:
  - /limitations/15
  - /curation_history/0
  evidence_ids:
  - before
  - finding
  - request
  - after
  - create
  - edit
  - checks
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/curcuma-longa-l35-1-cousins2008-microrhizome-scale-context.yaml
    role: Maintained record containing the limitation and the creation history.
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261225T125413Z-lead-cousins2008-native-history
    finding_id: F1
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/91
  disposition_reason: An exact inverse comparison confirms that the only differences
    are the deletion requested in issue 91 and one linked EDIT. The original CREATE
    and its sidecar are unchanged.
actions: []
limitations:
- Literature support was not reassessed. This review covers the provenance edit and
  preservation of existing scientific content.
- The input hashes describe the working tree. Repository-wide gates and publication
  checks are separate. The owner decides on issue closure.
- The predecessor is a privately retained lead review. Issue 91 independently records
  the correction requested for this record.
```
