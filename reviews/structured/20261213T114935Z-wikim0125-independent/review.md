# Independent scientific review of Lactiplantibacillus plantarum WiKim0125 scale transfer

- Review: 20261213T114935Z-wikim0125-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T11:48:11.583289Z
- Finished UTC: 2026-12-13T11:49:35.858480Z
- Reviewer: Codex discover_yeast_fungal review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

No confirmed curation defect in the named canonical record. Eight quantities preserve unclassified fermenter-scale labels, prepared medium amounts and the four exact Figure 4 24-hour concentrations. Source qualitative similarity remains separate from early kinetic differences, missing replication and physical controls. Preculture scope, recipe/graphic glucose inconsistency and PDF-versus-HTML licence versions remain explicit. Reviewer native validation and attributed root integration gates passed for the held 28-record working tree.

## Scope And Provenance

Entire maintained record and sole CREATE sidecar: eight quantities, two actual cultures, both observed-transfer comparisons, all 18 distinct evidence entries and repeated attachments, limits and exclusions. Independent source coverage includes full seven-page Korean PDF and actual Figure 4.

Selection: Exact requested target at held Git base f9c9249f449fdc66baa516df4e6a51fccc4d7391, canonical SHA256 6e91ff776e38a65d403039428f46b5f24720fa244c2e9cf2d55ab1aaca12daa5; no sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f9c9249f449fdc66baa516df4e6a51fccc4d7391.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer | data/scale_transfers/lactiplantibacillus-plantarum-wikim0125-scale-transfer.yaml | maintained | Lactiplantibacillus plantarum WiKim0125 viable cells and lactic acid scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary support for the retained cultivation evidence | passed | True | ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer | Full applied science matches the independent private source assessment, including all eight quantities, Figure 4 panel assignment, assays, comparisons and explicit source conflicts. |
| Exact scientific continuity and native CREATE inspection | passed | True | ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer | Requested canonical, draft and private-review hashes match; only the native CREATE event was added. Target, timestamp, action and actor agree with its sidecar. |
| Reviewer current-corpus native validation | passed | True | ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer | Actual reviewer exit 0; 28 records validated. |
| Root full integration gate | passed | True | ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer | Actual root exit 0; lint, 28 records, 231 passed, 3 skipped, 7 subtests in 21.00 s. |
| Root governed-artifact gate | passed | True | ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer | Actual root exit 0; 22 governed artifacts match the pin. |

## Scientific And Domain Assessments

### Identity and actual cultivation

evidence: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer.

The primary source explicitly uses Lactiplantibacillus plantarum WiKim0125 isolated from cabbage kimchi bought at a Gwangju traditional market. Both selected experiments belong to that strain. No accession, genotype or external taxonomy mapping is fabricated, and no cited comparator is substituted.

### Four volume quantities

evidence: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer.

The source gives 5 L and 50 L fermenter-scale labels and 3 L and 30 L prepared medium amounts. Retaining the vessel labels as REPORTED_VOLUME_UNSPECIFIED is appropriately conservative. INITIAL_MEDIUM_VOLUME captures the medium charge without assigning working, final or post-inoculation broth amounts. No sums or conversions were introduced.

### Seed versus production stage

evidence: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer.

The Korean pilot sentence describes WiKim0125 precultured in 300 and 30 mL sterile MRS broth for the 50 and 5 L arms. It does not unambiguously specify the physically transferred volume. The separate 1% (v/v) protocol is not used to calculate an absolute transferred dose. Keeping these amounts as preceding-stage context without a production inoculum quantity is supported.

### Exact four observations and arm assignment

evidence: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer.

The Korean Results lists 50 L before 5 L: viable concentrations 6.2 and 6.4×10⁹ CFU/mL, and lactic acid 24.0 and 23.3 g/L, at 24 h. Figure 4A is 5 L and 4B is 50 L. All four draft literals, numeric transcriptions, units and condition assignments match. These are reported culture observations rather than model predictions or graph-derived estimates.

### Endpoint identity and assay

evidence: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer.

Viable counts use dilution, MRS agar and 48 h cultivation. BIOMASS is bounded to viable cell concentration in CFU/mL, without turning it into dry mass. Culture filtration through 0.22 μm precedes HPLC organic-acid analysis with the source UV-vis detector/Aminex column description. The lactic acid TITER is a filtered-culture concentration; no stereochemistry, recovery fraction or substrate denominator is invented.

### Medium, controls and source discrepancy

evidence: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer.

Glucose 2%, yeast extract 3% and the four basal salt percentages match the primary text. Source selection of anaerobic 30°C cultivation and the pilot same-composition/same-condition assertion are supported. Percent conventions and salt hydration are not inferred. Actual Figure 4 starts its glucose markers at the printed 30-g/L tick; the record preserves that discrepancy without converting percentages, replacing the recipe or creating a substrate quantity. The absence of specified physical control trajectories remains explicit.

### Sampling and uncertainty

evidence: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer.

Figure 4 shows markers at 0, 3, 6, 9, 12 and 24 h and no visible error bars. Neither its caption nor selected prose defines numeric uncertainty, replicate count or a between-scale significance test. The record correctly limits missing-uncertainty statements to the retained arms; other optimization/downstream graphics have error bars and do not supply uncertainty for Figure 4. No maximum is inferred from a connecting curve.

