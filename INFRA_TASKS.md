# Infrastructure intake

This candidate ledger does not start a goal or authorize execution.

<!-- mech-infra-tasks:start -->
```yaml
schema_version: '1.0.0'
tasks:
  - task_id: strict-validation-history-budget
    summary: Allow the full immutable review history and subsequent gates to complete.
    status: open
    issue_url: https://github.com/CultureBotAI/ScaleupMech/issues/75
    disposition: Timeout repair prepared; successful successor hosted validation remains required.
  - task_id: historical-working-tree-review-admission
    summary: Preserve original review identities and finding ancestry when admitting historical working-tree attestations.
    status: note
    issue_url: null
    disposition: Pending issue link; current governed admission requires the original HEAD, and public writes remain held by the unresolved repository-visibility decision.
```
<!-- mech-infra-tasks:end -->

Component deferrals and prerequisites are recorded in workflow/mech-template.json.
This intake does not dispatch a runtime cycle.

## strict-validation-history-budget

During the authorized open-access curation task, the 92-record PR job
[151253497071](https://github.com/CultureBotAI/ScaleupMech/actions/runs/49168487503/job/151253497071)
hit its 15-minute limit. Its immutable-history check successfully inspected
108 bases in 867 seconds; native checks were then cancelled and governance
was skipped. The corpus and scientific reviews were unaffected.

The native strict workflow now allows 30 minutes. The regression reserves the
observed replay duration plus five minutes for setup and the remaining gates.
It rejects the original budget without requiring one exact timeout value.
All validation commands, history coverage, governed artifacts and pins remain
unchanged. This task stays open until the repaired revision completes the
hosted PR history, native and governance steps. It grants no merge or runtime
cycle authority.

## historical-working-tree-review-admission

The open-access curation task found 27 retained native-shaped private review
files (25 review IDs) for 14 of the 242 accepted private records remaining
after the Wolffia commit. All bind the previous working-tree HEAD
`9d9c4c6e0a297ce15d4e249be3f0eb13706c6d2d`. All 111 declared input bindings
still match, but the maintained saver rejects these reports at current HEAD
`22fc30b8e94b1f4c1cff110492858b319971330e`. This is the helper's provenance
guard, not evidence of a scientific defect or permission to bypass it.

Five records have finding-free reports and can receive honestly dated fresh
observations. Nine records have resolved lineages with 19 predecessor finding
occurrences that are not yet canonical. New clean reports cannot replace those
identities or close their findings. The other 228 records need mapping of their
custom review artifacts; this count does not establish missing scientific review.

The bounded audit covered the maintained helper, review schema and docs, and
the installed `kg_microbe_reviews` package. It found no supported historical
working-tree admission option. `check --base` verifies append-only history;
it does not override the save guard. Converting these reports to `git_commit`
would misstate provenance because each includes an input absent from that
historical tracked tree. Already saved historical attestations remain readable.

Local evidence is `.temp/oa-20261213/native-review-head-readiness-fungal-v1.json`,
SHA-256 `b4b656a4737acf51254748135f18cc5a008ebdf5c43b2ab327d82ad8358be6f5`.
The read-only audit completed with exit 0 and preserved original reports,
timestamps, IDs, input hashes, and the exact predecessor graph. No canonical
review or governed file was changed by the audit.

Searches of open and closed ScaleupMech and CLAW issues did not identify an
exact historical-attestation admission task in the returned results. A public
issue link remains pending under the visibility hold. The next design must
use supported upstream governance and prove unchanged historical identities,
input attestations, and finding ancestry. Local governed patches, manual
canonical bundle publication, metadata rewriting, Git shims, and moving HEAD
backward are outside this intake. The existing goal remains restricted to this
worktree and branch; no auxiliary worktree or runtime-cycle activation is
authorized by this note.
