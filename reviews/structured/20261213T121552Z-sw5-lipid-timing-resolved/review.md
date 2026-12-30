# SW5 lipid-comparison timing: scoped independent issue-28 resolution

- Review: 20261213T121552Z-sw5-lipid-timing-resolved
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T12:13:34Z
- Finished UTC: 2026-12-13T12:15:52Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The exact issue-28 F1 is resolved in its three-field scope. The lipid comparison now states common week-6 sampling and the extracted-lipid/dry-biomass denominator, with precise table/assay anchors and retained statistical, nitrate and physical-control limits. All six quantities and growth-comparison fields are unchanged. No full-record scientific verdict is assigned.

## Scope And Provenance

Bounded successor reassessment of comparisons[1].comparability_basis, comparisons[1].evidence[1].claim and comparisons[1].evidence[1].locator, preserving the complete field and target scope of initial F1. Quantity/growth/history equality checks support change integrity without extending scientific coverage.

Selection: Corrected canonical SW5 SHA256 4e9cdeaa11e90b336b1bf1ee78ea38b58881432a633cc3a799169d66838e9db2 at held HEAD 38510f56529b7530d4ea4e65c317e3b39363f2da, rechecked against initial 20261213T121155Z-sw5-lipid-timing-initial/F1.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 38510f56529b7530d4ea4e65c317e3b39363f2da.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context | data/scale_transfers/chlorella-sp-sw5-same-inoculum-scale-context.yaml | maintained | Chlorella sp. SW5 lipid-comparison timing scope |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent bounded primary-source recheck | passed | True | ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context | Fresh table header-footnote links, Equation3 and statistical/context source reread supports all three corrected fields. |
| Exact correction, preserved quantities and append-only history | passed | True | ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context | Three-field scientific delta verified; six complete quantity objects and all growth-comparison fields unchanged, initial history preserved and one authentic EDIT appended. |
| Native schema, references and history validation | passed | True | ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context | Reviewer actual exit0 for30records after fresh inspect. |
| Fresh full native gate | passed | True | ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context | Root actual exit0; reviewer log inspection confirms30records and231passed,3skipped,7subtests in20.16s. |
| Fresh governed-artifact gate | passed | True | ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context | Root actual exit0; reviewer log inspection confirms22artifacts match. |

## Scientific And Domain Assessments

### Lipid-specific week6 and dry-biomass denominator

scope: supported. Targets: ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context.

All three corrected fields now identify the common week6 lipid observations and their source mass-fraction basis. Growth-rate-window uncertainty no longer limits this lipid comparison, and the locator specifically supports the revised endpoint scope.

### Statistical, nitrate and physical-control limits

evidence: supported. Targets: ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context.

The correction preserves within-volume test scope, unresolved nitrate basis and incomplete physical-control equivalence. Common time and denominator are not promoted to statistical comparability or a volume-only effect.

### Exact F1 lineage and bounded native EDIT

provenance: supported. Targets: ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context.

The initial F1 and both immutable representations remain intact. The scientific delta matches its exact three fields, the six quantities and growth comparison are unchanged, and the native history append is valid. These integrity checks do not broaden the partial scientific review.

## Findings

### F1: Growth-rate timing uncertainty is misapplied to the week-6 lipid comparison

minor / resolved / confirmed; issue key: sw5-lipid-comparison-timing-scope.

The initial lipid comparison imported uncertain growth-rate intervals despite explicit week6 lipid observations. The corrected comparison basis and its attached claim now state common week6 and extracted-lipid mass relative to dry biomass; the locator names the supporting table footnotes and Equation3. Independent nitrate, physical-control and statistical limits remain.

