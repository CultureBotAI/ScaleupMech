# Append-only clarification of the original Hi-SA2 review heading locators

- Review: 20261213T105119Z-hisa2-review-headings-clarified
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T10:51:19Z
- Finished UTC: 2026-12-13T10:51:19Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

F1 is resolved by this new append-only observation for both original artifacts: use Strains, reagents, and medium, paragraph 2 for medium formulations, and Metabolite extraction and quantification, paragraph 1 for fermentation-broth metabolites. Later mitochondrial assays remain separate. The original YAML and Markdown hashes remain unchanged; this is corrected locator interpretation, not a byte replacement or new scientific verdict.

## Scope And Provenance

Bounded successor for the same two original artifact targets and both primary-heading aliases. The new observation supplies the corrected interpretation of the historical YAML locators and all corresponding Markdown renderings; no scientific-record claim is reassessed.

Selection: Exact original YAML/Markdown targets retained from 20261213T105010Z-hisa2-review-headings-initial/F1, with no predecessor target dropped.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: working_tree at Git base 14a3e1153372d9a05621ec2906f03c207fc4db06.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| Hi-SA2-review-20261213T103522Z-yaml | reviews/structured/20261213T103522Z-hisa2-independent/review.yaml | maintained | Original Hi-SA2 independent review YAML artifact |
| Hi-SA2-review-20261213T103522Z-md | reviews/structured/20261213T103522Z-hisa2-independent/review.md | generated | Original Hi-SA2 independent review MD artifact |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Fresh original-pair and predecessor inspection | passed | True | Hi-SA2-review-20261213T103522Z-yaml, Hi-SA2-review-20261213T103522Z-md | Fresh helper inspect captures both unchanged original hashes plus the exact initial review pair as context. Direct SHA-256 reads match the first capture. Every affected target and field is retained. |
| Canonical integrity after initial finding save | passed | True | Hi-SA2-review-20261213T103522Z-yaml, Hi-SA2-review-20261213T103522Z-md | Actual direct check after saving the initial finding exited 0 with 46 valid bundles. Other agents saved separate observations concurrently; this is the actual count in that log. |

## Scientific And Domain Assessments

### Accurate heading and paragraph interpretation appended

provenance: supported. Targets: Hi-SA2-review-20261213T103522Z-yaml, Hi-SA2-review-20261213T103522Z-md.

Both affected artifacts now have an explicit corrective observation: medium formulation under Strains, reagents, and medium, paragraph 2; broth metabolites under Metabolite extraction and quantification, paragraph 1. The later mitochondrial assays are separate.

### Immutable original pair and exact predecessor preserved

consistency: supported. Targets: Hi-SA2-review-20261213T103522Z-yaml, Hi-SA2-review-20261213T103522Z-md.

Fresh inspection and hashes confirm no original bytes changed. Exact prior review/F1 identity and both target IDs are retained; the corrective observation does not close separate canonical-record findings.

## Findings

### F1: Original Hi-SA2 review uses two inaccurate primary-heading aliases

minor / resolved / confirmed; issue key: hisa2-review-primary-heading-locators.

The original volumes-medium-controls locator says Strains and media instead of Strains, reagents, and medium. The assay locator says Analytical methods instead of Metabolite extraction and quantification. The formulation is in paragraph 2 of the former, and the fermentation-broth assay is paragraph 1 of the latter; later mitochondrial assays are separate. Both incorrect aliases are reproduced in the Markdown evidence table and embedded YAML. Append a correction for both files without modifying the originals or reissuing a full scientific verdict.

