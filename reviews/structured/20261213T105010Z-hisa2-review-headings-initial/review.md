# Independent locator audit of the original Hi-SA2 review artifacts

- Review: 20261213T105010Z-hisa2-review-headings-initial
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T10:49:03Z
- Finished UTC: 2026-12-13T10:50:10Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: false

## Summary

One confirmed minor finding covers two inaccurate primary-heading aliases in the original YAML and their Markdown renderings. Strains and media must be clarified to Strains, reagents, and medium; Analytical methods must be clarified to Metabolite extraction and quantification, first paragraph for broth metabolites. Preserve both originals and append a linked correction.

## Scope And Provenance

Only the primary-heading locators of evidence_ids volumes-medium-controls and assay in the named immutable YAML and generated Markdown. The corresponding paragraph scopes and artifact pairing are checked.

Selection: Explicit two-artifact audit requested under issue 23; all occurrences of these two aliases in the selected artifacts included.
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
| Original artifact locators versus primary Methods headings | passed | True | Hi-SA2-review-20261213T103522Z-yaml, Hi-SA2-review-20261213T103522Z-md | Independent in-memory primary XML inspection confirms the literal headings and paragraph scopes. Both artifact files contain the inaccurate aliases; this completed inspection identifies F1. |
| Canonical immutable review integrity | passed | True | Hi-SA2-review-20261213T103522Z-yaml, Hi-SA2-review-20261213T103522Z-md | Direct execution before this initial save exited 0 with 42 valid bundles. Embedded YAML in the target Markdown also exactly equals its authoritative YAML. |

## Scientific And Domain Assessments

### Two primary headings and assay paragraph scope

provenance: concern. Targets: Hi-SA2-review-20261213T103522Z-yaml, Hi-SA2-review-20261213T103522Z-md.

F1 affects both artifact files. Medium evidence should name Strains, reagents, and medium, paragraph 2 for formulation; broth-assay evidence should name Metabolite extraction and quantification, paragraph 1, distinct from later mitochondrial assays.

### Authoritative/rendered pair identity and immutable correction route

consistency: supported. Targets: Hi-SA2-review-20261213T103522Z-yaml, Hi-SA2-review-20261213T103522Z-md.

Both original targets and their exact aliases are established; embedded YAML matches. The correction must be an append-only observation preserving both hashes.

## Findings

### F1: Original Hi-SA2 review uses two inaccurate primary-heading aliases

minor / open / confirmed; issue key: hisa2-review-primary-heading-locators.

The original volumes-medium-controls locator says Strains and media instead of Strains, reagents, and medium. The assay locator says Analytical methods instead of Metabolite extraction and quantification. The formulation is in paragraph 2 of the former, and the fermentation-broth assay is paragraph 1 of the latter; later mitochondrial assays are separate. Both incorrect aliases are reproduced in the Markdown evidence table and embedded YAML. Append a correction for both files without modifying the originals or reissuing a full scientific verdict.

## Recommended Actions And Acceptance Checks

### A1

Append a linked observation giving the exact two primary headings and scoped paragraph locations for both immutable artifact targets.

