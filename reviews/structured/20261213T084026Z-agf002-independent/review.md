# Independent source review of Chlorella vulgaris AGF002 industrial heterotrophic scale transfer

- Review: 20261213T084026Z-agf002-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T01:37:32Z
- Finished UTC: 2026-12-13T08:40:26Z
- Reviewer: Codex discover_bacterial review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The record faithfully represents AGF002 at the observed 200- and 5000-L industrial heterotrophic scales. All eight Table 2 values match their mean or maximum columns, calculated rates retain that evidence level, and statistical comparability is limited to the source's mean-column tests. Reactor volumes remain explicitly unclassified and the outdoor autotrophic stage remains separate. No curation defect was confirmed; source-reporting limitations remain explicit.

## Scope And Provenance

All fields of one canonical AGF002 record, including strain identity, both industrial culture conditions, eight measurements, two comparisons, source licensing, limitations, research gaps and native history.

Selection: The exact newly authored AGF002 record selected for independent adversarial source review before publication of its commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ce512aba6bfe343166ab03f97a97f320c07b48c5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer | data/scale_transfers/chlorella-vulgaris-agf002-heterotrophic-scale-transfer.yaml | maintained | Chlorella vulgaris AGF002 industrial heterotrophic scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary publication cross-check | passed | True | ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer | Read the article's primary XML, including all scientific Results/Methods, Table 2, Figure 4 caption, calculation equations and licence. Canonical science matched the already reviewed draft exactly; the native history was separately inspected. |
| Native lint, closed-schema/data/history validation and tests | passed | True | ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer | The root agent confirmed exit code 0 for the completed four-record run; the reviewer inspected the retained output: 231 passed, 3 skipped, 7 subtests passed. |
| Immutable governed artifact verification | passed | True | ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer | Root confirmed exit code 0, and the retained output verifies all 22 governed artifacts against the immutable claw pin. |

## Scientific And Domain Assessments

### Same reported organism and strain at both observed industrial scales

identity: supported. Targets: ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer.

AGF002 is directly supported by Figure 4A and Methods at both paired heterotrophic scales, with no inferred accession or taxonomy identifier.

### Reported reactor volume without invented liquid-volume category

representation: supported. Targets: ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer.

Both quantities preserve the source's 200-L and 5000-L reactor labels using REPORTED_VOLUME_UNSPECIFIED. Working, initial and final broth volumes are not inferred.

### Eight source-calculated mean and maximum rates

quantity: supported. Targets: ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer.

The four measurement categories remain distinct at each scale, their units and uncertainty literals match Table 2, and all are correctly typed REPORTED_CALCULATION. No new rate or ratio was computed.

### Source comparison applies to mean columns only

scope: supported. Targets: ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer.

Both comparisons reference actual condition/measurement IDs for the matching mean endpoints. Source-supported no-significant-difference statements are kept distinct from equivalence and from untested maxima.

### Medium and operational context with source limitations

evidence: supported. Targets: ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer.

The source explicitly carries the earlier heterotrophic-route conditions into both industrial fermenters; the record preserves this scope, separates nitrate medium description from ammonia pH control and acknowledges unresolved medium details.

### Industrial heterotrophic transfer excludes later outdoor stage

scope: supported. Targets: ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer.

The record does not mix the Figure 4B autotrophic endpoint, its different replicate count or later protein/chlorophyll results into the industrial-fermenter comparisons. No PISCES or economic equivalence is asserted.

### Primary citation, open licence and native curation history

provenance: supported. Targets: ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer.