### Qualitative source comparison

evidence: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer.

The source explicitly reports slower earlier kinetics at 50 L but similar 24-hour cultivation results. Both OBSERVED_TRANSFER comparisons use the same actual strain, selected medium/conditions, time and matching endpoint assays. SOURCE_REPORTED_COMPARABLE remains qualitative and does not assert a statistical equivalence test, identical trajectories, independent replication or a scale-only causal explanation.

### Excluded outcomes

evidence: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer.

The earlier 5-L optimized-versus-MRS values and 38.6%/19.4% gains are separate medium comparisons. They are not substituted for the Figure 4 5-L arm or attributed to scale-up. Gas/temperature screening, downstream powder viability, product-recovery claims, mechanisms and economic/process models remain outside the selected outcomes.

### Source-version licences and full primary coverage

provenance: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer.

The title/DOI/strain identity is verified, and HTML BY-NC 4.0 versus PDF BY-NC 3.0 is accurately preserved by source version. All seven PDF pages and actual Figure 4 support the declared source coverage.

### Exact science, citations and authentic CREATE

consistency: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer.

The full applied scientific record equals the independently reviewed draft. All six exact HTML anchors and repeated citations remain the inspected source locations. Two comparison pairs have known condition/measurement IDs, matching within-pair names and correct BIOMASS/TITER endpoints. Sole native CREATE and sidecar are consistent.

### Fresh reviewer native validation and attributed integration gates

schema: supported. Targets: ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer.

