# Independent review of ten combined prose and licence corrections

- Review: 20261229T233613Z-spacing-licences-ten-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-29T23:34:38Z
- Finished UTC: 2026-12-29T23:36:13Z
- Reviewer: Codex independent prose and licence reviewer (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

The ten applied edits restore 19,048 spaces across 4,056 prose fields and omit 4,135 unverified licence statements while retaining provenance. All 1,436 remaining joins identified in the prior review were addressed. The 4,161 source references, titles and locators, 686 reported quantity literals with units and qualifiers, and 12 earlier events are intact. Each target has one new EDIT.

## Scope And Provenance

Review of the complete applied delta for the ten revised proposals, their earlier versions, cited source boundaries, attribution, issue receipts and linked events. The reviewed working tree is based on 9549957. The original 02df605 versions of these records match that base.

Selection: Ten records affected by both the licence rule and joined prose that underwent a second spacing review. Each citation was assessed against its own source. These are the revised applications only.
Coverage: full; 10 reviewed / 10 in the declared population.
Source: working_tree at Git base 954995735519f20d3e41af1e13052f5d9d0b8462.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context | data/scale_transfers/chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context.yaml | maintained | chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context |
| ScaleupMech:daucus-carota-madhusudhan1998-anthocyanin-scale-context | data/scale_transfers/daucus-carota-madhusudhan1998-anthocyanin-scale-context.yaml | maintained | daucus-carota-madhusudhan1998-anthocyanin-scale-context |
| ScaleupMech:eucalyptus-gn107-mcalister2003-multiplication-scale-context | data/scale_transfers/eucalyptus-gn107-mcalister2003-multiplication-scale-context.yaml | maintained | eucalyptus-gn107-mcalister2003-multiplication-scale-context |
| ScaleupMech:eucalyptus-gn108-mcalister2003-multiplication-scale-context | data/scale_transfers/eucalyptus-gn108-mcalister2003-multiplication-scale-context.yaml | maintained | eucalyptus-gn108-mcalister2003-multiplication-scale-context |
| ScaleupMech:eucalyptus-gu177-mcalister2003-multiplication-scale-context | data/scale_transfers/eucalyptus-gu177-mcalister2003-multiplication-scale-context.yaml | maintained | eucalyptus-gu177-mcalister2003-multiplication-scale-context |
| ScaleupMech:eucalyptus-nh058-mcalister2003-multiplication-scale-context | data/scale_transfers/eucalyptus-nh058-mcalister2003-multiplication-scale-context.yaml | maintained | eucalyptus-nh058-mcalister2003-multiplication-scale-context |
| ScaleupMech:eucalyptus-tag31-mcalister2003-multiplication-scale-context | data/scale_transfers/eucalyptus-tag31-mcalister2003-multiplication-scale-context.yaml | maintained | eucalyptus-tag31-mcalister2003-multiplication-scale-context |
| ScaleupMech:phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context | data/scale_transfers/phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context.yaml | maintained | phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context |
| ScaleupMech:scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer | data/scale_transfers/scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer.yaml | maintained | scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer |
| ScaleupMech:spirulina-leb18-andrade2009-biomass-productivity-scale-context | data/scale_transfers/spirulina-leb18-andrade2009-biomass-productivity-scale-context.yaml | maintained | spirulina-leb18-andrade2009-biomass-productivity-scale-context |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Capture the actual working tree and linked history | passed | True | ScaleupMech:chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context, ScaleupMech:daucus-carota-madhusudhan1998-anthocyanin-scale-context, ScaleupMech:eucalyptus-gn107-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gn108-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu177-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-nh058-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-tag31-mcalister2003-multiplication-scale-context, ScaleupMech:phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context, ScaleupMech:scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer, ScaleupMech:spirulina-leb18-andrade2009-biomass-productivity-scale-context | All 42 inspected input hashes match the reviewed working tree. |
| Replay the prior review and compare every record and receipt | passed | True | ScaleupMech:chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context, ScaleupMech:daucus-carota-madhusudhan1998-anthocyanin-scale-context, ScaleupMech:eucalyptus-gn107-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gn108-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu177-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-nh058-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-tag31-mcalister2003-multiplication-scale-context, ScaleupMech:phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context, ScaleupMech:scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer, ScaleupMech:spirulina-leb18-andrade2009-biomass-productivity-scale-context | All 1,436 residual rows replayed exactly. The final changes affect 4,056 prose fields and omit 4,135 non-grants. The 19,531 protected scalar values and all earlier sidecars are intact. |
| Validate the native records and history | passed | True | ScaleupMech:chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context, ScaleupMech:daucus-carota-madhusudhan1998-anthocyanin-scale-context, ScaleupMech:eucalyptus-gn107-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gn108-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu177-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-nh058-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-tag31-mcalister2003-multiplication-scale-context, ScaleupMech:phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context, ScaleupMech:scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer, ScaleupMech:spirulina-leb18-andrade2009-biomass-productivity-scale-context | Every target and all 22 history files passed. |
| Challenge the checks in fresh processes | passed | True | ScaleupMech:chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context, ScaleupMech:daucus-carota-madhusudhan1998-anthocyanin-scale-context, ScaleupMech:eucalyptus-gn107-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gn108-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu177-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-nh058-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-tag31-mcalister2003-multiplication-scale-context, ScaleupMech:phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context, ScaleupMech:scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer, ScaleupMech:spirulina-leb18-andrade2009-biomass-productivity-scale-context | Ten unchanged controls passed and 45 isolated faults were rejected as expected. |

## Scientific And Domain Assessments

### Schoepp, CC-1690

provenance: supported. Targets: ScaleupMech:chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context.

The edit restores 120 spaces across 52 prose fields and removes 97 unverified licence fields. The wavelength and following decimal are distinct in the original. The thesis credit, rights reservation and access context remain in limitation 7.

### Madhusudhan, Daucus carota

provenance: supported. Targets: ScaleupMech:daucus-carota-madhusudhan1998-anthocyanin-scale-context.

The edit restores 1,665 spaces across 679 prose fields and removes 780 unverified licence fields. The restored articles before numbers and separators between distinct conditions preserve the printed statistical annotation. Limitation 11 retains the original thesis rights qualification.

### McAlister, GN107

provenance: supported. Targets: ScaleupMech:eucalyptus-gn107-mcalister2003-multiplication-scale-context.

The edit restores 1,262 spaces across 451 prose fields and removes 504 unverified licence fields. The corrected prose separates the pH and temperature references. The thesis and its registered bibliographic metadata remain distinct. Both older events are intact.

### McAlister, GN108

provenance: supported. Targets: ScaleupMech:eucalyptus-gn108-mcalister2003-multiplication-scale-context.

The edit restores 3,523 spaces across 985 prose fields and removes 854 unverified licence fields. The corrected punctuation separates clone labels from following counts, cycle labels from durations, and pH from temperature. The PDF access caveat remains explicit.

### McAlister, GU177

provenance: supported. Targets: ScaleupMech:eucalyptus-gu177-mcalister2003-multiplication-scale-context.

The edit restores 1,200 spaces across 220 prose fields and removes 217 unverified licence fields. The statistical group letter now follows a space. The media names, clone code, source group and two earlier events are unchanged. The repository metadata does not grant PDF reuse.

### McAlister, NH058

provenance: supported. Targets: ScaleupMech:eucalyptus-nh058-mcalister2003-multiplication-scale-context.

The edit restores 1,329 spaces across 465 prose fields and removes 483 unverified licence fields. The prose now separates pH from temperature. The record keeps its distinct source forms for the clone and attributes access to the repository copy.

### McAlister, TAG31

provenance: supported. Targets: ScaleupMech:eucalyptus-tag31-mcalister2003-multiplication-scale-context.

The edit restores 1,051 spaces across 389 prose fields and removes 422 unverified licence fields. The punctuation now separates the stated pH and temperature. The original title and locators are unchanged. The new limitation distinguishes the thesis from the metadata object.

### Schoepp, Phaeodactylum tricornutum

provenance: supported. Targets: ScaleupMech:phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context.

The edit restores 156 spaces across 28 prose fields and removes 53 unverified licence fields. The prose separates the percentage from the gas label. The study still reports no strain identifier. Limitation 9 preserves the author credit, rights reservation and institutional access.

### Schoepp, UTEX 1237

provenance: supported. Targets: ScaleupMech:scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer.

The edit restores 363 spaces across 98 prose fields and removes 145 unverified licence fields. The two wavelength boundaries are supported by the primary text. The title retains the study key and limitation 8 preserves copyright and access context.

### Andrade, LEB-18

provenance: supported. Targets: ScaleupMech:spirulina-leb18-andrade2009-biomass-productivity-scale-context.

The edit restores 8,379 spaces across 689 prose fields and removes 580 unverified licence fields. The prose separates joined words, including the two issue examples, and separates the uncertainty symbol from adjacent words. The repository flag and deposit template stay in the access note. Decimal commas and source labels are intact.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries

- retain: ScaleupMech:chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context, ScaleupMech:daucus-carota-madhusudhan1998-anthocyanin-scale-context, ScaleupMech:eucalyptus-gn107-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gn108-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu177-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-nh058-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-tag31-mcalister2003-multiplication-scale-context, ScaleupMech:phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context, ScaleupMech:scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer, ScaleupMech:spirulina-leb18-andrade2009-biomass-productivity-scale-context. A single EDIT per target addressed the two overlapping findings. The same field-preservation criteria apply to each record. Shared authorship or vocabulary does not imply shared experimental material or reuse permissions.

## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| rule | src/scaleupmech/schema/scaleupmech.yaml; EvidenceItem.source_license, lines 151–164 | supports | A licence field requires a grant verified for the actual cited item. Unestablished licences must be omitted. |
| issue92 | https://github.com/CultureBotAI/ScaleupMech/issues/92; Body in the 169-issue inventory, zero comments at the recorded query time. | supports | Retain verified grants, links, attribution and access history while removing statements that describe unverified rights. |
| issue98 | https://github.com/CultureBotAI/ScaleupMech/issues/98; Body in the 169-issue inventory, zero comments at the recorded query time. | supports | Review candidate joins in context, restore spaces in prose and preserve identifiers, reported values, units, locators and printed labels. |
| issue48 | https://github.com/CultureBotAI/ScaleupMech/issues/48; Body in the 169-issue inventory, zero comments at the recorded query time. | supports | The productivity literal concerns LAMB220. The Andrade record is LEB-18. |
| issue51 | https://github.com/CultureBotAI/ScaleupMech/issues/51; Body in the 169-issue inventory, zero comments at the recorded query time. | supports | The six earlier CREATE events are a separate history question. The LEB-18 EDIT preserves all preceding history. |
| issue65 | https://github.com/CultureBotAI/ScaleupMech/issues/65; Body in the 169-issue inventory, zero comments at the recorded query time. | supports | The N017 and N023 timing locators concern a different publication. The Schoepp record retains the original unreported strain. |
| inspection | Canonical record review helper; inspection.json, input hashes at 9549957 | supports | The inspection covered all ten records, twelve earlier sidecars, ten appended sidecars and ten repository inputs. |
| before | Independent proposal comparison at 02df605; audit.json, one entry for each proposal before the residual pass | supports | I reviewed the first set of space insertions and their surrounding language independently. I compared all removed notices to the title, URL, original statement and ordered paths from the pre-edit review. |
| rights | Independent decisions by citation; citation-decisions.tsv, the ten selected record IDs | supports | These sources retain copyright, attribution and access information. The removed statements concern institutional access or uncertain rights. No verified licence field belonged to the affected citations. |
| residual | Independent review of remaining joined prose; residuals.tsv, record ID, JSON pointer, Unicode offset, original and corrected fragment | supports | The additional 1,436 places include a missing separator before the statistical group letter, articles joined to numbers, and punctuation between separate measurements. I replayed them against the prior candidate hashes, without applying a blanket punctuation rule. |
| guard | Separate review of ambiguous source forms; guarded.tsv, candidate contexts | supports | I left the printed statistical annotation, figure labels, decimal commas, source notation and unresolved shorthand outside the bulk replacements. The compact Schoepp2013 study key remains in the display titles. |
| od | https://escholarship.org/uc/item/1pj2t5kk; Schoepp thesis, PDF pages 17 and 21. Exact catalogue object source:escholarship:qt1pj2t5kk-pdf. | supports | The two pages distinguish the wavelength label from the decimal reading that follows it. They support the 15 restored boundaries where digit runs changed in prose. The structured quantities were unchanged. |
| issueproof | Intake and final live issue receipts; issue-snapshot-71b387f7d64e.json | supports | I compared the recorded issues query and result hashes to the 169-item inventory, replayed matching terms against the issue bodies and available comments, and verified each final check ended less than a second before application. |
| after | Independent post-application comparison; post.json, per-target digests and transaction receipts | supports | The ten parent records and their linked history files have identical bytes at 02df605 and 9549957. The reconstructed proposals match the applied records apart from the expected single appended EDIT per target. The dry run, recheck, applied receipt, actor, outcome, summary and new history file agree. |
| native | Native ScaleupMech validators; native.json, 10 records and 22 sidecars | supports | Each record passed the local schema and semantic validator. Every linked event passed the native history checks. |
| controls | Independent fresh-process controls; post-controls.json, individual commands and expected diagnostics | supports | All ten unmodified cases passed. All 45 in-memory mutants failed at the expected check. The tests covered omitted spaces, a reverted residual, borrowed grants, lost provenance, changed source fields, quantities, identifiers, history, command flags, live queries and the wavelength boundary. |
| target01 | data/scale_transfers/chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context.yaml; First prose edit /description, first omission /organism/evidence/0/source_license at 02df605. Applied event 2026-12-29T233323Z-codex-scaleup-lead-3dec12. | supports | All 97 citation title, reference and locator triples and all 17 structured quantity literals, units and qualifiers are intact. The residual replay accounts for 0 places. |
| target02 | data/scale_transfers/daucus-carota-madhusudhan1998-anthocyanin-scale-context.yaml; First prose edit /process_context/evidence/4/claim, first omission /organism/evidence/0/source_license at 02df605. Applied event 2026-12-29T233332Z-codex-scaleup-lead-04b5bf. | supports | All 806 citation title, reference and locator triples and all 160 structured quantity literals, units and qualifiers are intact. The residual replay accounts for 76 places. |
| target03 | data/scale_transfers/eucalyptus-gn107-mcalister2003-multiplication-scale-context.yaml; First prose edit /description, first omission /organism/evidence/0/source_license at 02df605. Applied event 2026-12-29T233340Z-codex-scaleup-lead-9c96fb. | supports | All 504 citation title, reference and locator triples and all 57 structured quantity literals, units and qualifiers are intact. The residual replay accounts for 219 places. |
| target04 | data/scale_transfers/eucalyptus-gn108-mcalister2003-multiplication-scale-context.yaml; First prose edit /description, first omission /organism/evidence/0/source_license at 02df605. Applied event 2026-12-29T233350Z-codex-scaleup-lead-d710ed. | supports | All 854 citation title, reference and locator triples and all 138 structured quantity literals, units and qualifiers are intact. The residual replay accounts for 457 places. |
| target05 | data/scale_transfers/eucalyptus-gu177-mcalister2003-multiplication-scale-context.yaml; First prose edit /name, first omission /organism/evidence/0/source_license at 02df605. Applied event 2026-12-29T233358Z-codex-scaleup-lead-bdd5b6. | supports | All 217 citation title, reference and locator triples and all 33 structured quantity literals, units and qualifiers are intact. The residual replay accounts for 56 places. |
| target06 | data/scale_transfers/eucalyptus-nh058-mcalister2003-multiplication-scale-context.yaml; First prose edit /description, first omission /organism/evidence/0/source_license at 02df605. Applied event 2026-12-29T233406Z-codex-scaleup-lead-76b764. | supports | All 483 citation title, reference and locator triples and all 59 structured quantity literals, units and qualifiers are intact. The residual replay accounts for 211 places. |
| target07 | data/scale_transfers/eucalyptus-tag31-mcalister2003-multiplication-scale-context.yaml; First prose edit /description, first omission /organism/evidence/0/source_license at 02df605. Applied event 2026-12-29T233415Z-codex-scaleup-lead-89ee21. | supports | All 422 citation title, reference and locator triples and all 52 structured quantity literals, units and qualifiers are intact. The residual replay accounts for 171 places. |
| target08 | data/scale_transfers/phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context.yaml; First prose edit /description, first omission /organism/evidence/0/source_license at 02df605. Applied event 2026-12-29T233422Z-codex-scaleup-lead-180675. | supports | All 53 citation title, reference and locator triples and all 8 structured quantity literals, units and qualifiers are intact. The residual replay accounts for 10 places. |
| target09 | data/scale_transfers/scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer.yaml; First prose edit /description, first omission /organism/evidence/0/source_license at 02df605. Applied event 2026-12-29T233429Z-codex-scaleup-lead-f6a3ef. | supports | All 145 citation title, reference and locator triples and all 27 structured quantity literals, units and qualifiers are intact. The residual replay accounts for 0 places. |
| target10 | data/scale_transfers/spirulina-leb18-andrade2009-biomass-productivity-scale-context.yaml; First prose edit /name, first omission /organism/evidence/0/source_license at 02df605. Applied event 2026-12-29T233438Z-codex-scaleup-lead-02f6e3. | supports | All 580 citation title, reference and locator triples and all 135 structured quantity literals, units and qualifiers are intact. The residual replay accounts for 236 places. |

## Limits And Additional Notes

- This is a technical re-review. Literature support for the scientific claims was not reassessed. The additional source check covered the two wavelength and reading boundaries in the Schoepp thesis.
- I verified the reviewed joins and protected content within this group. The separate pipeline prevention request in issue 98, other targets and branch-wide gates are outside this assessment. No exhaustive dictionary or rights determination is claimed.
- The issue check uses dated receipts and the matched inventory. The owner retains all issue dispositions.
- I retained compact study identifiers, printed labels and unresolved notation. Comparisons with the base include untouched prior history and all sidecars. After reversing the approved content changes, the only remaining difference in each target is the single appended EDIT.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261229T233613Z-spacing-licences-ten-independent
kind: category
repository: CultureBotAI/ScaleupMech
title: Independent review of ten combined prose and licence corrections
started_at: '2026-12-29T23:34:38Z'
finished_at: '2026-12-29T23:36:13Z'
reviewer:
  identity: Codex independent prose and licence reviewer
  kind: agent
  independence: independent
  independence_basis: I did not author or apply the record edits, history transactions
    or issue checks. I identified the remaining prose defects in the earlier proposals,
    then independently replayed that inventory and compared the actual records to
    the original revision and the application base.
skill: .claude/skills/review-yaml-category/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: false
summary: The ten applied edits restore 19,048 spaces across 4,056 prose fields and
  omit 4,135 unverified licence statements while retaining provenance. All 1,436 remaining
  joins identified in the prior review were addressed. The 4,161 source references,
  titles and locators, 686 reported quantity literals with units and qualifiers, and
  12 earlier events are intact. Each target has one new EDIT.
source:
  git_revision: 954995735519f20d3e41af1e13052f5d9d0b8462
  state: working_tree
  inputs:
  - path: .claude/skills/review-yaml-category/SKILL.md
    sha256: 0674b1999be59101a00c52ee5a011009c6f7d1cb407bda008783db0abfadbf0f
    role: context
  - path: AGENTS.md
    sha256: 121383a325204eccff91e11e7f7ee309f8fdfb78c106050c498ff88a0fb911f2
    role: context
  - path: data/scale_transfers/chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context.yaml
    sha256: 2d87d485f750b9119bc926bcee9b5e056e0464d5c984ab465fce31c0ba503934
    role: target
  - path: data/scale_transfers/daucus-carota-madhusudhan1998-anthocyanin-scale-context.yaml
    sha256: 83907c9e15d2bcb051560bb33f4383d97c9fb60b43b134bdb6a59547cda8af68
    role: target
  - path: data/scale_transfers/eucalyptus-gn107-mcalister2003-multiplication-scale-context.yaml
    sha256: 822b4db95f0edff690052315bc2941e909498d4647450966476557b30e01d1ab
    role: target
  - path: data/scale_transfers/eucalyptus-gn108-mcalister2003-multiplication-scale-context.yaml
    sha256: fef2e834e65856363130db020c21d2ac0b6dfc71f58a1cfc13348a6d353e0445
    role: target
  - path: data/scale_transfers/eucalyptus-gu177-mcalister2003-multiplication-scale-context.yaml
    sha256: e15abaaca719eadd234a31df650139df6c6a367b059ee4af4700fb02cf6b5ec0
    role: target
  - path: data/scale_transfers/eucalyptus-nh058-mcalister2003-multiplication-scale-context.yaml
    sha256: a078e10829fbbfc8b4cf69a27adf831a7130b662feda87b2ff66530973f9352a
    role: target
  - path: data/scale_transfers/eucalyptus-tag31-mcalister2003-multiplication-scale-context.yaml
    sha256: bcc6bad57b16ab15aee5672e43bb24a21bc6a9f79455a03de0df0203f7cf22c5
    role: target
  - path: data/scale_transfers/phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context.yaml
    sha256: 98cbcffbb7a1d269939beba656dd2b6513ca4f41c0ebd926584633be65d50cbc
    role: target
  - path: data/scale_transfers/scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer.yaml
    sha256: 0910c9b403e68f8fffb696cf173bcefc2431c88c392c749b8519b2d4ac4c9bcf
    role: target
  - path: data/scale_transfers/spirulina-leb18-andrade2009-biomass-productivity-scale-context.yaml
    sha256: 951005a5c390bf76f19bdc9b46f8bdfa01c409d7f7fc6a14c216d7aa49469e45
    role: target
  - path: docs/record-review-profile.md
    sha256: 8c2d2584aca031281216a2e20ead677dca21c24896681b6cfe33553ae493ca49
    role: context
  - path: docs/record-reviews.md
    sha256: eaedec5783b40925a3f0e159dfd1202c315a12e98c8859526378ceea5c547822
    role: context
  - path: history/records/chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context/2026-12-23T142000Z-gpt-rosalind-codex-root-f9927d.yaml
    sha256: 936e8844a78875ab8f44b44860e8ed61890e4f7f6027c3e31cfe2762414f3982
    role: context
  - path: history/records/chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context/2026-12-29T233323Z-codex-scaleup-lead-3dec12.yaml
    sha256: 65d590315fda4ec62fe13717863e6a7bd2957ac463967a725b1510ee612d4ae5
    role: context
  - path: history/records/daucus-carota-madhusudhan1998-anthocyanin-scale-context/2026-12-25T140413Z-gpt-rosalind-codex-root-f4dced.yaml
    sha256: 0a4c03d3499df49e5c6943759ed49645629d0d854cfdbd9cb8de772e6dd6494d
    role: context
  - path: history/records/daucus-carota-madhusudhan1998-anthocyanin-scale-context/2026-12-29T233332Z-codex-scaleup-lead-04b5bf.yaml
    sha256: c2d9aabbd00b4ce205ff47bf4601557f7b99ed394422bf24d16d07d79addcc84
    role: context
  - path: history/records/eucalyptus-gn107-mcalister2003-multiplication-scale-context/2026-12-25T192802Z-gpt-rosalind-codex-root-bad6d5.yaml
    sha256: f0c4bb572e69d027cade0e6342653a072c0c73519193cfb1c525801e1fdbe7bd
    role: context
  - path: history/records/eucalyptus-gn107-mcalister2003-multiplication-scale-context/2026-12-26T074021Z-gpt-rosalind-codex-root-ab482c.yaml
    sha256: 8231654bef906c87af09cf35026bdef61844ea5595e42653629d10670b140aa3
    role: context
  - path: history/records/eucalyptus-gn107-mcalister2003-multiplication-scale-context/2026-12-29T233340Z-codex-scaleup-lead-9c96fb.yaml
    sha256: e75517b983dc65d2bb24c60d06cbf2669428f931accdb2dde6e99f2b64274be8
    role: context
  - path: history/records/eucalyptus-gn108-mcalister2003-multiplication-scale-context/2026-12-26T014623Z-gpt-rosalind-codex-root-f6d26b.yaml
    sha256: 3e3fee76838783ebb4a2a3de14e5fc5ead2c41b3b8ac83338d55a609cc54162e
    role: context
  - path: history/records/eucalyptus-gn108-mcalister2003-multiplication-scale-context/2026-12-29T233350Z-codex-scaleup-lead-d710ed.yaml
    sha256: 246dd9e14bcaef55a481688d68b3514274db7f69e05fa9c143d37f320e734756
    role: context
  - path: history/records/eucalyptus-gu177-mcalister2003-multiplication-scale-context/2026-12-25T153727Z-gpt-rosalind-codex-root-cd172e.yaml
    sha256: ab19b76369a08e48c5ea2549b8f359a1e10379bec69c7503025abf21fb2df6a0
    role: context
  - path: history/records/eucalyptus-gu177-mcalister2003-multiplication-scale-context/2026-12-26T090157Z-gpt-rosalind-codex-root-230e30.yaml
    sha256: f548ba15be124928fc55e177bd1409ea8ed9d85ac6a2a8cdd587a6b68c84be81
    role: context
  - path: history/records/eucalyptus-gu177-mcalister2003-multiplication-scale-context/2026-12-29T233358Z-codex-scaleup-lead-bdd5b6.yaml
    sha256: 79b468086bff100a615a16ca7f511039edcf74bf383b23d65b03d33f87f9cb98
    role: context
  - path: history/records/eucalyptus-nh058-mcalister2003-multiplication-scale-context/2026-12-25T231036Z-gpt-rosalind-codex-root-7a1261.yaml
    sha256: 35459d9519af22d29597d7112710308634e9289a2037ba4592d88ca0911cc9e7
    role: context
  - path: history/records/eucalyptus-nh058-mcalister2003-multiplication-scale-context/2026-12-29T233406Z-codex-scaleup-lead-76b764.yaml
    sha256: f580d18bdec629cd24a9bc94e508c87ba8a294c880168ede56ae1c18d91abbf4
    role: context
  - path: history/records/eucalyptus-tag31-mcalister2003-multiplication-scale-context/2026-12-25T215048Z-gpt-rosalind-codex-root-5bfbe1.yaml
    sha256: 38e975053b62c5cd9a5329596dfc1d48880b56c7c3478e39e64c520a8eb3c6ca
    role: context
  - path: history/records/eucalyptus-tag31-mcalister2003-multiplication-scale-context/2026-12-29T233415Z-codex-scaleup-lead-89ee21.yaml
    sha256: 6f48fcf9f5117d4d9bce8083ec51affd6eed8d5ce87e872cd8d929a0f7d90e96
    role: context
  - path: history/records/phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context/2026-12-23T142015Z-gpt-rosalind-codex-root-b240fd.yaml
    sha256: 22a9db0d61665ac587c59ad81ad6f146b5102b744eaa0607a8410e8397a3c198
    role: context
  - path: history/records/phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context/2026-12-29T233422Z-codex-scaleup-lead-180675.yaml
    sha256: 4b9828cba4169c7a7821e2cf0f5479cd2336fac641ab5edd267a6963d7730b8a
    role: context
  - path: history/records/scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer/2026-12-23T141955Z-gpt-rosalind-codex-root-e07717.yaml
    sha256: a635add1213f2e77a80731746e6ba00592af85cdce2d71f46232b1ea673730e8
    role: context
  - path: history/records/scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer/2026-12-29T233429Z-codex-scaleup-lead-f6a3ef.yaml
    sha256: 0500c1550a46ea5f2fb79b06cfe2738790c42f72ea05261aff1aa4328d87fe87
    role: context
  - path: history/records/spirulina-leb18-andrade2009-biomass-productivity-scale-context/2026-12-23T184649Z-gpt-rosalind-codex-root-53e192.yaml
    sha256: a6d9b130302d502b387d08f253030baf1db3dc2150cfc0960c2e347468ebffca
    role: context
  - path: history/records/spirulina-leb18-andrade2009-biomass-productivity-scale-context/2026-12-29T233438Z-codex-scaleup-lead-02f6e3.yaml
    sha256: 34817c4905f0635da63b5063f90f9be4c37038a2807f351cfeaeb854fbf1386f
    role: context
  - path: justfile
    sha256: 32dbaefb92028101a0f0cf33abc3be0d7fe6ea125ea055f056519045210c25d8
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/scaleupmech/cli.py
    sha256: 1dc9a8410e37c9f90cdda69ddb99320562a92d6a08c0f53cee898e493f8bed37
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
  - path: src/scaleupmech/validate.py
    sha256: 429b74dbbe4aac82e1adf31f60f00e7c5c0cccbe6730d42bb93c9e6bfb3dbd3e
    role: context
targets:
- target_id: ScaleupMech:chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context
  path: data/scale_transfers/chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context
  ownership_note: ScaleupMech maintains this record and its linked history. Review
    covers prose spacing, licence placement, content preservation and the edit transaction.
- target_id: ScaleupMech:daucus-carota-madhusudhan1998-anthocyanin-scale-context
  path: data/scale_transfers/daucus-carota-madhusudhan1998-anthocyanin-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: daucus-carota-madhusudhan1998-anthocyanin-scale-context
  ownership_note: ScaleupMech maintains this record and its linked history. Review
    covers prose spacing, licence placement, content preservation and the edit transaction.
- target_id: ScaleupMech:eucalyptus-gn107-mcalister2003-multiplication-scale-context
  path: data/scale_transfers/eucalyptus-gn107-mcalister2003-multiplication-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: eucalyptus-gn107-mcalister2003-multiplication-scale-context
  ownership_note: ScaleupMech maintains this record and its linked history. Review
    covers prose spacing, licence placement, content preservation and the edit transaction.
- target_id: ScaleupMech:eucalyptus-gn108-mcalister2003-multiplication-scale-context
  path: data/scale_transfers/eucalyptus-gn108-mcalister2003-multiplication-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: eucalyptus-gn108-mcalister2003-multiplication-scale-context
  ownership_note: ScaleupMech maintains this record and its linked history. Review
    covers prose spacing, licence placement, content preservation and the edit transaction.
- target_id: ScaleupMech:eucalyptus-gu177-mcalister2003-multiplication-scale-context
  path: data/scale_transfers/eucalyptus-gu177-mcalister2003-multiplication-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: eucalyptus-gu177-mcalister2003-multiplication-scale-context
  ownership_note: ScaleupMech maintains this record and its linked history. Review
    covers prose spacing, licence placement, content preservation and the edit transaction.
- target_id: ScaleupMech:eucalyptus-nh058-mcalister2003-multiplication-scale-context
  path: data/scale_transfers/eucalyptus-nh058-mcalister2003-multiplication-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: eucalyptus-nh058-mcalister2003-multiplication-scale-context
  ownership_note: ScaleupMech maintains this record and its linked history. Review
    covers prose spacing, licence placement, content preservation and the edit transaction.
- target_id: ScaleupMech:eucalyptus-tag31-mcalister2003-multiplication-scale-context
  path: data/scale_transfers/eucalyptus-tag31-mcalister2003-multiplication-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: eucalyptus-tag31-mcalister2003-multiplication-scale-context
  ownership_note: ScaleupMech maintains this record and its linked history. Review
    covers prose spacing, licence placement, content preservation and the edit transaction.
- target_id: ScaleupMech:phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context
  path: data/scale_transfers/phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context
  ownership_note: ScaleupMech maintains this record and its linked history. Review
    covers prose spacing, licence placement, content preservation and the edit transaction.
- target_id: ScaleupMech:scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer
  path: data/scale_transfers/scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer
  ownership_note: ScaleupMech maintains this record and its linked history. Review
    covers prose spacing, licence placement, content preservation and the edit transaction.
- target_id: ScaleupMech:spirulina-leb18-andrade2009-biomass-productivity-scale-context
  path: data/scale_transfers/spirulina-leb18-andrade2009-biomass-productivity-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: spirulina-leb18-andrade2009-biomass-productivity-scale-context
  ownership_note: ScaleupMech maintains this record and its linked history. Review
    covers prose spacing, licence placement, content preservation and the edit transaction.
scope:
  description: Review of the complete applied delta for the ten revised proposals,
    their earlier versions, cited source boundaries, attribution, issue receipts and
    linked events. The reviewed working tree is based on 9549957. The original 02df605
    versions of these records match that base.
  selection: Ten records affected by both the licence rule and joined prose that underwent
    a second spacing review. Each citation was assessed against its own source. These
    are the revised applications only.
  coverage: full
  population_size: 10
  reviewed_target_ids:
  - ScaleupMech:chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:daucus-carota-madhusudhan1998-anthocyanin-scale-context
  - ScaleupMech:eucalyptus-gn107-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gn108-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu177-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-nh058-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-tag31-mcalister2003-multiplication-scale-context
  - ScaleupMech:phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer
  - ScaleupMech:spirulina-leb18-andrade2009-biomass-productivity-scale-context
checks:
- check_id: inspect
  name: Capture the actual working tree and linked history
  status: passed
  required: true
  command: .venv/bin/python -B .temp/review-revised/capture.py
  exit_code: 0
  summary: All 42 inspected input hashes match the reviewed working tree.
  target_ids:
  - ScaleupMech:chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:daucus-carota-madhusudhan1998-anthocyanin-scale-context
  - ScaleupMech:eucalyptus-gn107-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gn108-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu177-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-nh058-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-tag31-mcalister2003-multiplication-scale-context
  - ScaleupMech:phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer
  - ScaleupMech:spirulina-leb18-andrade2009-biomass-productivity-scale-context
  evidence_ids:
  - inspection
- check_id: check
  name: Replay the prior review and compare every record and receipt
  status: passed
  required: true
  command: .venv/bin/python -B .temp/review-revised/post.py
  exit_code: 0
  summary: All 1,436 residual rows replayed exactly. The final changes affect 4,056
    prose fields and omit 4,135 non-grants. The 19,531 protected scalar values and
    all earlier sidecars are intact.
  target_ids:
  - ScaleupMech:chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:daucus-carota-madhusudhan1998-anthocyanin-scale-context
  - ScaleupMech:eucalyptus-gn107-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gn108-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu177-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-nh058-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-tag31-mcalister2003-multiplication-scale-context
  - ScaleupMech:phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer
  - ScaleupMech:spirulina-leb18-andrade2009-biomass-productivity-scale-context
  evidence_ids:
  - after
  - before
  - residual
  - rights
  - issueproof
  - guard
  - od
- check_id: validate
  name: Validate the native records and history
  status: passed
  required: true
  command: PYTHONPATH=src .venv/bin/python -B .temp/review-revised/native.py
  exit_code: 0
  summary: Every target and all 22 history files passed.
  target_ids:
  - ScaleupMech:chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:daucus-carota-madhusudhan1998-anthocyanin-scale-context
  - ScaleupMech:eucalyptus-gn107-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gn108-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu177-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-nh058-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-tag31-mcalister2003-multiplication-scale-context
  - ScaleupMech:phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer
  - ScaleupMech:spirulina-leb18-andrade2009-biomass-productivity-scale-context
  evidence_ids:
  - native
- check_id: faults
  name: Challenge the checks in fresh processes
  status: passed
  required: true
  command: .venv/bin/python -B .temp/review-revised/controls.py
  exit_code: 0
  summary: Ten unchanged controls passed and 45 isolated faults were rejected as expected.
  target_ids:
  - ScaleupMech:chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:daucus-carota-madhusudhan1998-anthocyanin-scale-context
  - ScaleupMech:eucalyptus-gn107-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gn108-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu177-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-nh058-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-tag31-mcalister2003-multiplication-scale-context
  - ScaleupMech:phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer
  - ScaleupMech:spirulina-leb18-andrade2009-biomass-productivity-scale-context
  evidence_ids:
  - controls
evidence:
- evidence_id: rule
  kind: authority
  reference: src/scaleupmech/schema/scaleupmech.yaml
  locator: EvidenceItem.source_license, lines 151–164
  accessed_at: '2026-12-29T23:36:13Z'
  support: supports
  summary: A licence field requires a grant verified for the actual cited item. Unestablished
    licences must be omitted.
  snapshot_sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
- evidence_id: issue92
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/92
  locator: Body in the 169-issue inventory, zero comments at the recorded query time.
  accessed_at: '2026-12-29T23:36:13Z'
  support: supports
  summary: Retain verified grants, links, attribution and access history while removing
    statements that describe unverified rights.
  snapshot_sha256: aa1d94f39d51168ff00c18a81dc00e7705fd50d57be342c726ab42064392743d
- evidence_id: issue98
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/98
  locator: Body in the 169-issue inventory, zero comments at the recorded query time.
  accessed_at: '2026-12-29T23:36:13Z'
  support: supports
  summary: Review candidate joins in context, restore spaces in prose and preserve
    identifiers, reported values, units, locators and printed labels.
  snapshot_sha256: 42b9aef7ab030ea1c57ffa0df6805b7fa2711a7ec5f6d8a3c9ee43ed42dd74a6
- evidence_id: issue48
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/48
  locator: Body in the 169-issue inventory, zero comments at the recorded query time.
  accessed_at: '2026-12-29T23:36:13Z'
  support: supports
  summary: The productivity literal concerns LAMB220. The Andrade record is LEB-18.
  snapshot_sha256: 08b5996ddcbf43cf7298b8bb47a67bb5ba7d2d2548d62de908fb7685b4ea9079
- evidence_id: issue51
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/51
  locator: Body in the 169-issue inventory, zero comments at the recorded query time.
  accessed_at: '2026-12-29T23:36:13Z'
  support: supports
  summary: The six earlier CREATE events are a separate history question. The LEB-18
    EDIT preserves all preceding history.
  snapshot_sha256: ebacad5e21471e52b238aae1b385bc4dd6fb31a07e0aa51d456490a8b1533e05
- evidence_id: issue65
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/65
  locator: Body in the 169-issue inventory, zero comments at the recorded query time.
  accessed_at: '2026-12-29T23:36:13Z'
  support: supports
  summary: The N017 and N023 timing locators concern a different publication. The
    Schoepp record retains the original unreported strain.
  snapshot_sha256: 2446f89ffaab45714557d5e4dc0faf1588c05d3524965c56dd2877060a238ddb
- evidence_id: inspection
  kind: validation
  reference: Canonical record review helper
  locator: inspection.json, input hashes at 9549957
  accessed_at: '2026-12-29T23:34:38Z'
  support: supports
  summary: The inspection covered all ten records, twelve earlier sidecars, ten appended
    sidecars and ten repository inputs.
  snapshot_sha256: 9419262293f328f8c63e58c059a7ca5e24140766f509c4daac19564852743e1d
- evidence_id: before
  kind: validation
  reference: Independent proposal comparison at 02df605
  locator: audit.json, one entry for each proposal before the residual pass
  accessed_at: '2026-12-29T23:36:13Z'
  support: supports
  summary: I reviewed the first set of space insertions and their surrounding language
    independently. I compared all removed notices to the title, URL, original statement
    and ordered paths from the pre-edit review.
  snapshot_sha256: 0544c90d7d12b3de5dc00a9eddb02220da3dd3602eb7633ce6a9732178dd8e20
- evidence_id: rights
  kind: validation
  reference: Independent decisions by citation
  locator: citation-decisions.tsv, the ten selected record IDs
  accessed_at: '2026-12-29T23:36:13Z'
  support: supports
  summary: These sources retain copyright, attribution and access information. The
    removed statements concern institutional access or uncertain rights. No verified
    licence field belonged to the affected citations.
  snapshot_sha256: 59317e8c0aca15c6e6657c2834e5b6544b6d4f4958ee1e533f596cd22aefd065
- evidence_id: residual
  kind: validation
  reference: Independent review of remaining joined prose
  locator: residuals.tsv, record ID, JSON pointer, Unicode offset, original and corrected
    fragment
  accessed_at: '2026-12-29T23:36:13Z'
  support: supports
  summary: The additional 1,436 places include a missing separator before the statistical
    group letter, articles joined to numbers, and punctuation between separate measurements.
    I replayed them against the prior candidate hashes, without applying a blanket
    punctuation rule.
  snapshot_sha256: 2d274ca697fb35d45a14e57ed4bb8ad188fe56621ff459b16f6f13bfb14491f6
- evidence_id: guard
  kind: validation
  reference: Separate review of ambiguous source forms
  locator: guarded.tsv, candidate contexts
  accessed_at: '2026-12-29T23:36:13Z'
  support: supports
  summary: I left the printed statistical annotation, figure labels, decimal commas,
    source notation and unresolved shorthand outside the bulk replacements. The compact
    Schoepp2013 study key remains in the display titles.
  snapshot_sha256: 580b447205cb0d889d854ec8902e922d903a2f6c5b255f34ac3894b0cdf0dafc
- evidence_id: od
  kind: primary_source
  reference: https://escholarship.org/uc/item/1pj2t5kk
  locator: Schoepp thesis, PDF pages 17 and 21. Exact catalogue object source:escholarship:qt1pj2t5kk-pdf.
  accessed_at: '2026-12-29T23:32:46Z'
  support: supports
  summary: The two pages distinguish the wavelength label from the decimal reading
    that follows it. They support the 15 restored boundaries where digit runs changed
    in prose. The structured quantities were unchanged.
  snapshot_sha256: 499ed4efad04e1bad9df32ce43902eccdca383abc34acf0376837ef6efb2d222
- evidence_id: issueproof
  kind: validation
  reference: Intake and final live issue receipts
  locator: issue-snapshot-71b387f7d64e.json
  accessed_at: '2026-12-29T23:34:43Z'
  support: supports
  summary: I compared the recorded issues query and result hashes to the 169-item
    inventory, replayed matching terms against the issue bodies and available comments,
    and verified each final check ended less than a second before application.
  snapshot_sha256: 71b387f7d64e2ca29e557476475d470d91aeb1725cd038f1ccd959cf338019f0
- evidence_id: after
  kind: validation
  reference: Independent post-application comparison
  locator: post.json, per-target digests and transaction receipts
  accessed_at: '2026-12-29T23:34:43Z'
  support: supports
  summary: The ten parent records and their linked history files have identical bytes
    at 02df605 and 9549957. The reconstructed proposals match the applied records
    apart from the expected single appended EDIT per target. The dry run, recheck,
    applied receipt, actor, outcome, summary and new history file agree.
  snapshot_sha256: c9567b69fea5dbca7ce0536701f2095e08c96c4b5371ebca7611eb6796a646eb
- evidence_id: native
  kind: validation
  reference: Native ScaleupMech validators
  locator: native.json, 10 records and 22 sidecars
  accessed_at: '2026-12-29T23:34:46Z'
  support: supports
  summary: Each record passed the local schema and semantic validator. Every linked
    event passed the native history checks.
  snapshot_sha256: 01b39e59f96fd8b8b7d4aa0f62ff6cb9eb3d10101ea9851cde056da5ef8fbd0e
- evidence_id: controls
  kind: validation
  reference: Independent fresh-process controls
  locator: post-controls.json, individual commands and expected diagnostics
  accessed_at: '2026-12-29T23:34:53Z'
  support: supports
  summary: All ten unmodified cases passed. All 45 in-memory mutants failed at the
    expected check. The tests covered omitted spaces, a reverted residual, borrowed
    grants, lost provenance, changed source fields, quantities, identifiers, history,
    command flags, live queries and the wavelength boundary.
  snapshot_sha256: beb65b6ab160170e94dafe1ce8d7c7f067806eff44d8282a365486858061cc26
- evidence_id: target01
  kind: record_content
  reference: data/scale_transfers/chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context.yaml
  locator: First prose edit /description, first omission /organism/evidence/0/source_license
    at 02df605. Applied event 2026-12-29T233323Z-codex-scaleup-lead-3dec12.
  accessed_at: '2026-12-29T23:34:43Z'
  support: supports
  summary: All 97 citation title, reference and locator triples and all 17 structured
    quantity literals, units and qualifiers are intact. The residual replay accounts
    for 0 places.
  snapshot_sha256: 2d87d485f750b9119bc926bcee9b5e056e0464d5c984ab465fce31c0ba503934
- evidence_id: target02
  kind: record_content
  reference: data/scale_transfers/daucus-carota-madhusudhan1998-anthocyanin-scale-context.yaml
  locator: First prose edit /process_context/evidence/4/claim, first omission /organism/evidence/0/source_license
    at 02df605. Applied event 2026-12-29T233332Z-codex-scaleup-lead-04b5bf.
  accessed_at: '2026-12-29T23:34:43Z'
  support: supports
  summary: All 806 citation title, reference and locator triples and all 160 structured
    quantity literals, units and qualifiers are intact. The residual replay accounts
    for 76 places.
  snapshot_sha256: 83907c9e15d2bcb051560bb33f4383d97c9fb60b43b134bdb6a59547cda8af68
- evidence_id: target03
  kind: record_content
  reference: data/scale_transfers/eucalyptus-gn107-mcalister2003-multiplication-scale-context.yaml
  locator: First prose edit /description, first omission /organism/evidence/0/source_license
    at 02df605. Applied event 2026-12-29T233340Z-codex-scaleup-lead-9c96fb.
  accessed_at: '2026-12-29T23:34:43Z'
  support: supports
  summary: All 504 citation title, reference and locator triples and all 57 structured
    quantity literals, units and qualifiers are intact. The residual replay accounts
    for 219 places.
  snapshot_sha256: 822b4db95f0edff690052315bc2941e909498d4647450966476557b30e01d1ab
- evidence_id: target04
  kind: record_content
  reference: data/scale_transfers/eucalyptus-gn108-mcalister2003-multiplication-scale-context.yaml
  locator: First prose edit /description, first omission /organism/evidence/0/source_license
    at 02df605. Applied event 2026-12-29T233350Z-codex-scaleup-lead-d710ed.
  accessed_at: '2026-12-29T23:34:43Z'
  support: supports
  summary: All 854 citation title, reference and locator triples and all 138 structured
    quantity literals, units and qualifiers are intact. The residual replay accounts
    for 457 places.
  snapshot_sha256: fef2e834e65856363130db020c21d2ac0b6dfc71f58a1cfc13348a6d353e0445
- evidence_id: target05
  kind: record_content
  reference: data/scale_transfers/eucalyptus-gu177-mcalister2003-multiplication-scale-context.yaml
  locator: First prose edit /name, first omission /organism/evidence/0/source_license
    at 02df605. Applied event 2026-12-29T233358Z-codex-scaleup-lead-bdd5b6.
  accessed_at: '2026-12-29T23:34:43Z'
  support: supports
  summary: All 217 citation title, reference and locator triples and all 33 structured
    quantity literals, units and qualifiers are intact. The residual replay accounts
    for 56 places.
  snapshot_sha256: e15abaaca719eadd234a31df650139df6c6a367b059ee4af4700fb02cf6b5ec0
- evidence_id: target06
  kind: record_content
  reference: data/scale_transfers/eucalyptus-nh058-mcalister2003-multiplication-scale-context.yaml
  locator: First prose edit /description, first omission /organism/evidence/0/source_license
    at 02df605. Applied event 2026-12-29T233406Z-codex-scaleup-lead-76b764.
  accessed_at: '2026-12-29T23:34:43Z'
  support: supports
  summary: All 483 citation title, reference and locator triples and all 59 structured
    quantity literals, units and qualifiers are intact. The residual replay accounts
    for 211 places.
  snapshot_sha256: a078e10829fbbfc8b4cf69a27adf831a7130b662feda87b2ff66530973f9352a
- evidence_id: target07
  kind: record_content
  reference: data/scale_transfers/eucalyptus-tag31-mcalister2003-multiplication-scale-context.yaml
  locator: First prose edit /description, first omission /organism/evidence/0/source_license
    at 02df605. Applied event 2026-12-29T233415Z-codex-scaleup-lead-89ee21.
  accessed_at: '2026-12-29T23:34:43Z'
  support: supports
  summary: All 422 citation title, reference and locator triples and all 52 structured
    quantity literals, units and qualifiers are intact. The residual replay accounts
    for 171 places.
  snapshot_sha256: bcc6bad57b16ab15aee5672e43bb24a21bc6a9f79455a03de0df0203f7cf22c5
- evidence_id: target08
  kind: record_content
  reference: data/scale_transfers/phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context.yaml
  locator: First prose edit /description, first omission /organism/evidence/0/source_license
    at 02df605. Applied event 2026-12-29T233422Z-codex-scaleup-lead-180675.
  accessed_at: '2026-12-29T23:34:43Z'
  support: supports
  summary: All 53 citation title, reference and locator triples and all 8 structured
    quantity literals, units and qualifiers are intact. The residual replay accounts
    for 10 places.
  snapshot_sha256: 98cbcffbb7a1d269939beba656dd2b6513ca4f41c0ebd926584633be65d50cbc
- evidence_id: target09
  kind: record_content
  reference: data/scale_transfers/scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer.yaml
  locator: First prose edit /description, first omission /organism/evidence/0/source_license
    at 02df605. Applied event 2026-12-29T233429Z-codex-scaleup-lead-f6a3ef.
  accessed_at: '2026-12-29T23:34:43Z'
  support: supports
  summary: All 145 citation title, reference and locator triples and all 27 structured
    quantity literals, units and qualifiers are intact. The residual replay accounts
    for 0 places.
  snapshot_sha256: 0910c9b403e68f8fffb696cf173bcefc2431c88c392c749b8519b2d4ac4c9bcf
- evidence_id: target10
  kind: record_content
  reference: data/scale_transfers/spirulina-leb18-andrade2009-biomass-productivity-scale-context.yaml
  locator: First prose edit /name, first omission /organism/evidence/0/source_license
    at 02df605. Applied event 2026-12-29T233438Z-codex-scaleup-lead-02f6e3.
  accessed_at: '2026-12-29T23:34:43Z'
  support: supports
  summary: All 580 citation title, reference and locator triples and all 135 structured
    quantity literals, units and qualifiers are intact. The residual replay accounts
    for 236 places.
  snapshot_sha256: 951005a5c390bf76f19bdc9b46f8bdfa01c409d7f7fc6a14c216d7aa49469e45
assessments:
- assessment_id: atarget01
  area: provenance
  topic: Schoepp, CC-1690
  outcome: supported
  summary: The edit restores 120 spaces across 52 prose fields and removes 97 unverified
    licence fields. The wavelength and following decimal are distinct in the original.
    The thesis credit, rights reservation and access context remain in limitation
    7.
  target_ids:
  - ScaleupMech:chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context
  evidence_ids:
  - target01
  - rule
  - rights
  - residual
  - after
  - issue92
  - issue98
  - od
- assessment_id: atarget02
  area: provenance
  topic: Madhusudhan, Daucus carota
  outcome: supported
  summary: The edit restores 1,665 spaces across 679 prose fields and removes 780
    unverified licence fields. The restored articles before numbers and separators
    between distinct conditions preserve the printed statistical annotation. Limitation
    11 retains the original thesis rights qualification.
  target_ids:
  - ScaleupMech:daucus-carota-madhusudhan1998-anthocyanin-scale-context
  evidence_ids:
  - target02
  - rule
  - rights
  - residual
  - after
  - issue92
  - issue98
- assessment_id: atarget03
  area: provenance
  topic: McAlister, GN107
  outcome: supported
  summary: The edit restores 1,262 spaces across 451 prose fields and removes 504
    unverified licence fields. The corrected prose separates the pH and temperature
    references. The thesis and its registered bibliographic metadata remain distinct.
    Both older events are intact.
  target_ids:
  - ScaleupMech:eucalyptus-gn107-mcalister2003-multiplication-scale-context
  evidence_ids:
  - target03
  - rule
  - rights
  - residual
  - after
  - issue92
  - issue98
- assessment_id: atarget04
  area: provenance
  topic: McAlister, GN108
  outcome: supported
  summary: The edit restores 3,523 spaces across 985 prose fields and removes 854
    unverified licence fields. The corrected punctuation separates clone labels from
    following counts, cycle labels from durations, and pH from temperature. The PDF
    access caveat remains explicit.
  target_ids:
  - ScaleupMech:eucalyptus-gn108-mcalister2003-multiplication-scale-context
  evidence_ids:
  - target04
  - rule
  - rights
  - residual
  - after
  - issue92
  - issue98
- assessment_id: atarget05
  area: provenance
  topic: McAlister, GU177
  outcome: supported
  summary: The edit restores 1,200 spaces across 220 prose fields and removes 217
    unverified licence fields. The statistical group letter now follows a space. The
    media names, clone code, source group and two earlier events are unchanged. The
    repository metadata does not grant PDF reuse.
  target_ids:
  - ScaleupMech:eucalyptus-gu177-mcalister2003-multiplication-scale-context
  evidence_ids:
  - target05
  - rule
  - rights
  - residual
  - after
  - issue92
  - issue98
- assessment_id: atarget06
  area: provenance
  topic: McAlister, NH058
  outcome: supported
  summary: The edit restores 1,329 spaces across 465 prose fields and removes 483
    unverified licence fields. The prose now separates pH from temperature. The record
    keeps its distinct source forms for the clone and attributes access to the repository
    copy.
  target_ids:
  - ScaleupMech:eucalyptus-nh058-mcalister2003-multiplication-scale-context
  evidence_ids:
  - target06
  - rule
  - rights
  - residual
  - after
  - issue92
  - issue98
- assessment_id: atarget07
  area: provenance
  topic: McAlister, TAG31
  outcome: supported
  summary: The edit restores 1,051 spaces across 389 prose fields and removes 422
    unverified licence fields. The punctuation now separates the stated pH and temperature.
    The original title and locators are unchanged. The new limitation distinguishes
    the thesis from the metadata object.
  target_ids:
  - ScaleupMech:eucalyptus-tag31-mcalister2003-multiplication-scale-context
  evidence_ids:
  - target07
  - rule
  - rights
  - residual
  - after
  - issue92
  - issue98
- assessment_id: atarget08
  area: provenance
  topic: Schoepp, Phaeodactylum tricornutum
  outcome: supported
  summary: The edit restores 156 spaces across 28 prose fields and removes 53 unverified
    licence fields. The prose separates the percentage from the gas label. The study
    still reports no strain identifier. Limitation 9 preserves the author credit,
    rights reservation and institutional access.
  target_ids:
  - ScaleupMech:phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context
  evidence_ids:
  - target08
  - rule
  - rights
  - residual
  - after
  - issue92
  - issue98
  - od
  - issue65
- assessment_id: atarget09
  area: provenance
  topic: Schoepp, UTEX 1237
  outcome: supported
  summary: The edit restores 363 spaces across 98 prose fields and removes 145 unverified
    licence fields. The two wavelength boundaries are supported by the primary text.
    The title retains the study key and limitation 8 preserves copyright and access
    context.
  target_ids:
  - ScaleupMech:scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer
  evidence_ids:
  - target09
  - rule
  - rights
  - residual
  - after
  - issue92
  - issue98
  - od
- assessment_id: atarget10
  area: provenance
  topic: Andrade, LEB-18
  outcome: supported
  summary: The edit restores 8,379 spaces across 689 prose fields and removes 580
    unverified licence fields. The prose separates joined words, including the two
    issue examples, and separates the uncertainty symbol from adjacent words. The
    repository flag and deposit template stay in the access note. Decimal commas and
    source labels are intact.
  target_ids:
  - ScaleupMech:spirulina-leb18-andrade2009-biomass-productivity-scale-context
  evidence_ids:
  - target10
  - rule
  - rights
  - residual
  - after
  - issue92
  - issue98
  - issue48
  - issue51
findings: []
actions: []
boundary_decisions:
- action: retain
  target_ids:
  - ScaleupMech:chlamydomonas-reinhardtii-cc1690-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:daucus-carota-madhusudhan1998-anthocyanin-scale-context
  - ScaleupMech:eucalyptus-gn107-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gn108-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu177-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-nh058-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-tag31-mcalister2003-multiplication-scale-context
  - ScaleupMech:phaeodactylum-tricornutum-unreported-strain-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:scenedesmus-dimorphus-utex1237-schoepp2013-biomass-scale-transfer
  - ScaleupMech:spirulina-leb18-andrade2009-biomass-productivity-scale-context
  rationale: A single EDIT per target addressed the two overlapping findings. The
    same field-preservation criteria apply to each record. Shared authorship or vocabulary
    does not imply shared experimental material or reuse permissions.
  evidence_ids:
  - rule
  - issue92
  - issue98
  - before
  - after
limitations:
- This is a technical re-review. Literature support for the scientific claims was
  not reassessed. The additional source check covered the two wavelength and reading
  boundaries in the Schoepp thesis.
- I verified the reviewed joins and protected content within this group. The separate
  pipeline prevention request in issue 98, other targets and branch-wide gates are
  outside this assessment. No exhaustive dictionary or rights determination is claimed.
- The issue check uses dated receipts and the matched inventory. The owner retains
  all issue dispositions.
notes:
- I retained compact study identifiers, printed labels and unresolved notation. Comparisons
  with the base include untouched prior history and all sidecars. After reversing
  the approved content changes, the only remaining difference in each target is the
  single appended EDIT.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/92
- https://github.com/CultureBotAI/ScaleupMech/issues/98
tags:
- spacing
- licensing
- provenance
- independent
```