The article's CC-BY-4.0 licence, direct citation and condition/measurement-specific locators are supported; the AI-authored native CREATE history and deterministic integrity checks are retained.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| strain-stages | https://doi.org/10.1038/s41598-019-50206-z; Materials and Methods: Microalgal growth and Cultivation in industrial fermenters; Results: Two-stage industrial cultivation; Figure 4A-B caption | supports | The primary source names Chlorella vulgaris AGF002 and explicitly identifies its 200- and 5000-L heterotrophic industrial fermenters in Figure 4A, n = 4. The 200-L culture seeds the 5000-L reactor; the later 100-m3 outdoor autotrophic stage appears separately in Figure 4B, n = 8. |
| rates | https://doi.org/10.1038/s41598-019-50206-z; Table 2, both rows and all four measurement columns | supports | The 200-L row reports mean productivity 27.54 ± 5.07 and maximum productivity 32.56 g L−1 d−1, mean growth rate 0.92 ± 0.11 and maximum growth rate 2.44 d−1. The 5000-L row reports 31.86 ± 2.87 and 34.82 g L−1 d−1, and 0.88 ± 0.26 and 2.32 d−1. All eight record values match, including the ± literals. The volume heading is Reactor volume (L), without a nominal-versus-working designation. |
| statistics | https://doi.org/10.1038/s41598-019-50206-z; Results: Two-stage industrial cultivation, first paragraph; Table 2 mean columns and footnote | supports | The source reports similar mean productivities and growth rates with p &gt; 0.05. Matching superscript a is present only on the mean-column values; the footnote defines same-column comparisons. No statistical-equivalence conclusion or comparison of maxima is supplied. |
| media-operation | https://doi.org/10.1038/s41598-019-50206-z; Materials and Methods: Microalgal growth, Heterotrophic route and Cultivation in industrial fermenters | supports | HM adds glucose to a local-water adaptation of Guillard F2 with source-reported C:N 6.7:1; nitrate is the stated nitrogen source in the base autotrophic medium. Both industrial fermenters explicitly use the previously described heterotrophic-route conditions: 28 °C, pH 6.5 with 24% w/w ammonia solution, glucose fed upon depletion, and approximately 1 vvm air with agitation adjusted to avoid oxygen limitation. Local-water adaptation and C:N denominator details remain unspecified. |
| calculations | https://doi.org/10.1038/s41598-019-50206-z; Materials and Methods: Growth estimation; Equations 1 and 2.2; Figure 4A caption | supports | Biomass productivity is calculated from dry-weight change over time, and heterotrophic growth rate from the logarithmic dry-weight ratio over time. Dry weight is measured through washed-sample filtration and drying, or an in-house optical-density correlation when that procedure is unavailable. Figure 4A specifies four replicates and SD, but Table 2 does not independently specify every mean/maximum aggregation interval or its ± convention. |
| rights | https://doi.org/10.1038/s41598-019-50206-z; Primary XML article permissions and copyright statement | supports | The primary article identifies © The Author(s) 2019 and explicitly grants Creative Commons Attribution 4.0 International rights; the record retains the citation and licence. |
| native-check | .temp/oa-20261213/check-batch2.log | supports | Completed four-record lint/validation/test output: 231 passed, 3 skipped and 7 subtests passed in 43.11 s. Root confirmed actual process 7387 exit code 0. |
| vendored-check | .temp/oa-20261213/check-vendored-batch2.log | supports | The completed output reports that 22 governed artifacts match the pinned claw revision. Root confirmed actual process 19082 exit code 0. |
| record-history | history/records/chlorella-vulgaris-agf002-heterotrophic-scale-transfer/2026-12-13T013531Z-codex-discover-yeast-fungal-3dd85e.yaml | supports | The canonical CREATE history identifies the AI curator and targets the correct native record. Its bytes were inspected and included in this review's source inputs. |

## Limits And Additional Notes

- The source does not resolve nominal vessel capacity versus working liquid volume for the paired industrial reactors; the record correctly leaves the kind unspecified.
- Table 2 does not separately define all uncertainty conventions or exact calculation/aggregation intervals for the mean and maximum statistics. Figure 4A's SD and replicate statement are not automatically assigned to each table statistic.
- The local-water adaptation of Guillard F2 and mass-versus-molar basis of C:N 6.7:1 are incompletely specified, and the record does not reconstruct them.
- The p &gt; 0.05 comparison is source-reported failure to detect differences between means, not proof of equivalence or a statistical test of the maxima.
- No figure values were digitized or new biological quantities calculated. This review checks the selected reported endpoints, not the paper's full economic or process-performance claims.
- Three tests were skipped in the completed native suite. Hosted checks for the eventual AGF002 commit and the user's merge decision remain separate gates.
- Primary XML was independently read through the anonymous Europe PMC endpoint. Shared-library publication is managed by root and is not certified by this scientific review.
- No gene-regulatory, transcriptomic or mechanistic claims require an iModulonDB cross-check for this record.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T084026Z-agf002-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent source review of Chlorella vulgaris AGF002 industrial heterotrophic
  scale transfer