- Corrected medium anchor names Strains, reagents, and medium, paragraph 2 for formulation.
- Corrected broth-assay anchor names Metabolite extraction and quantification, paragraph 1; later mitochondrial assays remain separate.
- Both affected target IDs and exact initial review/F1 lineage are retained under hisa2-review-primary-heading-locators and issue 23.
- Original YAML/Markdown hashes remain unchanged; canonical validate/save/check pass for the appended clarification.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| original-locators | reviews/structured/20261213T103522Z-hisa2-independent/review.yaml; evidence[2].locator (volumes-medium-controls), YAML line 166; evidence[6].locator (assay), YAML line 216; Markdown Evidence rows at lines 97/101 and embedded YAML at lines 292/342 | supports | The authoritative YAML uses Strains and media once and Analytical methods once. The Markdown uses each alias twice, in its evidence table and complete embedded YAML. Both target hashes are captured by inspect: YAML 1800e6289cd782190b41de294fb10b01012e51a9d2297b2f850321bd03b9e0c0; Markdown cf1757c703932dde7a39b0ad9b3e6500f0178cc4240f529b8ca70e1aebf8c9df. The embedded structured record equals the authoritative YAML. |
| primary-headings | https://pmc-oa-opendata.s3.amazonaws.com/PMC10733433.1/PMC10733433.1.xml; Methods: Strains, reagents, and medium (Sec10), paragraph 2; Metabolite extraction and quantification (Sec20), paragraph 1 and separate paragraphs 3–4 | refutes | The anonymous NLM XML, 108197 bytes, has exact heading Strains, reagents, and medium with two direct paragraphs; the second contains the medium formulations. Metabolite extraction and quantification has four direct paragraphs. Its first addresses fermentation-broth metabolites and HPLC, while the third and fourth concern mitochondrial preparation/activity assays. The two aliases in the original review are not the primary heading labels. This is source-anchor verification only. |
| contract | docs/record-reviews.md; Capture And Save: immutable pairs and correction by a new linked observation; Triage And Follow-Up: exact finding lineage | supports | The original YAML and rendered Markdown must remain unchanged. Append a separate corrective observation with the same affected targets and exact predecessor finding rather than editing or regenerating the pair. |
| issue | https://github.com/CultureBotAI/ScaleupMech/issues/23; Issue body, paragraph describing source headings and the immutable original independent review | context_only | The read-only issue body identifies the two literal Methods headings and permits bounded append-only clarification of the original review. This artifact-specific key is distinct from the canonical-record keys in that issue. |
| integrity | .temp/oa-20261213/review-hisa2-artifact-before-check.log | supports | Direct helper check exited 0 with 42 valid bundles and declared_scopes_only coverage. No source truth or fresh scientific clearance follows from this structural pass. |

## Limits And Additional Notes

- Metadata-only audit; scientific_review is false. Original scientific claims, numerical results, sampling schedule, source workbooks and historical gates are not reassessed.
- The publisher browser endpoint failed; anonymous NLM primary XML succeeded with the reported hash. No source file or library operation was performed.
- This finding concerns only original review locators. It neither resolves nor replaces the independently tracked scientific-record findings under issue 23.
- Structural helper results do not establish scientific support or authorize changes to original artifacts.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T105010Z-hisa2-review-headings-initial
kind: batch
repository: CultureBotAI/ScaleupMech
title: Independent locator audit of the original Hi-SA2 review artifacts
started_at: '2026-12-13T10:49:03Z'
finished_at: '2026-12-13T10:50:10Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: This reviewer did not author or edit the original Hi-SA2 scientific
    review, its underlying record or the root artifact audit. It independently read
    both artifact representations and the primary Methods headings and relevant paragraph
    boundaries. It authors this bounded metadata finding, without issuing a new scientific
    review of Hi-SA2.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: false
summary: One confirmed minor finding covers two inaccurate primary-heading aliases
  in the original YAML and their Markdown renderings. Strains and media must be clarified
  to Strains, reagents, and medium; Analytical methods must be clarified to Metabolite
  extraction and quantification, first paragraph for broth metabolites. Preserve both
  originals and append a linked correction.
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
scope:
  description: Only the primary-heading locators of evidence_ids volumes-medium-controls
    and assay in the named immutable YAML and generated Markdown. The corresponding
    paragraph scopes and artifact pairing are checked.
  selection: Explicit two-artifact audit requested under issue 23; all occurrences
    of these two aliases in the selected artifacts included.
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
- check_id: source-anchors
  name: Original artifact locators versus primary Methods headings
  status: passed
  required: true
  summary: Independent in-memory primary XML inspection confirms the literal headings
    and paragraph scopes. Both artifact files contain the inaccurate aliases; this
    completed inspection identifies F1.
  target_ids:
  - Hi-SA2-review-20261213T103522Z-yaml
  - Hi-SA2-review-20261213T103522Z-md
  evidence_ids:
  - original-locators
  - primary-headings
