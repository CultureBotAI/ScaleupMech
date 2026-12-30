# RH6829 cholesterol comparison category: bounded independent issue-31 resolution

- Review: 20261213T133020Z-rh6829-comparison-category-resolved
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T13:28:39.647080Z
- Finished UTC: 2026-12-13T13:30:20.459481Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The exact issue-31 F1 is resolved. The glucose-fed 50 L comparison now selects SOURCE_REPORTED_DIFFERENT, matching the source-reported higher cholesterol endpoint. Its matched-condition basis, all three measurement links, all five complete quantities, medium-label uncertainty and separate cofeed arm remain unchanged. This is a scoped successor, not a new full-record verdict.

## Scope And Provenance

Bounded independent successor for comparisons[0].comparability. The initial target and full affected field scope are preserved. Complete-object comparisons establish change integrity, not renewed scientific support for every unchanged field.

Selection: Exact corrected canonical SHA-256 c0ec890588050ee494bdb78ab40562c5e959ed1926a2408b779ef6bc74d434d0 at held base c2653d4db582cb0083f41f7622a02a12f54edd90, resolving 20261213T131241Z-rh6829-comparison-category-initial/F1.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base c2653d4db582cb0083f41f7622a02a12f54edd90.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml | maintained | RH6829 glucose-fed cholesterol comparison category, issue 31 |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent bounded primary-source recheck | passed | True | ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | Freshly reread the full Results subsection sec15, Figure 5 caption and article-specific permissions. The 330.11 mg/l glucose-fed 50 L endpoint is explicitly 9.05% higher than 302.72 mg/l at 5 L under the source-described same conditions. The earlier same-session actual Figure 5 inspection is reused transparently; no new graphic digitization is claimed. |
| Exact corrected scope and append-only provenance | passed | True | ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | Only comparisons[0].comparability changed scientifically. All five complete quantity objects and all remaining scientific fields are identical to the initial Git bytes, including all three measurement links (two absolute titers and the reported relative difference), the matched-condition comparison basis and the glucose-only versus citric-acid cofeed distinction. One authentic EDIT appended; predecessor immutable. |
| Native schema, references and history validation | passed | True | ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | Reviewer actual execution validated 36 current records. |
| Fresh full native integration gate | passed | True | ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | Root actual exit 0; reviewer-inspected log: 36 records, 231 passed, 3 skipped, 7 subtests passed in 20.68 s. |
| Fresh governed-artifact gate | passed | True | ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol | Root actual exit 0; reviewer-inspected log confirms all 22 artifacts match. |

## Scientific And Domain Assessments

### Endpoint-specific comparison categories

evidence: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol.

Freshly reread the full Results subsection sec15, Figure 5 caption and article-specific permissions. The 330.11 mg/l glucose-fed 50 L endpoint is explicitly 9.05% higher than 302.72 mg/l at 5 L under the source-described same conditions. The earlier same-session actual Figure 5 inspection is reused transparently; no new graphic digitization is claimed.

### Preserved quantities, comparison context and exact finding lineage

scope: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol.

Only comparisons[0].comparability changed scientifically. All five complete quantity objects and all remaining scientific fields are identical to the initial Git bytes, including all three measurement links (two absolute titers and the reported relative difference), the matched-condition comparison basis and the glucose-only versus citric-acid cofeed distinction. The exact initial F1 is resolved while all old reviews remain immutable.

## Findings

### F1: Comparison selector omits the source-reported higher cholesterol endpoint

minor / resolved / confirmed; issue key: rh6829-glucose-titer-comparison-category.

The exact issue-31 F1 is resolved. The glucose-fed 50 L comparison now selects SOURCE_REPORTED_DIFFERENT, matching the source-reported higher cholesterol endpoint. Its matched-condition basis, all three measurement links, all five complete quantities, medium-label uncertainty and separate cofeed arm remain unchanged. This is a scoped successor, not a new full-record verdict.