Disposition: Fresh primary source recheck supports all three corrected fields. Exact delta verification confirms the complete F1 scope is addressed without altering quantities or growth-comparison science. Required native and attributed root integration checks passed.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| week-six | https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml; Tables 1/T1 and 2/T2: lipid content (% DW) headers, selected 10⁶ cells/mL rows, captions and linked table footnotes Tfn1/Tfn2 | supports | Freshly read Table1/T1 and Table2/T2 lipid-content headers link to footnotes Tfn1/Tfn2, both explicitly assigning week6. Selected lipid values remain 42.27 ± 5.05 and 46.98 ± 5.30 % DW. The growth-rate headers do not carry those footnotes. Current lipid-specific wording correctly distinguishes their common sampling week from uncertain growth-rate intervals. |
| lipid-basis | https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml; Section 2.4 Lipid content and lipid productivity determination (s2-4), sole paragraph and actual MathML Equation 3 | supports | Freshly read Section2.4 and Equation3 express extracted lipid mass divided by dry biomass mass times100%, using weekly lipid sampling. The corrected comparison explicitly retains that mass-fraction denominator and does not turn it into a culture-volume titer or growth-rate result. |
| limits | https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml; Section 2.6 Data analysis (s2-6), sole paragraph; Table 1/2 captions; Sections 2.1–2.2; Section 3 (s3), direct paragraphs 1, 4 and 6 | supports | Fresh Section2.6, table captions and Results paragraph4 confirm triplicates, means/SD and separate inoculum comparisons within2L and5L. Results paragraphs1/6 and the same-session Methods2.1–2.2 read preserve source nitrate stock-versus-medium ambiguity and incomplete physical-control matching. The correction leaves these limits explicit and does not assert between-scale statistical equivalence or causality. |
| source-version | https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml; Original publisher XML and article-specific permissions | supports | Fresh anonymous publisher XML:93462bytes,SHA256982797f1f05621a4d23b06e9bae82815ad0fcaa97ee3c9b17fe6f746ece52704, identical to the original scoped read. Its article-specific CC BY4.0 permissions and attribution remain unchanged. No source file or library entry was written. |
| current-fields | data/scale_transfers/chlorella-sp-sw5-same-inoculum-scale-context.yaml; comparisons[1].comparability_basis; comparisons[1].evidence[1].claim; comparisons[1].evidence[1].locator | supports | Corrected canonical SHA2564e9cdeaa11e90b336b1bf1ee78ea38b58881432a633cc3a799169d66838e9db2 now explicitly states common week6 and dry-biomass lipid fraction in both affected texts. Its locator identifies Tables1/2 selected rows, headers and Tfn1/Tfn2, Equation3, statistics and relevant Results. Those exact three fields are the entire scientific delta from initial a189439c38a64cf79f3f89cdb78de58a6921347bb216a6aded5324f63512695e. |
| issue-scope | https://github.com/CultureBotAI/ScaleupMech/issues/28; Issue body, as inspected in root-provided .temp/oa-20261213/issue-28-readback.json | context_only | Issue 28 requests common week-6 lipid sampling and dry-biomass basis while retaining within-volume statistics and unresolved physical controls. The reviewer independently verified the source rather than treating the issue as scientific proof. |
| native-check | .venv/bin/scaleupmech validate; Reviewer execution after fresh canonical inspect | supports | Reviewer directly reran .venv/bin/scaleupmech validate after fresh inspect of the corrected record. Actual exit0;30records validated. This checks native shape, references and history, not independent scientific support for unreviewed fields. |
| delta-history | data/scale_transfers/chlorella-sp-sw5-same-inoculum-scale-context.yaml; Three affected field paths; all six complete quantity objects; comparisons[0]; curation_history and new EDIT sidecar | supports | Compared current record to exact Git38510f56529b7530d4ea4e65c317e3b39363f2da target bytes, whose SHA256 is a189439c38a64cf79f3f89cdb78de58a6921347bb216a6aded5324f63512695e. Only the three F1 scientific fields changed. All six quantity objects and the entire growth comparison are identical. The prior CREATE history prefix is unchanged and one EDIT was appended at2026-12-13T12:13:03Z. New sidecar SHA256ddaec9a3c3e9bd767b57d86b7c83b74c9c269cfd3704226c9998b533f2803f9a correctly attributes codex-researcher as an AI actor and describes the bounded correction. |
| predecessor | reviews/structured/20261213T121155Z-sw5-lipid-timing-initial/review.yaml; Exact initial F1, issue key, target and three field paths; immutable paired Markdown | supports | Initial review20261213T121155Z-sw5-lipid-timing-initial/F1 uses key sw5-lipid-comparison-timing-scope and issue28. Its YAML SHA25608b1ffe63971bbcef1a49e0568aba7f74f25958b22690e65252ae43e4ac03d33 and Markdown SHA256539f3dd3b5a8e4a0dd42134f5f641d2770b02b7ea7b28a679a3eec720ee5820f are unchanged. This successor retains the exact affected target and field scope. |
| root-gates | .temp/oa-20261213/check-thirty-sw5-corrected.log; Completed full log and sibling check-vendored-thirty-sw5-corrected.log; root terminal confirmation | supports | Root observed actual terminal exit0 for full check session60640 and vendored49934. Reviewer inspected logs:30records,231passed,3skipped,7subtests in20.16s;22governedartifacts match. Full log SHA256cd2c4b89480284e2a2ab124f9ca85c180af19a668fc01f30f0522cf6ebbc84ae; vendored SHA256b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6. These are root executions with reviewer log inspection. |