Reviewer validation passed 28 records. Root full and vendored gates completed with actual exit 0 and their logs were independently read. These checks do not establish scientific support for any other record.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-1 | https://www.elabp.org/archive/view_article?pid=labp-9-1-18; Article titles; Methods 사용 균주, p.19 / HTML idm1255965584; pilot Methods and Figure 4 caption | supports | The primary source explicitly uses Lactiplantibacillus plantarum WiKim0125 isolated from cabbage kimchi bought at a Gwangju traditional market. Both selected experiments belong to that strain. No accession, genotype or external taxonomy mapping is fabricated, and no cited comparator is substituted. |
| primary-2 | https://www.elabp.org/archive/view_article?pid=labp-9-1-18; Methods 배양 조건 최적화 and 대량 생산을 위한 50 L pilot scale 배양, p.20 / HTML idm1256085536 and idm1256082584; scale-up Results pp.21–22 | supports | The source gives 5 L and 50 L fermenter-scale labels and 3 L and 30 L prepared medium amounts. Retaining the vessel labels as REPORTED_VOLUME_UNSPECIFIED is appropriately conservative. INITIAL_MEDIUM_VOLUME captures the medium charge without assigning working, final or post-inoculation broth amounts. No sums or conversions were introduced. |
| primary-3 | https://www.elabp.org/archive/view_article?pid=labp-9-1-18; Pilot Methods final sentence, p.20 / idm1256082584; cultivation-condition Methods final sentence; general strain Methods | supports | The Korean pilot sentence describes WiKim0125 precultured in 300 and 30 mL sterile MRS broth for the 50 and 5 L arms. It does not unambiguously specify the physically transferred volume. The separate 1% (v/v) protocol is not used to calculate an absolute transferred dose. Keeping these amounts as preceding-stage context without a production inoculum quantity is supported. |
| primary-4 | https://www.elabp.org/archive/view_article?pid=labp-9-1-18; 최적 배지 및 배양 조건을 이용한 대량 배양, sole paragraph spanning pp.21–22 / HTML idm1256042480; Figure 4 caption p.23 | supports | The Korean Results lists 50 L before 5 L: viable concentrations 6.2 and 6.4×10⁹ CFU/mL, and lactic acid 24.0 and 23.3 g/L, at 24 h. Figure 4A is 5 L and 4B is 50 L. All four draft literals, numeric transcriptions, units and condition assignments match. These are reported culture observations rather than model predictions or graph-derived estimates. |
| primary-5 | https://www.elabp.org/archive/view_article?pid=labp-9-1-18; Methods 사용 균주 final sentence and 배양 특성 분석을 위한 균체 수율, 기질 소비, 대사산물 생산량 측정, p.19 / idm1255965584 and idm1255964360 | supports | Viable counts use dilution, MRS agar and 48 h cultivation. BIOMASS is bounded to viable cell concentration in CFU/mL, without turning it into dry mass. Culture filtration through 0.22 μm precedes HPLC organic-acid analysis with the source UV-vis detector/Aminex column description. The lactic acid TITER is a filtered-culture concentration; no stereochemistry, recovery fraction or substrate denominator is invented. |
| primary-6 | https://www.elabp.org/archive/view_article?pid=labp-9-1-18; Medium-screening Methods p.19 / idm1255959104; condition and pilot Methods p.20; optimization Results p.21; actual Figure 4 | supports | Glucose 2%, yeast extract 3% and the four basal salt percentages match the primary text. Source selection of anaerobic 30°C cultivation and the pilot same-composition/same-condition assertion are supported. Percent conventions and salt hydration are not inferred. Actual Figure 4 starts its glucose markers at the printed 30-g/L tick; the record preserves that discrepancy without converting percentages, replacing the recipe or creating a substrate quantity. The absence of specified physical control trajectories remains explicit. |
| primary-7 | https://www.elabp.org/archive/view_article?pid=labp-9-1-18; Actual Figure 4A/B and caption p.23; adjacent scale-up Results pp.21–22; full Methods | supports | Figure 4 shows markers at 0, 3, 6, 9, 12 and 24 h and no visible error bars. Neither its caption nor selected prose defines numeric uncertainty, replicate count or a between-scale significance test. The record correctly limits missing-uncertainty statements to the retained arms; other optimization/downstream graphics have error bars and do not supply uncertainty for Figure 4. No maximum is inferred from a connecting curve. |
| primary-8 | https://www.elabp.org/archive/view_article?pid=labp-9-1-18; Scale-up Results pp.21–22 / idm1256042480; pilot Methods p.20; Summary pp.22–23 | supports | The source explicitly reports slower earlier kinetics at 50 L but similar 24-hour cultivation results. Both OBSERVED_TRANSFER comparisons use the same actual strain, selected medium/conditions, time and matching endpoint assays. SOURCE_REPORTED_COMPARABLE remains qualitative and does not assert a statistical equivalence test, identical trajectories, independent replication or a scale-only causal explanation. |
| primary-9 | https://www.elabp.org/archive/view_article?pid=labp-9-1-18; Final paragraph of 최적 배양 조건 탐색, p.21; Summary pp.22–23; Figures 2, 3 and 5 | supports | The earlier 5-L optimized-versus-MRS values and 38.6%/19.4% gains are separate medium comparisons. They are not substituted for the Figure 4 5-L arm or attributed to scale-up. Gas/temperature screening, downstream powder viability, product-recovery claims, mechanisms and economic/process models remain outside the selected outcomes. |
| rights-source | https://www.elabp.org/archive/view_article?pid=labp-9-1-18; Article-specific HTML copyright block; original seven-page PDF p.18 rights notice; all PDF pp.18–24; actual Figure 4 GIF and caption | supports | Independent primary reading confirms current HTML CC BY-NC 4.0 and original PDF CC BY-NC 3.0, both crediting the Korean Society for Lactic Acid Bacteria and Probiotics. The draft correctly scopes the version-specific attribution. All seven PDF pages were text-read and individually visually inspected in memory; the complete Figure 4 GIF was separately viewed. Original PDF was 810489 bytes, SHA256 0bc12d4806fe2cb3b656ddbf6fe88b8ffaf82bd76e642149af52115245a94632; Figure 4 was 83379 bytes, SHA256 232dca7a4d738e4817c06fdf4ea3458233fd6de4070302bc354ac6041d4f1eed. The independently read live HTML was 84478 bytes, SHA256 2b846087dcad7d6f294808700afccb15f93640518a36e17f3ef35e2df7264b55, distinct from the author ledger dynamic snapshot. These are same-session inspections, not new source downloads or a shared-library certification. |
| canonical-continuity | data/scale_transfers/lactiplantibacillus-plantarum-wikim0125-scale-transfer.yaml; Entire canonical record and sole CREATE sidecar history/records/lactiplantibacillus-plantarum-wikim0125-scale-transfer/2026-12-13T114257Z-codex-discover-bacterial-f90586.yaml | supports | Requested canonical SHA256 6e91ff776e38a65d403039428f46b5f24720fa244c2e9cf2d55ab1aaca12daa5 matches. All scientific fields equal independently reviewed prospective input SHA256 83deccac79e4c5a5c445981118c85087ee13eb945790e71088d8074d2c6caec1; only native CREATE was added. Inline history and sidecar agree on target, timestamp, CREATE and bacterial author attribution. All eight quantity objects, two comparison pairs, uncertainty statements, licence-version conflict and preculture/medium limits remain unchanged. |
| private-context | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-wikim0125-draft-initial.json; Entire exact private assessment and eight-quantity audit | context_only | Private review SHA256 a0515f7a20a08065b362202e0794d22e98312efe1ba4fec10369007665b8f9ac independently verified every distinct evidence entry and live HTML anchor, with no finding. This is the first canonical observation; no earlier canonical defect or previous_occurrences is invented. |
| native-validation | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-wikim0125-canonical-native.log | supports | Reviewer directly ran .venv/bin/scaleupmech validate after fresh helper inspection. Actual exit 0; 28 records validated, including closed shape, source/identity boundaries, quantities, reference/name semantics and native history links. |
| full-suite | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-twenty-eight-initial.log | supports | Root confirmed actual process exit 0 after the four CREATE transactions. Reviewer independently read the log: lint passed, 28 records validated, 231 tests passed, 3 skipped and 7 subtests passed in 21.00 s. This is root integration execution, not a reviewer-run full suite. |
| vendored | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-vendored-twenty-eight-initial.log | supports | Root confirmed actual process exit 0. Reviewer independently read the complete log confirming 22 governed artifacts match the pin. |

## Limits And Additional Notes