Disposition: Freshly reread the full Results subsection sec15, Figure 5 caption and article-specific permissions. The 330.11 mg/l glucose-fed 50 L endpoint is explicitly 9.05% higher than 302.72 mg/l at 5 L under the source-described same conditions. The earlier same-session actual Figure 5 inspection is reused transparently; no new graphic digitization is claimed. Only comparisons[0].comparability changed scientifically. All five complete quantity objects and all remaining scientific fields are identical to the initial Git bytes, including all three measurement links (two absolute titers and the reported relative difference), the matched-condition comparison basis and the glucose-only versus citric-acid cofeed distinction. Fresh native validation and attributed root full/vendored gates passed.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-direction | https://doi.org/10.4014/jmb.2106.06026; Results and Discussion, Batch and Fed-Batch Fermentation in 5-L &amp; 50-L Bioreactors, PMC9628975 sec15, first direct paragraph: Figure 5C and Figure 5E sentences | supports | The authors report 302.72 mg/l for glucose-fed 5 L and 330.11 mg/l for glucose-fed 50 L, explicitly describing the latter as 9.05% higher under the same conditions. Their favorable assessment of the process supplies a basis for comparison; the reported endpoint direction is higher. No new percentage is calculated and no significance or volume-only causation is inferred. |
| actual-figure | https://pmc-oa-opendata.s3.amazonaws.com/PMC9628975.1/jmb-32-9-1178-f5.jpg; Actual Figure 5, especially panel E legend and glucose-fed 5-L/50-L trajectories; panels C/D and source F5 caption for glucose-only versus citric-acid cofeed scope | supports | Reused same-session initial visual inspection, not a new image acquisition. Actual source Figure 5 was viewed in memory: 151320 source bytes, SHA-256 b79e740f84af0a0232ba98d162e5d997f1e153b19edbed051192d830bb9ef016. Panel E identifies separate batch 5-L, fed-batch 5-L and fed-batch 50-L trajectories and supports the stated direction. Caption C/E specifies glucose feeding; D is the separate glucose-plus-citric-acid intervention. No point, time or uncertainty was digitized. |
| primary-version | https://pmc.ncbi.nlm.nih.gov/articles/PMC9628975/; Article title/DOI, permissions block with CC BY 4.0 link, Strain and Media sec3, reactor Methods sec7–sec8, sec15 and F5 caption | context_only | Existing original XML read directly outside the repository: 54889 bytes, SHA-256 d6109ae02ef68e6227cde84eb063686e48bca2f012cacb0c1810b9843dd1f76d. It identifies RH6829 and distinguishes the cofeed intervention. Medium-label and physical-control limits remain; this bounded review does not reapprove every source or record claim. Article permissions explicitly link CC BY 4.0. |
| corrected-fields | data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml; comparisons[0].comparability | supports | Fresh helper inspection identifies corrected canonical SHA-256 c0ec890588050ee494bdb78ab40562c5e959ed1926a2408b779ef6bc74d434d0. Only comparisons[0].comparability changed scientifically. All five complete quantity objects and all remaining scientific fields are identical to the initial Git bytes, including all three measurement links (two absolute titers and the reported relative difference), the matched-condition comparison basis and the glucose-only versus citric-acid cofeed distinction. |
| delta-history | history/records/saccharomyces-cerevisiae-rh6829-cholesterol/2026-12-13T131855Z-codex-researcher-80e73b.yaml; Complete appended EDIT sidecar; comparison to HEAD initial bytes and old curation_history | supports | Reviewer independently compared the full parsed scientific objects to Git HEAD, whose record SHA-256 is 0dc97254f8e6decc1f0cb3e3e1fc5fae793e55baa9613058fc5bb4fa61472370. Exact scientific delta: comparisons[0].comparability. All 5 complete quantity objects are unchanged. Prior history entries remain identical and one authentic root EDIT is appended, consistent with the inspected native apply proof. |
| predecessor | reviews/structured/20261213T131241Z-rh6829-comparison-category-initial/review.yaml; Exact initial F1, affected target/field paths, issue key and external issue; immutable YAML and rendered Markdown | supports | The successor retains the complete initial F1 scope and links its exact review/finding identity. Initial YAML SHA-256 4a79cc49a01060c1846ea7fecd0c81047353edaca478f37fca2bd1d638eba676; Markdown SHA-256 f4ac08dbffd4f0ce9ab22c5cc9479456d4dc3b81bb33ec7a3b6bb53d0d3b74c4. Earlier clean reviews remain historical context and are not invented finding predecessors. |
| native-check | .temp/oa-20261213/rh6829-category-resolved-native.log; Reviewer actual execution of .venv/bin/scaleupmech validate after fresh inspect | supports | Actual exit 0; 36 current records validated. Log SHA-256 070e6a167201d513a9ecd77a4356f4b240a19eedee97444e821bac58ac624ac9. This deterministic validation is not scientific approval of unreviewed fields. |
| root-gates | .temp/oa-20261213/thirty-six-selectors-corrected-gates-receipt.json; Root actual terminal exits and reviewer-inspected full/vendored logs after all three selector EDITs | supports | Root executed just check and just check-vendored; reviewer independently inspected the logs and verified their receipt hashes. Full gate validated 36 records, with 231 passed, 3 skipped and 7 subtests passed in 20.68 s; 22 governed artifacts matched. Full log SHA-256 99866730308d3d5fbb638bf9eb27b62c4ca4a2be081ea33ab801fc2ff0bd7377; vendored b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6. These are attributed root executions, not reviewer executions. |