Disposition: This appended immutable observation supplies both exact primary headings and their relevant paragraph scopes for the YAML locators and every corresponding Markdown rendering. It satisfies the prescribed append-only correction while preserving the original YAML/Markdown hashes. Resolution means the historical aliases now have an explicit corrected interpretation; it does not claim the original text was edited, adjudicate separate scientific-record findings or issue a new scientific verdict.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| original-locators | reviews/structured/20261213T103522Z-hisa2-independent/review.yaml; evidence[2].locator (volumes-medium-controls), YAML line 166; evidence[6].locator (assay), YAML line 216; Markdown Evidence rows at lines 97/101 and embedded YAML at lines 292/342 | supports | The authoritative YAML uses Strains and media once and Analytical methods once. The Markdown uses each alias twice, in its evidence table and complete embedded YAML. Both target hashes are captured by inspect: YAML 1800e6289cd782190b41de294fb10b01012e51a9d2297b2f850321bd03b9e0c0; Markdown cf1757c703932dde7a39b0ad9b3e6500f0178cc4240f529b8ca70e1aebf8c9df. The embedded structured record equals the authoritative YAML. |
| primary-headings | https://pmc-oa-opendata.s3.amazonaws.com/PMC10733433.1/PMC10733433.1.xml; Methods: Strains, reagents, and medium (Sec10), paragraph 2; Metabolite extraction and quantification (Sec20), paragraph 1 and separate paragraphs 3–4 | refutes | The anonymous NLM XML, 108197 bytes, has exact heading Strains, reagents, and medium with two direct paragraphs; the second contains the medium formulations. Metabolite extraction and quantification has four direct paragraphs. Its first addresses fermentation-broth metabolites and HPLC, while the third and fourth concern mitochondrial preparation/activity assays. The two aliases in the original review are not the primary heading labels. This is source-anchor verification only. |
| contract | docs/record-reviews.md; Capture And Save: immutable pairs and correction by a new linked observation; Triage And Follow-Up: exact finding lineage | supports | The original YAML and rendered Markdown must remain unchanged. Append a separate corrective observation with the same affected targets and exact predecessor finding rather than editing or regenerating the pair. |
| issue | https://github.com/CultureBotAI/ScaleupMech/issues/23; Issue body, paragraph describing source headings and the immutable original independent review | context_only | The read-only issue body identifies the two literal Methods headings and permits bounded append-only clarification of the original review. This artifact-specific key is distinct from the canonical-record keys in that issue. |
| integrity | .temp/oa-20261213/review-hisa2-artifact-after-initial-check.log | supports | Direct canonical helper check after the initial save exited 0 with 46 valid review bundles and declared_scopes_only coverage. This is the observed count before the present successor is saved. |
| corrected-anchors | https://pmc-oa-opendata.s3.amazonaws.com/PMC10733433.1/PMC10733433.1.xml; Methods: Strains, reagents, and medium (Sec10), paragraph 2; Metabolite extraction and quantification (Sec20), paragraph 1 | supports | Effective corrected locator for evidence_id volumes-medium-controls: Methods, Strains, reagents, and medium, second paragraph (medium formulations); both complete Fed-batch fermentation in bioreactors paragraphs; Results modified-CM1 production paragraphs. Effective corrected locator for evidence_id assay: Methods, Metabolite extraction and quantification, first paragraph (fermentation-broth metabolites); distinct mitochondrial and recovery preparations. These replacements apply to authoritative YAML evidence[2].locator/evidence[6].locator and both Markdown representations. The source directly supports the literal headings, second-paragraph formulation anchor, and first-paragraph broth assay. Later mitochondrial paragraphs are separate. Other components of the original compound locators are retained as historical context, not newly certified by this bounded audit. |
| initial-finding | reviews/structured/20261213T105010Z-hisa2-review-headings-initial/review.yaml; F1 / hisa2-review-primary-heading-locators, both affected artifact targets and all four field-path entries; companion Markdown | supports | The exact saved initial observation identifies the two heading aliases in both immutable files. This successor retains the complete affected target set and supplies the correction required by its A1 acceptance checks. The prior finding and original scientific observation remain intact. |

## Limits And Additional Notes