- The 5/50 L fermenter-scale labels are not explicitly nominal or working. The 3/30 L quantities are prepared medium, and no working, final or summed volume is inferred.
- The 30/300 mL MRS amounts describe precultures; the physically transferred dose is not unambiguously reported. The separate 1% (v/v) protocol is not used to calculate an absolute inoculum.
- Recipe glucose 2% differs from Figure 4 starting markers at the printed 30-g/L tick. Percent basis and salt hydration are unspecified; neither a unit conversion nor replacement recipe resolves that conflict here.
- Selected observations are at 24 h. The source reports slower earlier kinetics at the larger scale, and qualitative similarity does not imply identical trajectories, statistical equivalence or a scale-only cause.
- Figure 4 has no visible error bars and selected prose gives no numeric uncertainty or replicate definition. Earlier figures with error bars do not establish uncertainty for these scale-up endpoints.
- CFU/mL denotes viable cell concentration, not dry biomass. Lactic acid g/L is a filtered-culture assay concentration, without inferred stereoisomer, recovery fraction or substrate denominator.
- Current HTML CC BY-NC 4.0 and original PDF CC BY-NC 3.0 are distinct inspected notices. The review preserves their source versions without selecting one universal licence.
- Same-session source fingerprints and visual inspection are not a new source download or shared-library attestation. The canonical review covers held working-tree bytes, not future publication, hosted status or merge.
- This is the first canonical scientific observation for WiKim0125. The earlier private qualified pass is context only, with no manufactured canonical predecessor or finding resolution.
- Ignored-inclusive search of reviews/structured for the exact target ID found no earlier canonical bundle before the requested saves. No scientific record, native history, Git, library or source file was changed by this reviewer.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T114935Z-wikim0125-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent scientific review of Lactiplantibacillus plantarum WiKim0125 scale
  transfer
started_at: '2026-12-13T11:48:11.583289Z'
finished_at: '2026-12-13T11:49:35.858480Z'
reviewer:
  identity: Codex discover_yeast_fungal review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The bacterial agent authored the frozen scientific draft and
    root applied native CREATE. This reviewer authored neither scientific input nor
    record/history. It independently read all seven PDF pages, live Korean HTML and
    exact anchors, inspected every PDF page visually and the original Figure 4 GIF,
    then assessed the frozen draft. This canonical observation rechecks complete science
    equality and authentic history.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: No confirmed curation defect in the named canonical record. Eight quantities
  preserve unclassified fermenter-scale labels, prepared medium amounts and the four
  exact Figure 4 24-hour concentrations. Source qualitative similarity remains separate
  from early kinetic differences, missing replication and physical controls. Preculture
  scope, recipe/graphic glucose inconsistency and PDF-versus-HTML licence versions
  remain explicit. Reviewer native validation and attributed root integration gates
  passed for the held 28-record working tree.
source:
  git_revision: f9c9249f449fdc66baa516df4e6a51fccc4d7391
  state: working_tree
  inputs:
  - path: .temp/oa-20261213/check-twenty-eight-initial.log
    sha256: 4d471177fee74a0a9af6f890edc347943bf5affe4b9366a45966abcaa662a49d
    role: context
  - path: .temp/oa-20261213/check-vendored-twenty-eight-initial.log
    sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
    role: context
  - path: .temp/oa-20261213/lactiplantibacillus-plantarum-wikim0125-scale-transfer.json
    sha256: 83deccac79e4c5a5c445981118c85087ee13eb945790e71088d8074d2c6caec1
    role: context
  - path: .temp/oa-20261213/review-wikim0125-draft-initial.json
    sha256: a0515f7a20a08065b362202e0794d22e98312efe1ba4fec10369007665b8f9ac
    role: context
  - path: .temp/oa-20261213/twenty-eight-native-apply-receipts.json
    sha256: 1c0c1f47065e27f80147ce8f32abde89be929743b673eb62ceca1d214fdbeca3
    role: context
  - path: .temp/oa-20261213/twenty-eight-native-dryrun-receipts.json
    sha256: 5ade841e73aa7710970c2b3329a7ceefee7dc737c1b354df74b2e4580a0eb29e
    role: context
  - path: .temp/oa-20261213/wikim0125-source-ledger.md
    sha256: 58f62ed213f60e29ebd3796205f3b888adfb67686a9031ce3b87b6fb5efd0ed5
    role: context
  - path: data/scale_transfers/lactiplantibacillus-plantarum-wikim0125-scale-transfer.yaml
    sha256: 6e91ff776e38a65d403039428f46b5f24720fa244c2e9cf2d55ab1aaca12daa5
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/lactiplantibacillus-plantarum-wikim0125-scale-transfer/2026-12-13T114257Z-codex-discover-bacterial-f90586.yaml
    sha256: aa5908918c2a55a59628b467b62c32b9cfe296c29a34591177eefd93eb8939b6
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: 'Entire maintained record and sole CREATE sidecar: eight quantities,
    two actual cultures, both observed-transfer comparisons, all 18 distinct evidence
    entries and repeated attachments, limits and exclusions. Independent source coverage
    includes full seven-page Korean PDF and actual Figure 4.'
  selection: Exact requested target at held Git base f9c9249f449fdc66baa516df4e6a51fccc4d7391,
    canonical SHA256 6e91ff776e38a65d403039428f46b5f24720fa244c2e9cf2d55ab1aaca12daa5;
    no sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  exclusions:
  - target: Other 27 records and later revisions
    reason: Native corpus checks do not extend this single-record source assessment.
  - target: Earlier medium/gas/temperature optimization endpoints, downstream powder
      survival, raw-data reproduction and economic claims
    reason: They are separate experiments or outside faithful representation of the
      retained Figure 4 cultivation pair.