## Limits And Additional Notes

- Partial scientific successor only; passing this exact finding does not constitute a new full-record or full-publication assessment.
- The source-reported direction is not a significance test or proof of an isolated volume effect. The medium-label inconsistency and physical-control limits remain.
- The actual Figure 5 inspection occurred during the same-session initial review; this successor freshly reread prose and caption and did not re-download or digitize the image.
- The schema enumerates both categories without a statistical threshold; the assessment follows explicit primary endpoint judgments and the existing corpus convention.
- No scientific record, history, original review, Git state or library entry was altered by this reviewer. Root integration executions are attributed explicitly.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T133020Z-rh6829-comparison-category-resolved
kind: record
repository: CultureBotAI/ScaleupMech
title: 'RH6829 cholesterol comparison category: bounded independent issue-31 resolution'
started_at: '2026-12-13T13:28:39.647080Z'
finished_at: '2026-12-13T13:30:20.459481Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The fungal agent authored the scientific record and root authored
    the native selector correction. This reviewer authored the earlier independent
    scientific observations, including the exact initial F1, but did not author or
    edit the scientific record. Its earlier assessments missed the selector inconsistency;
    they remain immutable. This successor freshly inspects the corrected record, independently
    rereads the bounded primary evidence and verifies the complete delta and history.
    It does not claim another full-record scientific review.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The exact issue-31 F1 is resolved. The glucose-fed 50 L comparison now selects
  SOURCE_REPORTED_DIFFERENT, matching the source-reported higher cholesterol endpoint.
  Its matched-condition basis, all three measurement links, all five complete quantities,
  medium-label uncertainty and separate cofeed arm remain unchanged. This is a scoped
  successor, not a new full-record verdict.
source:
  git_revision: c2653d4db582cb0083f41f7622a02a12f54edd90
  state: working_tree
  inputs:
  - path: data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml
    sha256: c0ec890588050ee494bdb78ab40562c5e959ed1926a2408b779ef6bc74d434d0
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: history/records/saccharomyces-cerevisiae-rh6829-cholesterol/2026-12-13T131855Z-codex-researcher-80e73b.yaml
    sha256: f6fa97370b2150d7f1a65d3eb277d76d6d05c8c5c95a7de6e11215e336112028
    role: context
  - path: reviews/structured/20261213T131241Z-rh6829-comparison-category-initial/review.md
    sha256: f4ac08dbffd4f0ce9ab22c5cc9479456d4dc3b81bb33ec7a3b6bb53d0d3b74c4
    role: context
  - path: reviews/structured/20261213T131241Z-rh6829-comparison-category-initial/review.yaml
    sha256: 4a79cc49a01060c1846ea7fecd0c81047353edaca478f37fca2bd1d638eba676
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Bounded independent successor for comparisons[0].comparability. The
    initial target and full affected field scope are preserved. Complete-object comparisons
    establish change integrity, not renewed scientific support for every unchanged
    field.
  selection: Exact corrected canonical SHA-256 c0ec890588050ee494bdb78ab40562c5e959ed1926a2408b779ef6bc74d434d0
    at held base c2653d4db582cb0083f41f7622a02a12f54edd90, resolving 20261213T131241Z-rh6829-comparison-category-initial/F1.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  exclusions:
  - target: Remaining record claims and all other corpus records
    reason: Read as context where needed; no new full-record or corpus scientific
      verdict.
  - target: New statistical calculations, equivalence claims, causal scale isolation
      and graphic digitization
    reason: The correction preserves explicit source endpoint judgments and existing
      limitations only.
