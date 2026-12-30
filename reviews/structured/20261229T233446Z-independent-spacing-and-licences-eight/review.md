# Independent technical review of eight combined spacing and licence corrections

- Review: 20261229T233446Z-independent-spacing-and-licences-eight
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-29T23:28:44Z
- Finished UTC: 2026-12-29T23:34:46Z
- Reviewer: Codex independent prose and provenance reviewer (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

All eight applications preserve the source labels, author credits, reported quantities, units, locators and prior events. The edits restore 4,657 spaces across 1,792 fields and remove 1,767 unverified licence placements. The PV2011 record distinguishes three publications. Each record has one new EDIT.

## Scope And Provenance

Technical inspection of every changed field, retained field and prior event in these eight applied corrections.

Selection: The eight accepted applications in the initial combined batch for issues 92 and 98. Ten other candidates with residual spacing issues were withheld for separate revision and review. This population excludes those ten, the separate licence-only batch and unrelated findings.
Coverage: full; 8 reviewed / 8 in the declared population.
Source: working_tree at Git base 954995735519f20d3e41af1e13052f5d9d0b8462.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context | data/scale_transfers/anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context.yaml | maintained | Anabaena sp. PCC 7120 PCC 7120 cultivation contexts in Schoepp2013 |
| ScaleupMech:aspergillus-niger-h4002-citric-acid-scale-context | data/scale_transfers/aspergillus-niger-h4002-citric-acid-scale-context.yaml | maintained | Aspergillus niger H4002 flask screening and three expanded stirred-tank cultures |
| ScaleupMech:aspergillus-niger-xhw3-citric-acid-scale-context | data/scale_transfers/aspergillus-niger-xhw3-citric-acid-scale-context.yaml | maintained | Aspergillus niger XHW3 flask citric-acid and dry-biomass context |
| ScaleupMech:eucalyptus-gu175-mcalister2003-multiplication-scale-context | data/scale_transfers/eucalyptus-gu175-mcalister2003-multiplication-scale-context.yaml | maintained | GU175 Eucalyptus establishment, multiplication and greenhouse cultivation contexts |
| ScaleupMech:eucalyptus-gu178-mcalister2003-multiplication-scale-context | data/scale_transfers/eucalyptus-gu178-mcalister2003-multiplication-scale-context.yaml | maintained | GU178 Eucalyptus multiplication and greenhouse cultivation contexts |
| ScaleupMech:eucalyptus-gu180-mcalister2003-multiplication-scale-context | data/scale_transfers/eucalyptus-gu180-mcalister2003-multiplication-scale-context.yaml | maintained | GU180 Eucalyptus establishment, multiplication and greenhouse cultivation contexts |
| ScaleupMech:ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume | data/scale_transfers/ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume.yaml | maintained | Sweet potato INIVITB2-2005 temporary-immersion multiplication and medium loading |
| ScaleupMech:musa-inivit-pv2011-basail2013-density-medium-scale-context | data/scale_transfers/musa-inivit-pv2011-basail2013-density-medium-scale-context.yaml | maintained | INIVITPV-2011 Basail 2013 complete temporary-immersion cultivation evidence |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Validate record structure and linked history, then inspect all inputs | passed | True | ScaleupMech:anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context, ScaleupMech:aspergillus-niger-h4002-citric-acid-scale-context, ScaleupMech:aspergillus-niger-xhw3-citric-acid-scale-context, ScaleupMech:eucalyptus-gu175-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu178-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu180-mcalister2003-multiplication-scale-context, ScaleupMech:ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume, ScaleupMech:musa-inivit-pv2011-basail2013-density-medium-scale-context | The native validators accepted eight distinct record IDs and 17 linked sidecars. I checked each history directory directly, including ignored files. The canonical helper captured 27 input hashes. |
| Reconstruct and compare the entire applied change | passed | True | ScaleupMech:anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context, ScaleupMech:aspergillus-niger-h4002-citric-acid-scale-context, ScaleupMech:aspergillus-niger-xhw3-citric-acid-scale-context, ScaleupMech:eucalyptus-gu175-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu178-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu180-mcalister2003-multiplication-scale-context, ScaleupMech:ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume, ScaleupMech:musa-inivit-pv2011-basail2013-density-medium-scale-context | Only approved space insertions, source-specific licence changes and limitations, and one new EDIT per record were present. I checked 386 reported-value fields and 2,733 evidence locators. |
| Test that a missing or misapplied correction is detected | passed | True | ScaleupMech:anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context, ScaleupMech:aspergillus-niger-h4002-citric-acid-scale-context, ScaleupMech:aspergillus-niger-xhw3-citric-acid-scale-context, ScaleupMech:eucalyptus-gu175-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu178-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu180-mcalister2003-multiplication-scale-context, ScaleupMech:ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume, ScaleupMech:musa-inivit-pv2011-basail2013-density-medium-scale-context | All 91 separate mutation processes failed with the intended reason. The control runner exited successfully. The Ipomoea notice test addressed the pre-existing limitation at index 9. |
| Run the repository validator | passed | True | ScaleupMech:anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context, ScaleupMech:aspergillus-niger-h4002-citric-acid-scale-context, ScaleupMech:aspergillus-niger-xhw3-citric-acid-scale-context, ScaleupMech:eucalyptus-gu175-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu178-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu180-mcalister2003-multiplication-scale-context, ScaleupMech:ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume, ScaleupMech:musa-inivit-pv2011-basail2013-density-medium-scale-context | The wrapper ran just validate using the existing offline cache in the lead workspace. Validated 592 scale-transfer records |

## Scientific And Domain Assessments

### Anabaena PCC 7120

provenance: supported. Targets: ScaleupMech:anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context.

111 spaces restored in 38 prose fields. The edit removes 63 unverified fields and preserves all 63 evidence locators. The description now separates the Table 3 reference. The thesis reservation names Nathan Schoepp and preserves the 2013 credit and page 3 locator.

### Aspergillus H4002

provenance: supported. Targets: ScaleupMech:aspergillus-niger-h4002-citric-acid-scale-context.

51 spaces restored in 42 prose fields. The edit removes 185 unverified fields and preserves all 185 evidence locators. The evidence claim restores spaces around the pH expression. The article credit still names both copyright holders and the earlier limitation retains the reuse uncertainty.

### Aspergillus XHW3

provenance: supported. Targets: ScaleupMech:aspergillus-niger-xhw3-citric-acid-scale-context.

27 spaces restored in 19 prose fields. The edit removes 31 unverified fields and preserves all 31 evidence locators. The corresponding evidence claim restores the same prose boundaries for the separate XHW3 record. Its article credit and reuse caveat remain explicit.

### Eucalyptus GU175

provenance: supported. Targets: ScaleupMech:eucalyptus-gu175-mcalister2003-multiplication-scale-context.

770 spaces restored in 388 prose fields. The edit removes 307 unverified fields and preserves all 307 evidence locators. The source claim separates the Tables reference from its numbering. The limitations distinguish the reading copy from the registered metadata and pending receipt.

### Eucalyptus GU178

provenance: supported. Targets: ScaleupMech:eucalyptus-gu178-mcalister2003-multiplication-scale-context.

137 spaces restored in 68 prose fields. The edit removes 148 unverified fields and preserves all 148 evidence locators. The summary separates the abbreviation SD from its value. Both previous history events and the distinction between thesis access and metadata registration remain intact.

### Eucalyptus GU180

provenance: supported. Targets: ScaleupMech:eucalyptus-gu180-mcalister2003-multiplication-scale-context.

810 spaces restored in 408 prose fields. The edit removes 321 unverified fields and preserves all 321 evidence locators. The claim separates the Tables reference. The clone label and each source locator are unchanged, with repository access and registration scope retained in limitations.

### Ipomoea INIVITB2-2005

provenance: supported. Targets: ScaleupMech:ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume.

2,428 spaces restored in 812 prose fields. The edit removes 710 unverified fields and preserves all 710 evidence locators. The description separates the verb from the number. The 76 name edits only separate Table from its number. The 2008 reuse caveat remains verbatim in limitation 9.

### Musa INIVITPV-2011

provenance: supported. Targets: ScaleupMech:musa-inivit-pv2011-basail2013-density-medium-scale-context.

323 spaces restored in 17 prose fields. The edit removes 2 unverified fields and preserves all 968 evidence locators. The score descriptions now separate the scale, each number and the corresponding words. Exactly 964 references to the 2013 article receive its grant. Both 2015 entries remain unresolved, and both 2024 notices remain byte-identical.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries

- retain: ScaleupMech:anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context, ScaleupMech:aspergillus-niger-h4002-citric-acid-scale-context, ScaleupMech:aspergillus-niger-xhw3-citric-acid-scale-context, ScaleupMech:eucalyptus-gu175-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu178-mcalister2003-multiplication-scale-context, ScaleupMech:eucalyptus-gu180-mcalister2003-multiplication-scale-context, ScaleupMech:ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume, ScaleupMech:musa-inivit-pv2011-basail2013-density-medium-scale-context. The same technical question applies to each record. Separate studies, strains and publication-specific terms remain distinct. The repeated editorial defect gives no reason to combine their biological identities or transfer licence grants.

## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| issue92 | https://github.com/CultureBotAI/ScaleupMech/issues/92; Issue body and review examples in the frozen issue snapshot | supports | An unknown licence belongs outside the verified licence field. Each work retains its own attribution and access context. |
| issue98 | https://github.com/CultureBotAI/ScaleupMech/issues/98; Issue body and review examples in the frozen issue snapshot | supports | Separate joined words in curator prose and inspect repeated copies. Preserve literal labels, identifiers and source readings. |
| field | src/scaleupmech/schema/scaleupmech.yaml; EvidenceItem, lines 151–164 | supports | The optional source_license field is reserved for a verified licence for that cited work. |
| publisher | https://revistas.unal.edu.co/index.php/biotecnologia/article/view/39842; Cómo citar and Licencia, after the citation export options | supports | The publisher identifies the 2013 article in volume 15, issue 1, pages 98–107. The work carries CC BY 4.0 with a 2013 journal copyright credit. |
| pdf0 | https://revistas.unal.edu.co/index.php/biotecnologia/article/download/39842/41761/177927; First PDF page, title and byline | supports | The printed byline includes Alexi Ortega Ortiz as a ninth author. The unchanged record retains that credit, beyond the eight authors in the publisher citation export. |
| pdf1 | https://biblat.unam.mx/hevila/Biotecnologiavegetal/2015/vol15/no3/7.pdf; First PDF page, header | supports | The 2015 item is a separate publication in Biotecnología Vegetal 15(3), pages 177–180. The 2013 licence does not resolve its rights. |
| pdf2 | https://bionaturajournal.com/files/N2024.01.04.14.pdf; Page 13, copyright notice and licence URL | supports | The 2024 article has an author credit and its own CC BY 4.0 link. The two existing notices retain their wording. |
| inspection | .temp/review-mixed/native.json; Eight native records and their linked history files | supports | The native record and history validators accepted eight current records, nine earlier sidecars and eight EDIT sidecars. The helper bound all of them plus the schema and validation code to the working tree. |
| changes | .temp/review-mixed/complete-eight.json; One result per applied record, indexed by path and SHA-256 | supports | I reconstructed each allowed change against the original Git blob, checked every other field, compared all earlier history bytes, and checked the dry run, immediate issue recheck and apply receipts. The eight starting records match both 02df605 and the captured base. |
| mutations | .temp/review-mixed/controls.json; 91 fresh processes and their rejection reasons | supports | Each record was challenged with an omitted space correction, changes to the strain, reported value, unit, locator or author credit, a restored unverified licence, lost rights context and corrupted history. Three additional tests challenged the three PV2011 source decisions. |
| target1 | data/scale_transfers/anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context.yaml; /description and all changed fields, limitations and curation_history | supports | The description now separates the Table 3 reference. The thesis reservation names Nathan Schoepp and preserves the 2013 credit and page 3 locator. The appended event is history/records/anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context/2026-12-29T232537Z-codex-scaleup-lead-044a33.yaml. |
| target2 | data/scale_transfers/aspergillus-niger-h4002-citric-acid-scale-context.yaml; /process_context/evidence/3/claim and all changed fields, limitations and curation_history | supports | The evidence claim restores spaces around the pH expression. The article credit still names both copyright holders and the earlier limitation retains the reuse uncertainty. The appended event is history/records/aspergillus-niger-h4002-citric-acid-scale-context/2026-12-29T232544Z-codex-scaleup-lead-c41dc1.yaml. |
| target3 | data/scale_transfers/aspergillus-niger-xhw3-citric-acid-scale-context.yaml; /process_context/evidence/1/claim and all changed fields, limitations and curation_history | supports | The corresponding evidence claim restores the same prose boundaries for the separate XHW3 record. Its article credit and reuse caveat remain explicit. The appended event is history/records/aspergillus-niger-xhw3-citric-acid-scale-context/2026-12-29T232551Z-codex-scaleup-lead-12df8f.yaml. |
| target4 | data/scale_transfers/eucalyptus-gu175-mcalister2003-multiplication-scale-context.yaml; /organism/evidence/0/claim and all changed fields, limitations and curation_history | supports | The source claim separates the Tables reference from its numbering. The limitations distinguish the reading copy from the registered metadata and pending receipt. The appended event is history/records/eucalyptus-gu175-mcalister2003-multiplication-scale-context/2026-12-29T232628Z-codex-scaleup-lead-808211.yaml. |
| target5 | data/scale_transfers/eucalyptus-gu178-mcalister2003-multiplication-scale-context.yaml; /process_context/summary and all changed fields, limitations and curation_history | supports | The summary separates the abbreviation SD from its value. Both previous history events and the distinction between thesis access and metadata registration remain intact. The appended event is history/records/eucalyptus-gu178-mcalister2003-multiplication-scale-context/2026-12-29T232642Z-codex-scaleup-lead-0044dc.yaml. |
| target6 | data/scale_transfers/eucalyptus-gu180-mcalister2003-multiplication-scale-context.yaml; /organism/evidence/0/claim and all changed fields, limitations and curation_history | supports | The claim separates the Tables reference. The clone label and each source locator are unchanged, with repository access and registration scope retained in limitations. The appended event is history/records/eucalyptus-gu180-mcalister2003-multiplication-scale-context/2026-12-29T232650Z-codex-scaleup-lead-e93e3f.yaml. |
| target7 | data/scale_transfers/ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume.yaml; /description and all changed fields, limitations and curation_history | supports | The description separates the verb from the number. The 76 name edits only separate Table from its number. The 2008 reuse caveat remains verbatim in limitation 9. The appended event is history/records/ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume/2026-12-29T232715Z-codex-scaleup-lead-726f2f.yaml. |
| target8 | data/scale_transfers/musa-inivit-pv2011-basail2013-density-medium-scale-context.yaml; /measurements/10/quantity/basis and all changed fields, limitations and curation_history | supports | The score descriptions now separate the scale, each number and the corresponding words. Exactly 964 references to the 2013 article receive its grant. Both 2015 entries remain unresolved, and both 2024 notices remain byte-identical. The appended event is history/records/musa-inivit-pv2011-basail2013-density-medium-scale-context/2026-12-29T232724Z-codex-scaleup-lead-bd482a.yaml. |
| corpus | .temp/review-mixed/validation-offline.json; Native repository validation output | supports | The repository validator accepted the corpus in this working tree. The technical verdict covers the eight captured records only. |

## Limits And Additional Notes

- This technical review did not reassess literature support for scientific claims. It offers no conclusion about admission or resolution of the full issues.
- The licence determination is limited to attribution and field placement. Unverified rights remain open. I independently checked the PV2011 publisher notice and the relevant PDF pages. I did not research additional reuse grants for the other works.
- I retained compact citation keys, source notation and labels. The Anabaena title already repeats PCC 7120 in the original blob. That wording is outside the requested space restoration.
- Branch-wide tests and vendored checks are separate. The full validation run includes other local records and makes no assessment of the ten withheld applications.
- The initial just validate invocation exited 2 before validation when the default user cache was inaccessible. The existing offline gate cache enabled the successful rerun.
- The first negative-control harness targeted the last Ipomoea limitation and detected a prose change. I redirected that test to the existing access note at index 9 and reran all controls.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261229T233446Z-independent-spacing-and-licences-eight
kind: category
repository: CultureBotAI/ScaleupMech
title: Independent technical review of eight combined spacing and licence corrections
started_at: '2026-12-29T23:28:44Z'
finished_at: '2026-12-29T23:34:46Z'
reviewer:
  identity: Codex independent prose and provenance reviewer
  kind: agent
  independence: independent
  independence_basis: I read the original prose before this batch, then checked the
    proposals and applied bytes independently. I did not write any record, proposal,
    history event or application helper.
skill: .claude/skills/review-yaml-category/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: false
summary: All eight applications preserve the source labels, author credits, reported
  quantities, units, locators and prior events. The edits restore 4,657 spaces across
  1,792 fields and remove 1,767 unverified licence placements. The PV2011 record distinguishes
  three publications. Each record has one new EDIT.
source:
  git_revision: 954995735519f20d3e41af1e13052f5d9d0b8462
  state: working_tree
  inputs:
  - path: data/scale_transfers/anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context.yaml
    sha256: 65d8a6ab58ab647b1cd17a17a9911f60526a6d674f9fd0f5d4920d05f8355af7
    role: target
  - path: data/scale_transfers/aspergillus-niger-h4002-citric-acid-scale-context.yaml
    sha256: 2e830a927b7c09e2861895b8494b41388c54935be97ca91e48eb6ad392e6f525
    role: target
  - path: data/scale_transfers/aspergillus-niger-xhw3-citric-acid-scale-context.yaml
    sha256: 5d552b43280654935769b737680f898f1b71f1dd7c7f8f9e225b542dafa2a593
    role: target
  - path: data/scale_transfers/eucalyptus-gu175-mcalister2003-multiplication-scale-context.yaml
    sha256: 2ef411164fe8d036f1f7be906312992d24b9aa25031ffd7d5b0898ad4a6a48e0
    role: target
  - path: data/scale_transfers/eucalyptus-gu178-mcalister2003-multiplication-scale-context.yaml
    sha256: dd984a859b4ad6dd12e11146a56c2918e6badacfcbf5e7cb524f77908f09cf21
    role: target
  - path: data/scale_transfers/eucalyptus-gu180-mcalister2003-multiplication-scale-context.yaml
    sha256: 71526a8baed89bc8d2e612bf84529958bef80a5da424d26c688eb90ea4ae5b56
    role: target
  - path: data/scale_transfers/ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume.yaml
    sha256: 8262a902f2ef89f509106d62690bdc9166240cd4b22b3cbff48626e257725c9c
    role: target
  - path: data/scale_transfers/musa-inivit-pv2011-basail2013-density-medium-scale-context.yaml
    sha256: aa14e93d2f48adc1835a35af6fadaa5000bff64df85c8e977870a16832efe9a3
    role: target
  - path: history/records/anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context/2026-12-23T142005Z-gpt-rosalind-codex-root-4b5c71.yaml
    sha256: 671c835b3ee5b20ff17916db2978656b3aa47e9b25dce50cb7b4c37dbc7d83e7
    role: context
  - path: history/records/anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context/2026-12-29T232537Z-codex-scaleup-lead-044a33.yaml
    sha256: e394f711f1a8c6fa1354aaa2ea11905228542dd15ba8fa5494e6727f21966a7f
    role: context
  - path: history/records/aspergillus-niger-h4002-citric-acid-scale-context/2026-12-20T125447Z-gpt-rosalind-codex-root-0479d6.yaml
    sha256: e17cb597745dac8c7e524a5306e967c0c3ecf0a11b7495d66a2d207ddec04e4f
    role: context
  - path: history/records/aspergillus-niger-h4002-citric-acid-scale-context/2026-12-29T232544Z-codex-scaleup-lead-c41dc1.yaml
    sha256: 2d673b7cd3952cbd49d7c04a896e6a70b97b3890c7d0a0b19e7a15ec5aff445d
    role: context
  - path: history/records/aspergillus-niger-xhw3-citric-acid-scale-context/2026-12-20T125500Z-gpt-rosalind-codex-root-5c3db6.yaml
    sha256: 93cda0ccb36cddb75ec71ca48ddb884b6d080a720df3890a9b8a96c49c5720ff
    role: context
  - path: history/records/aspergillus-niger-xhw3-citric-acid-scale-context/2026-12-29T232551Z-codex-scaleup-lead-12df8f.yaml
    sha256: f93c28658bcec2f5bbe5e1548ceede854206d2c3564d32f45c4ebfbac5db59d2
    role: context
  - path: history/records/eucalyptus-gu175-mcalister2003-multiplication-scale-context/2026-12-26T004247Z-gpt-rosalind-codex-root-27ac2d.yaml
    sha256: c861de1813992dc9fc8c80beae8e1bdb6df838d4b58a982f277fc5399a96706a
    role: context
  - path: history/records/eucalyptus-gu175-mcalister2003-multiplication-scale-context/2026-12-29T232628Z-codex-scaleup-lead-808211.yaml
    sha256: d3db15d0936c101d55f7e9b94481c57c530173fe5235eb3984f53d688e4e9847
    role: context
  - path: history/records/eucalyptus-gu178-mcalister2003-multiplication-scale-context/2026-12-25T164940Z-gpt-rosalind-codex-root-6d65c1.yaml
    sha256: 7de84ccc2c4485fea583cdf64755daf32b37caa8c158babd0587c5e19b9aa60c
    role: context
  - path: history/records/eucalyptus-gu178-mcalister2003-multiplication-scale-context/2026-12-26T100331Z-gpt-rosalind-codex-root-fdebc1.yaml
    sha256: 4aa3a63d9033c4f5b781fba179b3b8100499aac6b366d77849ac395aab3cd3b6
    role: context
  - path: history/records/eucalyptus-gu178-mcalister2003-multiplication-scale-context/2026-12-29T232642Z-codex-scaleup-lead-0044dc.yaml
    sha256: 15b482cec996d7116a2ffde3e917b38ab4276ec8a162a73ce2f808654b9c3d5b
    role: context
  - path: history/records/eucalyptus-gu180-mcalister2003-multiplication-scale-context/2026-12-26T053104Z-gpt-rosalind-codex-root-2faf10.yaml
    sha256: 49190a334c0c9926c63de9a04b940a4dc7b261a77052540c342ab54ec4fed902
    role: context
  - path: history/records/eucalyptus-gu180-mcalister2003-multiplication-scale-context/2026-12-29T232650Z-codex-scaleup-lead-e93e3f.yaml
    sha256: ce141ad24753ea4c74eafeb16a24a401d0b39fdf05feebcce3530559f6fbcbc4
    role: context
  - path: history/records/ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume/2026-12-26T141757Z-gpt-rosalind-codex-root-3b232a.yaml
    sha256: 428ef1903b5cadfe6faab6aaf6d73f390cb1f481427bb78f3d9b25b4c2e2d8b3
    role: context
  - path: history/records/ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume/2026-12-29T232715Z-codex-scaleup-lead-726f2f.yaml
    sha256: 4b60bd19821a808051b9f5dcfdc202d95ecfd618bec868c78db69d924a6292bb
    role: context
  - path: history/records/musa-inivit-pv2011-basail2013-density-medium-scale-context/2026-12-26T162313Z-gpt-rosalind-codex-root-9abecb.yaml
    sha256: 2f970c9c878cf258483ef95888700060585caf8e852ebe20aa8003851c35e6f6
    role: context
  - path: history/records/musa-inivit-pv2011-basail2013-density-medium-scale-context/2026-12-29T232724Z-codex-scaleup-lead-bd482a.yaml
    sha256: 2fb372a449bf6deeb4ebe8c43cc972e4208f873e51d9a0bbebc8b67f1b6bc7bb
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
  - path: src/scaleupmech/validate.py
    sha256: 429b74dbbe4aac82e1adf31f60f00e7c5c0cccbe6730d42bb93c9e6bfb3dbd3e
    role: context
targets:
- target_id: ScaleupMech:anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context
  path: data/scale_transfers/anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: Anabaena sp. PCC 7120 PCC 7120 cultivation contexts in Schoepp2013
  ownership_note: ScaleupMech owns this native record and its append-only edit history.
    The assessment covers the proposed spacing and licence changes.
- target_id: ScaleupMech:aspergillus-niger-h4002-citric-acid-scale-context
  path: data/scale_transfers/aspergillus-niger-h4002-citric-acid-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: Aspergillus niger H4002 flask screening and three expanded stirred-tank cultures
  ownership_note: ScaleupMech owns this native record and its append-only edit history.
    The assessment covers the proposed spacing and licence changes.
- target_id: ScaleupMech:aspergillus-niger-xhw3-citric-acid-scale-context
  path: data/scale_transfers/aspergillus-niger-xhw3-citric-acid-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: Aspergillus niger XHW3 flask citric-acid and dry-biomass context
  ownership_note: ScaleupMech owns this native record and its append-only edit history.
    The assessment covers the proposed spacing and licence changes.
- target_id: ScaleupMech:eucalyptus-gu175-mcalister2003-multiplication-scale-context
  path: data/scale_transfers/eucalyptus-gu175-mcalister2003-multiplication-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: GU175 Eucalyptus establishment, multiplication and greenhouse cultivation
    contexts
  ownership_note: ScaleupMech owns this native record and its append-only edit history.
    The assessment covers the proposed spacing and licence changes.
- target_id: ScaleupMech:eucalyptus-gu178-mcalister2003-multiplication-scale-context
  path: data/scale_transfers/eucalyptus-gu178-mcalister2003-multiplication-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: GU178 Eucalyptus multiplication and greenhouse cultivation contexts
  ownership_note: ScaleupMech owns this native record and its append-only edit history.
    The assessment covers the proposed spacing and licence changes.
- target_id: ScaleupMech:eucalyptus-gu180-mcalister2003-multiplication-scale-context
  path: data/scale_transfers/eucalyptus-gu180-mcalister2003-multiplication-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: GU180 Eucalyptus establishment, multiplication and greenhouse cultivation
    contexts
  ownership_note: ScaleupMech owns this native record and its append-only edit history.
    The assessment covers the proposed spacing and licence changes.
- target_id: ScaleupMech:ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume
  path: data/scale_transfers/ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: Sweet potato INIVITB2-2005 temporary-immersion multiplication and medium
    loading
  ownership_note: ScaleupMech owns this native record and its append-only edit history.
    The assessment covers the proposed spacing and licence changes.
- target_id: ScaleupMech:musa-inivit-pv2011-basail2013-density-medium-scale-context
  path: data/scale_transfers/musa-inivit-pv2011-basail2013-density-medium-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: INIVITPV-2011 Basail 2013 complete temporary-immersion cultivation evidence
  ownership_note: ScaleupMech owns this native record and its append-only edit history.
    The assessment covers the proposed spacing and licence changes.
scope:
  description: Technical inspection of every changed field, retained field and prior
    event in these eight applied corrections.
  selection: The eight accepted applications in the initial combined batch for issues
    92 and 98. Ten other candidates with residual spacing issues were withheld for
    separate revision and review. This population excludes those ten, the separate
    licence-only batch and unrelated findings.
  coverage: full
  population_size: 8
  reviewed_target_ids:
  - ScaleupMech:anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:aspergillus-niger-h4002-citric-acid-scale-context
  - ScaleupMech:aspergillus-niger-xhw3-citric-acid-scale-context
  - ScaleupMech:eucalyptus-gu175-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu178-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu180-mcalister2003-multiplication-scale-context
  - ScaleupMech:ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume
  - ScaleupMech:musa-inivit-pv2011-basail2013-density-medium-scale-context
checks:
- check_id: capture
  name: Validate record structure and linked history, then inspect all inputs
  command: .venv/bin/python -B .temp/review-mixed/capture.py
  exit_code: 0
  status: passed
  required: true
  target_ids:
  - ScaleupMech:anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:aspergillus-niger-h4002-citric-acid-scale-context
  - ScaleupMech:aspergillus-niger-xhw3-citric-acid-scale-context
  - ScaleupMech:eucalyptus-gu175-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu178-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu180-mcalister2003-multiplication-scale-context
  - ScaleupMech:ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume
  - ScaleupMech:musa-inivit-pv2011-basail2013-density-medium-scale-context
  summary: The native validators accepted eight distinct record IDs and 17 linked
    sidecars. I checked each history directory directly, including ignored files.
    The canonical helper captured 27 input hashes.
  evidence_ids:
  - inspection
- check_id: diff
  name: Reconstruct and compare the entire applied change
  command: .venv/bin/python -B .temp/review-mixed/audit_eight.py
  exit_code: 0
  status: passed
  required: true
  target_ids:
  - ScaleupMech:anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:aspergillus-niger-h4002-citric-acid-scale-context
  - ScaleupMech:aspergillus-niger-xhw3-citric-acid-scale-context
  - ScaleupMech:eucalyptus-gu175-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu178-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu180-mcalister2003-multiplication-scale-context
  - ScaleupMech:ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume
  - ScaleupMech:musa-inivit-pv2011-basail2013-density-medium-scale-context
  summary: Only approved space insertions, source-specific licence changes and limitations,
    and one new EDIT per record were present. I checked 386 reported-value fields
    and 2,733 evidence locators.
  evidence_ids:
  - changes
  - field
  - issue92
  - issue98
- check_id: controls
  name: Test that a missing or misapplied correction is detected
  command: .venv/bin/python -B .temp/review-mixed/test_eight.py
  exit_code: 0
  status: passed
  required: true
  target_ids:
  - ScaleupMech:anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:aspergillus-niger-h4002-citric-acid-scale-context
  - ScaleupMech:aspergillus-niger-xhw3-citric-acid-scale-context
  - ScaleupMech:eucalyptus-gu175-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu178-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu180-mcalister2003-multiplication-scale-context
  - ScaleupMech:ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume
  - ScaleupMech:musa-inivit-pv2011-basail2013-density-medium-scale-context
  summary: All 91 separate mutation processes failed with the intended reason. The
    control runner exited successfully. The Ipomoea notice test addressed the pre-existing
    limitation at index 9.
  evidence_ids:
  - mutations
- check_id: validate
  name: Run the repository validator
  command: UV_CACHE_DIR="$L/gate-uv-cache" UV_OFFLINE=1 PYTHONDONTWRITEBYTECODE=1
    .venv/bin/python -B .temp/review-mixed/native_validate.py
  exit_code: 0
  status: passed
  required: true
  target_ids:
  - ScaleupMech:anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:aspergillus-niger-h4002-citric-acid-scale-context
  - ScaleupMech:aspergillus-niger-xhw3-citric-acid-scale-context
  - ScaleupMech:eucalyptus-gu175-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu178-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu180-mcalister2003-multiplication-scale-context
  - ScaleupMech:ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume
  - ScaleupMech:musa-inivit-pv2011-basail2013-density-medium-scale-context
  summary: The wrapper ran just validate using the existing offline cache in the lead
    workspace. Validated 592 scale-transfer records
  evidence_ids:
  - corpus
evidence:
- evidence_id: issue92
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/92
  locator: Issue body and review examples in the frozen issue snapshot
  summary: An unknown licence belongs outside the verified licence field. Each work
    retains its own attribution and access context.
  accessed_at: '2026-12-29T23:33:08Z'
  support: supports
  snapshot_sha256: aa1d94f39d51168ff00c18a81dc00e7705fd50d57be342c726ab42064392743d
- evidence_id: issue98
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/98
  locator: Issue body and review examples in the frozen issue snapshot
  summary: Separate joined words in curator prose and inspect repeated copies. Preserve
    literal labels, identifiers and source readings.
  accessed_at: '2026-12-29T23:33:08Z'
  support: supports
  snapshot_sha256: 42b9aef7ab030ea1c57ffa0df6805b7fa2711a7ec5f6d8a3c9ee43ed42dd74a6
- evidence_id: field
  kind: authority
  reference: src/scaleupmech/schema/scaleupmech.yaml
  locator: EvidenceItem, lines 151–164
  summary: The optional source_license field is reserved for a verified licence for
    that cited work.
  accessed_at: '2026-12-29T23:31:19Z'
  support: supports
  snapshot_sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
- evidence_id: publisher
  kind: primary_source
  reference: https://revistas.unal.edu.co/index.php/biotecnologia/article/view/39842
  locator: Cómo citar and Licencia, after the citation export options
  summary: The publisher identifies the 2013 article in volume 15, issue 1, pages
    98–107. The work carries CC BY 4.0 with a 2013 journal copyright credit.
  accessed_at: '2026-12-29T23:30:00Z'
  support: supports
- evidence_id: pdf0
  kind: primary_source
  reference: https://revistas.unal.edu.co/index.php/biotecnologia/article/download/39842/41761/177927
  locator: First PDF page, title and byline
  summary: The printed byline includes Alexi Ortega Ortiz as a ninth author. The unchanged
    record retains that credit, beyond the eight authors in the publisher citation
    export.
  accessed_at: '2026-12-29T23:33:08Z'
  support: supports
  snapshot_sha256: d90187f52032ca2ccbbbabf9fd37e2e8e69e4520de38664d976694bcd5b81e9b
- evidence_id: pdf1
  kind: primary_source
  reference: https://biblat.unam.mx/hevila/Biotecnologiavegetal/2015/vol15/no3/7.pdf
  locator: First PDF page, header
  summary: The 2015 item is a separate publication in Biotecnología Vegetal 15(3),
    pages 177–180. The 2013 licence does not resolve its rights.
  accessed_at: '2026-12-29T23:33:08Z'
  support: supports
  snapshot_sha256: fd880c34e7a05dc9d71ff16106c8cd0ca9d845f7e73bc87658fc9c0474f192aa
- evidence_id: pdf2
  kind: primary_source
  reference: https://bionaturajournal.com/files/N2024.01.04.14.pdf
  locator: Page 13, copyright notice and licence URL
  summary: The 2024 article has an author credit and its own CC BY 4.0 link. The two
    existing notices retain their wording.
  accessed_at: '2026-12-29T23:33:08Z'
  support: supports
  snapshot_sha256: d4f26cbd6c2bd13bb75e4852eaa652150f8af927dfc59514479694a3947b9e64
- evidence_id: inspection
  kind: validation
  reference: .temp/review-mixed/native.json
  locator: Eight native records and their linked history files
  summary: The native record and history validators accepted eight current records,
    nine earlier sidecars and eight EDIT sidecars. The helper bound all of them plus
    the schema and validation code to the working tree.
  accessed_at: '2026-12-29T23:31:19Z'
  support: supports
  snapshot_sha256: b04b304e34516fe1ff3f1fb1ce7ca2827dbbe6b2c0587f8628c6fca58353bbe3
- evidence_id: changes
  kind: validation
  reference: .temp/review-mixed/complete-eight.json
  locator: One result per applied record, indexed by path and SHA-256
  summary: I reconstructed each allowed change against the original Git blob, checked
    every other field, compared all earlier history bytes, and checked the dry run,
    immediate issue recheck and apply receipts. The eight starting records match both
    02df605 and the captured base.
  accessed_at: '2026-12-29T23:32:36Z'
  support: supports
  snapshot_sha256: ad82ff4ad2201f3f962c79083a1afee7bc25df969001744cd65bfccffd505fc0
- evidence_id: mutations
  kind: validation
  reference: .temp/review-mixed/controls.json
  locator: 91 fresh processes and their rejection reasons
  summary: Each record was challenged with an omitted space correction, changes to
    the strain, reported value, unit, locator or author credit, a restored unverified
    licence, lost rights context and corrupted history. Three additional tests challenged
    the three PV2011 source decisions.
  accessed_at: '2026-12-29T23:32:39Z'
  support: supports
  snapshot_sha256: d1bb96a29ecb9389c41ee1ea978f8906111ef46f5585a7961d6745d411fa4965
- evidence_id: target1
  kind: record_content
  reference: data/scale_transfers/anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context.yaml
  locator: /description and all changed fields, limitations and curation_history
  summary: The description now separates the Table 3 reference. The thesis reservation
    names Nathan Schoepp and preserves the 2013 credit and page 3 locator. The appended
    event is history/records/anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context/2026-12-29T232537Z-codex-scaleup-lead-044a33.yaml.
  accessed_at: '2026-12-29T23:32:35Z'
  support: supports
  snapshot_sha256: 65d8a6ab58ab647b1cd17a17a9911f60526a6d674f9fd0f5d4920d05f8355af7
- evidence_id: target2
  kind: record_content
  reference: data/scale_transfers/aspergillus-niger-h4002-citric-acid-scale-context.yaml
  locator: /process_context/evidence/3/claim and all changed fields, limitations and
    curation_history
  summary: The evidence claim restores spaces around the pH expression. The article
    credit still names both copyright holders and the earlier limitation retains the
    reuse uncertainty. The appended event is history/records/aspergillus-niger-h4002-citric-acid-scale-context/2026-12-29T232544Z-codex-scaleup-lead-c41dc1.yaml.
  accessed_at: '2026-12-29T23:32:35Z'
  support: supports
  snapshot_sha256: 2e830a927b7c09e2861895b8494b41388c54935be97ca91e48eb6ad392e6f525
- evidence_id: target3
  kind: record_content
  reference: data/scale_transfers/aspergillus-niger-xhw3-citric-acid-scale-context.yaml
  locator: /process_context/evidence/1/claim and all changed fields, limitations and
    curation_history
  summary: The corresponding evidence claim restores the same prose boundaries for
    the separate XHW3 record. Its article credit and reuse caveat remain explicit.
    The appended event is history/records/aspergillus-niger-xhw3-citric-acid-scale-context/2026-12-29T232551Z-codex-scaleup-lead-12df8f.yaml.
  accessed_at: '2026-12-29T23:32:35Z'
  support: supports
  snapshot_sha256: 5d552b43280654935769b737680f898f1b71f1dd7c7f8f9e225b542dafa2a593
- evidence_id: target4
  kind: record_content
  reference: data/scale_transfers/eucalyptus-gu175-mcalister2003-multiplication-scale-context.yaml
  locator: /organism/evidence/0/claim and all changed fields, limitations and curation_history
  summary: The source claim separates the Tables reference from its numbering. The
    limitations distinguish the reading copy from the registered metadata and pending
    receipt. The appended event is history/records/eucalyptus-gu175-mcalister2003-multiplication-scale-context/2026-12-29T232628Z-codex-scaleup-lead-808211.yaml.
  accessed_at: '2026-12-29T23:32:35Z'
  support: supports
  snapshot_sha256: 2ef411164fe8d036f1f7be906312992d24b9aa25031ffd7d5b0898ad4a6a48e0
- evidence_id: target5
  kind: record_content
  reference: data/scale_transfers/eucalyptus-gu178-mcalister2003-multiplication-scale-context.yaml
  locator: /process_context/summary and all changed fields, limitations and curation_history
  summary: The summary separates the abbreviation SD from its value. Both previous
    history events and the distinction between thesis access and metadata registration
    remain intact. The appended event is history/records/eucalyptus-gu178-mcalister2003-multiplication-scale-context/2026-12-29T232642Z-codex-scaleup-lead-0044dc.yaml.
  accessed_at: '2026-12-29T23:32:35Z'
  support: supports
  snapshot_sha256: dd984a859b4ad6dd12e11146a56c2918e6badacfcbf5e7cb524f77908f09cf21
- evidence_id: target6
  kind: record_content
  reference: data/scale_transfers/eucalyptus-gu180-mcalister2003-multiplication-scale-context.yaml
  locator: /organism/evidence/0/claim and all changed fields, limitations and curation_history
  summary: The claim separates the Tables reference. The clone label and each source
    locator are unchanged, with repository access and registration scope retained
    in limitations. The appended event is history/records/eucalyptus-gu180-mcalister2003-multiplication-scale-context/2026-12-29T232650Z-codex-scaleup-lead-e93e3f.yaml.
  accessed_at: '2026-12-29T23:32:35Z'
  support: supports
  snapshot_sha256: 71526a8baed89bc8d2e612bf84529958bef80a5da424d26c688eb90ea4ae5b56
- evidence_id: target7
  kind: record_content
  reference: data/scale_transfers/ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume.yaml
  locator: /description and all changed fields, limitations and curation_history
  summary: The description separates the verb from the number. The 76 name edits only
    separate Table from its number. The 2008 reuse caveat remains verbatim in limitation
    9. The appended event is history/records/ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume/2026-12-29T232715Z-codex-scaleup-lead-726f2f.yaml.
  accessed_at: '2026-12-29T23:32:35Z'
  support: supports
  snapshot_sha256: 8262a902f2ef89f509106d62690bdc9166240cd4b22b3cbff48626e257725c9c
- evidence_id: target8
  kind: record_content
  reference: data/scale_transfers/musa-inivit-pv2011-basail2013-density-medium-scale-context.yaml
  locator: /measurements/10/quantity/basis and all changed fields, limitations and
    curation_history
  summary: The score descriptions now separate the scale, each number and the corresponding
    words. Exactly 964 references to the 2013 article receive its grant. Both 2015
    entries remain unresolved, and both 2024 notices remain byte-identical. The appended
    event is history/records/musa-inivit-pv2011-basail2013-density-medium-scale-context/2026-12-29T232724Z-codex-scaleup-lead-bd482a.yaml.
  accessed_at: '2026-12-29T23:32:36Z'
  support: supports
  snapshot_sha256: aa14e93d2f48adc1835a35af6fadaa5000bff64df85c8e977870a16832efe9a3
- evidence_id: corpus
  kind: validation
  reference: .temp/review-mixed/validation-offline.json
  locator: Native repository validation output
  summary: The repository validator accepted the corpus in this working tree. The
    technical verdict covers the eight captured records only.
  accessed_at: '2026-12-29T23:34:40Z'
  support: supports
  snapshot_sha256: e7c0ffdd13a784523e7e9e7421700ae467b43d18a4d96c6281d6111868b87d1b
assessments:
- assessment_id: record1
  area: provenance
  topic: Anabaena PCC 7120
  target_ids:
  - ScaleupMech:anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context
  outcome: supported
  summary: 111 spaces restored in 38 prose fields. The edit removes 63 unverified
    fields and preserves all 63 evidence locators. The description now separates the
    Table 3 reference. The thesis reservation names Nathan Schoepp and preserves the
    2013 credit and page 3 locator.
  evidence_ids:
  - target1
  - inspection
  - changes
  - mutations
  - field
  - issue92
  - issue98
- assessment_id: record2
  area: provenance
  topic: Aspergillus H4002
  target_ids:
  - ScaleupMech:aspergillus-niger-h4002-citric-acid-scale-context
  outcome: supported
  summary: 51 spaces restored in 42 prose fields. The edit removes 185 unverified
    fields and preserves all 185 evidence locators. The evidence claim restores spaces
    around the pH expression. The article credit still names both copyright holders
    and the earlier limitation retains the reuse uncertainty.
  evidence_ids:
  - target2
  - inspection
  - changes
  - mutations
  - field
  - issue92
  - issue98
- assessment_id: record3
  area: provenance
  topic: Aspergillus XHW3
  target_ids:
  - ScaleupMech:aspergillus-niger-xhw3-citric-acid-scale-context
  outcome: supported
  summary: 27 spaces restored in 19 prose fields. The edit removes 31 unverified fields
    and preserves all 31 evidence locators. The corresponding evidence claim restores
    the same prose boundaries for the separate XHW3 record. Its article credit and
    reuse caveat remain explicit.
  evidence_ids:
  - target3
  - inspection
  - changes
  - mutations
  - field
  - issue92
  - issue98
- assessment_id: record4
  area: provenance
  topic: Eucalyptus GU175
  target_ids:
  - ScaleupMech:eucalyptus-gu175-mcalister2003-multiplication-scale-context
  outcome: supported
  summary: 770 spaces restored in 388 prose fields. The edit removes 307 unverified
    fields and preserves all 307 evidence locators. The source claim separates the
    Tables reference from its numbering. The limitations distinguish the reading copy
    from the registered metadata and pending receipt.
  evidence_ids:
  - target4
  - inspection
  - changes
  - mutations
  - field
  - issue92
  - issue98
- assessment_id: record5
  area: provenance
  topic: Eucalyptus GU178
  target_ids:
  - ScaleupMech:eucalyptus-gu178-mcalister2003-multiplication-scale-context
  outcome: supported
  summary: 137 spaces restored in 68 prose fields. The edit removes 148 unverified
    fields and preserves all 148 evidence locators. The summary separates the abbreviation
    SD from its value. Both previous history events and the distinction between thesis
    access and metadata registration remain intact.
  evidence_ids:
  - target5
  - inspection
  - changes
  - mutations
  - field
  - issue92
  - issue98
- assessment_id: record6
  area: provenance
  topic: Eucalyptus GU180
  target_ids:
  - ScaleupMech:eucalyptus-gu180-mcalister2003-multiplication-scale-context
  outcome: supported
  summary: 810 spaces restored in 408 prose fields. The edit removes 321 unverified
    fields and preserves all 321 evidence locators. The claim separates the Tables
    reference. The clone label and each source locator are unchanged, with repository
    access and registration scope retained in limitations.
  evidence_ids:
  - target6
  - inspection
  - changes
  - mutations
  - field
  - issue92
  - issue98
- assessment_id: record7
  area: provenance
  topic: Ipomoea INIVITB2-2005
  target_ids:
  - ScaleupMech:ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume
  outcome: supported
  summary: 2,428 spaces restored in 812 prose fields. The edit removes 710 unverified
    fields and preserves all 710 evidence locators. The description separates the
    verb from the number. The 76 name edits only separate Table from its number. The
    2008 reuse caveat remains verbatim in limitation 9.
  evidence_ids:
  - target7
  - inspection
  - changes
  - mutations
  - field
  - issue92
  - issue98
- assessment_id: record8
  area: provenance
  topic: Musa INIVITPV-2011
  target_ids:
  - ScaleupMech:musa-inivit-pv2011-basail2013-density-medium-scale-context
  outcome: supported
  summary: 323 spaces restored in 17 prose fields. The edit removes 2 unverified fields
    and preserves all 968 evidence locators. The score descriptions now separate the
    scale, each number and the corresponding words. Exactly 964 references to the
    2013 article receive its grant. Both 2015 entries remain unresolved, and both
    2024 notices remain byte-identical.
  evidence_ids:
  - target8
  - inspection
  - changes
  - mutations
  - field
  - issue92
  - issue98
  - publisher
  - pdf0
  - pdf1
  - pdf2
findings: []
actions: []
boundary_decisions:
- action: retain
  target_ids:
  - ScaleupMech:anabaena-sp-pcc7120-schoepp2013-biomass-productivity-scale-context
  - ScaleupMech:aspergillus-niger-h4002-citric-acid-scale-context
  - ScaleupMech:aspergillus-niger-xhw3-citric-acid-scale-context
  - ScaleupMech:eucalyptus-gu175-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu178-mcalister2003-multiplication-scale-context
  - ScaleupMech:eucalyptus-gu180-mcalister2003-multiplication-scale-context
  - ScaleupMech:ipomoea-batatas-inivitb2-2005-basail2008-multiplication-medium-volume
  - ScaleupMech:musa-inivit-pv2011-basail2013-density-medium-scale-context
  evidence_ids:
  - inspection
  - changes
  - issue92
  - issue98
  rationale: The same technical question applies to each record. Separate studies,
    strains and publication-specific terms remain distinct. The repeated editorial
    defect gives no reason to combine their biological identities or transfer licence
    grants.
limitations:
- This technical review did not reassess literature support for scientific claims.
  It offers no conclusion about admission or resolution of the full issues.
- The licence determination is limited to attribution and field placement. Unverified
  rights remain open. I independently checked the PV2011 publisher notice and the
  relevant PDF pages. I did not research additional reuse grants for the other works.
- I retained compact citation keys, source notation and labels. The Anabaena title
  already repeats PCC 7120 in the original blob. That wording is outside the requested
  space restoration.
- Branch-wide tests and vendored checks are separate. The full validation run includes
  other local records and makes no assessment of the ten withheld applications.
notes:
- The initial just validate invocation exited 2 before validation when the default
  user cache was inaccessible. The existing offline gate cache enabled the successful
  rerun.
- The first negative-control harness targeted the last Ipomoea limitation and detected
  a prose change. I redirected that test to the existing access note at index 9 and
  reran all controls.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/92
- https://github.com/CultureBotAI/ScaleupMech/issues/98
tags:
- licensing
- prose
- history
```