started_at: '2026-12-13T01:37:32Z'
finished_at: '2026-12-13T08:40:26Z'
reviewer:
  identity: Codex discover_bacterial review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The record was drafted by the discover_yeast_fungal agent and
    applied by root. This reviewer did not author or edit the AGF002 record, independently
    read the primary publication, and reassessed the exact canonical bytes and history
    after inspection.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The record faithfully represents AGF002 at the observed 200- and 5000-L industrial
  heterotrophic scales. All eight Table 2 values match their mean or maximum columns,
  calculated rates retain that evidence level, and statistical comparability is limited
  to the source's mean-column tests. Reactor volumes remain explicitly unclassified
  and the outdoor autotrophic stage remains separate. No curation defect was confirmed;
  source-reporting limitations remain explicit.
source:
  git_revision: ce512aba6bfe343166ab03f97a97f320c07b48c5
  state: working_tree
  inputs:
  - path: data/scale_transfers/chlorella-vulgaris-agf002-heterotrophic-scale-transfer.yaml
    sha256: 4fde2da27d164a6decd9aa7af8fe1185eeb4e7e2117d75802f5b936a8aef95d9
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/chlorella-vulgaris-agf002-heterotrophic-scale-transfer/2026-12-13T013531Z-codex-discover-yeast-fungal-3dd85e.yaml
    sha256: 9e4ff08af8269d95b978db07fa1a487b7d004aaf5cc1644de772175fdc1040c5
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: All fields of one canonical AGF002 record, including strain identity,
    both industrial culture conditions, eight measurements, two comparisons, source
    licensing, limitations, research gaps and native history.
  selection: The exact newly authored AGF002 record selected for independent adversarial
    source review before publication of its commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer
  exclusions:
  - target: Other ScaleupMech records
    reason: Outside this single-record scientific verdict; native tests operate on
      the current four-record corpus.
  - target: The source's 5-L preliminary route and Figure 4B outdoor autotrophic production
      stage
    reason: Read to verify the boundary, but neither is asserted as an additional
      paired condition in this industrial heterotrophic record.
  - target: Economic and footprint claims in the source
    reason: Outside organism/strain scale-transfer evidence and not imported into
      this record.
targets:
- target_id: ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer
  path: data/scale_transfers/chlorella-vulgaris-agf002-heterotrophic-scale-transfer.yaml
  label: Chlorella vulgaris AGF002 industrial heterotrophic scale transfer
  record_class: ScaleTransferRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/chlorella-vulgaris-agf002-heterotrophic-scale-transfer.yaml
    role: Native record maintained through just new-history
checks:
- check_id: primary-source-review
  name: Independent primary publication cross-check
  status: passed
  required: true
  summary: Read the article's primary XML, including all scientific Results/Methods,
    Table 2, Figure 4 caption, calculation equations and licence. Canonical science
    matched the already reviewed draft exactly; the native history was separately
    inspected.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer
  evidence_ids:
  - strain-stages
  - rates
  - statistics
  - media-operation
  - calculations
  - rights
- check_id: native-full-check
  name: Native lint, closed-schema/data/history validation and tests
  status: passed
  required: true
  command: just check
  exit_code: 0
  expected_exit_code: 0
  summary: 'The root agent confirmed exit code 0 for the completed four-record run;
    the reviewer inspected the retained output: 231 passed, 3 skipped, 7 subtests
    passed.'
  target_ids:
  - ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer
  evidence_ids:
  - native-check
  scope_note: Root executed this check after the canonical AGF002 CREATE; this reviewer
    inspected the actual completed result. The deterministic check does not establish
    scientific truth.
- check_id: vendored-check
  name: Immutable governed artifact verification
  status: passed
  required: true
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
  summary: Root confirmed exit code 0, and the retained output verifies all 22 governed
    artifacts against the immutable claw pin.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer
  evidence_ids:
  - vendored-check
  scope_note: Executed by root; completed output independently inspected by this reviewer.
