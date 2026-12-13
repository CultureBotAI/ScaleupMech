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