targets:
- target_id: ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  path: data/scale_transfers/lactiplantibacillus-plantarum-wikim0125-scale-transfer.yaml
  label: Lactiplantibacillus plantarum WiKim0125 viable cells and lactic acid scale
    transfer
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/lactiplantibacillus-plantarum-wikim0125-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-support
  name: Independent primary support for the retained cultivation evidence
  status: passed
  required: true
  summary: Full applied science matches the independent private source assessment,
    including all eight quantities, Figure 4 panel assignment, assays, comparisons
    and explicit source conflicts.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  evidence_ids:
  - primary-1
  - primary-2
  - primary-3
  - primary-4
  - primary-5
  - primary-6
  - primary-7
  - primary-8
  - primary-9
  - rights-source
- check_id: application
  name: Exact scientific continuity and native CREATE inspection
  status: passed
  required: true
  summary: Requested canonical, draft and private-review hashes match; only the native
    CREATE event was added. Target, timestamp, action and actor agree with its sidecar.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  evidence_ids:
  - canonical-continuity
  - private-context
- check_id: native-validation
  name: Reviewer current-corpus native validation
  command: .venv/bin/scaleupmech validate
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Actual reviewer exit 0; 28 records validated.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  evidence_ids:
  - native-validation
  scope_note: Reviewer native and root integration executions are separately attributed.
    No hosted or other-record scientific verdict is asserted.
- check_id: full-suite
  name: Root full integration gate
  command: just check
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Actual root exit 0; lint, 28 records, 231 passed, 3 skipped, 7 subtests
    in 21.00 s.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  evidence_ids:
  - full-suite
  scope_note: Reviewer native and root integration executions are separately attributed.
    No hosted or other-record scientific verdict is asserted.
- check_id: vendored
  name: Root governed-artifact gate
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Actual root exit 0; 22 governed artifacts match the pin.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  evidence_ids:
  - vendored
  scope_note: Reviewer native and root integration executions are separately attributed.
    No hosted or other-record scientific verdict is asserted.
evidence:
- evidence_id: primary-1
  kind: primary_source
  reference: https://www.elabp.org/archive/view_article?pid=labp-9-1-18
  locator: Article titles; Methods 사용 균주, p.19 / HTML idm1255965584; pilot Methods
    and Figure 4 caption
  accessed_at: '2026-12-13T11:40:29.977977Z'
  support: supports
  summary: The primary source explicitly uses Lactiplantibacillus plantarum WiKim0125
    isolated from cabbage kimchi bought at a Gwangju traditional market. Both selected
    experiments belong to that strain. No accession, genotype or external taxonomy
    mapping is fabricated, and no cited comparator is substituted.
- evidence_id: primary-2
  kind: primary_source
  reference: https://www.elabp.org/archive/view_article?pid=labp-9-1-18
  locator: Methods 배양 조건 최적화 and 대량 생산을 위한 50 L pilot scale 배양, p.20 / HTML idm1256085536
    and idm1256082584; scale-up Results pp.21–22
  accessed_at: '2026-12-13T11:40:29.977977Z'
  support: supports
  summary: The source gives 5 L and 50 L fermenter-scale labels and 3 L and 30 L prepared
    medium amounts. Retaining the vessel labels as REPORTED_VOLUME_UNSPECIFIED is
    appropriately conservative. INITIAL_MEDIUM_VOLUME captures the medium charge without
    assigning working, final or post-inoculation broth amounts. No sums or conversions
    were introduced.
- evidence_id: primary-3
  kind: primary_source
  reference: https://www.elabp.org/archive/view_article?pid=labp-9-1-18
  locator: Pilot Methods final sentence, p.20 / idm1256082584; cultivation-condition
    Methods final sentence; general strain Methods
  accessed_at: '2026-12-13T11:40:29.977977Z'
  support: supports
  summary: The Korean pilot sentence describes WiKim0125 precultured in 300 and 30
    mL sterile MRS broth for the 50 and 5 L arms. It does not unambiguously specify
    the physically transferred volume. The separate 1% (v/v) protocol is not used
    to calculate an absolute transferred dose. Keeping these amounts as preceding-stage
    context without a production inoculum quantity is supported.
- evidence_id: primary-4
  kind: primary_source
  reference: https://www.elabp.org/archive/view_article?pid=labp-9-1-18
  locator: 최적 배지 및 배양 조건을 이용한 대량 배양, sole paragraph spanning pp.21–22 / HTML idm1256042480;
    Figure 4 caption p.23
  accessed_at: '2026-12-13T11:40:29.977977Z'
  support: supports
  summary: 'The Korean Results lists 50 L before 5 L: viable concentrations 6.2 and
    6.4×10⁹ CFU/mL, and lactic acid 24.0 and 23.3 g/L, at 24 h. Figure 4A is 5 L and
    4B is 50 L. All four draft literals, numeric transcriptions, units and condition
    assignments match. These are reported culture observations rather than model predictions
    or graph-derived estimates.'