## Limits And Additional Notes

- This successor resolves only the three-field lipid-comparison scope of initial F1. It is not a new full-record or publication-wide scientific review.
- The source nitrate and physical-control uncertainties and absence of a selected-pair between-scale test remain unresolved; common week6 does not establish equivalence.
- No new figure reinspection or graph digitization is claimed. Actual table links, Equation3 and the stated context support this correction.
- The earlier clean review and initial finding bundle remain unchanged. This successor links only the exact initial F1 specified in previous_occurrences.
- Reviewer directly ran native validation; full/vendored results are root executions with reviewer log inspection. No scientific record, history, source file, library entry or Git object was changed by this reviewer.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T121552Z-sw5-lipid-timing-resolved
kind: record
repository: CultureBotAI/ScaleupMech
title: 'SW5 lipid-comparison timing: scoped independent issue-28 resolution'
started_at: '2026-12-13T12:13:34Z'
finished_at: '2026-12-13T12:15:52Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This reviewer authored the initial bounded finding but neither
    the SW5 scientific record nor root’s correction. It freshly inspected the corrected
    canonical fields, reread the primary table footnotes/Equation3/statistical context,
    compared the exact scientific delta against the frozen initial Git bytes and verified
    the appended history. It preserves partial coverage and does not claim a new full-record
    assessment.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The exact issue-28 F1 is resolved in its three-field scope. The lipid comparison
  now states common week-6 sampling and the extracted-lipid/dry-biomass denominator,
  with precise table/assay anchors and retained statistical, nitrate and physical-control
  limits. All six quantities and growth-comparison fields are unchanged. No full-record
  scientific verdict is assigned.
source:
  git_revision: 38510f56529b7530d4ea4e65c317e3b39363f2da
  state: working_tree
  inputs:
  - path: data/scale_transfers/chlorella-sp-sw5-same-inoculum-scale-context.yaml
    sha256: 4e9cdeaa11e90b336b1bf1ee78ea38b58881432a633cc3a799169d66838e9db2
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: history/records/chlorella-sp-sw5-same-inoculum-scale-context/2026-12-13T121303Z-codex-researcher-5e9879.yaml
    sha256: ddaec9a3c3e9bd767b57d86b7c83b74c9c269cfd3704226c9998b533f2803f9a
    role: context
  - path: reviews/structured/20261213T121155Z-sw5-lipid-timing-initial/review.md
    sha256: 539f3dd3b5a8e4a0dd42134f5f641d2770b02b7ea7b28a679a3eec720ee5820f
    role: context
  - path: reviews/structured/20261213T121155Z-sw5-lipid-timing-initial/review.yaml
    sha256: 08b1ffe63971bbcef1a49e0568aba7f74f25958b22690e65252ae43e4ac03d33
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Bounded successor reassessment of comparisons[1].comparability_basis,
    comparisons[1].evidence[1].claim and comparisons[1].evidence[1].locator, preserving
    the complete field and target scope of initial F1. Quantity/growth/history equality
    checks support change integrity without extending scientific coverage.
  selection: Corrected canonical SW5 SHA256 4e9cdeaa11e90b336b1bf1ee78ea38b58881432a633cc3a799169d66838e9db2
    at held HEAD 38510f56529b7530d4ea4e65c317e3b39363f2da, rechecked against initial
    20261213T121155Z-sw5-lipid-timing-initial/F1.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  exclusions:
  - target: Remaining SW5 scientific fields and all other records
    reason: No new full-record or corpus-level scientific assessment is requested.
      Native validation is deterministic only.
  - target: Growth-rate comparison, complete original figure assessment, raw data
      and external strain accession
    reason: The timing/denominator issue is established by actual primary tables and
      Methods; these broader areas are outside the bounded review.