targets:
- target_id: ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  path: data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml
  label: RH6829 glucose-fed cholesterol comparison category, issue 31
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: source-recheck
  name: Independent bounded primary-source recheck
  status: passed
  required: true
  summary: Freshly reread the full Results subsection sec15, Figure 5 caption and
    article-specific permissions. The 330.11 mg/l glucose-fed 50 L endpoint is explicitly
    9.05% higher than 302.72 mg/l at 5 L under the source-described same conditions.
    The earlier same-session actual Figure 5 inspection is reused transparently; no
    new graphic digitization is claimed.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - source-direction
  - actual-figure
  - primary-version
- check_id: exact-delta
  name: Exact corrected scope and append-only provenance
  status: passed
  required: true
  summary: Only comparisons[0].comparability changed scientifically. All five complete
    quantity objects and all remaining scientific fields are identical to the initial
    Git bytes, including all three measurement links (two absolute titers and the
    reported relative difference), the matched-condition comparison basis and the
    glucose-only versus citric-acid cofeed distinction. One authentic EDIT appended;
    predecessor immutable.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - corrected-fields
  - delta-history
  - predecessor
- check_id: native-validation
  name: Native schema, references and history validation
  status: passed
  required: true
  command: .venv/bin/scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: Reviewer actual execution validated 36 current records.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - native-check
- check_id: full-gate
  name: Fresh full native integration gate
  status: passed
  required: true
  command: just check
  exit_code: 0
  expected_exit_code: 0
  summary: 'Root actual exit 0; reviewer-inspected log: 36 records, 231 passed, 3
    skipped, 7 subtests passed in 20.68 s.'
  scope_note: Root execution with reviewer receipt/hash/log inspection.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - root-gates
- check_id: vendored-gate
  name: Fresh governed-artifact gate
  status: passed
  required: true
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit 0; reviewer-inspected log confirms all 22 artifacts match.
  scope_note: Root execution with reviewer receipt/hash/log inspection.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - root-gates
evidence:
- evidence_id: source-direction
  kind: primary_source
  reference: https://doi.org/10.4014/jmb.2106.06026
  locator: 'Results and Discussion, Batch and Fed-Batch Fermentation in 5-L & 50-L
    Bioreactors, PMC9628975 sec15, first direct paragraph: Figure 5C and Figure 5E
    sentences'
  accessed_at: '2026-12-13T13:28:57.739436Z'
  support: supports
  summary: The authors report 302.72 mg/l for glucose-fed 5 L and 330.11 mg/l for
    glucose-fed 50 L, explicitly describing the latter as 9.05% higher under the same
    conditions. Their favorable assessment of the process supplies a basis for comparison;
    the reported endpoint direction is higher. No new percentage is calculated and
    no significance or volume-only causation is inferred.
- evidence_id: actual-figure
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC9628975.1/jmb-32-9-1178-f5.jpg
  locator: Actual Figure 5, especially panel E legend and glucose-fed 5-L/50-L trajectories;
    panels C/D and source F5 caption for glucose-only versus citric-acid cofeed scope
  accessed_at: '2026-12-13T13:07:47.816535Z'
  support: supports
  summary: 'Reused same-session initial visual inspection, not a new image acquisition.
    Actual source Figure 5 was viewed in memory: 151320 source bytes, SHA-256 b79e740f84af0a0232ba98d162e5d997f1e153b19edbed051192d830bb9ef016.
    Panel E identifies separate batch 5-L, fed-batch 5-L and fed-batch 50-L trajectories
    and supports the stated direction. Caption C/E specifies glucose feeding; D is
    the separate glucose-plus-citric-acid intervention. No point, time or uncertainty
    was digitized.'
- evidence_id: primary-version
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC9628975/
  locator: Article title/DOI, permissions block with CC BY 4.0 link, Strain and Media
    sec3, reactor Methods sec7–sec8, sec15 and F5 caption
  accessed_at: '2026-12-13T13:28:57.739436Z'
  support: context_only
  summary: 'Existing original XML read directly outside the repository: 54889 bytes,
    SHA-256 d6109ae02ef68e6227cde84eb063686e48bca2f012cacb0c1810b9843dd1f76d. It identifies
    RH6829 and distinguishes the cofeed intervention. Medium-label and physical-control
    limits remain; this bounded review does not reapprove every source or record claim.
    Article permissions explicitly link CC BY 4.0.'