- Metadata-only successor, scientific_review false. It does not recheck the underlying fermentation quantities, sampling protocol, source workbooks, figures, biological interpretation or historical tests.
- The inaccurate aliases remain visible in immutable original bytes. This new observation corrects their interpretation for both target files; neither original is edited or regenerated.
- Only the two primary headings and relevant paragraph boundaries were independently checked. Other portions of the compound locators remain historical context rather than newly certified source coverage.
- The exact source read at 2026-12-13T10:49:04Z is reused transparently. Browser access failed; NLM primary XML was read anonymously in memory, with no local source acquisition or library operation.
- The direct integrity check observed 46 bundles before this successor. Its own validate/save/check results remain separate integration output and do not establish scientific support.
- Other issue 23 findings concerning the scientific record remain outside this artifact lineage. Root owns subsequent independent artifact audit and publication.
- Corrected volumes-medium-controls locator: Methods, Strains, reagents, and medium, second paragraph (medium formulations); both complete Fed-batch fermentation in bioreactors paragraphs; Results modified-CM1 production paragraphs.
- Corrected assay locator: Methods, Metabolite extraction and quantification, first paragraph (fermentation-broth metabolites); distinct mitochondrial and recovery preparations.
- The corrective author does not claim independent review of this new clarification; root will audit its bytes before publication.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T105119Z-hisa2-review-headings-clarified
kind: batch
repository: CultureBotAI/ScaleupMech
title: Append-only clarification of the original Hi-SA2 review heading locators
started_at: '2026-12-13T10:51:19Z'
finished_at: '2026-12-13T10:51:19Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This reviewer did not author or edit the original Hi-SA2 scientific
    review or underlying record. It independently verified the two primary heading
    errors and authored the separate initial artifact finding. This successor supplies
    the requested append-only clarification and resolves that exact finding; it does
    not claim independent review of its own newly written clarification or a new scientific
    review of Hi-SA2.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: false
summary: 'F1 is resolved by this new append-only observation for both original artifacts:
  use Strains, reagents, and medium, paragraph 2 for medium formulations, and Metabolite
  extraction and quantification, paragraph 1 for fermentation-broth metabolites. Later
  mitochondrial assays remain separate. The original YAML and Markdown hashes remain
  unchanged; this is corrected locator interpretation, not a byte replacement or new
  scientific verdict.'
source:
  git_revision: 14a3e1153372d9a05621ec2906f03c207fc4db06
  state: working_tree
  inputs:
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: reviews/structured/20261213T103522Z-hisa2-independent/review.md
    sha256: cf1757c703932dde7a39b0ad9b3e6500f0178cc4240f529b8ca70e1aebf8c9df
    role: target
  - path: reviews/structured/20261213T103522Z-hisa2-independent/review.yaml
    sha256: 1800e6289cd782190b41de294fb10b01012e51a9d2297b2f850321bd03b9e0c0
    role: target
  - path: reviews/structured/20261213T105010Z-hisa2-review-headings-initial/review.md
    sha256: 6dee8178af39b1f5e6ccd69c183c05d50f4419387552621f9728c3938e265ffc
    role: context
  - path: reviews/structured/20261213T105010Z-hisa2-review-headings-initial/review.yaml
    sha256: 96fbcaf91c24ca30b5395b9aa523212a17513cc6eff9d4989c49bbb55bef87d1
    role: context
scope:
  description: Bounded successor for the same two original artifact targets and both
    primary-heading aliases. The new observation supplies the corrected interpretation
    of the historical YAML locators and all corresponding Markdown renderings; no
    scientific-record claim is reassessed.
  selection: Exact original YAML/Markdown targets retained from 20261213T105010Z-hisa2-review-headings-initial/F1,
    with no predecessor target dropped.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - Hi-SA2-review-20261213T103522Z-yaml
  - Hi-SA2-review-20261213T103522Z-md
  exclusions:
  - target: Underlying Hi-SA2 scientific record, sampling schedule, worksheet locators
      and its separate finding lineage
    reason: Other reviewer and root own those corrections. This report uses the distinct
      artifact key hisa2-review-primary-heading-locators.
  - target: Other scientific claims, quantities, historical tests, source graphics,
      supplements and other bundles
    reason: The report does not repeat the original scientific verdict or validate
      experimental support beyond the two locator anchors.