targets:
- target_id: ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  path: data/scale_transfers/chlorella-sp-sw5-same-inoculum-scale-context.yaml
  label: Chlorella sp. SW5 lipid-comparison timing scope
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/chlorella-sp-sw5-same-inoculum-scale-context.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-source
  name: Independent bounded primary-source recheck
  status: passed
  required: true
  summary: Fresh table header-footnote links, Equation3 and statistical/context source
    reread supports all three corrected fields.
  target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  evidence_ids:
  - week-six
  - lipid-basis
  - limits
  - source-version
- check_id: canonical-delta
  name: Exact correction, preserved quantities and append-only history
  status: passed
  required: true
  summary: Three-field scientific delta verified; six complete quantity objects and
    all growth-comparison fields unchanged, initial history preserved and one authentic
    EDIT appended.
  target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  evidence_ids:
  - current-fields
  - delta-history
  - predecessor
- check_id: native-validation
  name: Native schema, references and history validation
  status: passed
  required: true
  command: .venv/bin/scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: Reviewer actual exit0 for30records after fresh inspect.
  target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  evidence_ids:
  - native-check
- check_id: full-gate
  name: Fresh full native gate
  status: passed
  required: true
  command: just check
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit0; reviewer log inspection confirms30records and231passed,3skipped,7subtests
    in20.16s.
  scope_note: Root execution with reviewer log inspection.
  target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  evidence_ids:
  - root-gates
- check_id: vendored-gate
  name: Fresh governed-artifact gate
  status: passed
  required: true
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit0; reviewer log inspection confirms22artifacts match.
  scope_note: Root execution with reviewer log inspection.
  target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  evidence_ids:
  - root-gates
evidence:
- evidence_id: week-six
  kind: primary_source
  reference: https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml
  locator: 'Tables 1/T1 and 2/T2: lipid content (% DW) headers, selected 10⁶ cells/mL
    rows, captions and linked table footnotes Tfn1/Tfn2'
  accessed_at: '2026-12-13T12:14:03Z'
  support: supports
  summary: Freshly read Table1/T1 and Table2/T2 lipid-content headers link to footnotes
    Tfn1/Tfn2, both explicitly assigning week6. Selected lipid values remain 42.27
    ± 5.05 and 46.98 ± 5.30 % DW. The growth-rate headers do not carry those footnotes.
    Current lipid-specific wording correctly distinguishes their common sampling week
    from uncertain growth-rate intervals.
- evidence_id: lipid-basis
  kind: primary_source
  reference: https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml
  locator: Section 2.4 Lipid content and lipid productivity determination (s2-4),
    sole paragraph and actual MathML Equation 3
  accessed_at: '2026-12-13T12:14:03Z'
  support: supports
  summary: Freshly read Section2.4 and Equation3 express extracted lipid mass divided
    by dry biomass mass times100%, using weekly lipid sampling. The corrected comparison
    explicitly retains that mass-fraction denominator and does not turn it into a
    culture-volume titer or growth-rate result.
- evidence_id: limits
  kind: primary_source
  reference: https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml
  locator: Section 2.6 Data analysis (s2-6), sole paragraph; Table 1/2 captions; Sections
    2.1–2.2; Section 3 (s3), direct paragraphs 1, 4 and 6
  accessed_at: '2026-12-13T12:14:03Z'
  support: supports
  summary: Fresh Section2.6, table captions and Results paragraph4 confirm triplicates,
    means/SD and separate inoculum comparisons within2L and5L. Results paragraphs1/6
    and the same-session Methods2.1–2.2 read preserve source nitrate stock-versus-medium
    ambiguity and incomplete physical-control matching. The correction leaves these
    limits explicit and does not assert between-scale statistical equivalence or causality.
- evidence_id: source-version
  kind: primary_source
  reference: https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml
  locator: Original publisher XML and article-specific permissions
  accessed_at: '2026-12-13T12:14:03Z'
  support: supports
  summary: Fresh anonymous publisher XML:93462bytes,SHA256982797f1f05621a4d23b06e9bae82815ad0fcaa97ee3c9b17fe6f746ece52704,
    identical to the original scoped read. Its article-specific CC BY4.0 permissions
    and attribution remain unchanged. No source file or library entry was written.
