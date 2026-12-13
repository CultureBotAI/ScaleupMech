# Independent scientific review of SC-Lager2 with newly verified accession context

- Review: 20261213T123344Z-sc-lager2-accession-initial
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T12:29:52.063964Z
- Finished UTC: 2026-12-13T12:33:44.457510Z
- Reviewer: Codex discover_yeast_fungal review agent (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One minor new-source completeness/provenance finding: the current NCBI record for paper-reported PV582135 identifies isolate LVB, while the canonical record still says the external accession was unchecked. Preserve the paper’s SC-Lager2 label and accession and document the database label separately without inferring synonymy or a collection deposit. All nine retained quantities and their source-scoped cultivation comparisons remain supported. Native and attributed root integration gates passed; the new external-source finding is scientific context that those gates do not test.

## Scope And Provenance

Entire named maintained record and sole CREATE sidecar: 9 quantities, 4 conditions, 3 comparisons, all evidence placements, source restrictions and excluded arms. The canonical scope is complete; primary-source coverage is precisely bounded in the source evidence and limitations.

Selection: Exact requested target at held Git base 39cda4e9ba04f131ba4d15554410d7f64f7b1e64; canonical SHA256 c60bff90bcd96b68bc05df98bf28cf923ce60a49c0ba8c718cf52809e04b2207; no sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 39cda4e9ba04f131ba4d15554410d7f64f7b1e64.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer | data/scale_transfers/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.yaml | maintained | Saccharomyces cerevisiae SC-Lager2 dry biomass in laboratory and duplicate pilot validations |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent retained-claim primary source assessment | passed | True | ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer | All 9 quantities and all retained scientific claims remain supported within the explicitly bounded independent primary-source coverage. |
| Canonical science and native CREATE continuity | passed | True | ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer | Requested canonical and input hashes match. Entire science is equal; sole authentic CREATE agrees with sidecar and native apply receipt. |
| Reviewer native corpus validation | passed | True | ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer | Reviewer actual exit 0; 33 records. |
| Root full integration gate | passed | True | ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer | Root actual exit 0; lint, 33 records, 231 passed, 3 skipped, 7 subtests in 20.25 s. |
| Root governed-artifact gate | passed | True | ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer | Root actual exit 0; 22 governed artifacts match the pin. |
| Current external accession context completeness | failed | True | ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer | NCBI was independently checked after the private pass; the canonical record still has its earlier unchecked-state wording and omits the different database isolate label. One minor source-context follow-up is required. |

## Scientific And Domain Assessments

### Identity and molecular uncertainty

evidence: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.

The source explicitly calls the cultivated strain Saccharomyces cerevisiae SC-Lager2 from the UDLA institutional collection. The ITS similarity/placement near S. bayanus/pastorianus and source accession PV582135 are preserved without remapping the species or treating a sequence accession as a culture-collection identifier. Unseen Figure S2 is not claimed verified.

### Five volumes and four separate culture arms

evidence: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.

The explicit 2-L flask capacity and 1.4-L working volume are distinct. Both individual pilot validations use the source 83-liter capacity label, without invented working/initial/final amounts. Synthetic validation is separately labelled 0.5 L with unspecified volume role; its 500-mL wording is corroboration only. The isolated Discussion 58-L reference is not inferred to be pilot working volume.

### Four exact biomass observations

evidence: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.

Table 3 gives laboratory 10.0, pilot validation 1 9.62 and pilot validation 2 8.14 g·L−1 with shared batch/72-h conditions. Section 3.4 gives the distinct synthetic 1.8 g/L at 72 h. All literals, decimal precision, numeric transcriptions, original units and assignments match. Table maximum-column wording is preserved alongside prose endpoint descriptions without deriving a dry-weight trajectory maximum.

### Assay and endpoint classification

evidence: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.

The retained outcomes are gravimetric dry biomass per culture volume: centrifuged/washed pellets are dried to constant mass. BIOMASS and OBSERVED accurately distinguish these measured concentrations from cell counts, source-calculated growth rates, substrate-normalized yields, viability and model predictions. No substrate denominator or new ratio is introduced.

### Replicate and uncertainty scope

evidence: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.

Pilot duplication is represented as two separately reported runs, not a pooled mean. Four dry-weight outcomes lack numerical uncertainty and unambiguous assay/laboratory replication in the inspected main source. Figure 1 n=3/SD belongs to screening and is not assigned to validation. Actual Figures 2-4 show no visible error bars but are cell-count plots, not gravimetric uncertainty sources.

### Graphical and prose conflicts

evidence: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.

The graph axes use biomass wording but explicitly display cells/mL or their logarithmic transform. Figure 3A displayed range does not encompass the prose laboratory cell-count endpoint. Pilot-2 prose uses 4.7 and 4.74×10^9 cells/mL in separate passages. These excluded-cell-count conflicts and 58/83-L wording remain explicit, with no graphical digitization or silent repair.

### Media and physical controls

evidence: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.

The brewery-derived malt/yeast extract and synthetic high-purity formulation remain separate. Main-text versus Table 1 yeast-extract ranges and distinct zinc statements are unresolved; no screening level is promoted to a complete final recipe. Both low-cost scales report pH 5.5, 100 rpm and 25°C, but orbital/mechanical hydrodynamics, semi-controlled pilot operation and separate medium batches remain limits, not proven explanations.

### Comparability and source attribution

evidence: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.

The source explicitly calls low-cost transfer performance comparable despite different hydrodynamics. Two OBSERVED_TRANSFER comparisons retain that qualitative statement separately for each pilot result, with common 72-h gravimetric basis and unresolved physical/replication limits. Neither statistical equivalence nor a scale-only cause is asserted. Synthetic versus low-cost comparison remains CONTEXT_ONLY/NOT_ESTABLISHED in accord with the source caution about separately optimized conditions.

### Exclusions and exact citations

evidence: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.

Named sections, paragraph descriptions, PDF pages, table cells and graphical panels support the retained claims. Other-study Table 3 rows, viability, growth-rate/doubling-time calculations, cost and beer-performance claims remain excluded. The supplement gap is explicit and does not become a claim that omitted detail is absent from the entire publication.

### Article identity, licence and actual source coverage

provenance: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.

Article-specific CC BY 4.0 and source identity are verified. Explicit text/figure coverage supports retained claims; unavailable or uninspected material remains outside the verdict.

### Whole-record equality and authentic native CREATE

consistency: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.

All 9 complete quantity objects, every condition/comparison and all scientific context equal the independently source-reviewed input. The sole CREATE is authenticated by exact sidecar, inline metadata and root receipt.

### Fresh native and attributed root integration gates

schema: supported. Targets: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.

Reviewer native validation passed 33 records. Root full/vendored executions completed actual exit 0 and their captured logs and fingerprints were independently inspected. These checks do not broaden the scientific scope.

### Newly checked external sequence accession and isolate-label distinction

completeness: concern. Targets: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.

The accession resolves, but the current database isolate label differs from the paper label. Update two access-state statements and add separately sourced database evidence while retaining unresolved label/material correspondence and the paper-reported organism/strain.

## Findings

### SC-LAGER2-001: Newly verified NCBI isolate label is missing from accession context

minor / open / confirmed; issue key: sc-lager2-accession-isolate-label.

The canonical limitation and strain gap retain the earlier statement that PV582135 was not checked externally. A current independent NCBI ESummary check resolves PV582135.1 as Saccharomyces cerevisiae with isolate LVB in both title and isolate qualifier. Document that database label as a separate source observation, preserving the paper’s SC-Lager2 label and the sequence accession. The relationship between the labels and the identity of the sequenced versus cultivated material remain unresolved. This is new evidence to incorporate, not proof that the paper-reported strain identity or retained quantities are wrong.

## Recommended Actions And Acceptance Checks

### A1

Use the native writer to update the two accession-context statements and add narrowly scoped NCBI evidence, then obtain an independent successor for SC-LAGER2-001.

- The two former unchecked-state statements acknowledge the external PV582135.1 record and its LVB isolate label with a precise NCBI source reference.
- Paper SC-Lager2 and PV582135 remain attributed to the paper; NCBI LVB remains separately attributed to NCBI. No synonym, cultured-material identity, collection deposit or taxonomy reassignment is inferred.
- All nine complete quantities, all conditions, comparisons and paper-supported scientific context remain unchanged outside the bounded new-source additions.
- Native EDIT history and record validate; independent successor retains this exact finding, issue key and external issue; root completes fresh integration gates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary-1 | https://doi.org/10.3390/fermentation11120688; Sections 2.1-2.2, pp.2-3; Section 3.2, pp.6-7 | supports | The source explicitly calls the cultivated strain Saccharomyces cerevisiae SC-Lager2 from the UDLA institutional collection. The ITS similarity/placement near S. bayanus/pastorianus and source accession PV582135 are preserved without remapping the species or treating a sequence accession as a culture-collection identifier. Unseen Figure S2 is not claimed verified. |
| primary-2 | https://doi.org/10.3390/fermentation11120688; Section 2.6, pp.5-6; Figure 2 caption p.8; Figure 4 caption p.9; Discussion p.13 | supports | The explicit 2-L flask capacity and 1.4-L working volume are distinct. Both individual pilot validations use the source 83-liter capacity label, without invented working/initial/final amounts. Synthetic validation is separately labelled 0.5 L with unspecified volume role; its 500-mL wording is corroboration only. The isolated Discussion 58-L reference is not inferred to be pilot working volume. |
| primary-3 | https://doi.org/10.3390/fermentation11120688; Section 3.4 final sentence p.7; Section 3.5 pp.8-9; Table 3 first row p.10 | supports | Table 3 gives laboratory 10.0, pilot validation 1 9.62 and pilot validation 2 8.14 g·L−1 with shared batch/72-h conditions. Section 3.4 gives the distinct synthetic 1.8 g/L at 72 h. All literals, decimal precision, numeric transcriptions, original units and assignments match. Table maximum-column wording is preserved alongside prose endpoint descriptions without deriving a dry-weight trajectory maximum. |
| primary-4 | https://doi.org/10.3390/fermentation11120688; Sections 2.4.1-2.4.2, pp.4-5 | supports | The retained outcomes are gravimetric dry biomass per culture volume: centrifuged/washed pellets are dried to constant mass. BIOMASS and OBSERVED accurately distinguish these measured concentrations from cell counts, source-calculated growth rates, substrate-normalized yields, viability and model predictions. No substrate denominator or new ratio is introduced. |
| primary-5 | https://doi.org/10.3390/fermentation11120688; Section 3.5 pilot paragraph p.8; Figures 1-4 captions; Table 3 p.10 | supports | Pilot duplication is represented as two separately reported runs, not a pooled mean. Four dry-weight outcomes lack numerical uncertainty and unambiguous assay/laboratory replication in the inspected main source. Figure 1 n=3/SD belongs to screening and is not assigned to validation. Actual Figures 2-4 show no visible error bars but are cell-count plots, not gravimetric uncertainty sources. |
| primary-6 | https://doi.org/10.3390/fermentation11120688; Actual Figures 2-4, pp.8-9; Sections 3.5-3.6, pp.8-10; Discussion p.13 | supports | The graph axes use biomass wording but explicitly display cells/mL or their logarithmic transform. Figure 3A displayed range does not encompass the prose laboratory cell-count endpoint. Pilot-2 prose uses 4.7 and 4.74×10^9 cells/mL in separate passages. These excluded-cell-count conflicts and 58/83-L wording remain explicit, with no graphical digitization or silent repair. |
| primary-7 | https://doi.org/10.3390/fermentation11120688; Sections 2.3.1-2.3.2, Tables 1-2, Section 2.6; Discussion pp.12-13 | supports | The brewery-derived malt/yeast extract and synthetic high-purity formulation remain separate. Main-text versus Table 1 yeast-extract ranges and distinct zinc statements are unresolved; no screening level is promoted to a complete final recipe. Both low-cost scales report pH 5.5, 100 rpm and 25°C, but orbital/mechanical hydrodynamics, semi-controlled pilot operation and separate medium batches remain limits, not proven explanations. |
| primary-8 | https://doi.org/10.3390/fermentation11120688; Discussion p.13 transfer/variability paragraphs; Sections 2.6 and 3.5; Section 3.6 first two paragraphs pp.9-10 | supports | The source explicitly calls low-cost transfer performance comparable despite different hydrodynamics. Two OBSERVED_TRANSFER comparisons retain that qualitative statement separately for each pilot result, with common 72-h gravimetric basis and unresolved physical/replication limits. Neither statistical equivalence nor a scale-only cause is asserted. Synthetic versus low-cost comparison remains CONTEXT_ONLY/NOT_ESTABLISHED in accord with the source caution about separately optimized conditions. |
| primary-9 | https://doi.org/10.3390/fermentation11120688; All 14 distinct evidence objects and 77 placements; Table 3 other-study rows; supplement list p.14 | supports | Named sections, paragraph descriptions, PDF pages, table cells and graphical panels support the retained claims. Other-study Table 3 rows, viability, growth-rate/doubling-time calculations, cost and beer-performance claims remain excluded. The supplement gap is explicit and does not become a claim that omitted detail is absent from the entire publication. |
| rights-source | https://www.mdpi.com/2311-5637/11/12/688; Original PDF all 16 pages text; actual Figures 2–4 on pages 8–9 and Table 3 page 10; first-page rights; official publisher metadata | supports | Article identity and CC BY 4.0 were independently verified in the original PDF and corroborated on the official publisher page. The original 16-page PDF was 2205806 bytes, SHA256 e814d00ab04fbe7eca561f2ce9271750c74175fb4fe662b6153c93a24758c8ed. All 16 pages were independently text-read, with truncated early output supplemented by complete pages 1–3. Pages 8–10 were also individually rendered and actually viewed for Figures 2–4 and Table 3. In-memory JPEG render SHA256 values were b42896644fe0e1014441af2ffe09cb542303bf9581d77f98b61b2907e709a8a8; 98d27130c25d2fe9a01a6f42241f37de09e8fae5ef324a17477e020da3b245a8; 45bc7a79a4ccc136c3c542f9ede0d89633a093a0795f641162bbb0302c39d3f6. These identify review renderings, not publisher image objects. Figure 1 artwork and SI were not viewed; the official supplement link failed in the web reader. Main text supports the retained quantities, while SI-dependent recipes and phylogenetic detail remain unreviewed. These are earlier same-session independent readings, not new source acquisition or library-publication attestations. |
| canonical-continuity | data/scale_transfers/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.yaml; Entire record and sole CREATE sidecar history/records/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer/2026-12-13T122508Z-codex-review-yanglinensis-770c3e.yaml | supports | Exact canonical SHA256 c60bff90bcd96b68bc05df98bf28cf923ce60a49c0ba8c718cf52809e04b2207 matches the request. Every scientific field equals independently reviewed input SHA256 2bda2a39af045446901cb0c6c40a9e0388d7b41d432b80ffe8d88ffd74262ab2; only authentic CREATE history was added. All 9 complete quantities, 4 conditions, 3 comparisons and every evidence placement are unchanged. Inline and sidecar target, timestamp, CREATE type, summary and Yang author identity agree; root native apply receipt records actual exit 0. |
| private-context | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-sc-lager2-draft-initial.json; Complete independent private assessment, quantity audit, source fingerprints and evidence-placement audit | context_only | Captured private review SHA256 b984c020f497af9a7efc261601d49192568a12826177ecfcad6802f246daad5a was a pass with limitations and no findings. It documents the independent primary-source reading supporting unchanged canonical science. This is the first canonical observation for the target; private prospective checks are not manufactured canonical predecessors or resolutions. |
| native-validation | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-gs115-sc-lager2-canonical-native.log | supports | Reviewer directly ran .venv/bin/scaleupmech validate during this two-record canonical review session after GS115 helper inspection. Actual exit 0; all 33 records validated, including native quantities, reference/name semantics and history. The same unchanged-corpus execution supports both sequential reviews. |
| full-suite | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-thirty-three-initial.log | supports | Root directly executed just check after all three CREATEs and observed process exit 0 in session 69266. Reviewer independently read the log and verified its SHA256 against the captured terminal receipt: lint passed; 33 records validated; 231 tests passed, 3 skipped and 7 subtests passed in 20.25 s. This is attributed root execution, not a reviewer-run full suite. |
| vendored | /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-vendored-thirty-three-initial.log | supports | Root directly executed just check-vendored and observed process exit 0 in session 26112. Reviewer independently read the complete log and verified its SHA256 against the terminal receipt: all 22 governed artifacts match the pinned revision. |
| ncbi-accession | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=nuccore&amp;id=2966092226&amp;retmode=json; ESummary result UID 2966092226: accessionversion, organism, title, subtype and subname | partial | Independently retrieved and read the complete anonymous NCBI ESummary response in memory: 823 bytes, SHA256 dc2d6944665511f4c360d7f44e0f55a4a94829ba93c9553e4548847e55b67802. It identifies accession version PV582135.1 and Saccharomyces cerevisiae; title and isolate qualifier give LVB. This confirms external sequence-record identity and a different isolate label from the paper, without proving that SC-Lager2 and LVB are synonyms, that the sequence derives from the cultivated material, or that a culture-collection deposit exists. No alignment, phylogeny reconstruction or sequence-content verification was performed. |
| accession-fields | data/scale_transfers/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.yaml; limitations[0]; research_gaps[0].reason; paper-attributed organism.evidence[0] | partial | The limitation states that the external accession was not verified and the gap says it is not externally validated. That historical access limitation was honest in the prospective pass, but the current independently inspected database context is now missing. The existing organism evidence accurately attributes SC-Lager2 and PV582135 to the paper; it need not be rewritten into a synonym or database-identity assertion. |

## Limits And Additional Notes

- Pilot working volume, absolute inoculum/final amounts, complete run-specific recipes and the 58/83-L discrepancy remain unresolved.
- Selected dry-weight analytical/laboratory replication and numeric uncertainty remain unspecified in the inspected main article; pilot outcomes remain individual runs.
- Actual main Figures 2-4 and Table 3 were viewed; Figure 1 artwork and supplement figures/tables were not. Supplement access remains an explicit coverage limit, not proof of absence.
- No new arithmetic, unit conversion, graphical digitization, experimental causal claim or source redistribution was introduced.
- The main-source gravimetric endpoints support the selected record despite uninspected supplementary tables/figures; no claim of complete publication-wide coverage or absence of supplementary detail is made.
- Source fingerprints and source-reading times come from this reviewer’s earlier independent same-session assessment; present work freshly verifies canonical science and CREATE. No new source files, source-library calls, Git changes or scientific-record edits were performed.
- The review covers these exact held working-tree bytes. Root full/vendored executions are explicitly attributed and do not establish other-record scientific support, hosted checks, future publication or merge.
- The current external check is ESummary metadata only. It establishes the present accession/title/isolate fields, not sequence alignment, taxonomic resolution, strain synonymy or a collection deposit. No inference is made from the database creation/update dates to the paper’s data provenance.
- This is the first canonical scientific observation for this target and the first canonical occurrence of SC-LAGER2-001. The earlier private pass predated the external check and remains immutable; it is context only and is not a canonical predecessor or a resolution.
- An ignored-inclusive search of reviews/structured for both exact GS115 and SC-Lager2 target slugs found no earlier canonical bundle before these saves. Scientific records, histories, source files, Git and library state were not changed by this reviewer.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T123344Z-sc-lager2-accession-initial
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent scientific review of SC-Lager2 with newly verified accession context
started_at: '2026-12-13T12:29:52.063964Z'
finished_at: '2026-12-13T12:33:44.457510Z'
reviewer:
  identity: Codex discover_yeast_fungal review agent
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: Yang (/root/review_yanglinensis) authored the prospective scientific
    input; root executed native CREATE with that author attribution. This reviewer
    authored neither science nor history. It independently read the primary sources
    and relevant actual graphics, assessed the frozen input, and now freshly inspects
    exact canonical science and CREATE provenance.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: 'One minor new-source completeness/provenance finding: the current NCBI record
  for paper-reported PV582135 identifies isolate LVB, while the canonical record still
  says the external accession was unchecked. Preserve the paper’s SC-Lager2 label
  and accession and document the database label separately without inferring synonymy
  or a collection deposit. All nine retained quantities and their source-scoped cultivation
  comparisons remain supported. Native and attributed root integration gates passed;
  the new external-source finding is scientific context that those gates do not test.'
source:
  git_revision: 39cda4e9ba04f131ba4d15554410d7f64f7b1e64
  state: working_tree
  inputs:
  - path: .temp/oa-20261213/check-thirty-three-initial.log
    sha256: c75738d331e6ab47be6a3a8ba7cf30db37f8ff91ba7dd657bea82f1795ada641
    role: context
  - path: .temp/oa-20261213/check-vendored-thirty-three-initial.log
    sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
    role: context
  - path: .temp/oa-20261213/review-sc-lager2-draft-initial.json
    sha256: b984c020f497af9a7efc261601d49192568a12826177ecfcad6802f246daad5a
    role: context
  - path: .temp/oa-20261213/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.json
    sha256: 2bda2a39af045446901cb0c6c40a9e0388d7b41d432b80ffe8d88ffd74262ab2
    role: context
  - path: .temp/oa-20261213/sc-lager2-reviewer-ncbi-access.json
    sha256: 4e7bfd7e52e6f6e5464a4dbda3dded291a9b3985fdeab1c8aa343780deae67e3
    role: context
  - path: .temp/oa-20261213/thirty-three-gates-terminal-receipt.json
    sha256: b3964d83c95b40f610d8ded315196c2b32b4d58f7f682d8f0df29f0629d2c54c
    role: context
  - path: .temp/oa-20261213/thirty-three-native-apply-receipts.json
    sha256: 28fed32beb160b07fd788749cc4bbfab738b714bea7cd4401984d872cb1fd2a8
    role: context
  - path: data/scale_transfers/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.yaml
    sha256: c60bff90bcd96b68bc05df98bf28cf923ce60a49c0ba8c718cf52809e04b2207
    role: target
  - path: docs/record-review-profile.md
    sha256: f2faaf44603e804e377f10f63d9ed5a523b8557e610f68c20bf02c24a02fd0d4
    role: context
  - path: history/records/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer/2026-12-13T122508Z-codex-review-yanglinensis-770c3e.yaml
    sha256: cd08f594df158ace436e4ba955001b9b5f45426c2e954deb531978dafb72f7f6
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: 'Entire named maintained record and sole CREATE sidecar: 9 quantities,
    4 conditions, 3 comparisons, all evidence placements, source restrictions and
    excluded arms. The canonical scope is complete; primary-source coverage is precisely
    bounded in the source evidence and limitations.'
  selection: Exact requested target at held Git base 39cda4e9ba04f131ba4d15554410d7f64f7b1e64;
    canonical SHA256 c60bff90bcd96b68bc05df98bf28cf923ce60a49c0ba8c718cf52809e04b2207;
    no sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  exclusions:
  - target: Other 32 records and future versions
    reason: Corpus validation does not confer scientific support on other records
      or later bytes.
  - target: Unselected cell-count/rate and viability results, other-study Table 3
      rows, costs and brewing-performance claims
    reason: These do not supply the four retained gravimetric outcomes. Figure 1 artwork,
      supplementary tables/figures and external accession resolution remain unreviewed.
targets:
- target_id: ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  path: data/scale_transfers/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.yaml
  label: Saccharomyces cerevisiae SC-Lager2 dry biomass in laboratory and duplicate
    pilot validations
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-support
  name: Independent retained-claim primary source assessment
  status: passed
  required: true
  summary: All 9 quantities and all retained scientific claims remain supported within
    the explicitly bounded independent primary-source coverage.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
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
  name: Canonical science and native CREATE continuity
  status: passed
  required: true
  summary: Requested canonical and input hashes match. Entire science is equal; sole
    authentic CREATE agrees with sidecar and native apply receipt.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - canonical-continuity
  - private-context
- check_id: native-validation
  name: Reviewer native corpus validation
  command: .venv/bin/scaleupmech validate
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Reviewer actual exit 0; 33 records.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - native-validation
  scope_note: Reviewer native and root integration executions are separately attributed.
    The common native execution is reused across these sequential reviews of unchanged
    corpus bytes; no hosted or other-record scientific verdict is asserted.
- check_id: full-suite
  name: Root full integration gate
  command: just check
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit 0; lint, 33 records, 231 passed, 3 skipped, 7 subtests
    in 20.25 s.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - full-suite
  scope_note: Reviewer native and root integration executions are separately attributed.
    The common native execution is reused across these sequential reviews of unchanged
    corpus bytes; no hosted or other-record scientific verdict is asserted.
- check_id: vendored
  name: Root governed-artifact gate
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: Root actual exit 0; 22 governed artifacts match the pin.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - vendored
  scope_note: Reviewer native and root integration executions are separately attributed.
    The common native execution is reused across these sequential reviews of unchanged
    corpus bytes; no hosted or other-record scientific verdict is asserted.
- check_id: external-accession-context
  name: Current external accession context completeness
  status: failed
  required: true
  summary: NCBI was independently checked after the private pass; the canonical record
    still has its earlier unchecked-state wording and omits the different database
    isolate label. One minor source-context follow-up is required.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - ncbi-accession
  - accession-fields
evidence:
- evidence_id: primary-1
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation11120688
  locator: Sections 2.1-2.2, pp.2-3; Section 3.2, pp.6-7
  accessed_at: '2026-12-13T12:22:27.694169Z'
  support: supports
  summary: The source explicitly calls the cultivated strain Saccharomyces cerevisiae
    SC-Lager2 from the UDLA institutional collection. The ITS similarity/placement
    near S. bayanus/pastorianus and source accession PV582135 are preserved without
    remapping the species or treating a sequence accession as a culture-collection
    identifier. Unseen Figure S2 is not claimed verified.
- evidence_id: primary-2
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation11120688
  locator: Section 2.6, pp.5-6; Figure 2 caption p.8; Figure 4 caption p.9; Discussion
    p.13
  accessed_at: '2026-12-13T12:22:27.694169Z'
  support: supports
  summary: The explicit 2-L flask capacity and 1.4-L working volume are distinct.
    Both individual pilot validations use the source 83-liter capacity label, without
    invented working/initial/final amounts. Synthetic validation is separately labelled
    0.5 L with unspecified volume role; its 500-mL wording is corroboration only.
    The isolated Discussion 58-L reference is not inferred to be pilot working volume.
- evidence_id: primary-3
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation11120688
  locator: Section 3.4 final sentence p.7; Section 3.5 pp.8-9; Table 3 first row p.10
  accessed_at: '2026-12-13T12:22:27.694169Z'
  support: supports
  summary: Table 3 gives laboratory 10.0, pilot validation 1 9.62 and pilot validation
    2 8.14 g·L−1 with shared batch/72-h conditions. Section 3.4 gives the distinct
    synthetic 1.8 g/L at 72 h. All literals, decimal precision, numeric transcriptions,
    original units and assignments match. Table maximum-column wording is preserved
    alongside prose endpoint descriptions without deriving a dry-weight trajectory
    maximum.
- evidence_id: primary-4
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation11120688
  locator: Sections 2.4.1-2.4.2, pp.4-5
  accessed_at: '2026-12-13T12:22:27.694169Z'
  support: supports
  summary: 'The retained outcomes are gravimetric dry biomass per culture volume:
    centrifuged/washed pellets are dried to constant mass. BIOMASS and OBSERVED accurately
    distinguish these measured concentrations from cell counts, source-calculated
    growth rates, substrate-normalized yields, viability and model predictions. No
    substrate denominator or new ratio is introduced.'
- evidence_id: primary-5
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation11120688
  locator: Section 3.5 pilot paragraph p.8; Figures 1-4 captions; Table 3 p.10
  accessed_at: '2026-12-13T12:22:27.694169Z'
  support: supports
  summary: Pilot duplication is represented as two separately reported runs, not a
    pooled mean. Four dry-weight outcomes lack numerical uncertainty and unambiguous
    assay/laboratory replication in the inspected main source. Figure 1 n=3/SD belongs
    to screening and is not assigned to validation. Actual Figures 2-4 show no visible
    error bars but are cell-count plots, not gravimetric uncertainty sources.
- evidence_id: primary-6
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation11120688
  locator: Actual Figures 2-4, pp.8-9; Sections 3.5-3.6, pp.8-10; Discussion p.13
  accessed_at: '2026-12-13T12:22:27.694169Z'
  support: supports
  summary: The graph axes use biomass wording but explicitly display cells/mL or their
    logarithmic transform. Figure 3A displayed range does not encompass the prose
    laboratory cell-count endpoint. Pilot-2 prose uses 4.7 and 4.74×10^9 cells/mL
    in separate passages. These excluded-cell-count conflicts and 58/83-L wording
    remain explicit, with no graphical digitization or silent repair.
- evidence_id: primary-7
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation11120688
  locator: Sections 2.3.1-2.3.2, Tables 1-2, Section 2.6; Discussion pp.12-13
  accessed_at: '2026-12-13T12:22:27.694169Z'
  support: supports
  summary: The brewery-derived malt/yeast extract and synthetic high-purity formulation
    remain separate. Main-text versus Table 1 yeast-extract ranges and distinct zinc
    statements are unresolved; no screening level is promoted to a complete final
    recipe. Both low-cost scales report pH 5.5, 100 rpm and 25°C, but orbital/mechanical
    hydrodynamics, semi-controlled pilot operation and separate medium batches remain
    limits, not proven explanations.
- evidence_id: primary-8
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation11120688
  locator: Discussion p.13 transfer/variability paragraphs; Sections 2.6 and 3.5;
    Section 3.6 first two paragraphs pp.9-10
  accessed_at: '2026-12-13T12:22:27.694169Z'
  support: supports
  summary: The source explicitly calls low-cost transfer performance comparable despite
    different hydrodynamics. Two OBSERVED_TRANSFER comparisons retain that qualitative
    statement separately for each pilot result, with common 72-h gravimetric basis
    and unresolved physical/replication limits. Neither statistical equivalence nor
    a scale-only cause is asserted. Synthetic versus low-cost comparison remains CONTEXT_ONLY/NOT_ESTABLISHED
    in accord with the source caution about separately optimized conditions.
- evidence_id: primary-9
  kind: primary_source
  reference: https://doi.org/10.3390/fermentation11120688
  locator: All 14 distinct evidence objects and 77 placements; Table 3 other-study
    rows; supplement list p.14
  accessed_at: '2026-12-13T12:22:27.694169Z'
  support: supports
  summary: Named sections, paragraph descriptions, PDF pages, table cells and graphical
    panels support the retained claims. Other-study Table 3 rows, viability, growth-rate/doubling-time
    calculations, cost and beer-performance claims remain excluded. The supplement
    gap is explicit and does not become a claim that omitted detail is absent from
    the entire publication.
- evidence_id: rights-source
  kind: primary_source
  reference: https://www.mdpi.com/2311-5637/11/12/688
  locator: Original PDF all 16 pages text; actual Figures 2–4 on pages 8–9 and Table
    3 page 10; first-page rights; official publisher metadata
  accessed_at: '2026-12-13T12:22:27.694169Z'
  support: supports
  summary: Article identity and CC BY 4.0 were independently verified in the original
    PDF and corroborated on the official publisher page. The original 16-page PDF
    was 2205806 bytes, SHA256 e814d00ab04fbe7eca561f2ce9271750c74175fb4fe662b6153c93a24758c8ed.
    All 16 pages were independently text-read, with truncated early output supplemented
    by complete pages 1–3. Pages 8–10 were also individually rendered and actually
    viewed for Figures 2–4 and Table 3. In-memory JPEG render SHA256 values were b42896644fe0e1014441af2ffe09cb542303bf9581d77f98b61b2907e709a8a8;
    98d27130c25d2fe9a01a6f42241f37de09e8fae5ef324a17477e020da3b245a8; 45bc7a79a4ccc136c3c542f9ede0d89633a093a0795f641162bbb0302c39d3f6.
    These identify review renderings, not publisher image objects. Figure 1 artwork
    and SI were not viewed; the official supplement link failed in the web reader.
    Main text supports the retained quantities, while SI-dependent recipes and phylogenetic
    detail remain unreviewed. These are earlier same-session independent readings,
    not new source acquisition or library-publication attestations.
- evidence_id: canonical-continuity
  kind: record_content
  reference: data/scale_transfers/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.yaml
  locator: Entire record and sole CREATE sidecar history/records/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer/2026-12-13T122508Z-codex-review-yanglinensis-770c3e.yaml
  accessed_at: '2026-12-13T12:33:44.457510Z'
  support: supports
  summary: Exact canonical SHA256 c60bff90bcd96b68bc05df98bf28cf923ce60a49c0ba8c718cf52809e04b2207
    matches the request. Every scientific field equals independently reviewed input
    SHA256 2bda2a39af045446901cb0c6c40a9e0388d7b41d432b80ffe8d88ffd74262ab2; only
    authentic CREATE history was added. All 9 complete quantities, 4 conditions, 3
    comparisons and every evidence placement are unchanged. Inline and sidecar target,
    timestamp, CREATE type, summary and Yang author identity agree; root native apply
    receipt records actual exit 0.
- evidence_id: private-context
  kind: prior_review
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-sc-lager2-draft-initial.json
  locator: Complete independent private assessment, quantity audit, source fingerprints
    and evidence-placement audit
  accessed_at: '2026-12-13T12:33:44.457510Z'
  support: context_only
  summary: Captured private review SHA256 b984c020f497af9a7efc261601d49192568a12826177ecfcad6802f246daad5a
    was a pass with limitations and no findings. It documents the independent primary-source
    reading supporting unchanged canonical science. This is the first canonical observation
    for the target; private prospective checks are not manufactured canonical predecessors
    or resolutions.
- evidence_id: native-validation
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/review-gs115-sc-lager2-canonical-native.log
  accessed_at: '2026-12-13T12:33:44.457510Z'
  support: supports
  summary: Reviewer directly ran .venv/bin/scaleupmech validate during this two-record
    canonical review session after GS115 helper inspection. Actual exit 0; all 33
    records validated, including native quantities, reference/name semantics and history.
    The same unchanged-corpus execution supports both sequential reviews.
- evidence_id: full-suite
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-thirty-three-initial.log
  accessed_at: '2026-12-13T12:33:44.457510Z'
  support: supports
  summary: 'Root directly executed just check after all three CREATEs and observed
    process exit 0 in session 69266. Reviewer independently read the log and verified
    its SHA256 against the captured terminal receipt: lint passed; 33 records validated;
    231 tests passed, 3 skipped and 7 subtests passed in 20.25 s. This is attributed
    root execution, not a reviewer-run full suite.'
- evidence_id: vendored
  kind: validation
  reference: /Users/marcin/agent-work/ScaleupMech/researcher-20261213/.temp/oa-20261213/check-vendored-thirty-three-initial.log
  accessed_at: '2026-12-13T12:33:44.457510Z'
  support: supports
  summary: 'Root directly executed just check-vendored and observed process exit 0
    in session 26112. Reviewer independently read the complete log and verified its
    SHA256 against the terminal receipt: all 22 governed artifacts match the pinned
    revision.'
- evidence_id: ncbi-accession
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=nuccore&id=2966092226&retmode=json
  locator: 'ESummary result UID 2966092226: accessionversion, organism, title, subtype
    and subname'
  accessed_at: '2026-12-13T12:32:03.770297Z'
  support: partial
  summary: 'Independently retrieved and read the complete anonymous NCBI ESummary
    response in memory: 823 bytes, SHA256 dc2d6944665511f4c360d7f44e0f55a4a94829ba93c9553e4548847e55b67802.
    It identifies accession version PV582135.1 and Saccharomyces cerevisiae; title
    and isolate qualifier give LVB. This confirms external sequence-record identity
    and a different isolate label from the paper, without proving that SC-Lager2 and
    LVB are synonyms, that the sequence derives from the cultivated material, or that
    a culture-collection deposit exists. No alignment, phylogeny reconstruction or
    sequence-content verification was performed.'
- evidence_id: accession-fields
  kind: record_content
  reference: data/scale_transfers/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.yaml
  locator: limitations[0]; research_gaps[0].reason; paper-attributed organism.evidence[0]
  accessed_at: '2026-12-13T12:33:44.457510Z'
  support: partial
  summary: The limitation states that the external accession was not verified and
    the gap says it is not externally validated. That historical access limitation
    was honest in the prospective pass, but the current independently inspected database
    context is now missing. The existing organism evidence accurately attributes SC-Lager2
    and PV582135 to the paper; it need not be rewritten into a synonym or database-identity
    assertion.
assessments:
- assessment_id: primary-1
  area: evidence
  topic: Identity and molecular uncertainty
  outcome: supported
  summary: The source explicitly calls the cultivated strain Saccharomyces cerevisiae
    SC-Lager2 from the UDLA institutional collection. The ITS similarity/placement
    near S. bayanus/pastorianus and source accession PV582135 are preserved without
    remapping the species or treating a sequence accession as a culture-collection
    identifier. Unseen Figure S2 is not claimed verified.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - primary-1
- assessment_id: primary-2
  area: evidence
  topic: Five volumes and four separate culture arms
  outcome: supported
  summary: The explicit 2-L flask capacity and 1.4-L working volume are distinct.
    Both individual pilot validations use the source 83-liter capacity label, without
    invented working/initial/final amounts. Synthetic validation is separately labelled
    0.5 L with unspecified volume role; its 500-mL wording is corroboration only.
    The isolated Discussion 58-L reference is not inferred to be pilot working volume.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - primary-2
- assessment_id: primary-3
  area: evidence
  topic: Four exact biomass observations
  outcome: supported
  summary: Table 3 gives laboratory 10.0, pilot validation 1 9.62 and pilot validation
    2 8.14 g·L−1 with shared batch/72-h conditions. Section 3.4 gives the distinct
    synthetic 1.8 g/L at 72 h. All literals, decimal precision, numeric transcriptions,
    original units and assignments match. Table maximum-column wording is preserved
    alongside prose endpoint descriptions without deriving a dry-weight trajectory
    maximum.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - primary-3
- assessment_id: primary-4
  area: evidence
  topic: Assay and endpoint classification
  outcome: supported
  summary: 'The retained outcomes are gravimetric dry biomass per culture volume:
    centrifuged/washed pellets are dried to constant mass. BIOMASS and OBSERVED accurately
    distinguish these measured concentrations from cell counts, source-calculated
    growth rates, substrate-normalized yields, viability and model predictions. No
    substrate denominator or new ratio is introduced.'
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - primary-4
- assessment_id: primary-5
  area: evidence
  topic: Replicate and uncertainty scope
  outcome: supported
  summary: Pilot duplication is represented as two separately reported runs, not a
    pooled mean. Four dry-weight outcomes lack numerical uncertainty and unambiguous
    assay/laboratory replication in the inspected main source. Figure 1 n=3/SD belongs
    to screening and is not assigned to validation. Actual Figures 2-4 show no visible
    error bars but are cell-count plots, not gravimetric uncertainty sources.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - primary-5
- assessment_id: primary-6
  area: evidence
  topic: Graphical and prose conflicts
  outcome: supported
  summary: The graph axes use biomass wording but explicitly display cells/mL or their
    logarithmic transform. Figure 3A displayed range does not encompass the prose
    laboratory cell-count endpoint. Pilot-2 prose uses 4.7 and 4.74×10^9 cells/mL
    in separate passages. These excluded-cell-count conflicts and 58/83-L wording
    remain explicit, with no graphical digitization or silent repair.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - primary-6
- assessment_id: primary-7
  area: evidence
  topic: Media and physical controls
  outcome: supported
  summary: The brewery-derived malt/yeast extract and synthetic high-purity formulation
    remain separate. Main-text versus Table 1 yeast-extract ranges and distinct zinc
    statements are unresolved; no screening level is promoted to a complete final
    recipe. Both low-cost scales report pH 5.5, 100 rpm and 25°C, but orbital/mechanical
    hydrodynamics, semi-controlled pilot operation and separate medium batches remain
    limits, not proven explanations.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - primary-7
- assessment_id: primary-8
  area: evidence
  topic: Comparability and source attribution
  outcome: supported
  summary: The source explicitly calls low-cost transfer performance comparable despite
    different hydrodynamics. Two OBSERVED_TRANSFER comparisons retain that qualitative
    statement separately for each pilot result, with common 72-h gravimetric basis
    and unresolved physical/replication limits. Neither statistical equivalence nor
    a scale-only cause is asserted. Synthetic versus low-cost comparison remains CONTEXT_ONLY/NOT_ESTABLISHED
    in accord with the source caution about separately optimized conditions.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - primary-8
- assessment_id: primary-9
  area: evidence
  topic: Exclusions and exact citations
  outcome: supported
  summary: Named sections, paragraph descriptions, PDF pages, table cells and graphical
    panels support the retained claims. Other-study Table 3 rows, viability, growth-rate/doubling-time
    calculations, cost and beer-performance claims remain excluded. The supplement
    gap is explicit and does not become a claim that omitted detail is absent from
    the entire publication.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - primary-9
- assessment_id: rights
  area: provenance
  topic: Article identity, licence and actual source coverage
  outcome: supported
  summary: Article-specific CC BY 4.0 and source identity are verified. Explicit text/figure
    coverage supports retained claims; unavailable or uninspected material remains
    outside the verdict.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - rights-source
- assessment_id: canonical
  area: consistency
  topic: Whole-record equality and authentic native CREATE
  outcome: supported
  summary: All 9 complete quantity objects, every condition/comparison and all scientific
    context equal the independently source-reviewed input. The sole CREATE is authenticated
    by exact sidecar, inline metadata and root receipt.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - canonical-continuity
  - private-context
  - native-validation
- assessment_id: gates
  area: schema
  topic: Fresh native and attributed root integration gates
  outcome: supported
  summary: Reviewer native validation passed 33 records. Root full/vendored executions
    completed actual exit 0 and their captured logs and fingerprints were independently
    inspected. These checks do not broaden the scientific scope.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - native-validation
  - full-suite
  - vendored
- assessment_id: accession-context
  area: completeness
  topic: Newly checked external sequence accession and isolate-label distinction
  outcome: concern
  summary: The accession resolves, but the current database isolate label differs
    from the paper label. Update two access-state statements and add separately sourced
    database evidence while retaining unresolved label/material correspondence and
    the paper-reported organism/strain.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  evidence_ids:
  - ncbi-accession
  - accession-fields
  - primary-1
findings:
- finding_id: SC-LAGER2-001
  issue_key: sc-lager2-accession-isolate-label
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: Newly verified NCBI isolate label is missing from accession context
  description: The canonical limitation and strain gap retain the earlier statement
    that PV582135 was not checked externally. A current independent NCBI ESummary
    check resolves PV582135.1 as Saccharomyces cerevisiae with isolate LVB in both
    title and isolate qualifier. Document that database label as a separate source
    observation, preserving the paper’s SC-Lager2 label and the sequence accession.
    The relationship between the labels and the identity of the sequenced versus cultivated
    material remain unresolved. This is new evidence to incorporate, not proof that
    the paper-reported strain identity or retained quantities are wrong.
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  field_paths:
  - organism.evidence
  - limitations[0]
  - research_gaps[0].reason
  - evidence
  evidence_ids:
  - ncbi-accession
  - accession-fields
  - primary-1
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  rule_id: 'docs/record-review-profile.md and review-yaml-record: verify relied-on
    stable source identifiers and preserve source-specific identity conflicts'
  native_severity: minor
  normalization_reason: Bounded source-context/provenance update. The paper-attributed
    organism and strain, all nine quantities and their cultivation scope remain supported.
    No taxonomy reassignment, synonym inference or quantitative correction follows.
  external_issues:
  - https://github.com/CultureBotAI/ScaleupMech/issues/29
actions:
- action_id: A1
  description: Use the native writer to update the two accession-context statements
    and add narrowly scoped NCBI evidence, then obtain an independent successor for
    SC-LAGER2-001.
  finding_ids:
  - SC-LAGER2-001
  target_ids:
  - ScaleupMech:saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/saccharomyces-cerevisiae-sc-lager2-biomass-scale-transfer.yaml
    role: Native scientific record maintained through just new-history
  acceptance_checks:
  - The two former unchecked-state statements acknowledge the external PV582135.1
    record and its LVB isolate label with a precise NCBI source reference.
  - Paper SC-Lager2 and PV582135 remain attributed to the paper; NCBI LVB remains
    separately attributed to NCBI. No synonym, cultured-material identity, collection
    deposit or taxonomy reassignment is inferred.
  - All nine complete quantities, all conditions, comparisons and paper-supported
    scientific context remain unchanged outside the bounded new-source additions.
  - Native EDIT history and record validate; independent successor retains this exact
    finding, issue key and external issue; root completes fresh integration gates.
limitations:
- Pilot working volume, absolute inoculum/final amounts, complete run-specific recipes
  and the 58/83-L discrepancy remain unresolved.
- Selected dry-weight analytical/laboratory replication and numeric uncertainty remain
  unspecified in the inspected main article; pilot outcomes remain individual runs.
- Actual main Figures 2-4 and Table 3 were viewed; Figure 1 artwork and supplement
  figures/tables were not. Supplement access remains an explicit coverage limit, not
  proof of absence.
- No new arithmetic, unit conversion, graphical digitization, experimental causal
  claim or source redistribution was introduced.
- The main-source gravimetric endpoints support the selected record despite uninspected
  supplementary tables/figures; no claim of complete publication-wide coverage or
  absence of supplementary detail is made.
- Source fingerprints and source-reading times come from this reviewer’s earlier independent
  same-session assessment; present work freshly verifies canonical science and CREATE.
  No new source files, source-library calls, Git changes or scientific-record edits
  were performed.
- The review covers these exact held working-tree bytes. Root full/vendored executions
  are explicitly attributed and do not establish other-record scientific support,
  hosted checks, future publication or merge.
- The current external check is ESummary metadata only. It establishes the present
  accession/title/isolate fields, not sequence alignment, taxonomic resolution, strain
  synonymy or a collection deposit. No inference is made from the database creation/update
  dates to the paper’s data provenance.
notes:
- This is the first canonical scientific observation for this target and the first
  canonical occurrence of SC-LAGER2-001. The earlier private pass predated the external
  check and remains immutable; it is context only and is not a canonical predecessor
  or a resolution.
- An ignored-inclusive search of reviews/structured for both exact GS115 and SC-Lager2
  target slugs found no earlier canonical bundle before these saves. Scientific records,
  histories, source files, Git and library state were not changed by this reviewer.
links:
- https://doi.org/10.3390/fermentation11120688
- https://www.mdpi.com/2311-5637/11/12/688
- https://www.ncbi.nlm.nih.gov/nuccore/PV582135.1
- https://github.com/CultureBotAI/ScaleupMech/issues/29
tags:
- independent
- scientific-review
- first-canonical-review
- graphics-inspected
- accession-context
- new-source-finding
```
