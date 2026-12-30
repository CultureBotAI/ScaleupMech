---
name: curate-scale-transfer
description: "Curate organism- and strain-level scale-transfer evidence with exact reported quantities and scoped external links."
---

Read `AGENTS.md`, the source record and primary evidence. Keep actual scale transfer separate from experimental or simulated scale-down. Preserve reported biological identity, volume kind/component, quantity literal, unit, basis and sampling context. Do not calculate missing results or imply a comparison the source does not support.

For PISCES, verify the external flowsheet metadata and retain only its matching identifier, label, citation and URL with context-only scope. Never copy flowsheet, unit-operation or TEA content.

Before admitting or updating a record, inspect the live open GitHub issues for its record ID, organism/strain labels, aliases and cited study identifiers. Read each matching issue and its comments, and retain the query time, issue URLs and dispositions with the admission evidence. Recheck immediately before `just new-history --apply`. An earlier passing review does not supersede an open finding. Resolve applicable findings or record an evidence-backed disagreement on the issue before publishing. Remediation may be applied locally for validation, but requires independent re-review before publication. If the issue check is unavailable, hold admission until it can be completed.

Prepare the complete record and use `just new-history` in dry-run mode before authorized apply. Run `just check` and `just check-vendored`. Scientific reviews must follow `docs/record-reviews.md` and `docs/record-review-profile.md` and persist a validated bundle through `scripts/record_review.py`. Prose alone is not a completed structured review. Independent PR review and user merge decisions remain separate.