- check_id: artifact-integrity
  name: Canonical immutable review integrity
  status: passed
  required: true
  command: .venv/bin/python scripts/record_review.py check
  exit_code: 0
  expected_exit_code: 0
  summary: Direct execution before this initial save exited 0 with 42 valid bundles.
    Embedded YAML in the target Markdown also exactly equals its authoritative YAML.
  target_ids:
  - Hi-SA2-review-20261213T103522Z-yaml
  - Hi-SA2-review-20261213T103522Z-md
  evidence_ids:
  - integrity
  scope_note: Deterministic review-bundle integrity only; no native scientific validation
    or fresh full-suite execution is claimed.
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
  reference: .temp/oa-20261213/review-hisa2-artifact-before-check.log
  accessed_at: '2026-12-13T10:50:10Z'
  support: supports
  summary: Direct helper check exited 0 with 42 valid bundles and declared_scopes_only
    coverage. No source truth or fresh scientific clearance follows from this structural
    pass.
assessments:
- assessment_id: anchors
  area: provenance
  topic: Two primary headings and assay paragraph scope
  outcome: concern
  summary: F1 affects both artifact files. Medium evidence should name Strains, reagents,
    and medium, paragraph 2 for formulation; broth-assay evidence should name Metabolite
    extraction and quantification, paragraph 1, distinct from later mitochondrial
    assays.
  target_ids:
  - Hi-SA2-review-20261213T103522Z-yaml
  - Hi-SA2-review-20261213T103522Z-md
  evidence_ids:
  - original-locators
  - primary-headings
- assessment_id: preservation
  area: consistency
  topic: Authoritative/rendered pair identity and immutable correction route
  outcome: supported
  summary: Both original targets and their exact aliases are established; embedded
    YAML matches. The correction must be an append-only observation preserving both
    hashes.
  target_ids:
  - Hi-SA2-review-20261213T103522Z-yaml
  - Hi-SA2-review-20261213T103522Z-md
  evidence_ids:
  - original-locators
  - contract
  - integrity
findings:
- finding_id: F1
  issue_key: hisa2-review-primary-heading-locators
  category: provenance
  severity: minor
  status: open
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
  - issue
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
actions:
- action_id: A1
  description: Append a linked observation giving the exact two primary headings and
    scoped paragraph locations for both immutable artifact targets.
  finding_ids:
  - F1
  target_ids:
  - Hi-SA2-review-20261213T103522Z-yaml
  - Hi-SA2-review-20261213T103522Z-md
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: reviews/structured/20261213T103522Z-hisa2-independent/review.yaml
    role: Immutable authoritative observation; corrections require a new linked review,
      never an edit or regeneration
  acceptance_checks:
  - Corrected medium anchor names Strains, reagents, and medium, paragraph 2 for formulation.
  - Corrected broth-assay anchor names Metabolite extraction and quantification, paragraph
    1; later mitochondrial assays remain separate.
  - Both affected target IDs and exact initial review/F1 lineage are retained under
    hisa2-review-primary-heading-locators and issue 23.
  - Original YAML/Markdown hashes remain unchanged; canonical validate/save/check
    pass for the appended clarification.
limitations:
- Metadata-only audit; scientific_review is false. Original scientific claims, numerical
  results, sampling schedule, source workbooks and historical gates are not reassessed.
- The publisher browser endpoint failed; anonymous NLM primary XML succeeded with
  the reported hash. No source file or library operation was performed.
- This finding concerns only original review locators. It neither resolves nor replaces
  the independently tracked scientific-record findings under issue 23.
- Structural helper results do not establish scientific support or authorize changes
  to original artifacts.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T103522Z-hisa2-independent
  relationship: Original scientific review retained intact; this distinct metadata
    audit identifies two primary-heading aliases in its YAML and Markdown.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/23
- https://www.nature.com/articles/s41467-023-44245-4
- https://pmc-oa-opendata.s3.amazonaws.com/PMC10733433.1/PMC10733433.1.xml
tags:
- independent-artifact-audit
- append-only-correction
- not-scientific-review
- source-locators
```