- evidence_id: current-fields
  kind: record_content
  reference: data/scale_transfers/chlorella-sp-sw5-same-inoculum-scale-context.yaml
  locator: comparisons[1].comparability_basis; comparisons[1].evidence[1].claim; comparisons[1].evidence[1].locator
  accessed_at: '2026-12-13T12:15:52Z'
  support: supports
  summary: Corrected canonical SHA2564e9cdeaa11e90b336b1bf1ee78ea38b58881432a633cc3a799169d66838e9db2
    now explicitly states common week6 and dry-biomass lipid fraction in both affected
    texts. Its locator identifies Tables1/2 selected rows, headers and Tfn1/Tfn2,
    Equation3, statistics and relevant Results. Those exact three fields are the entire
    scientific delta from initial a189439c38a64cf79f3f89cdb78de58a6921347bb216a6aded5324f63512695e.
- evidence_id: issue-scope
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/28
  locator: Issue body, as inspected in root-provided .temp/oa-20261213/issue-28-readback.json
  accessed_at: '2026-12-13T12:11:55Z'
  support: context_only
  summary: Issue 28 requests common week-6 lipid sampling and dry-biomass basis while
    retaining within-volume statistics and unresolved physical controls. The reviewer
    independently verified the source rather than treating the issue as scientific
    proof.
- evidence_id: native-check
  kind: validation
  reference: .venv/bin/scaleupmech validate
  locator: Reviewer execution after fresh canonical inspect
  accessed_at: '2026-12-13T12:15:52Z'
  support: supports
  summary: Reviewer directly reran .venv/bin/scaleupmech validate after fresh inspect
    of the corrected record. Actual exit0;30records validated. This checks native
    shape, references and history, not independent scientific support for unreviewed
    fields.
- evidence_id: delta-history
  kind: record_content
  reference: data/scale_transfers/chlorella-sp-sw5-same-inoculum-scale-context.yaml
  locator: Three affected field paths; all six complete quantity objects; comparisons[0];
    curation_history and new EDIT sidecar
  accessed_at: '2026-12-13T12:15:52Z'
  support: supports
  summary: Compared current record to exact Git38510f56529b7530d4ea4e65c317e3b39363f2da
    target bytes, whose SHA256 is a189439c38a64cf79f3f89cdb78de58a6921347bb216a6aded5324f63512695e.
    Only the three F1 scientific fields changed. All six quantity objects and the
    entire growth comparison are identical. The prior CREATE history prefix is unchanged
    and one EDIT was appended at2026-12-13T12:13:03Z. New sidecar SHA256ddaec9a3c3e9bd767b57d86b7c83b74c9c269cfd3704226c9998b533f2803f9a
    correctly attributes codex-researcher as an AI actor and describes the bounded
    correction.
- evidence_id: predecessor
  kind: prior_review
  reference: reviews/structured/20261213T121155Z-sw5-lipid-timing-initial/review.yaml
  locator: Exact initial F1, issue key, target and three field paths; immutable paired
    Markdown
  accessed_at: '2026-12-13T12:15:52Z'
  support: supports
  summary: Initial review20261213T121155Z-sw5-lipid-timing-initial/F1 uses key sw5-lipid-comparison-timing-scope
    and issue28. Its YAML SHA25608b1ffe63971bbcef1a49e0568aba7f74f25958b22690e65252ae43e4ac03d33
    and Markdown SHA256539f3dd3b5a8e4a0dd42134f5f641d2770b02b7ea7b28a679a3eec720ee5820f
    are unchanged. This successor retains the exact affected target and field scope.
- evidence_id: root-gates
  kind: validation
  reference: .temp/oa-20261213/check-thirty-sw5-corrected.log
  locator: Completed full log and sibling check-vendored-thirty-sw5-corrected.log;
    root terminal confirmation
  accessed_at: '2026-12-13T12:15:52Z'
  support: supports
  summary: Root observed actual terminal exit0 for full check session60640 and vendored49934.
    Reviewer inspected logs:30records,231passed,3skipped,7subtests in20.16s;22governedartifacts
    match. Full log SHA256cd2c4b89480284e2a2ab124f9ca85c180af19a668fc01f30f0522cf6ebbc84ae;
    vendored SHA256b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6.
    These are root executions with reviewer log inspection.