targets:
- target_id: Hi-SA2-review-20261213T103522Z-yaml
  path: reviews/structured/20261213T103522Z-hisa2-independent/review.yaml
  label: Original Hi-SA2 independent review YAML artifact
  kind: maintained
  record_class: RecordReview
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: reviews/structured/20261213T103522Z-hisa2-independent/review.yaml
    role: Immutable authoritative observation; corrections require a new linked review,
      never an edit or regeneration
- target_id: Hi-SA2-review-20261213T103522Z-md
  path: reviews/structured/20261213T103522Z-hisa2-independent/review.md
  label: Original Hi-SA2 independent review MD artifact
  kind: generated
  record_class: RenderedRecordReview
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: reviews/structured/20261213T103522Z-hisa2-independent/review.yaml
    role: Immutable authoritative observation; corrections require a new linked review,
      never an edit or regeneration
checks:
- check_id: preservation
  name: Fresh original-pair and predecessor inspection
  status: passed
  required: true
  summary: Fresh helper inspect captures both unchanged original hashes plus the exact
    initial review pair as context. Direct SHA-256 reads match the first capture.
    Every affected target and field is retained.
  target_ids:
  - Hi-SA2-review-20261213T103522Z-yaml
  - Hi-SA2-review-20261213T103522Z-md
  evidence_ids:
  - original-locators
  - initial-finding
  - corrected-anchors
- check_id: artifact-integrity
  name: Canonical integrity after initial finding save
  status: passed
  required: true
  command: .venv/bin/python scripts/record_review.py check
  exit_code: 0
  expected_exit_code: 0
  summary: Actual direct check after saving the initial finding exited 0 with 46 valid
    bundles. Other agents saved separate observations concurrently; this is the actual
    count in that log.
  target_ids:
  - Hi-SA2-review-20261213T103522Z-yaml
  - Hi-SA2-review-20261213T103522Z-md
  evidence_ids:
  - integrity
  scope_note: Deterministic artifact integrity only. This report does not claim fresh
    native-corpus validation or a whole scientific review.
evidence:
- evidence_id: original-locators
  kind: record_content
  reference: reviews/structured/20261213T103522Z-hisa2-independent/review.yaml
  locator: evidence[2].locator (volumes-medium-controls), YAML line 166; evidence[6].locator
    (assay), YAML line 216; Markdown Evidence rows at lines 97/101 and embedded YAML
    at lines 292/342
  accessed_at: '2026-12-13T10:49:04Z'
  support: supports
  summary: 'The authoritative YAML uses Strains and media once and Analytical methods
    once. The Markdown uses each alias twice, in its evidence table and complete embedded
    YAML. Both target hashes are captured by inspect: YAML 1800e6289cd782190b41de294fb10b01012e51a9d2297b2f850321bd03b9e0c0;
    Markdown cf1757c703932dde7a39b0ad9b3e6500f0178cc4240f529b8ca70e1aebf8c9df. The
    embedded structured record equals the authoritative YAML.'
- evidence_id: primary-headings
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC10733433.1/PMC10733433.1.xml
  locator: 'Methods: Strains, reagents, and medium (Sec10), paragraph 2; Metabolite
    extraction and quantification (Sec20), paragraph 1 and separate paragraphs 3–4'
  accessed_at: '2026-12-13T10:49:04Z'
  support: refutes
  snapshot_sha256: 0a8844088c21421ab8dbc1474f0c1dc53af189a5c9f42aa158992b6b072deae9
  summary: The anonymous NLM XML, 108197 bytes, has exact heading Strains, reagents,
    and medium with two direct paragraphs; the second contains the medium formulations.
    Metabolite extraction and quantification has four direct paragraphs. Its first
    addresses fermentation-broth metabolites and HPLC, while the third and fourth
    concern mitochondrial preparation/activity assays. The two aliases in the original
    review are not the primary heading labels. This is source-anchor verification
    only.
- evidence_id: contract
  kind: authority
  reference: docs/record-reviews.md
  locator: 'Capture And Save: immutable pairs and correction by a new linked observation;
    Triage And Follow-Up: exact finding lineage'
  accessed_at: '2026-12-13T10:50:10Z'
  support: supports
  summary: The original YAML and rendered Markdown must remain unchanged. Append a
    separate corrective observation with the same affected targets and exact predecessor
    finding rather than editing or regenerating the pair.
