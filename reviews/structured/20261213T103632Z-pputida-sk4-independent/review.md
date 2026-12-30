# Independent scientific review of KT2440 Δflag SK4 rhamnolipid-mixture scale transfer

- Review: 20261213T103632Z-pputida-sk4-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T10:36:18.058361Z
- Finished UTC: 2026-12-13T10:36:32.753721Z
- Reviewer: Codex discover_yeast_fungal review agent (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

No confirmed canonical curation defect. All four volumes and two observed mixture titers retain exact source scope: 24-h flask versus 10-h reactor, about 1.5 g/L approximation, mono-rhamnolipid/HAA mixture, and separate reactor/foam phases. Exact producer genotype, phosphate-description distinction, graphical uncertainty and source comparison caveat are preserved. The modeled technical process remains excluded. Reviewer native validation and completed root full/vendored gates passed on the held twenty-record working tree.

## Scope And Provenance

Entire named canonical record, sole CREATE sidecar, all 6 selected quantities, both observed conditions, all comparison references, distinct repeated evidence claims and explicit limits. Primary coverage is the retained-claim text, associated supplement and actual selected figures independently read in this same session.

Selection: Exact requested working-tree target at held Git base 14a3e1153372d9a05621ec2906f03c207fc4db06, SHA256 8fc8f28ca279248e4f594869d22b943bd18d71a5784d62b81b3f6dba82ca0a73; no sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 14a3e1153372d9a05621ec2906f03c207fc4db06.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer | data/scale_transfers/pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer.yaml | maintained | Pseudomonas putida KT2440 Δflag SK4 rhamnolipid-mixture scale transfer |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent retained-claims primary-source review | passed | True | ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer | The complete canonical claims match the source-backed independent private assessment in this same session. All selected quantities, genotype/strain scope, actual figures, assay basis, medium and uncertainty limits were checked; no new unsupported claim appeared in canonical CREATE. |
| Exact canonical content and CREATE comparison | passed | True | ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer | Exact target and private input hashes match; all scientific fields are equal and all 6 quantities remain unchanged. Only the native CREATE event is added. |
| Reviewer current-corpus native validation | passed | True | ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer | Direct actual exit 0; twenty native records validated. |
| Root full integration gate | passed | True | ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer | Root actual exit 0; independently inspected log shows lint, twenty native records, 231 passed, 3 skipped and 7 subtests in 18.60 s. |
| Root governed-artifact gate | passed | True | ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer | Root actual exit 0; independently inspected log confirms 22 governed artifacts match the pin. |

## Scientific And Domain Assessments

### Exact producer identity and genotype scope

identity: supported. Targets: ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer.

The source row explicitly gives Pseudomonas putida KT2440 Δflag SK4, ΔPP_4328-PP_4344 and ΔPP_4351-PP_4397, rhlAB at attTn7 and P14ffg. Scale-up explicitly selects that strain. Parent SK4, other deletion combinations and inducible SK40 remain separate. No collection accession, external taxonomy reassignment or additional genotype is inferred.

### Four reported volumes and actual cultivation contexts

quantity: supported. Targets: ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer.

The source supplies 500-mL flask capacity and 50-mL filling volume directly. Keeping the latter as REPORTED_VOLUME_UNSPECIFIED preserves the source term without forcing initial, working or final roles. Reactor Methods explicitly distinguishes 1.3-L nominal and 1.0-L working volume. Deep-well alternatives, seed contexts and foam collection capacity are not added as production scales or summed volumes. Flask 30 C, 300 rpm, 50-mm shaking diameter and initial OD600 0.1 are supported; reactor 30 C, pH 7 ±0.05, DO above 30%, 0.1 L/min/0.1 vvm, initial OD600 0.5, the two agitation cascade intervals, and foam return starting after one hour are supported.

### Flask observation and 24-hour attribution

quantity: supported. Targets: ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer.

The scale-up opening prose explicitly reports the highest prior titer as 1.1 g/L and selects the engineered flagellar-deletion strain. The preceding text/figure identifies Δflag as the highest-producing mutant in the 24-h experiment. This is a defensible cross-reference rather than a result calculated from 0.47 g/L or 130%. The actual bar and strain labels support the assignment; no concentration is digitized.

### Approximate reactor result, endpoint time and foam boundary

quantity: supported. Targets: ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer.

The source explicitly gives about 1.5 g/L at the end of a 10-h fermentation, and Figure 8A distinguishes reactor and foam trajectories. APPROXIMATE with the literal about 1.5 is faithful. The selected endpoint is the reactor-phase concentration; it is not pooled foam/product mass or a derived concentration. The 24-h flask and 10-h reactor values remain different-time observations.

### Directly inspected graphical uncertainty

evidence: supported. Targets: ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer.

Figure 6 has a separately labelled Δflag bar with visible capped error bars. Figure 8A has separate reactor/foam circles and visible uncertainty bars. Both captions attribute the error bars to biological duplicates without naming SD, SE or another statistic. The prose titers lack numerical uncertainty, and the record correctly avoids constructing a graphical interval or treating absent numeric uncertainty as absent plotted errors.

### Assay material and paper-defined mixture

representation: supported. Targets: ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer.

The assay begins with cell-free broth, acetonitrile treatment, centrifugation and filtration, followed by reversed-phase chromatography with charged aerosol detection. The second paragraph explicitly defines the paper’s rhamnolipid term as mono-rhamnolipids plus a small HAA fraction. Both observed TITER endpoints therefore correctly retain the product-mixture basis without purification, recovery or HAA subtraction. HAA measurements and downstream extract concentrations are not substituted for the reported mixture titers.

### Phosphate formulation and supplement rights boundary

provenance: supported. Targets: ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer.

The supplement’s Delft paragraph explicitly says phosphate capacity was increased threefold and prints 11.64 g/L K2HPO4, 4.89 g/L NaH2PO4 and 2 g/L ammonium sulfate. The reactor Methods explicitly says standard phosphate buffer concentrations. Both selected arms use 10 g/L glucose, but their complete phosphate formulations cannot be treated as identical or reconstructed by division. The draft records the article licence and absence of a separate supplement-specific notice rather than asserting an independently printed supplement licence.

### Comparability, source calculation and modeled exclusion

scope: supported. Targets: ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer.

The source explicitly compares the same flagellar-deletion strain across actual flask and reactor cultures, reports a 38% increase and cautions about exact comparison. OBSERVED_TRANSFER with SOURCE_REPORTED_DIFFERENT preserves that source statement without claiming matched causality or statistical equivalence. The 38% remains attributed narrative, not a new or directly observed measurement. The larger technical process is a constructed, unexamined connected process chain; its volumes, seed stages, flowsheet, downstream recovery and LCA results are correctly excluded from observed culture evidence.

### Primary identity, licence and actually inspected source extent

provenance: supported. Targets: ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer.

The primary identity and article-specific CC BY 4.0 attribution are supported. Source inspection includes the complete retained-claim text, selected actual graphics and associated supplement within the stated coverage. Supplement-specific notice limits and in-memory-only access are preserved.

### Exact draft-to-canonical continuity and native CREATE history

consistency: supported. Targets: ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer.

Complete parsed comparison confirms scientific equality with the independently reviewed final private input, apart from the native CREATE event. IDs, source claims, quantity fields and comparison semantics remain unchanged. The sole history sidecar and inline event match. No canonical defect is identified.

### Fresh native and attributed twenty-record integration gates

schema: supported. Targets: ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer.

Reviewer native validation passed twenty records. Root full and vendored gates completed successfully and logs were independently read. These structural gates are distinct from this one-record scientific source assessment.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-claim-1 | https://doi.org/10.3389/fbioe.2020.00976; Table 1, biosurfactant-production strains, KT2440 Δflag SK4 row; Foam Recycling Results, first paragraph | supports | The source row explicitly gives Pseudomonas putida KT2440 Δflag SK4, ΔPP_4328-PP_4344 and ΔPP_4351-PP_4397, rhlAB at attTn7 and P14ffg. Scale-up explicitly selects that strain. Parent SK4, other deletion combinations and inducible SK40 remain separate. No collection accession, external taxonomy reassignment or additional genotype is inferred. |
| source-claim-2 | https://doi.org/10.3389/fbioe.2020.00976; Flask Cultivations, S2.SS2.SSS3; Fermentation, S2.SS2.SSS5; Figure 6 and Figure 8 captions | supports | The source supplies 500-mL flask capacity and 50-mL filling volume directly. Keeping the latter as REPORTED_VOLUME_UNSPECIFIED preserves the source term without forcing initial, working or final roles. Reactor Methods explicitly distinguishes 1.3-L nominal and 1.0-L working volume. Deep-well alternatives, seed contexts and foam collection capacity are not added as production scales or summed volumes. Flask 30 C, 300 rpm, 50-mm shaking diameter and initial OD600 0.1 are supported; reactor 30 C, pH 7 ±0.05, DO above 30%, 0.1 L/min/0.1 vvm, initial OD600 0.5, the two agitation cascade intervals, and foam return starting after one hour are supported. |
| source-claim-3 | https://doi.org/10.3389/fbioe.2020.00976; Chassis Optimization, S3.SS3, second paragraph; Figure 6 actual Δflag bar and caption; Foam Recycling, S3.SS6, first paragraph | supports | The scale-up opening prose explicitly reports the highest prior titer as 1.1 g/L and selects the engineered flagellar-deletion strain. The preceding text/figure identifies Δflag as the highest-producing mutant in the 24-h experiment. This is a defensible cross-reference rather than a result calculated from 0.47 g/L or 130%. The actual bar and strain labels support the assignment; no concentration is digitized. |
| source-claim-4 | https://doi.org/10.3389/fbioe.2020.00976; Foam Recycling, S3.SS6, third and fourth prose paragraphs; Figure 8A actual plot and caption | supports | The source explicitly gives about 1.5 g/L at the end of a 10-h fermentation, and Figure 8A distinguishes reactor and foam trajectories. APPROXIMATE with the literal about 1.5 is faithful. The selected endpoint is the reactor-phase concentration; it is not pooled foam/product mass or a derived concentration. The 24-h flask and 10-h reactor values remain different-time observations. |
| source-claim-5 | https://doi.org/10.3389/fbioe.2020.00976; Actual Figures 6 and 8A plus their captions | supports | Figure 6 has a separately labelled Δflag bar with visible capped error bars. Figure 8A has separate reactor/foam circles and visible uncertainty bars. Both captions attribute the error bars to biological duplicates without naming SD, SE or another statistic. The prose titers lack numerical uncertainty, and the record correctly avoids constructing a graphical interval or treating absent numeric uncertainty as absent plotted errors. |
| source-claim-6 | https://doi.org/10.3389/fbioe.2020.00976; Analytics, Quantification of Rhamnolipids, S2.SS5.SSS5, both paragraphs | supports | The assay begins with cell-free broth, acetonitrile treatment, centrifugation and filtration, followed by reversed-phase chromatography with charged aerosol detection. The second paragraph explicitly defines the paper’s rhamnolipid term as mono-rhamnolipids plus a small HAA fraction. Both observed TITER endpoints therefore correctly retain the product-mixture basis without purification, recovery or HAA subtraction. HAA measurements and downstream extract concentrations are not substituted for the reported mixture titers. |
| source-claim-7 | https://doi.org/10.3389/fbioe.2020.00976; Supplement Data_Sheet_1.PDF, section 1.2 Media, printed page 2; Figure 6 caption; Fermentation Methods final paragraph | supports | The supplement’s Delft paragraph explicitly says phosphate capacity was increased threefold and prints 11.64 g/L K2HPO4, 4.89 g/L NaH2PO4 and 2 g/L ammonium sulfate. The reactor Methods explicitly says standard phosphate buffer concentrations. Both selected arms use 10 g/L glucose, but their complete phosphate formulations cannot be treated as identical or reconstructed by division. The draft records the article licence and absence of a separate supplement-specific notice rather than asserting an independently printed supplement licence. |
| source-claim-8 | https://doi.org/10.3389/fbioe.2020.00976; Foam Recycling Results fourth paragraph; selected Methods/captions; Environmental Assessment, Process Development | supports | The source explicitly compares the same flagellar-deletion strain across actual flask and reactor cultures, reports a 38% increase and cautions about exact comparison. OBSERVED_TRANSFER with SOURCE_REPORTED_DIFFERENT preserves that source statement without claiming matched causality or statistical equivalence. The 38% remains attributed narrative, not a new or directly observed measurement. The larger technical process is a constructed, unexamined connected process chain; its volumes, seed stages, flowsheet, downstream recovery and LCA results are correctly excluded from observed culture evidence. |
| source-access-rights | https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2020.00976/full; Article bibliographic identity and permissions; associated supplement and selected source figures | supports | Primary permissions explicitly credit Tiso et al. (2020) and link CC BY 4.0. NLM metadata independently identifies the same DOI/PMID/title, open-access nonmanuscript status, nonretracted status and associated image/PDF assets. The six-page supplement is linked to this article by title/authorship and metadata, but its inspected text does not supply a separate licence notice; the draft preserves this distinction. Independently read primary NLM JATS (239682 bytes, SHA256 8f9c2c97891a3b86677d3890e5da0d9e4dfb416c4955b0725604676e5ab30fa1), full six-page supplement text (429062 bytes, SHA256 a30f6440fb94d53ef0f5e8c1f869576d00142c69a1a2def52136014fab648d2d), visually rendered supplement page 2, and actual Figures 6/8 in this same session. The NLM JATS is distinct from the author-read publisher XML version; hashes are not conflated. All canonical claims exactly match the source-reviewed input, and no source file was acquired in this canonical pass. |
| canonical-history | data/scale_transfers/pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer.yaml; Complete canonical record and sole CREATE sidecar history/records/pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer/2026-12-13T103216Z-codex-discover-bacterial-8282bf.yaml | supports | Canonical SHA256 8fc8f28ca279248e4f594869d22b943bd18d71a5784d62b81b3f6dba82ca0a73. Every scientific field equals private draft SHA256 f8548f4dc104213505b16ac22bad8ea562dc576c5073b4c3ed873cfddcd37947; only one native CREATE event differs. Target ID/path, history timestamp/sidecar, author attribution codex-discover-bacterial, model GPT-Rosalind and tool Codex are consistent. All 6 quantities, both condition IDs and comparison references retain their source-reviewed content. |
| private-review-context | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-pputida-sk4-draft-initial.json; Frozen independent private assessment and any private pre-application successor, retained only as context | context_only | The independent private review SHA256 8bc4144825f9b2a166aae15a008a6ff34dbf8ee8846860cc8621c98eceb2167e found no confirmed defect on frozen input f8548f4dc104213505b16ac22bad8ea562dc576c5073b4c3ed873cfddcd37947. It checked all six quantities, exact source genotype, timing, approximate titer, assay mixture, phosphate distinction, selected actual graphics and full native semantic rules beyond shape. This is the first canonical review; no predecessor finding disposition is fabricated. |
| native-validation | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-pputida-sk4-canonical-native.log | supports | Reviewer directly ran .venv/bin/scaleupmech validate after fresh canonical inspect: actual exit 0, twenty scale-transfer records validated. This covers native shape, quantity semantics, condition/measurement references, common endpoint names and native history links. |
| full-suite | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-next-six-20.log | supports | Root reported actual completed process exit 0. This reviewer inspected the complete saved log: lint passed, twenty records validated, 231 tests passed, 3 skipped and 7 subtests passed in 18.60 s. Root executed this gate on the held twenty-record working tree; this is attributed execution, not a reviewer-run full suite. |
| vendored | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-vendored-next-six-20.log | supports | Root reported actual completed process exit 0; this reviewer read the log confirming all 22 governed artifacts match the pinned claw revision. |

## Limits And Additional Notes

- The source 50-mL flask filling volume remains REPORTED_VOLUME_UNSPECIFIED. Absolute inoculum, post-inoculation and final amounts are not inferred; auxiliary foam capacity is not added to working volume.
- The flask sample is at 24 h and the reactor observation at the end of 10 h. The reactor literal remains approximate. This is not a common-time comparison or proof of scale-only causality.
- Paper-defined rhamnolipid includes a small HAA fraction. No purified mono-rhamnolipid endpoint, recovery correction or total reactor-plus-foam mass is inferred.
- Selected figure captions specify biological duplicates and visible bars, but do not define SD/SE or numerical uncertainty for the prose titers. No graph value or interval is digitized.
- Supplement Delft uses threefold phosphate capacity while reactor Methods specifies standard phosphate concentrations. No standard recipe is derived by division and no identical complete-medium claim is made.
- The source directly reports a higher reactor result and 38% increase while warning about exact comparison. That calculation remains attributed narrative; no new ratio, yield or significance test is constructed.
- Only Figures 6 and 8 were visually assessed for retained claims. All six supplement pages were text-read and page 2 visually inspected. Other graphics, downstream extraction engineering and LCA receive no independent scientific verdict.
- Source text, supplement and actual graphics were inspected in memory earlier in this same session; no source file or library operation was performed by this reviewer. Root owns acquisition/registration and no shared-library publication is claimed.
- No new ratio, unit conversion, yield denominator or unreported volume is inferred. Taxonomy remapping, iModulon support and PISCES resource matching are not asserted.
- The target has working-tree provenance at the held Git base. Future publication, hosted validation and merge decisions are outside this save. Canonical review helper validate/save/check integration is performed separately; structural validation does not establish scientific truth.
- This is a first canonical scientific observation. Private pre-application findings or clean assessments are preserved as context, not fabricated canonical predecessor occurrences.
- All primary sources and selected graphics were independently read before canonical creation in this same session; exact canonical equality preserves that assessed scope. No claim of a fresh source reacquisition is made.
- Session repository root: /Users/marcin/agent-work/ScaleupMech/researcher-20261213; durable private state: .temp/oa-20261213. No auxiliary checkout, canonical record edit, Git mutation or library transport by this reviewer.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T103632Z-pputida-sk4-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent scientific review of KT2440 Δflag SK4 rhamnolipid-mixture scale
  transfer
started_at: '2026-12-13T10:36:18.058361Z'
finished_at: '2026-12-13T10:36:32.753721Z'
reviewer:
  identity: Codex discover_yeast_fungal review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The bacterial agent authored the prospective input and root
    performed native CREATE. This reviewer authored neither the prospective nor canonical
    record/history. It independently read primary JATS, Table 1, the complete supplement
    text, selected actual figures and the supplement medium page, and assessed the
    frozen private draft without findings. This first canonical review independently
    verifies the exact applied content and native history.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: 'No confirmed canonical curation defect. All four volumes and two observed
  mixture titers retain exact source scope: 24-h flask versus 10-h reactor, about
  1.5 g/L approximation, mono-rhamnolipid/HAA mixture, and separate reactor/foam phases.
  Exact producer genotype, phosphate-description distinction, graphical uncertainty
  and source comparison caveat are preserved. The modeled technical process remains
  excluded. Reviewer native validation and completed root full/vendored gates passed
  on the held twenty-record working tree.'
source:
  git_revision: 14a3e1153372d9a05621ec2906f03c207fc4db06
  state: working_tree
  inputs:
  - path: data/scale_transfers/pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer.yaml
    sha256: 8fc8f28ca279248e4f594869d22b943bd18d71a5784d62b81b3f6dba82ca0a73
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: history/records/pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer/2026-12-13T103216Z-codex-discover-bacterial-8282bf.yaml
    sha256: 8f0bf490c1776f85b3ddeb136859e886fdf5810464b4198f1043320e5f466043
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: Entire named canonical record, sole CREATE sidecar, all 6 selected
    quantities, both observed conditions, all comparison references, distinct repeated
    evidence claims and explicit limits. Primary coverage is the retained-claim text,
    associated supplement and actual selected figures independently read in this same
    session.
  selection: Exact requested working-tree target at held Git base 14a3e1153372d9a05621ec2906f03c207fc4db06,
    SHA256 8fc8f28ca279248e4f594869d22b943bd18d71a5784d62b81b3f6dba82ca0a73; no sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  exclusions:
  - target: Other nineteen scientific records and future revisions
    reason: Native validation is corpus-wide; this scientific verdict assesses only
      the named maintained record.
  - target: Unselected experiments, genomic/analytical-method reconstruction, raw-data
      reproduction, downstream flowsheets and technical/economic models
    reason: This review verifies faithful reported strain cultivation evidence rather
      than independently reproducing the study or extending its source scope.
targets:
- target_id: ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  path: data/scale_transfers/pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer.yaml
  label: Pseudomonas putida KT2440 Δflag SK4 rhamnolipid-mixture scale transfer
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-support
  name: Independent retained-claims primary-source review
  status: passed
  required: true
  summary: The complete canonical claims match the source-backed independent private
    assessment in this same session. All selected quantities, genotype/strain scope,
    actual figures, assay basis, medium and uncertainty limits were checked; no new
    unsupported claim appeared in canonical CREATE.
  target_ids:
  - ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  evidence_ids:
  - source-claim-1
  - source-claim-2
  - source-claim-3
  - source-claim-4
  - source-claim-5
  - source-claim-6
  - source-claim-7
  - source-claim-8
  - source-access-rights
- check_id: application
  name: Exact canonical content and CREATE comparison
  status: passed
  required: true
  summary: Exact target and private input hashes match; all scientific fields are
    equal and all 6 quantities remain unchanged. Only the native CREATE event is added.
  target_ids:
  - ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  evidence_ids:
  - canonical-history
  - private-review-context
- check_id: native-validation
  name: Reviewer current-corpus native validation
  command: .venv/bin/scaleupmech validate
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Direct actual exit 0; twenty native records validated.
  target_ids:
  - ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  evidence_ids:
  - native-validation
  scope_note: Reviewer native execution and root integration executions are separately
    attributed. Deterministic checks do not extend scientific coverage to other records.
- check_id: full-suite
  name: Root full integration gate
  command: just check
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit 0; independently inspected log shows lint, twenty native
    records, 231 passed, 3 skipped and 7 subtests in 18.60 s.
  target_ids:
  - ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  evidence_ids:
  - full-suite
  scope_note: Reviewer native execution and root integration executions are separately
    attributed. Deterministic checks do not extend scientific coverage to other records.
- check_id: vendored
  name: Root governed-artifact gate
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit 0; independently inspected log confirms 22 governed artifacts
    match the pin.
  target_ids:
  - ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  evidence_ids:
  - vendored
  scope_note: Reviewer native execution and root integration executions are separately
    attributed. Deterministic checks do not extend scientific coverage to other records.
evidence:
- evidence_id: source-claim-1
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00976
  locator: Table 1, biosurfactant-production strains, KT2440 Δflag SK4 row; Foam Recycling
    Results, first paragraph
  accessed_at: '2026-12-13T10:29:52.547322Z'
  support: supports
  summary: The source row explicitly gives Pseudomonas putida KT2440 Δflag SK4, ΔPP_4328-PP_4344
    and ΔPP_4351-PP_4397, rhlAB at attTn7 and P14ffg. Scale-up explicitly selects
    that strain. Parent SK4, other deletion combinations and inducible SK40 remain
    separate. No collection accession, external taxonomy reassignment or additional
    genotype is inferred.
- evidence_id: source-claim-2
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00976
  locator: Flask Cultivations, S2.SS2.SSS3; Fermentation, S2.SS2.SSS5; Figure 6 and
    Figure 8 captions
  accessed_at: '2026-12-13T10:29:52.547322Z'
  support: supports
  summary: The source supplies 500-mL flask capacity and 50-mL filling volume directly.
    Keeping the latter as REPORTED_VOLUME_UNSPECIFIED preserves the source term without
    forcing initial, working or final roles. Reactor Methods explicitly distinguishes
    1.3-L nominal and 1.0-L working volume. Deep-well alternatives, seed contexts
    and foam collection capacity are not added as production scales or summed volumes.
    Flask 30 C, 300 rpm, 50-mm shaking diameter and initial OD600 0.1 are supported;
    reactor 30 C, pH 7 ±0.05, DO above 30%, 0.1 L/min/0.1 vvm, initial OD600 0.5,
    the two agitation cascade intervals, and foam return starting after one hour are
    supported.
- evidence_id: source-claim-3
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00976
  locator: Chassis Optimization, S3.SS3, second paragraph; Figure 6 actual Δflag bar
    and caption; Foam Recycling, S3.SS6, first paragraph
  accessed_at: '2026-12-13T10:29:52.547322Z'
  support: supports
  summary: The scale-up opening prose explicitly reports the highest prior titer as
    1.1 g/L and selects the engineered flagellar-deletion strain. The preceding text/figure
    identifies Δflag as the highest-producing mutant in the 24-h experiment. This
    is a defensible cross-reference rather than a result calculated from 0.47 g/L
    or 130%. The actual bar and strain labels support the assignment; no concentration
    is digitized.
- evidence_id: source-claim-4
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00976
  locator: Foam Recycling, S3.SS6, third and fourth prose paragraphs; Figure 8A actual
    plot and caption
  accessed_at: '2026-12-13T10:29:52.547322Z'
  support: supports
  summary: The source explicitly gives about 1.5 g/L at the end of a 10-h fermentation,
    and Figure 8A distinguishes reactor and foam trajectories. APPROXIMATE with the
    literal about 1.5 is faithful. The selected endpoint is the reactor-phase concentration;
    it is not pooled foam/product mass or a derived concentration. The 24-h flask
    and 10-h reactor values remain different-time observations.
- evidence_id: source-claim-5
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00976
  locator: Actual Figures 6 and 8A plus their captions
  accessed_at: '2026-12-13T10:29:52.547322Z'
  support: supports
  summary: Figure 6 has a separately labelled Δflag bar with visible capped error
    bars. Figure 8A has separate reactor/foam circles and visible uncertainty bars.
    Both captions attribute the error bars to biological duplicates without naming
    SD, SE or another statistic. The prose titers lack numerical uncertainty, and
    the record correctly avoids constructing a graphical interval or treating absent
    numeric uncertainty as absent plotted errors.
- evidence_id: source-claim-6
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00976
  locator: Analytics, Quantification of Rhamnolipids, S2.SS5.SSS5, both paragraphs
  accessed_at: '2026-12-13T10:29:52.547322Z'
  support: supports
  summary: The assay begins with cell-free broth, acetonitrile treatment, centrifugation
    and filtration, followed by reversed-phase chromatography with charged aerosol
    detection. The second paragraph explicitly defines the paper’s rhamnolipid term
    as mono-rhamnolipids plus a small HAA fraction. Both observed TITER endpoints
    therefore correctly retain the product-mixture basis without purification, recovery
    or HAA subtraction. HAA measurements and downstream extract concentrations are
    not substituted for the reported mixture titers.
- evidence_id: source-claim-7
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00976
  locator: Supplement Data_Sheet_1.PDF, section 1.2 Media, printed page 2; Figure
    6 caption; Fermentation Methods final paragraph
  accessed_at: '2026-12-13T10:29:52.547322Z'
  support: supports
  summary: The supplement’s Delft paragraph explicitly says phosphate capacity was
    increased threefold and prints 11.64 g/L K2HPO4, 4.89 g/L NaH2PO4 and 2 g/L ammonium
    sulfate. The reactor Methods explicitly says standard phosphate buffer concentrations.
    Both selected arms use 10 g/L glucose, but their complete phosphate formulations
    cannot be treated as identical or reconstructed by division. The draft records
    the article licence and absence of a separate supplement-specific notice rather
    than asserting an independently printed supplement licence.
- evidence_id: source-claim-8
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2020.00976
  locator: Foam Recycling Results fourth paragraph; selected Methods/captions; Environmental
    Assessment, Process Development
  accessed_at: '2026-12-13T10:29:52.547322Z'
  support: supports
  summary: The source explicitly compares the same flagellar-deletion strain across
    actual flask and reactor cultures, reports a 38% increase and cautions about exact
    comparison. OBSERVED_TRANSFER with SOURCE_REPORTED_DIFFERENT preserves that source
    statement without claiming matched causality or statistical equivalence. The 38%
    remains attributed narrative, not a new or directly observed measurement. The
    larger technical process is a constructed, unexamined connected process chain;
    its volumes, seed stages, flowsheet, downstream recovery and LCA results are correctly
    excluded from observed culture evidence.
- evidence_id: source-access-rights
  kind: primary_source
  reference: https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2020.00976/full
  locator: Article bibliographic identity and permissions; associated supplement and
    selected source figures
  accessed_at: '2026-12-13T10:29:52.547322Z'
  support: supports
  summary: Primary permissions explicitly credit Tiso et al. (2020) and link CC BY
    4.0. NLM metadata independently identifies the same DOI/PMID/title, open-access
    nonmanuscript status, nonretracted status and associated image/PDF assets. The
    six-page supplement is linked to this article by title/authorship and metadata,
    but its inspected text does not supply a separate licence notice; the draft preserves
    this distinction. Independently read primary NLM JATS (239682 bytes, SHA256 8f9c2c97891a3b86677d3890e5da0d9e4dfb416c4955b0725604676e5ab30fa1),
    full six-page supplement text (429062 bytes, SHA256 a30f6440fb94d53ef0f5e8c1f869576d00142c69a1a2def52136014fab648d2d),
    visually rendered supplement page 2, and actual Figures 6/8 in this same session.
    The NLM JATS is distinct from the author-read publisher XML version; hashes are
    not conflated. All canonical claims exactly match the source-reviewed input, and
    no source file was acquired in this canonical pass.
- evidence_id: canonical-history
  kind: record_content
  reference: data/scale_transfers/pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer.yaml
  locator: Complete canonical record and sole CREATE sidecar history/records/pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer/2026-12-13T103216Z-codex-discover-bacterial-8282bf.yaml
  accessed_at: '2026-12-13T10:36:32.753721Z'
  support: supports
  summary: Canonical SHA256 8fc8f28ca279248e4f594869d22b943bd18d71a5784d62b81b3f6dba82ca0a73.
    Every scientific field equals private draft SHA256 f8548f4dc104213505b16ac22bad8ea562dc576c5073b4c3ed873cfddcd37947;
    only one native CREATE event differs. Target ID/path, history timestamp/sidecar,
    author attribution codex-discover-bacterial, model GPT-Rosalind and tool Codex
    are consistent. All 6 quantities, both condition IDs and comparison references
    retain their source-reviewed content.
- evidence_id: private-review-context
  kind: prior_review
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-pputida-sk4-draft-initial.json
  locator: Frozen independent private assessment and any private pre-application successor,
    retained only as context
  accessed_at: '2026-12-13T10:36:32.753721Z'
  support: context_only
  summary: The independent private review SHA256 8bc4144825f9b2a166aae15a008a6ff34dbf8ee8846860cc8621c98eceb2167e
    found no confirmed defect on frozen input f8548f4dc104213505b16ac22bad8ea562dc576c5073b4c3ed873cfddcd37947.
    It checked all six quantities, exact source genotype, timing, approximate titer,
    assay mixture, phosphate distinction, selected actual graphics and full native
    semantic rules beyond shape. This is the first canonical review; no predecessor
    finding disposition is fabricated.
- evidence_id: native-validation
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-pputida-sk4-canonical-native.log
  accessed_at: '2026-12-13T10:36:32.753721Z'
  support: supports
  summary: 'Reviewer directly ran .venv/bin/scaleupmech validate after fresh canonical
    inspect: actual exit 0, twenty scale-transfer records validated. This covers native
    shape, quantity semantics, condition/measurement references, common endpoint names
    and native history links.'
- evidence_id: full-suite
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-next-six-20.log
  accessed_at: '2026-12-13T10:36:32.753721Z'
  support: supports
  summary: 'Root reported actual completed process exit 0. This reviewer inspected
    the complete saved log: lint passed, twenty records validated, 231 tests passed,
    3 skipped and 7 subtests passed in 18.60 s. Root executed this gate on the held
    twenty-record working tree; this is attributed execution, not a reviewer-run full
    suite.'
- evidence_id: vendored
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-vendored-next-six-20.log
  accessed_at: '2026-12-13T10:36:32.753721Z'
  support: supports
  summary: Root reported actual completed process exit 0; this reviewer read the log
    confirming all 22 governed artifacts match the pinned claw revision.
assessments:
- assessment_id: source-claim-1
  area: identity
  topic: Exact producer identity and genotype scope
  outcome: supported
  summary: The source row explicitly gives Pseudomonas putida KT2440 Δflag SK4, ΔPP_4328-PP_4344
    and ΔPP_4351-PP_4397, rhlAB at attTn7 and P14ffg. Scale-up explicitly selects
    that strain. Parent SK4, other deletion combinations and inducible SK40 remain
    separate. No collection accession, external taxonomy reassignment or additional
    genotype is inferred.
  target_ids:
  - ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  evidence_ids:
  - source-claim-1
- assessment_id: source-claim-2
  area: quantity
  topic: Four reported volumes and actual cultivation contexts
  outcome: supported
  summary: The source supplies 500-mL flask capacity and 50-mL filling volume directly.
    Keeping the latter as REPORTED_VOLUME_UNSPECIFIED preserves the source term without
    forcing initial, working or final roles. Reactor Methods explicitly distinguishes
    1.3-L nominal and 1.0-L working volume. Deep-well alternatives, seed contexts
    and foam collection capacity are not added as production scales or summed volumes.
    Flask 30 C, 300 rpm, 50-mm shaking diameter and initial OD600 0.1 are supported;
    reactor 30 C, pH 7 ±0.05, DO above 30%, 0.1 L/min/0.1 vvm, initial OD600 0.5,
    the two agitation cascade intervals, and foam return starting after one hour are
    supported.
  target_ids:
  - ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  evidence_ids:
  - source-claim-2
- assessment_id: source-claim-3
  area: quantity
  topic: Flask observation and 24-hour attribution
  outcome: supported
  summary: The scale-up opening prose explicitly reports the highest prior titer as
    1.1 g/L and selects the engineered flagellar-deletion strain. The preceding text/figure
    identifies Δflag as the highest-producing mutant in the 24-h experiment. This
    is a defensible cross-reference rather than a result calculated from 0.47 g/L
    or 130%. The actual bar and strain labels support the assignment; no concentration
    is digitized.
  target_ids:
  - ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  evidence_ids:
  - source-claim-3
- assessment_id: source-claim-4
  area: quantity
  topic: Approximate reactor result, endpoint time and foam boundary
  outcome: supported
  summary: The source explicitly gives about 1.5 g/L at the end of a 10-h fermentation,
    and Figure 8A distinguishes reactor and foam trajectories. APPROXIMATE with the
    literal about 1.5 is faithful. The selected endpoint is the reactor-phase concentration;
    it is not pooled foam/product mass or a derived concentration. The 24-h flask
    and 10-h reactor values remain different-time observations.
  target_ids:
  - ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  evidence_ids:
  - source-claim-4
- assessment_id: source-claim-5
  area: evidence
  topic: Directly inspected graphical uncertainty
  outcome: supported
  summary: Figure 6 has a separately labelled Δflag bar with visible capped error
    bars. Figure 8A has separate reactor/foam circles and visible uncertainty bars.
    Both captions attribute the error bars to biological duplicates without naming
    SD, SE or another statistic. The prose titers lack numerical uncertainty, and
    the record correctly avoids constructing a graphical interval or treating absent
    numeric uncertainty as absent plotted errors.
  target_ids:
  - ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  evidence_ids:
  - source-claim-5
- assessment_id: source-claim-6
  area: representation
  topic: Assay material and paper-defined mixture
  outcome: supported
  summary: The assay begins with cell-free broth, acetonitrile treatment, centrifugation
    and filtration, followed by reversed-phase chromatography with charged aerosol
    detection. The second paragraph explicitly defines the paper’s rhamnolipid term
    as mono-rhamnolipids plus a small HAA fraction. Both observed TITER endpoints
    therefore correctly retain the product-mixture basis without purification, recovery
    or HAA subtraction. HAA measurements and downstream extract concentrations are
    not substituted for the reported mixture titers.
  target_ids:
  - ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  evidence_ids:
  - source-claim-6
- assessment_id: source-claim-7
  area: provenance
  topic: Phosphate formulation and supplement rights boundary
  outcome: supported
  summary: The supplement’s Delft paragraph explicitly says phosphate capacity was
    increased threefold and prints 11.64 g/L K2HPO4, 4.89 g/L NaH2PO4 and 2 g/L ammonium
    sulfate. The reactor Methods explicitly says standard phosphate buffer concentrations.
    Both selected arms use 10 g/L glucose, but their complete phosphate formulations
    cannot be treated as identical or reconstructed by division. The draft records
    the article licence and absence of a separate supplement-specific notice rather
    than asserting an independently printed supplement licence.
  target_ids:
  - ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  evidence_ids:
  - source-claim-7
- assessment_id: source-claim-8
  area: scope
  topic: Comparability, source calculation and modeled exclusion
  outcome: supported
  summary: The source explicitly compares the same flagellar-deletion strain across
    actual flask and reactor cultures, reports a 38% increase and cautions about exact
    comparison. OBSERVED_TRANSFER with SOURCE_REPORTED_DIFFERENT preserves that source
    statement without claiming matched causality or statistical equivalence. The 38%
    remains attributed narrative, not a new or directly observed measurement. The
    larger technical process is a constructed, unexamined connected process chain;
    its volumes, seed stages, flowsheet, downstream recovery and LCA results are correctly
    excluded from observed culture evidence.
  target_ids:
  - ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  evidence_ids:
  - source-claim-8
- assessment_id: rights
  area: provenance
  topic: Primary identity, licence and actually inspected source extent
  outcome: supported
  summary: The primary identity and article-specific CC BY 4.0 attribution are supported.
    Source inspection includes the complete retained-claim text, selected actual graphics
    and associated supplement within the stated coverage. Supplement-specific notice
    limits and in-memory-only access are preserved.
  target_ids:
  - ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  evidence_ids:
  - source-access-rights
- assessment_id: application
  area: consistency
  topic: Exact draft-to-canonical continuity and native CREATE history
  outcome: supported
  summary: Complete parsed comparison confirms scientific equality with the independently
    reviewed final private input, apart from the native CREATE event. IDs, source
    claims, quantity fields and comparison semantics remain unchanged. The sole history
    sidecar and inline event match. No canonical defect is identified.
  target_ids:
  - ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  evidence_ids:
  - canonical-history
  - private-review-context
  - native-validation
- assessment_id: gates
  area: schema
  topic: Fresh native and attributed twenty-record integration gates
  outcome: supported
  summary: Reviewer native validation passed twenty records. Root full and vendored
    gates completed successfully and logs were independently read. These structural
    gates are distinct from this one-record scientific source assessment.
  target_ids:
  - ScaleupMech:pseudomonas-putida-kt2440-dflag-sk4-rhamnolipid-scale-transfer
  evidence_ids:
  - native-validation
  - full-suite
  - vendored
findings: []
actions: []
limitations:
- The source 50-mL flask filling volume remains REPORTED_VOLUME_UNSPECIFIED. Absolute
  inoculum, post-inoculation and final amounts are not inferred; auxiliary foam capacity
  is not added to working volume.
- The flask sample is at 24 h and the reactor observation at the end of 10 h. The
  reactor literal remains approximate. This is not a common-time comparison or proof
  of scale-only causality.
- Paper-defined rhamnolipid includes a small HAA fraction. No purified mono-rhamnolipid
  endpoint, recovery correction or total reactor-plus-foam mass is inferred.
- Selected figure captions specify biological duplicates and visible bars, but do
  not define SD/SE or numerical uncertainty for the prose titers. No graph value or
  interval is digitized.
- Supplement Delft uses threefold phosphate capacity while reactor Methods specifies
  standard phosphate concentrations. No standard recipe is derived by division and
  no identical complete-medium claim is made.
- The source directly reports a higher reactor result and 38% increase while warning
  about exact comparison. That calculation remains attributed narrative; no new ratio,
  yield or significance test is constructed.
- Only Figures 6 and 8 were visually assessed for retained claims. All six supplement
  pages were text-read and page 2 visually inspected. Other graphics, downstream extraction
  engineering and LCA receive no independent scientific verdict.
- Source text, supplement and actual graphics were inspected in memory earlier in
  this same session; no source file or library operation was performed by this reviewer.
  Root owns acquisition/registration and no shared-library publication is claimed.
- No new ratio, unit conversion, yield denominator or unreported volume is inferred.
  Taxonomy remapping, iModulon support and PISCES resource matching are not asserted.
- The target has working-tree provenance at the held Git base. Future publication,
  hosted validation and merge decisions are outside this save. Canonical review helper
  validate/save/check integration is performed separately; structural validation does
  not establish scientific truth.
notes:
- This is a first canonical scientific observation. Private pre-application findings
  or clean assessments are preserved as context, not fabricated canonical predecessor
  occurrences.
- All primary sources and selected graphics were independently read before canonical
  creation in this same session; exact canonical equality preserves that assessed
  scope. No claim of a fresh source reacquisition is made.
- 'Session repository root: /Users/marcin/agent-work/ScaleupMech/researcher-20261213;
  durable private state: .temp/oa-20261213. No auxiliary checkout, canonical record
  edit, Git mutation or library transport by this reviewer.'
links:
- https://doi.org/10.3389/fbioe.2020.00976
- https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2020.00976/full
tags:
- independent
- scientific-review
- observed-scale-transfer
- graphics-inspected
- first-canonical-review
```