- evidence_id: primary-5
  kind: primary_source
  reference: https://www.elabp.org/archive/view_article?pid=labp-9-1-18
  locator: Methods 사용 균주 final sentence and 배양 특성 분석을 위한 균체 수율, 기질 소비, 대사산물 생산량 측정,
    p.19 / idm1255965584 and idm1255964360
  accessed_at: '2026-12-13T11:40:29.977977Z'
  support: supports
  summary: Viable counts use dilution, MRS agar and 48 h cultivation. BIOMASS is bounded
    to viable cell concentration in CFU/mL, without turning it into dry mass. Culture
    filtration through 0.22 μm precedes HPLC organic-acid analysis with the source
    UV-vis detector/Aminex column description. The lactic acid TITER is a filtered-culture
    concentration; no stereochemistry, recovery fraction or substrate denominator
    is invented.
- evidence_id: primary-6
  kind: primary_source
  reference: https://www.elabp.org/archive/view_article?pid=labp-9-1-18
  locator: Medium-screening Methods p.19 / idm1255959104; condition and pilot Methods
    p.20; optimization Results p.21; actual Figure 4
  accessed_at: '2026-12-13T11:40:29.977977Z'
  support: supports
  summary: Glucose 2%, yeast extract 3% and the four basal salt percentages match
    the primary text. Source selection of anaerobic 30°C cultivation and the pilot
    same-composition/same-condition assertion are supported. Percent conventions and
    salt hydration are not inferred. Actual Figure 4 starts its glucose markers at
    the printed 30-g/L tick; the record preserves that discrepancy without converting
    percentages, replacing the recipe or creating a substrate quantity. The absence
    of specified physical control trajectories remains explicit.
- evidence_id: primary-7
  kind: primary_source
  reference: https://www.elabp.org/archive/view_article?pid=labp-9-1-18
  locator: Actual Figure 4A/B and caption p.23; adjacent scale-up Results pp.21–22;
    full Methods
  accessed_at: '2026-12-13T11:40:29.977977Z'
  support: supports
  summary: Figure 4 shows markers at 0, 3, 6, 9, 12 and 24 h and no visible error
    bars. Neither its caption nor selected prose defines numeric uncertainty, replicate
    count or a between-scale significance test. The record correctly limits missing-uncertainty
    statements to the retained arms; other optimization/downstream graphics have error
    bars and do not supply uncertainty for Figure 4. No maximum is inferred from a
    connecting curve.
- evidence_id: primary-8
  kind: primary_source
  reference: https://www.elabp.org/archive/view_article?pid=labp-9-1-18
  locator: Scale-up Results pp.21–22 / idm1256042480; pilot Methods p.20; Summary
    pp.22–23
  accessed_at: '2026-12-13T11:40:29.977977Z'
  support: supports
  summary: The source explicitly reports slower earlier kinetics at 50 L but similar
    24-hour cultivation results. Both OBSERVED_TRANSFER comparisons use the same actual
    strain, selected medium/conditions, time and matching endpoint assays. SOURCE_REPORTED_COMPARABLE
    remains qualitative and does not assert a statistical equivalence test, identical
    trajectories, independent replication or a scale-only causal explanation.
- evidence_id: primary-9
  kind: primary_source
  reference: https://www.elabp.org/archive/view_article?pid=labp-9-1-18
  locator: Final paragraph of 최적 배양 조건 탐색, p.21; Summary pp.22–23; Figures 2, 3 and
    5
  accessed_at: '2026-12-13T11:40:29.977977Z'
  support: supports
  summary: The earlier 5-L optimized-versus-MRS values and 38.6%/19.4% gains are separate
    medium comparisons. They are not substituted for the Figure 4 5-L arm or attributed
    to scale-up. Gas/temperature screening, downstream powder viability, product-recovery
    claims, mechanisms and economic/process models remain outside the selected outcomes.
- evidence_id: rights-source
  kind: primary_source
  reference: https://www.elabp.org/archive/view_article?pid=labp-9-1-18
  locator: Article-specific HTML copyright block; original seven-page PDF p.18 rights
    notice; all PDF pp.18–24; actual Figure 4 GIF and caption
  accessed_at: '2026-12-13T11:40:29.977977Z'
  support: supports
  summary: Independent primary reading confirms current HTML CC BY-NC 4.0 and original
    PDF CC BY-NC 3.0, both crediting the Korean Society for Lactic Acid Bacteria and
    Probiotics. The draft correctly scopes the version-specific attribution. All seven
    PDF pages were text-read and individually visually inspected in memory; the complete
    Figure 4 GIF was separately viewed. Original PDF was 810489 bytes, SHA256 0bc12d4806fe2cb3b656ddbf6fe88b8ffaf82bd76e642149af52115245a94632;
    Figure 4 was 83379 bytes, SHA256 232dca7a4d738e4817c06fdf4ea3458233fd6de4070302bc354ac6041d4f1eed.
    The independently read live HTML was 84478 bytes, SHA256 2b846087dcad7d6f294808700afccb15f93640518a36e17f3ef35e2df7264b55,
    distinct from the author ledger dynamic snapshot. These are same-session inspections,
    not new source downloads or a shared-library certification.