- evidence_id: issue
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/23
  locator: Issue body, paragraph describing source headings and the immutable original
    independent review
  accessed_at: '2026-12-13T10:50:10Z'
  support: context_only
  summary: The read-only issue body identifies the two literal Methods headings and
    permits bounded append-only clarification of the original review. This artifact-specific
    key is distinct from the canonical-record keys in that issue.
- evidence_id: integrity
  kind: validation
  reference: .temp/oa-20261213/review-hisa2-artifact-after-initial-check.log
  accessed_at: '2026-12-13T10:51:19Z'
  support: supports
  summary: Direct canonical helper check after the initial save exited 0 with 46 valid
    review bundles and declared_scopes_only coverage. This is the observed count before
    the present successor is saved.
- evidence_id: corrected-anchors
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC10733433.1/PMC10733433.1.xml
  locator: 'Methods: Strains, reagents, and medium (Sec10), paragraph 2; Metabolite
    extraction and quantification (Sec20), paragraph 1'
  accessed_at: '2026-12-13T10:49:04Z'
  support: supports
  snapshot_sha256: 0a8844088c21421ab8dbc1474f0c1dc53af189a5c9f42aa158992b6b072deae9
  summary: 'Effective corrected locator for evidence_id volumes-medium-controls: Methods,
    Strains, reagents, and medium, second paragraph (medium formulations); both complete
    Fed-batch fermentation in bioreactors paragraphs; Results modified-CM1 production
    paragraphs. Effective corrected locator for evidence_id assay: Methods, Metabolite
    extraction and quantification, first paragraph (fermentation-broth metabolites);
    distinct mitochondrial and recovery preparations. These replacements apply to
    authoritative YAML evidence[2].locator/evidence[6].locator and both Markdown representations.
    The source directly supports the literal headings, second-paragraph formulation
    anchor, and first-paragraph broth assay. Later mitochondrial paragraphs are separate.
    Other components of the original compound locators are retained as historical
    context, not newly certified by this bounded audit.'
- evidence_id: initial-finding
  kind: prior_review
  reference: reviews/structured/20261213T105010Z-hisa2-review-headings-initial/review.yaml
  locator: F1 / hisa2-review-primary-heading-locators, both affected artifact targets
    and all four field-path entries; companion Markdown
  accessed_at: '2026-12-13T10:51:19Z'
  support: supports
  summary: The exact saved initial observation identifies the two heading aliases
    in both immutable files. This successor retains the complete affected target set
    and supplies the correction required by its A1 acceptance checks. The prior finding
    and original scientific observation remain intact.
assessments:
- assessment_id: corrected-locators
  area: provenance
  topic: Accurate heading and paragraph interpretation appended
  outcome: supported
  summary: 'Both affected artifacts now have an explicit corrective observation: medium
    formulation under Strains, reagents, and medium, paragraph 2; broth metabolites
    under Metabolite extraction and quantification, paragraph 1. The later mitochondrial
    assays are separate.'
  target_ids:
  - Hi-SA2-review-20261213T103522Z-yaml
  - Hi-SA2-review-20261213T103522Z-md
  evidence_ids:
  - primary-headings
  - corrected-anchors
  - initial-finding
- assessment_id: lineage
  area: consistency
  topic: Immutable original pair and exact predecessor preserved
  outcome: supported
  summary: Fresh inspection and hashes confirm no original bytes changed. Exact prior
    review/F1 identity and both target IDs are retained; the corrective observation
    does not close separate canonical-record findings.
  target_ids:
  - Hi-SA2-review-20261213T103522Z-yaml
  - Hi-SA2-review-20261213T103522Z-md
  evidence_ids:
  - original-locators
  - contract
  - initial-finding
  - integrity