- evidence_id: corrected-fields
  kind: record_content
  reference: data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml
  locator: comparisons[0].comparability
  accessed_at: '2026-12-13T13:30:20.459481Z'
  support: supports
  summary: Fresh helper inspection identifies corrected canonical SHA-256 c0ec890588050ee494bdb78ab40562c5e959ed1926a2408b779ef6bc74d434d0.
    Only comparisons[0].comparability changed scientifically. All five complete quantity
    objects and all remaining scientific fields are identical to the initial Git bytes,
    including all three measurement links (two absolute titers and the reported relative
    difference), the matched-condition comparison basis and the glucose-only versus
    citric-acid cofeed distinction.
- evidence_id: delta-history
  kind: record_content
  reference: history/records/saccharomyces-cerevisiae-rh6829-cholesterol/2026-12-13T131855Z-codex-researcher-80e73b.yaml
  locator: Complete appended EDIT sidecar; comparison to HEAD initial bytes and old
    curation_history
  accessed_at: '2026-12-13T13:30:20.459481Z'
  support: supports
  summary: 'Reviewer independently compared the full parsed scientific objects to
    Git HEAD, whose record SHA-256 is 0dc97254f8e6decc1f0cb3e3e1fc5fae793e55baa9613058fc5bb4fa61472370.
    Exact scientific delta: comparisons[0].comparability. All 5 complete quantity
    objects are unchanged. Prior history entries remain identical and one authentic
    root EDIT is appended, consistent with the inspected native apply proof.'
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261213T131241Z-rh6829-comparison-category-initial/review.yaml
  locator: Exact initial F1, affected target/field paths, issue key and external issue;
    immutable YAML and rendered Markdown
  accessed_at: '2026-12-13T13:30:20.459481Z'
  support: supports
  summary: The successor retains the complete initial F1 scope and links its exact
    review/finding identity. Initial YAML SHA-256 4a79cc49a01060c1846ea7fecd0c81047353edaca478f37fca2bd1d638eba676;
    Markdown SHA-256 f4ac08dbffd4f0ce9ab22c5cc9479456d4dc3b81bb33ec7a3b6bb53d0d3b74c4.
    Earlier clean reviews remain historical context and are not invented finding predecessors.
- evidence_id: native-check
  kind: validation
  reference: .temp/oa-20261213/rh6829-category-resolved-native.log
  locator: Reviewer actual execution of .venv/bin/scaleupmech validate after fresh
    inspect
  accessed_at: '2026-12-13T13:30:20.459481Z'
  support: supports
  summary: Actual exit 0; 36 current records validated. Log SHA-256 070e6a167201d513a9ecd77a4356f4b240a19eedee97444e821bac58ac624ac9.
    This deterministic validation is not scientific approval of unreviewed fields.
- evidence_id: root-gates
  kind: validation
  reference: .temp/oa-20261213/thirty-six-selectors-corrected-gates-receipt.json
  locator: Root actual terminal exits and reviewer-inspected full/vendored logs after
    all three selector EDITs
  accessed_at: '2026-12-13T13:30:20.459481Z'
  support: supports
  summary: Root executed just check and just check-vendored; reviewer independently
    inspected the logs and verified their receipt hashes. Full gate validated 36 records,
    with 231 passed, 3 skipped and 7 subtests passed in 20.68 s; 22 governed artifacts
    matched. Full log SHA-256 99866730308d3d5fbb638bf9eb27b62c4ca4a2be081ea33ab801fc2ff0bd7377;
    vendored b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6. These
    are attributed root executions, not reviewer executions.
assessments:
- assessment_id: source-aligned-selectors
  area: evidence
  topic: Endpoint-specific comparison categories
  outcome: supported
  summary: Freshly reread the full Results subsection sec15, Figure 5 caption and
    article-specific permissions. The 330.11 mg/l glucose-fed 50 L endpoint is explicitly
    9.05% higher than 302.72 mg/l at 5 L under the source-described same conditions.
    The earlier same-session actual Figure 5 inspection is reused transparently; no
    new graphic digitization is claimed.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - source-direction
  - actual-figure
  - primary-version
  - corrected-fields