- evidence_id: canonical-continuity
  kind: record_content
  reference: data/scale_transfers/lactiplantibacillus-plantarum-wikim0125-scale-transfer.yaml
  locator: Entire canonical record and sole CREATE sidecar history/records/lactiplantibacillus-plantarum-wikim0125-scale-transfer/2026-12-13T114257Z-codex-discover-bacterial-f90586.yaml
  accessed_at: '2026-12-13T11:49:35.858480Z'
  support: supports
  summary: Requested canonical SHA256 6e91ff776e38a65d403039428f46b5f24720fa244c2e9cf2d55ab1aaca12daa5
    matches. All scientific fields equal independently reviewed prospective input
    SHA256 83deccac79e4c5a5c445981118c85087ee13eb945790e71088d8074d2c6caec1; only
    native CREATE was added. Inline history and sidecar agree on target, timestamp,
    CREATE and bacterial author attribution. All eight quantity objects, two comparison
    pairs, uncertainty statements, licence-version conflict and preculture/medium
    limits remain unchanged.
- evidence_id: private-context
  kind: prior_review
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-wikim0125-draft-initial.json
  locator: Entire exact private assessment and eight-quantity audit
  accessed_at: '2026-12-13T11:49:35.858480Z'
  support: context_only
  summary: Private review SHA256 a0515f7a20a08065b362202e0794d22e98312efe1ba4fec10369007665b8f9ac
    independently verified every distinct evidence entry and live HTML anchor, with
    no finding. This is the first canonical observation; no earlier canonical defect
    or previous_occurrences is invented.
- evidence_id: native-validation
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-wikim0125-canonical-native.log
  accessed_at: '2026-12-13T11:49:35.858480Z'
  support: supports
  summary: Reviewer directly ran .venv/bin/scaleupmech validate after fresh helper
    inspection. Actual exit 0; 28 records validated, including closed shape, source/identity
    boundaries, quantities, reference/name semantics and native history links.
- evidence_id: full-suite
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-twenty-eight-initial.log
  accessed_at: '2026-12-13T11:49:35.858480Z'
  support: supports
  summary: 'Root confirmed actual process exit 0 after the four CREATE transactions.
    Reviewer independently read the log: lint passed, 28 records validated, 231 tests
    passed, 3 skipped and 7 subtests passed in 21.00 s. This is root integration execution,
    not a reviewer-run full suite.'
- evidence_id: vendored
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-vendored-twenty-eight-initial.log
  accessed_at: '2026-12-13T11:49:35.858480Z'
  support: supports
  summary: Root confirmed actual process exit 0. Reviewer independently read the complete
    log confirming 22 governed artifacts match the pin.
assessments:
- assessment_id: primary-1
  area: evidence
  topic: Identity and actual cultivation
  outcome: supported
  summary: The primary source explicitly uses Lactiplantibacillus plantarum WiKim0125
    isolated from cabbage kimchi bought at a Gwangju traditional market. Both selected
    experiments belong to that strain. No accession, genotype or external taxonomy
    mapping is fabricated, and no cited comparator is substituted.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  evidence_ids:
  - primary-1
- assessment_id: primary-2
  area: evidence
  topic: Four volume quantities
  outcome: supported
  summary: The source gives 5 L and 50 L fermenter-scale labels and 3 L and 30 L prepared
    medium amounts. Retaining the vessel labels as REPORTED_VOLUME_UNSPECIFIED is
    appropriately conservative. INITIAL_MEDIUM_VOLUME captures the medium charge without
    assigning working, final or post-inoculation broth amounts. No sums or conversions
    were introduced.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  evidence_ids:
  - primary-2
- assessment_id: primary-3
  area: evidence
  topic: Seed versus production stage
  outcome: supported
  summary: The Korean pilot sentence describes WiKim0125 precultured in 300 and 30
    mL sterile MRS broth for the 50 and 5 L arms. It does not unambiguously specify
    the physically transferred volume. The separate 1% (v/v) protocol is not used
    to calculate an absolute transferred dose. Keeping these amounts as preceding-stage
    context without a production inoculum quantity is supported.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  evidence_ids:
  - primary-3
- assessment_id: primary-4
  area: evidence
  topic: Exact four observations and arm assignment
  outcome: supported
  summary: 'The Korean Results lists 50 L before 5 L: viable concentrations 6.2 and
    6.4×10⁹ CFU/mL, and lactic acid 24.0 and 23.3 g/L, at 24 h. Figure 4A is 5 L and
    4B is 50 L. All four draft literals, numeric transcriptions, units and condition
    assignments match. These are reported culture observations rather than model predictions
    or graph-derived estimates.'
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  evidence_ids:
  - primary-4
- assessment_id: primary-5
  area: evidence
  topic: Endpoint identity and assay
  outcome: supported
  summary: Viable counts use dilution, MRS agar and 48 h cultivation. BIOMASS is bounded
    to viable cell concentration in CFU/mL, without turning it into dry mass. Culture
    filtration through 0.22 μm precedes HPLC organic-acid analysis with the source
    UV-vis detector/Aminex column description. The lactic acid TITER is a filtered-culture
    concentration; no stereochemistry, recovery fraction or substrate denominator
    is invented.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  evidence_ids:
  - primary-5
- assessment_id: primary-6
  area: evidence
  topic: Medium, controls and source discrepancy
  outcome: supported
  summary: Glucose 2%, yeast extract 3% and the four basal salt percentages match
    the primary text. Source selection of anaerobic 30°C cultivation and the pilot
    same-composition/same-condition assertion are supported. Percent conventions and
    salt hydration are not inferred. Actual Figure 4 starts its glucose markers at
    the printed 30-g/L tick; the record preserves that discrepancy without converting
    percentages, replacing the recipe or creating a substrate quantity. The absence
    of specified physical control trajectories remains explicit.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  evidence_ids:
  - primary-6