assessments:
- assessment_id: corrected-scope
  area: scope
  topic: Lipid-specific week6 and dry-biomass denominator
  outcome: supported
  summary: All three corrected fields now identify the common week6 lipid observations
    and their source mass-fraction basis. Growth-rate-window uncertainty no longer
    limits this lipid comparison, and the locator specifically supports the revised
    endpoint scope.
  target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  evidence_ids:
  - week-six
  - lipid-basis
  - current-fields
- assessment_id: retained-limits
  area: evidence
  topic: Statistical, nitrate and physical-control limits
  outcome: supported
  summary: The correction preserves within-volume test scope, unresolved nitrate basis
    and incomplete physical-control equivalence. Common time and denominator are not
    promoted to statistical comparability or a volume-only effect.
  target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  evidence_ids:
  - limits
  - current-fields
- assessment_id: lineage-delta
  area: provenance
  topic: Exact F1 lineage and bounded native EDIT
  outcome: supported
  summary: The initial F1 and both immutable representations remain intact. The scientific
    delta matches its exact three fields, the six quantities and growth comparison
    are unchanged, and the native history append is valid. These integrity checks
    do not broaden the partial scientific review.
  target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  evidence_ids:
  - predecessor
  - delta-history
findings:
- finding_id: F1
  issue_key: sw5-lipid-comparison-timing-scope
  category: scope
  severity: minor
  status: resolved
  certainty: confirmed
  title: Growth-rate timing uncertainty is misapplied to the week-6 lipid comparison
  description: The initial lipid comparison imported uncertain growth-rate intervals
    despite explicit week6 lipid observations. The corrected comparison basis and
    its attached claim now state common week6 and extracted-lipid mass relative to
    dry biomass; the locator names the supporting table footnotes and Equation3. Independent
    nitrate, physical-control and statistical limits remain.
  target_ids:
  - ScaleupMech:chlorella-sp-sw5-same-inoculum-scale-context
  field_paths:
  - comparisons[1].comparability_basis
  - comparisons[1].evidence[1].claim
  - comparisons[1].evidence[1].locator
  evidence_ids:
  - week-six
  - lipid-basis
  - limits
  - current-fields
  - delta-history
  - predecessor
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/chlorella-sp-sw5-same-inoculum-scale-context.yaml
    role: Native scientific record maintained through just new-history
  rule_id: 'docs/record-review-profile.md: bind sampling context, endpoint basis and
    comparison scope to primary evidence'
  native_severity: minor
  normalization_reason: Bounded wording and evidence-scope error; the endpoint literals,
    context-only classification and existing individual lipid sampling contexts are
    already correct.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/28
  disposition_reason: Fresh primary source recheck supports all three corrected fields.
    Exact delta verification confirms the complete F1 scope is addressed without altering
    quantities or growth-comparison science. Required native and attributed root integration
    checks passed.
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T121155Z-sw5-lipid-timing-initial
    finding_id: F1
actions: []
limitations:
- This successor resolves only the three-field lipid-comparison scope of initial F1.
  It is not a new full-record or publication-wide scientific review.
- The source nitrate and physical-control uncertainties and absence of a selected-pair
  between-scale test remain unresolved; common week6 does not establish equivalence.
- No new figure reinspection or graph digitization is claimed. Actual table links,
  Equation3 and the stated context support this correction.
- The earlier clean review and initial finding bundle remain unchanged. This successor
  links only the exact initial F1 specified in previous_occurrences.
- Reviewer directly ran native validation; full/vendored results are root executions
  with reviewer log inspection. No scientific record, history, source file, library
  entry or Git object was changed by this reviewer.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/28
- https://doi.org/10.3389/fenrg.2024.1490421
- https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2024.1490421/xml
tags:
- independent
- scientific-review
- partial-review
- issue-28
- resolved-finding
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T121155Z-sw5-lipid-timing-initial
  relationship: Scoped successor independently resolves the exact F1 while retaining
    all predecessor target and field scope and leaving the initial bundle immutable.
```