findings:
- finding_id: F1
  issue_key: hisa2-review-primary-heading-locators
  category: provenance
  severity: minor
  status: resolved
  certainty: confirmed
  title: Original Hi-SA2 review uses two inaccurate primary-heading aliases
  description: The original volumes-medium-controls locator says Strains and media
    instead of Strains, reagents, and medium. The assay locator says Analytical methods
    instead of Metabolite extraction and quantification. The formulation is in paragraph
    2 of the former, and the fermentation-broth assay is paragraph 1 of the latter;
    later mitochondrial assays are separate. Both incorrect aliases are reproduced
    in the Markdown evidence table and embedded YAML. Append a correction for both
    files without modifying the originals or reissuing a full scientific verdict.
  target_ids:
  - Hi-SA2-review-20261213T103522Z-yaml
  - Hi-SA2-review-20261213T103522Z-md
  field_paths:
  - review.yaml:evidence[2].locator (evidence_id=volumes-medium-controls)
  - review.yaml:evidence[6].locator (evidence_id=assay)
  - review.md:Evidence table, volumes-medium-controls and assay rows
  - review.md:Complete Structured Record, evidence[2].locator and evidence[6].locator
  evidence_ids:
  - original-locators
  - primary-headings
  - contract
  - corrected-anchors
  - initial-finding
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: reviews/structured/20261213T103522Z-hisa2-independent/review.yaml
    role: Immutable authoritative observation; corrections require a new linked review,
      never an edit or regeneration
  rule_id: 'docs/record-reviews.md: precise evidence locators and append-only corrections'
  native_severity: minor
  normalization_reason: Bounded source-anchor errors in historical review metadata.
    This finding does not change a quantity, classify a fermentation, or adjudicate
    the separate scientific-record corrections.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/23
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T105010Z-hisa2-review-headings-initial
    finding_id: F1
  disposition_reason: This appended immutable observation supplies both exact primary
    headings and their relevant paragraph scopes for the YAML locators and every corresponding
    Markdown rendering. It satisfies the prescribed append-only correction while preserving
    the original YAML/Markdown hashes. Resolution means the historical aliases now
    have an explicit corrected interpretation; it does not claim the original text
    was edited, adjudicate separate scientific-record findings or issue a new scientific
    verdict.
actions: []
limitations:
- Metadata-only successor, scientific_review false. It does not recheck the underlying
  fermentation quantities, sampling protocol, source workbooks, figures, biological
  interpretation or historical tests.
- The inaccurate aliases remain visible in immutable original bytes. This new observation
  corrects their interpretation for both target files; neither original is edited
  or regenerated.
- Only the two primary headings and relevant paragraph boundaries were independently
  checked. Other portions of the compound locators remain historical context rather
  than newly certified source coverage.
- The exact source read at 2026-12-13T10:49:04Z is reused transparently. Browser access
  failed; NLM primary XML was read anonymously in memory, with no local source acquisition
  or library operation.
- The direct integrity check observed 46 bundles before this successor. Its own validate/save/check
  results remain separate integration output and do not establish scientific support.
- Other issue 23 findings concerning the scientific record remain outside this artifact
  lineage. Root owns subsequent independent artifact audit and publication.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T103522Z-hisa2-independent
  relationship: Original scientific review retained intact; this distinct metadata
    audit identifies two primary-heading aliases in its YAML and Markdown.
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T105010Z-hisa2-review-headings-initial
  relationship: Exact predecessor with artifact F1, resolved here by a new locator
    clarification preserving both affected targets and all original bytes.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/23
- https://www.nature.com/articles/s41467-023-44245-4
- https://pmc-oa-opendata.s3.amazonaws.com/PMC10733433.1/PMC10733433.1.xml
tags:
- independent-artifact-audit
- append-only-correction
- not-scientific-review
- source-locators
notes:
- 'Corrected volumes-medium-controls locator: Methods, Strains, reagents, and medium,
  second paragraph (medium formulations); both complete Fed-batch fermentation in
  bioreactors paragraphs; Results modified-CM1 production paragraphs.'
- 'Corrected assay locator: Methods, Metabolite extraction and quantification, first
  paragraph (fermentation-broth metabolites); distinct mitochondrial and recovery
  preparations.'
- The corrective author does not claim independent review of this new clarification;
  root will audit its bytes before publication.
```
