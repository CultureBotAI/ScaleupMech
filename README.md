# ScaleupMech

ScaleupMech curates organism- and strain-level evidence about transferring cultivation between scales: reported titer, rate and yield, oxygen transfer (OTR and kLa), scale-down models and media at scale. The [public project site](https://culturebotai.github.io/ScaleupMech/) links to the schema, review documentation and record directory. Scientific records live in `data/scale_transfers/`; their source limitations and independent structured reviews remain explicit.

Each record preserves named experimental conditions, the source-reported biological identity, measurement units and denominator/basis, and explicit limitations. Nominal vessel volume, working volume, initial medium, inoculum and final broth are distinct observations. Reported measurements are kept separate from model predictions; experimental scale-down systems do not establish an observed manufacturing-scale transfer. Comparisons reference actual condition and measurement identifiers and preserve the source's comparability statement. Missing values, strain information and unsupported comparisons remain explicit gaps.

## PISCES boundary

ScaleupMech complements [Project PISCES](https://projectpisces.org/) and its LBNL process flowsheets in SFF/DSP Designer. **PISCES integration is links only: never copy flowsheet, unit-operation or TEA content into ScaleupMech.** Records may retain verified flowsheet identifiers, labels, source citations and external URLs as context. A PISCES link does not imply that a cultivation experiment is equivalent to the flowsheet or that experimental endpoints validate its economics. Missing verified matches are recorded as gaps.

The initial supported link format is `https://projectpisces.org/flowsheets/<positive integer>` with its matching `SFID-<integer>` identifier. Format validation does not establish that a resource exists or is scientifically relevant; both require source review. The closed schema has no field for importing a flowsheet or its contents.

## Development

Install uv and just, then run:

```sh
uv sync --locked
just check
just check-vendored
```

`just check` runs native lint, closed LinkML schema/data/history validation and tests. `just check-vendored` verifies canonical files against the immutable claw pin and requires access to their public upstream source. CI runs both on unconditional pull requests, pushes and merge groups. Its additional event-boundary step verifies immutable reviews against the actual GitHub event base, including earlier review ancestry on first branch pushes.

Records live at `data/scale_transfers/<slug>.yaml`, with schema `src/scaleupmech/schema/scaleupmech.yaml`. Numeric fields must be finite; volumes must be positive. Quantity literals, units and bases are retained as reported, without new unit conversions, ratios or inferred missing results. These structural checks do not establish scientific truth.

Check the draft’s prose for missing spaces before running the history helper. The preview and repository validator flag likely punctuation joins, a limited set of fused words, and joins between numerals and the curator words printed, approximately, chapter, cycle, temperature and roughly. The diagnostic identifies the record, field path and passage. Read that passage against the source before editing. Keep printed labels, values, units and source locations verbatim. The numeral rule excludes names and complete embedded JSON metadata, while still checking surrounding prose; these excluded fields need separate review. Run the preview again after correcting the draft. This limited vocabulary can miss other joins, so review the full prose as well.

Prepare a complete draft outside the record inventory and author its canonical history through:

```sh
just new-history --record data/scale_transfers/example.yaml --input workspace/example.json --summary "Describe the change" --details "Sources inspected and what changed" --actor curator --action CREATE
just new-history --record data/scale_transfers/example.yaml --input workspace/example.json --summary "Describe the change" --details "Sources inspected and what changed" --actor curator --action CREATE --apply
```

The first command validates without writing. Apply stages the record and canonical history sidecar together through the repository lock and recoverable transaction, preserving existing history. Native serialization is deterministic JSON as a YAML subset; no unmeasured shared YAML emit profile is claimed.

## Governance and release state

ScaleupMech uses [CLAW revision `80c13d234d7cd0a71878da93797129f46c46121c`](https://github.com/CultureBotAI/culturebotai-claw/commit/80c13d234d7cd0a71878da93797129f46c46121c) for its 22 governed files, project dependency and lockfile. Run `just check-vendored` to verify the installation. The template checker has its own version pin.

[CLAW #1543](https://github.com/CultureBotAI/culturebotai-claw/pull/1543) binds the public audit to this revision. [CLAW #1536](https://github.com/CultureBotAI/culturebotai-claw/pull/1536) tracks fleet membership for governed file synchronization. Scientific records, automated curation and queue activation each require separate review.

Independent adversarial review, issues for confirmed findings, fixes, re-review and green hosted checks precede the user's merge decision. Merge queue automation remains paused. Native CI invokes no research provider. Original code and schemas use CC0; scientific records use CC-BY-4.0 while cited sources and governed files retain their own rights and notices.