- assessment_id: scope-and-provenance
  area: scope
  topic: Preserved quantities, comparison context and exact finding lineage
  outcome: supported
  summary: Only comparisons[0].comparability changed scientifically. All five complete
    quantity objects and all remaining scientific fields are identical to the initial
    Git bytes, including all three measurement links (two absolute titers and the
    reported relative difference), the matched-condition comparison basis and the
    glucose-only versus citric-acid cofeed distinction. The exact initial F1 is resolved
    while all old reviews remain immutable.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  evidence_ids:
  - corrected-fields
  - delta-history
  - predecessor
  - native-check
  - root-gates
findings:
- finding_id: F1
  issue_key: rh6829-glucose-titer-comparison-category
  category: consistency
  severity: minor
  status: resolved
  certainty: confirmed
  title: Comparison selector omits the source-reported higher cholesterol endpoint
  description: The exact issue-31 F1 is resolved. The glucose-fed 50 L comparison
    now selects SOURCE_REPORTED_DIFFERENT, matching the source-reported higher cholesterol
    endpoint. Its matched-condition basis, all three measurement links, all five complete
    quantities, medium-label uncertainty and separate cofeed arm remain unchanged.
    This is a scoped successor, not a new full-record verdict.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-rh6829-cholesterol
  field_paths:
  - comparisons[0].comparability
  evidence_ids:
  - source-direction
  - actual-figure
  - primary-version
  - corrected-fields
  - delta-history
  - predecessor
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/saccharomyces-cerevisiae-rh6829-cholesterol.yaml
    role: Native scientific record maintained through just new-history
  rule_id: 'docs/record-review-profile.md: preserve the source-supported endpoint
    and comparability statement; current native corpus outcome-category convention'
  native_severity: minor
  normalization_reason: Non-blocking semantic/category inconsistency in one selector.
    Identity, reported numeric outcomes and comparison prose are already accurate
    within the inspected scope; the schema accepts both enumerated values.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/31
  disposition_reason: Freshly reread the full Results subsection sec15, Figure 5 caption
    and article-specific permissions. The 330.11 mg/l glucose-fed 50 L endpoint is
    explicitly 9.05% higher than 302.72 mg/l at 5 L under the source-described same
    conditions. The earlier same-session actual Figure 5 inspection is reused transparently;
    no new graphic digitization is claimed. Only comparisons[0].comparability changed
    scientifically. All five complete quantity objects and all remaining scientific
    fields are identical to the initial Git bytes, including all three measurement
    links (two absolute titers and the reported relative difference), the matched-condition
    comparison basis and the glucose-only versus citric-acid cofeed distinction. Fresh
    native validation and attributed root full/vendored gates passed.
  previous_occurrences:
  - repository: CultureBotAI/ScaleupMech
    review_id: 20261213T131241Z-rh6829-comparison-category-initial
    finding_id: F1
actions: []
limitations:
- Partial scientific successor only; passing this exact finding does not constitute
  a new full-record or full-publication assessment.
- The source-reported direction is not a significance test or proof of an isolated
  volume effect. The medium-label inconsistency and physical-control limits remain.
- The actual Figure 5 inspection occurred during the same-session initial review;
  this successor freshly reread prose and caption and did not re-download or digitize
  the image.
- The schema enumerates both categories without a statistical threshold; the assessment
  follows explicit primary endpoint judgments and the existing corpus convention.
- No scientific record, history, original review, Git state or library entry was altered
  by this reviewer. Root integration executions are attributed explicitly.
related_reviews:
- repository: CultureBotAI/ScaleupMech
  review_id: 20261213T131241Z-rh6829-comparison-category-initial
  relationship: Scoped successor independently resolves exact F1 with its stable issue
    key, external issue and all affected target/field scope retained. The initial
    bundle remains immutable.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/31
- https://doi.org/10.4014/jmb.2106.06026
- https://pmc-oa-opendata.s3.amazonaws.com/PMC9628975.1/jmb-32-9-1178-f5.jpg
tags:
- independent
- scientific-review
- partial-review
- issue-31
- resolved
- comparison-category
```