- assessment_id: primary-7
  area: evidence
  topic: Sampling and uncertainty
  outcome: supported
  summary: Figure 4 shows markers at 0, 3, 6, 9, 12 and 24 h and no visible error
    bars. Neither its caption nor selected prose defines numeric uncertainty, replicate
    count or a between-scale significance test. The record correctly limits missing-uncertainty
    statements to the retained arms; other optimization/downstream graphics have error
    bars and do not supply uncertainty for Figure 4. No maximum is inferred from a
    connecting curve.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  evidence_ids:
  - primary-7
- assessment_id: primary-8
  area: evidence
  topic: Qualitative source comparison
  outcome: supported
  summary: The source explicitly reports slower earlier kinetics at 50 L but similar
    24-hour cultivation results. Both OBSERVED_TRANSFER comparisons use the same actual
    strain, selected medium/conditions, time and matching endpoint assays. SOURCE_REPORTED_COMPARABLE
    remains qualitative and does not assert a statistical equivalence test, identical
    trajectories, independent replication or a scale-only causal explanation.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  evidence_ids:
  - primary-8
- assessment_id: primary-9
  area: evidence
  topic: Excluded outcomes
  outcome: supported
  summary: The earlier 5-L optimized-versus-MRS values and 38.6%/19.4% gains are separate
    medium comparisons. They are not substituted for the Figure 4 5-L arm or attributed
    to scale-up. Gas/temperature screening, downstream powder viability, product-recovery
    claims, mechanisms and economic/process models remain outside the selected outcomes.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  evidence_ids:
  - primary-9
- assessment_id: rights
  area: provenance
  topic: Source-version licences and full primary coverage
  outcome: supported
  summary: The title/DOI/strain identity is verified, and HTML BY-NC 4.0 versus PDF
    BY-NC 3.0 is accurately preserved by source version. All seven PDF pages and actual
    Figure 4 support the declared source coverage.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  evidence_ids:
  - rights-source
- assessment_id: canonical
  area: consistency
  topic: Exact science, citations and authentic CREATE
  outcome: supported
  summary: The full applied scientific record equals the independently reviewed draft.
    All six exact HTML anchors and repeated citations remain the inspected source
    locations. Two comparison pairs have known condition/measurement IDs, matching
    within-pair names and correct BIOMASS/TITER endpoints. Sole native CREATE and
    sidecar are consistent.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  evidence_ids:
  - canonical-continuity
  - private-context
  - native-validation
- assessment_id: gates
  area: schema
  topic: Fresh reviewer native validation and attributed integration gates
  outcome: supported
  summary: Reviewer validation passed 28 records. Root full and vendored gates completed
    with actual exit 0 and their logs were independently read. These checks do not
    establish scientific support for any other record.
  target_ids:
  - ScaleupMech:lactiplantibacillus-plantarum-wikim0125-scale-transfer
  evidence_ids:
  - native-validation
  - full-suite
  - vendored
findings: []
actions: []
limitations:
- The 5/50 L fermenter-scale labels are not explicitly nominal or working. The 3/30
  L quantities are prepared medium, and no working, final or summed volume is inferred.
- The 30/300 mL MRS amounts describe precultures; the physically transferred dose
  is not unambiguously reported. The separate 1% (v/v) protocol is not used to calculate
  an absolute inoculum.
- Recipe glucose 2% differs from Figure 4 starting markers at the printed 30-g/L tick.
  Percent basis and salt hydration are unspecified; neither a unit conversion nor
  replacement recipe resolves that conflict here.
- Selected observations are at 24 h. The source reports slower earlier kinetics at
  the larger scale, and qualitative similarity does not imply identical trajectories,
  statistical equivalence or a scale-only cause.
- Figure 4 has no visible error bars and selected prose gives no numeric uncertainty
  or replicate definition. Earlier figures with error bars do not establish uncertainty
  for these scale-up endpoints.
- CFU/mL denotes viable cell concentration, not dry biomass. Lactic acid g/L is a
  filtered-culture assay concentration, without inferred stereoisomer, recovery fraction
  or substrate denominator.
- Current HTML CC BY-NC 4.0 and original PDF CC BY-NC 3.0 are distinct inspected notices.
  The review preserves their source versions without selecting one universal licence.
- Same-session source fingerprints and visual inspection are not a new source download
  or shared-library attestation. The canonical review covers held working-tree bytes,
  not future publication, hosted status or merge.
notes:
- This is the first canonical scientific observation for WiKim0125. The earlier private
  qualified pass is context only, with no manufactured canonical predecessor or finding
  resolution.
- Ignored-inclusive search of reviews/structured for the exact target ID found no
  earlier canonical bundle before the requested saves. No scientific record, native
  history, Git, library or source file was changed by this reviewer.
links:
- https://doi.org/10.35732/ctlabp.2023.9.1.18
- https://www.elabp.org/archive/view_article?pid=labp-9-1-18
- https://www.elabp.org/journal/labp/labp-9-1/gif/labp-9-1-18-g4.gif
tags:
- independent
- scientific-review
- first-canonical-review
- observed-scale-transfer
- graphics-inspected
```