evidence:
- evidence_id: strain-stages
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-019-50206-z
  locator: 'Materials and Methods: Microalgal growth and Cultivation in industrial
    fermenters; Results: Two-stage industrial cultivation; Figure 4A-B caption'
  accessed_at: '2026-12-13T01:33:23Z'
  support: supports
  summary: The primary source names Chlorella vulgaris AGF002 and explicitly identifies
    its 200- and 5000-L heterotrophic industrial fermenters in Figure 4A, n = 4. The
    200-L culture seeds the 5000-L reactor; the later 100-m3 outdoor autotrophic stage
    appears separately in Figure 4B, n = 8.
- evidence_id: rates
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-019-50206-z
  locator: Table 2, both rows and all four measurement columns
  accessed_at: '2026-12-13T01:33:23Z'
  support: supports
  summary: The 200-L row reports mean productivity 27.54 ± 5.07 and maximum productivity
    32.56 g L−1 d−1, mean growth rate 0.92 ± 0.11 and maximum growth rate 2.44 d−1.
    The 5000-L row reports 31.86 ± 2.87 and 34.82 g L−1 d−1, and 0.88 ± 0.26 and 2.32
    d−1. All eight record values match, including the ± literals. The volume heading
    is Reactor volume (L), without a nominal-versus-working designation.
- evidence_id: statistics
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-019-50206-z
  locator: 'Results: Two-stage industrial cultivation, first paragraph; Table 2 mean
    columns and footnote'
  accessed_at: '2026-12-13T01:33:23Z'
  support: supports
  summary: The source reports similar mean productivities and growth rates with p
    > 0.05. Matching superscript a is present only on the mean-column values; the
    footnote defines same-column comparisons. No statistical-equivalence conclusion
    or comparison of maxima is supplied.
- evidence_id: media-operation
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-019-50206-z
  locator: 'Materials and Methods: Microalgal growth, Heterotrophic route and Cultivation
    in industrial fermenters'
  accessed_at: '2026-12-13T01:33:23Z'
  support: supports
  summary: 'HM adds glucose to a local-water adaptation of Guillard F2 with source-reported
    C:N 6.7:1; nitrate is the stated nitrogen source in the base autotrophic medium.
    Both industrial fermenters explicitly use the previously described heterotrophic-route
    conditions: 28 °C, pH 6.5 with 24% w/w ammonia solution, glucose fed upon depletion,
    and approximately 1 vvm air with agitation adjusted to avoid oxygen limitation.
    Local-water adaptation and C:N denominator details remain unspecified.'
- evidence_id: calculations
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-019-50206-z
  locator: 'Materials and Methods: Growth estimation; Equations 1 and 2.2; Figure
    4A caption'
  accessed_at: '2026-12-13T01:33:23Z'
  support: supports
  summary: Biomass productivity is calculated from dry-weight change over time, and
    heterotrophic growth rate from the logarithmic dry-weight ratio over time. Dry
    weight is measured through washed-sample filtration and drying, or an in-house
    optical-density correlation when that procedure is unavailable. Figure 4A specifies
    four replicates and SD, but Table 2 does not independently specify every mean/maximum
    aggregation interval or its ± convention.
- evidence_id: rights
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-019-50206-z
  locator: Primary XML article permissions and copyright statement
  accessed_at: '2026-12-13T01:33:23Z'
  support: supports
  summary: The primary article identifies © The Author(s) 2019 and explicitly grants
    Creative Commons Attribution 4.0 International rights; the record retains the
    citation and licence.
- evidence_id: native-check
  kind: validation
  reference: .temp/oa-20261213/check-batch2.log
  accessed_at: '2026-12-13T08:40:26Z'
  support: supports
  summary: 'Completed four-record lint/validation/test output: 231 passed, 3 skipped
    and 7 subtests passed in 43.11 s. Root confirmed actual process 7387 exit code
    0.'
- evidence_id: vendored-check
  kind: validation
  reference: .temp/oa-20261213/check-vendored-batch2.log
  accessed_at: '2026-12-13T08:40:26Z'
  support: supports
  summary: The completed output reports that 22 governed artifacts match the pinned
    claw revision. Root confirmed actual process 19082 exit code 0.
- evidence_id: record-history
  kind: record_content
  reference: history/records/chlorella-vulgaris-agf002-heterotrophic-scale-transfer/2026-12-13T013531Z-codex-discover-yeast-fungal-3dd85e.yaml
  accessed_at: '2026-12-13T08:40:26Z'
  support: supports
  summary: The canonical CREATE history identifies the AI curator and targets the
    correct native record. Its bytes were inspected and included in this review's
    source inputs.
assessments:
- assessment_id: identity
  area: identity
  topic: Same reported organism and strain at both observed industrial scales
  outcome: supported
  summary: AGF002 is directly supported by Figure 4A and Methods at both paired heterotrophic
    scales, with no inferred accession or taxonomy identifier.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer
  evidence_ids:
  - strain-stages
- assessment_id: volumes
  area: representation
  topic: Reported reactor volume without invented liquid-volume category
  outcome: supported
  summary: Both quantities preserve the source's 200-L and 5000-L reactor labels using
    REPORTED_VOLUME_UNSPECIFIED. Working, initial and final broth volumes are not
    inferred.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer
  evidence_ids:
  - rates
  - strain-stages
- assessment_id: rates
  area: quantity
  topic: Eight source-calculated mean and maximum rates
  outcome: supported
  summary: The four measurement categories remain distinct at each scale, their units
    and uncertainty literals match Table 2, and all are correctly typed REPORTED_CALCULATION.
    No new rate or ratio was computed.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer
  evidence_ids:
  - rates
  - calculations
- assessment_id: comparability
  area: scope
  topic: Source comparison applies to mean columns only
  outcome: supported
  summary: Both comparisons reference actual condition/measurement IDs for the matching
    mean endpoints. Source-supported no-significant-difference statements are kept
    distinct from equivalence and from untested maxima.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer
  evidence_ids:
  - statistics
  - rates
- assessment_id: culture-context
  area: evidence
  topic: Medium and operational context with source limitations
  outcome: supported
  summary: The source explicitly carries the earlier heterotrophic-route conditions
    into both industrial fermenters; the record preserves this scope, separates nitrate
    medium description from ammonia pH control and acknowledges unresolved medium
    details.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer
  evidence_ids:
  - media-operation
- assessment_id: stage-boundary
  area: scope
  topic: Industrial heterotrophic transfer excludes later outdoor stage
  outcome: supported
  summary: The record does not mix the Figure 4B autotrophic endpoint, its different
    replicate count or later protein/chlorophyll results into the industrial-fermenter
    comparisons. No PISCES or economic equivalence is asserted.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer
  evidence_ids:
  - strain-stages
- assessment_id: provenance
  area: provenance
  topic: Primary citation, open licence and native curation history
  outcome: supported
  summary: The article's CC-BY-4.0 licence, direct citation and condition/measurement-specific
    locators are supported; the AI-authored native CREATE history and deterministic
    integrity checks are retained.
  target_ids:
  - ScaleupMech:chlorella-vulgaris-agf002-heterotrophic-scale-transfer
  evidence_ids:
  - rights
  - record-history
  - native-check
  - vendored-check
findings: []
actions: []
limitations:
- The source does not resolve nominal vessel capacity versus working liquid volume
  for the paired industrial reactors; the record correctly leaves the kind unspecified.
- Table 2 does not separately define all uncertainty conventions or exact calculation/aggregation
  intervals for the mean and maximum statistics. Figure 4A's SD and replicate statement
  are not automatically assigned to each table statistic.
- The local-water adaptation of Guillard F2 and mass-versus-molar basis of C:N 6.7:1
  are incompletely specified, and the record does not reconstruct them.
- The p > 0.05 comparison is source-reported failure to detect differences between
  means, not proof of equivalence or a statistical test of the maxima.
- No figure values were digitized or new biological quantities calculated. This review
  checks the selected reported endpoints, not the paper's full economic or process-performance
  claims.
- Three tests were skipped in the completed native suite. Hosted checks for the eventual
  AGF002 commit and the user's merge decision remain separate gates.
- Primary XML was independently read through the anonymous Europe PMC endpoint. Shared-library
  publication is managed by root and is not certified by this scientific review.
- No gene-regulatory, transcriptomic or mechanistic claims require an iModulonDB cross-check
  for this record.
links:
- https://doi.org/10.1038/s41598-019-50206-z
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6763493/fullTextXML
tags:
- independent
- open-access
- microalgae
- scale-transfer
```
