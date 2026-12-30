# Independent review of nine prose corrections for issue 98

- Review: 20261229T235608Z-issue98-independent-prose-nine
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-29T23:53:12Z
- Finished UTC: 2026-12-29T23:56:08Z
- Reviewer: Codex independent prose reviewer (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

All nine applications match the reviewed wording and one new EDIT each. The changes add 118,413 spaces in 20,936 prose fields. The nine examples now read correctly. Identifiers, source attributions, literal values, units, locators and all ten earlier history files are intact.

## Scope And Provenance

Full technical review of the nine applied prose corrections selected for extra inspection of densely joined wording and embedded source data.

Selection: Six records come from the owner’s pattern list and three from a separate reading of the original corpus. The review covers all nine in this application batch. The other group of 68, earlier combined licence corrections and the admission guard have separate scopes.
Coverage: full; 9 reviewed / 9 in the declared population.
Source: working_tree at Git base 4aeb831f1da7367a43386dfd612cc767175f0854.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:celosia-argentea-ramlall2025-bioreactor-scale-context | data/scale_transfers/celosia-argentea-ramlall2025-bioreactor-scale-context.yaml | maintained | Celosia argentea source-cohort bioreactor propagation and harvested nutrient scale context |
| ScaleupMech:chlorella-sp-hs5-cho2026-dry-biomass-scale-context | data/scale_transfers/chlorella-sp-hs5-cho2026-dry-biomass-scale-context.yaml | maintained | Chlorella sp. HS5 complete screening, optimization and pilot cultivation evidence (2026) |
| ScaleupMech:cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context | data/scale_transfers/cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context.yaml | maintained | Cyberlindnera subsufficiens C6.1 — Bellut2019 brewing scale context |
| ScaleupMech:lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context | data/scale_transfers/lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context.yaml | maintained | Lachancea fermentati KBI 12.1 — Bellut2020 brewing scale context |
| ScaleupMech:ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context | data/scale_transfers/ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context.yaml | maintained | Ocimum basilicum Genovese: micropropagation, BA response and hydroponic growth |
| ScaleupMech:paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer | data/scale_transfers/paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer.yaml | maintained | Paraburkholderia sp. SOS3 flask-to-bioreactor cultivation and biomass production |
| ScaleupMech:s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context | data/scale_transfers/s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context.yaml | maintained | S. eubayanus CRUB 1568T fermentation and oxygen strategies across laboratory, semi-pilot and brewery scales |
| ScaleupMech:viola-palustris-kendon2021-temporary-immersion-scale-context | data/scale_transfers/viola-palustris-kendon2021-temporary-immersion-scale-context.yaml | maintained | Viola palustris seed-cohort propagation and temporary-immersion scale context |
| ScaleupMech:wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context | data/scale_transfers/wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context.yaml | maintained | Wickerhamomyces pijperi H403 — Leischtfeld2025 biomass and cocoa scale context |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Inspect the applied records and complete history | passed | True | ScaleupMech:celosia-argentea-ramlall2025-bioreactor-scale-context, ScaleupMech:chlorella-sp-hs5-cho2026-dry-biomass-scale-context, ScaleupMech:cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context, ScaleupMech:lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context, ScaleupMech:ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context, ScaleupMech:paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer, ScaleupMech:s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context, ScaleupMech:viola-palustris-kendon2021-temporary-immersion-scale-context, ScaleupMech:wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context | Nine native records, ten earlier sidecars and nine new EDIT sidecars passed record and linkage checks. All 30 captured hashes agree with the working tree. |
| Replay the corrections against the original revision | passed | True | ScaleupMech:celosia-argentea-ramlall2025-bioreactor-scale-context, ScaleupMech:chlorella-sp-hs5-cho2026-dry-biomass-scale-context, ScaleupMech:cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context, ScaleupMech:lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context, ScaleupMech:ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context, ScaleupMech:paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer, ScaleupMech:s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context, ScaleupMech:viola-palustris-kendon2021-temporary-immersion-scale-context, ScaleupMech:wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context | All nine reported examples were corrected. The replay matched 118,413 inserted spaces across 20,936 fields. It preserved all 96 embedded arrays in edited passages and restricted changes inside objects to the reviewed prose keys. |
| Verify applications against proposals and receipts | passed | True | ScaleupMech:celosia-argentea-ramlall2025-bioreactor-scale-context, ScaleupMech:chlorella-sp-hs5-cho2026-dry-biomass-scale-context, ScaleupMech:cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context, ScaleupMech:lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context, ScaleupMech:ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context, ScaleupMech:paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer, ScaleupMech:s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context, ScaleupMech:viola-palustris-kendon2021-temporary-immersion-scale-context, ScaleupMech:wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context | Each application matches its approved proposal plus one new linked EDIT. Prior inline entries, prior sidecars and all other content are unchanged. |
| Exercise the independent comparison in fresh processes | passed | True | ScaleupMech:celosia-argentea-ramlall2025-bioreactor-scale-context, ScaleupMech:chlorella-sp-hs5-cho2026-dry-biomass-scale-context, ScaleupMech:cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context, ScaleupMech:lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context, ScaleupMech:ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context, ScaleupMech:paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer, ScaleupMech:s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context, ScaleupMech:viola-palustris-kendon2021-temporary-immersion-scale-context, ScaleupMech:wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context | Each of 98 alterations to an in-memory copy was rejected with the expected reason. The control runner exited successfully. |

## Scientific And Domain Assessments

### Celosia argentea

provenance: supported. Targets: ScaleupMech:celosia-argentea-ramlall2025-bioreactor-scale-context.

27,518 inserted spaces in 1,878 fields. All 195 reported value and unit pairs and 1,167 locators are unchanged. The description separates the list and the combined five-week phrase. Both earlier events and the workbook addresses are preserved.

### Chlorella HS5

provenance: supported. Targets: ScaleupMech:chlorella-sp-hs5-cho2026-dry-biomass-scale-context.

3,523 inserted spaces in 410 fields. All 93 reported value and unit pairs and 171 locators are unchanged. The title separates screening from optimization. Limitation 3 separates initial medium and restores the two sentence boundaries before quantities.

### Cyberlindnera C6.1

provenance: supported. Targets: ScaleupMech:cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context.

3,606 inserted spaces in 2,186 fields. All 633 reported value and unit pairs and 3,562 locators are unchanged. The quoted facts now separate the words in the example. Only scope, limits and facts changed inside the affected objects. Literal lists remain intact.

### Lachancea KBI 12.1

provenance: supported. Targets: ScaleupMech:lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context.

47,741 inserted spaces in 11,378 fields. All 2,304 reported value and unit pairs and 8,843 locators are unchanged. The limitation restores the full sentence. The 4,116 repeated sample descriptions match the heading cells and all 18 stored filename, MS-Omics ID and Customer ID triples. Two exact about55 transcriptions and six score out of10 units remain compact. Only the editorial paraphrase uses about 55%.

### Ocimum Genovese

provenance: supported. Targets: ScaleupMech:ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context.

976 inserted spaces in 308 fields. All 47 reported value and unit pairs and 244 locators are unchanged. The claim separates the repeated endpoint list. Treatment labels and reported measurements retain their original context.

### Paraburkholderia SOS3

provenance: supported. Targets: ScaleupMech:paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer.

10,039 inserted spaces in 2,143 fields. All 800 reported value and unit pairs and 955 locators are unchanged. The limitation separates the conjunction from around. The phrase from MMS retains its full medium abbreviation. Worksheet values and addresses remain intact.

### S. eubayanus CRUB 1568T

provenance: supported. Targets: ScaleupMech:s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context.

179 inserted spaces in 151 fields. All 132 reported value and unit pairs and 303 locators are unchanged. The sampling context separates two sentences. The arm references and significance letters retain their source identities.

### Viola palustris

provenance: supported. Targets: ScaleupMech:viola-palustris-kendon2021-temporary-immersion-scale-context.

3,610 inserted spaces in 353 fields. All 24 reported value and unit pairs and 214 locators are unchanged. The description now separates the two stages. Accession numbers, stage labels and schematic multipliers are preserved.

### Wickerhamomyces H403

provenance: supported. Targets: ScaleupMech:wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context.

21,221 inserted spaces in 2,129 fields. All 661 reported value and unit pairs and 1,114 locators are unchanged. The description separates the timing phrase. The test description in evidence item 161 now separates its words. Literal strings, row arrays and source labels remain unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries

- retain: ScaleupMech:celosia-argentea-ramlall2025-bioreactor-scale-context, ScaleupMech:chlorella-sp-hs5-cho2026-dry-biomass-scale-context, ScaleupMech:cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context, ScaleupMech:lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context, ScaleupMech:ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context, ScaleupMech:paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer, ScaleupMech:s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context, ScaleupMech:viola-palustris-kendon2021-temporary-immersion-scale-context, ScaleupMech:wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context. The records share a documentary correction and the same requirement to preserve embedded and structured source data. Their distinct study, strain and condition identities remain separate.

## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| request | https://github.com/CultureBotAI/ScaleupMech/issues/98; Requested correction and example table | supports | Restore missing prose spaces through the history helper while preserving source readings, units, literal labels, identifiers and locators. |
| selection | .temp/review-prose-deep/combined-receipt.json; Nine initial file digests and counts of approved space insertions | supports | I reviewed all nine initial proposals and identified 37,012 further boundaries in 10,743 fields. Each position is tied to a file digest. The later replay includes every suggested position. |
| replay | .temp/review-prose-deep/reconstruction.json; The nine source, proposal and final candidate hashes, original examples and protected field counts | supports | The starting files match the same Git blobs at 02df605 and 4aeb831. Only spaces were inserted in prose. All 4,889 reported values and their units, 16,573 reference, title and locator triples, and 15,891 source licence placements are unchanged. |
| linkage | .temp/review-prose-deep/applied-nine.json; One entry per application with prior and new event hashes and linked issue receipt | supports | Dry runs preceded live issue rechecks and successful applications. All supplied matches have dispositions. I compared every applied record with the reviewed proposal plus its single EDIT and checked earlier event bytes against both Git trees. |
| files | .temp/review-prose-deep/native-nine.json; Nine paths, all 19 linked history files and the native validator results | supports | Each applied record passed the native record and history validators. Each history directory was enumerated directly, including ignored and hidden entries. The canonical inspection captured 30 inputs including the schema and validator. |
| controls | .temp/review-prose-deep/negative.json; 98 separate child processes, their input changes and observed rejection reasons | supports | Ten tests per record challenged a restored join, protected fields or history. Eight additional tests challenged an embedded page number, raw worksheet value, sample heading, exact quantity or unit transcription, quoted literal, test description and a second independently identified join. |
| record1 | data/scale_transfers/celosia-argentea-ramlall2025-bioreactor-scale-context.yaml; /description and all modified fields, with history/records/celosia-argentea-ramlall2025-bioreactor-scale-context/2026-12-29T235336Z-codex-scaleup-lead-993319.yaml | supports | The original example reads “seed,screening”. The applied reading is “seed, screening”. The description separates the list and the combined five-week phrase. Both earlier events and the workbook addresses are preserved. |
| record2 | data/scale_transfers/chlorella-sp-hs5-cho2026-dry-biomass-scale-context.yaml; /name and all modified fields, with history/records/chlorella-sp-hs5-cho2026-dry-biomass-scale-context/2026-12-29T235344Z-codex-scaleup-lead-026c65.yaml | supports | The original example reads “screening,optimization”. The applied reading is “screening, optimization”. The title separates screening from optimization. Limitation 3 separates initial medium and restores the two sentence boundaries before quantities. |
| record3 | data/scale_transfers/cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context.yaml; /evidence/101/claim and all modified fields, with history/records/cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context/2026-12-29T235357Z-codex-scaleup-lead-863076.yaml | supports | The original example reads “aerobicmaltoseutilization”. The applied reading is “aerobic maltose utilization”. The quoted facts now separate the words in the example. Only scope, limits and facts changed inside the affected objects. Literal lists remain intact. |
| record4 | data/scale_transfers/lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context.yaml; /limitations/17 and all modified fields, with history/records/lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context/2026-12-29T235423Z-codex-scaleup-lead-c51344.yaml and /evidence/168/claim through the stored sample rows | supports | The original example reads “stableextractaftertwoconsecutivedays;discussion”. The applied reading is “stable extract after two consecutive days; discussion”. The limitation restores the full sentence. The 4,116 repeated sample descriptions match the heading cells and all 18 stored filename, MS-Omics ID and Customer ID triples. Two exact about55 transcriptions and six score out of10 units remain compact. Only the editorial paraphrase uses about 55%. |
| record5 | data/scale_transfers/ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context.yaml; /conditions/8/evidence/1/claim and all modified fields, with history/records/ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context/2026-12-29T235434Z-codex-scaleup-lead-d3defa.yaml | supports | The original example reads “height,shoot”. The applied reading is “height, shoot”. The claim separates the repeated endpoint list. Treatment labels and reported measurements retain their original context. |
| record6 | data/scale_transfers/paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer.yaml; /limitations/6 and all modified fields, with history/records/paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer/2026-12-29T235444Z-codex-scaleup-lead-3e2ed9.yaml | supports | The original example reads “andaround”. The applied reading is “and around”. The limitation separates the conjunction from around. The phrase from MMS retains its full medium abbreviation. Worksheet values and addresses remain intact. |
| record7 | data/scale_transfers/s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context.yaml; /measurements/16/sampling_context and all modified fields, with history/records/s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context/2026-12-29T235452Z-codex-scaleup-lead-3032cf.yaml | supports | The original example reads “assay.Within”. The applied reading is “assay. Within”. The sampling context separates two sentences. The arm references and significance letters retain their source identities. |
| record8 | data/scale_transfers/viola-palustris-kendon2021-temporary-immersion-scale-context.yaml; /description and all modified fields, with history/records/viola-palustris-kendon2021-temporary-immersion-scale-context/2026-12-29T235500Z-codex-scaleup-lead-4c35b6.yaml | supports | The original example reads “multiplication,photoautotrophic”. The applied reading is “multiplication, photoautotrophic”. The description now separates the two stages. Accession numbers, stage labels and schematic multipliers are preserved. |
| record9 | data/scale_transfers/wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context.yaml; /conditions/51/description and all modified fields, with history/records/wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context/2026-12-29T235510Z-codex-scaleup-lead-6e15a0.yaml and /evidence/161/claim | supports | The original example reads “each,overnight”. The applied reading is “each, overnight”. The description separates the timing phrase. The test description in evidence item 161 now separates its words. Literal strings, row arrays and source labels remain unchanged. |

## Limits And Additional Notes

- This technical review did not reassess scientific support in the primary literature. It covers the stated wording and provenance corrections only.
- Compact source notation, verbatim arrays, worksheet cells, headings, labels and uncertain joins were deliberately preserved. The check does not establish that every possible typographic issue in the corpus has been located.
- Repository-wide tests, vendored consistency, prevention of future joins and disposition of other open issues are outside this nine-record review.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261229T235608Z-issue98-independent-prose-nine
kind: category
repository: CultureBotAI/ScaleupMech
title: Independent review of nine prose corrections for issue 98
started_at: '2026-12-29T23:53:12Z'
finished_at: '2026-12-29T23:56:08Z'
reviewer:
  identity: Codex independent prose reviewer
  kind: agent
  independence: independent
  independence_basis: I reviewed the initial proposals and supplied editorial recommendations.
    A different agent authored the proposals, incorporated the recommendations and
    applied the edits. I independently compared all final records and history with
    the committed originals. I did not write records, history or application code.
skill: .claude/skills/review-yaml-category/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: false
summary: All nine applications match the reviewed wording and one new EDIT each. The
  changes add 118,413 spaces in 20,936 prose fields. The nine examples now read correctly.
  Identifiers, source attributions, literal values, units, locators and all ten earlier
  history files are intact.
source:
  git_revision: 4aeb831f1da7367a43386dfd612cc767175f0854
  state: working_tree
  inputs:
  - path: data/scale_transfers/celosia-argentea-ramlall2025-bioreactor-scale-context.yaml
    sha256: 6c0831c91213a9599afea411ece00340a624a2d19b0177803c1f74049942d589
    role: target
  - path: data/scale_transfers/chlorella-sp-hs5-cho2026-dry-biomass-scale-context.yaml
    sha256: 9cc7fbdda6b5b4247910015c8a5919f64f455d9e79058d68c49b3cf2aba7010f
    role: target
  - path: data/scale_transfers/cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context.yaml
    sha256: df8138ce26f0fe6c21a7497156df6851a75b2dd9e15ff19c1c9ce44be09b06fc
    role: target
  - path: data/scale_transfers/lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context.yaml
    sha256: ab3c7bebaee02683a03f6ec6d70b860419856c82979c7559ff56f0d75d443385
    role: target
  - path: data/scale_transfers/ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context.yaml
    sha256: 84f3cf8f1531956af4975099960ab5803139069490bbb8b457e79c697eba4542
    role: target
  - path: data/scale_transfers/paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer.yaml
    sha256: c0ac9d0c18e06e668ae7eb4f3c0b4a044bb85a30a77515b6c9a8f73618df1711
    role: target
  - path: data/scale_transfers/s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context.yaml
    sha256: 7d9abfb02ed723819a41fe44a0e70377df5ffa12306c9999bdafe881a05f92a7
    role: target
  - path: data/scale_transfers/viola-palustris-kendon2021-temporary-immersion-scale-context.yaml
    sha256: 90cef63690a5e6a71dec567491f5736e6b64fd3352a659b6655174edc62f3a23
    role: target
  - path: data/scale_transfers/wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context.yaml
    sha256: 61f8ec3afd777aeaa26772b24a00740f3fdd5bd408bb2307d1a8af0caaa2d987
    role: target
  - path: history/records/celosia-argentea-ramlall2025-bioreactor-scale-context/2026-12-16T051436Z-codex-scaleup-oa-researcher-bee93e.yaml
    sha256: 8aab944bf25535764ee23ce520222d1987504c7d48b357d2f0d05ae4eafbabb8
    role: context
  - path: history/records/celosia-argentea-ramlall2025-bioreactor-scale-context/2026-12-16T053739Z-codex-scaleup-oa-researcher-1c39ca.yaml
    sha256: b01e2cc8050eed793d897266a697ed6b29057790d658706c776cabd05d8f2688
    role: context
  - path: history/records/celosia-argentea-ramlall2025-bioreactor-scale-context/2026-12-29T235336Z-codex-scaleup-lead-993319.yaml
    sha256: 4c41f332426b3abbe15f0015ead62359a2a9ddc737a6435df807cd4040149cec
    role: context
  - path: history/records/chlorella-sp-hs5-cho2026-dry-biomass-scale-context/2026-12-23T175411Z-gpt-rosalind-codex-root-0f5824.yaml
    sha256: 44b544a3742a05f46867ce6cddec051d06e8bf299e75e8fa38c6db8ed717f4b8
    role: context
  - path: history/records/chlorella-sp-hs5-cho2026-dry-biomass-scale-context/2026-12-29T235344Z-codex-scaleup-lead-026c65.yaml
    sha256: d14f72e45c9046e4791a243f629adeca882246c0d30ab140de83fe9a17b2f2d3
    role: context
  - path: history/records/cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context/2026-12-18T195420Z-codex-researcher-49b437.yaml
    sha256: 5130e711ad6511ca3869e8ede44bd334e424eda4a5da93ecec8c251f06778dda
    role: context
  - path: history/records/cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context/2026-12-29T235357Z-codex-scaleup-lead-863076.yaml
    sha256: 35f03670fa4aafbac87b5e31031111549988885e7c3fc8efcfe2969e0a80e617
    role: context
  - path: history/records/lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context/2026-12-18T215710Z-codex-researcher-12eb8f.yaml
    sha256: 4a2c5e03a6bc1c3d65ce3f1e64cd9ec3cbd01c584400066764ba1f785aedb651
    role: context
  - path: history/records/lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context/2026-12-29T235423Z-codex-scaleup-lead-c51344.yaml
    sha256: 9486f9ea4048c754352c500eb2f5c84be90e97a320932d4a99a0bd1a89e1dadf
    role: context
  - path: history/records/ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context/2026-12-27T111843Z-gpt-rosalind-codex-root-6d5f6e.yaml
    sha256: 5a8ace45765ba0496645008bfa7857cae72e185cd117c3ebc9f7a6b4c4b10eb7
    role: context
  - path: history/records/ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context/2026-12-29T235434Z-codex-scaleup-lead-d3defa.yaml
    sha256: d4d03f0a36facfe2fab2fef24ac236e65305d3f335d0a1171c8909d887a8de93
    role: context
  - path: history/records/paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer/2026-12-23T023233Z-gpt-rosalind-codex-root-b40f35.yaml
    sha256: e1cb0b9e442871fdaaf404aa6210ed4af6e9a2b08ddeeaadc371dc44a3193308
    role: context
  - path: history/records/paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer/2026-12-29T235444Z-codex-scaleup-lead-3e2ed9.yaml
    sha256: 549c8f7943bd937bbfc6c4c96017f8f2bf73f287c9a6b8bd840ba8b78ecaada6
    role: context
  - path: history/records/s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context/2026-12-29T033322Z-gpt-rosalind-codex-root-f785b1.yaml
    sha256: aa4196130cb7aca17b444e42f27dd191cd728de7fd1bea9f8fb23c3f9fe5f500
    role: context
  - path: history/records/s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context/2026-12-29T235452Z-codex-scaleup-lead-3032cf.yaml
    sha256: 212914f411ae21acdc4de7ade45998ddeb751c5bfb1adc07c166526f463d280e
    role: context
  - path: history/records/viola-palustris-kendon2021-temporary-immersion-scale-context/2026-12-16T035843Z-codex-scaleup-oa-researcher-f93593.yaml
    sha256: 8f836471ddff1e2c74d062f94727892166879149fbf1740f60539af31dc6d119
    role: context
  - path: history/records/viola-palustris-kendon2021-temporary-immersion-scale-context/2026-12-29T235500Z-codex-scaleup-lead-4c35b6.yaml
    sha256: 988140281a478868ea7bd17094d871b0747e4de0c754eae570371adac254860c
    role: context
  - path: history/records/wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context/2026-12-18T230415Z-codex-researcher-a80bab.yaml
    sha256: cb71f0f37c8d52128588202811bf8209a1070c5a30b92b089cb0ee1a8a340276
    role: context
  - path: history/records/wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context/2026-12-29T235510Z-codex-scaleup-lead-6e15a0.yaml
    sha256: 9f24dee3f7e5ea572db798c6cf3513e9dc64ad38826e73c6f3565c277eba4750
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
  - path: src/scaleupmech/validate.py
    sha256: 429b74dbbe4aac82e1adf31f60f00e7c5c0cccbe6730d42bb93c9e6bfb3dbd3e
    role: context
targets:
- target_id: ScaleupMech:celosia-argentea-ramlall2025-bioreactor-scale-context
  path: data/scale_transfers/celosia-argentea-ramlall2025-bioreactor-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: Celosia argentea source-cohort bioreactor propagation and harvested nutrient
    scale context
  ownership_note: ScaleupMech maintains this record and its linked history. This review
    concerns the issue 98 prose correction.
- target_id: ScaleupMech:chlorella-sp-hs5-cho2026-dry-biomass-scale-context
  path: data/scale_transfers/chlorella-sp-hs5-cho2026-dry-biomass-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: Chlorella sp. HS5 complete screening, optimization and pilot cultivation
    evidence (2026)
  ownership_note: ScaleupMech maintains this record and its linked history. This review
    concerns the issue 98 prose correction.
- target_id: ScaleupMech:cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context
  path: data/scale_transfers/cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: Cyberlindnera subsufficiens C6.1 — Bellut2019 brewing scale context
  ownership_note: ScaleupMech maintains this record and its linked history. This review
    concerns the issue 98 prose correction.
- target_id: ScaleupMech:lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context
  path: data/scale_transfers/lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: Lachancea fermentati KBI 12.1 — Bellut2020 brewing scale context
  ownership_note: ScaleupMech maintains this record and its linked history. This review
    concerns the issue 98 prose correction.
- target_id: ScaleupMech:ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context
  path: data/scale_transfers/ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: 'Ocimum basilicum Genovese: micropropagation, BA response and hydroponic
    growth'
  ownership_note: ScaleupMech maintains this record and its linked history. This review
    concerns the issue 98 prose correction.
- target_id: ScaleupMech:paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer
  path: data/scale_transfers/paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: Paraburkholderia sp. SOS3 flask-to-bioreactor cultivation and biomass production
  ownership_note: ScaleupMech maintains this record and its linked history. This review
    concerns the issue 98 prose correction.
- target_id: ScaleupMech:s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context
  path: data/scale_transfers/s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: S. eubayanus CRUB 1568T fermentation and oxygen strategies across laboratory,
    semi-pilot and brewery scales
  ownership_note: ScaleupMech maintains this record and its linked history. This review
    concerns the issue 98 prose correction.
- target_id: ScaleupMech:viola-palustris-kendon2021-temporary-immersion-scale-context
  path: data/scale_transfers/viola-palustris-kendon2021-temporary-immersion-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: Viola palustris seed-cohort propagation and temporary-immersion scale context
  ownership_note: ScaleupMech maintains this record and its linked history. This review
    concerns the issue 98 prose correction.
- target_id: ScaleupMech:wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context
  path: data/scale_transfers/wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context.yaml
  kind: maintained
  record_class: ScaleTransferRecord
  label: Wickerhamomyces pijperi H403 — Leischtfeld2025 biomass and cocoa scale context
  ownership_note: ScaleupMech maintains this record and its linked history. This review
    concerns the issue 98 prose correction.
scope:
  description: Full technical review of the nine applied prose corrections selected
    for extra inspection of densely joined wording and embedded source data.
  selection: Six records come from the owner’s pattern list and three from a separate
    reading of the original corpus. The review covers all nine in this application
    batch. The other group of 68, earlier combined licence corrections and the admission
    guard have separate scopes.
  coverage: full
  population_size: 9
  reviewed_target_ids:
  - ScaleupMech:celosia-argentea-ramlall2025-bioreactor-scale-context
  - ScaleupMech:chlorella-sp-hs5-cho2026-dry-biomass-scale-context
  - ScaleupMech:cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context
  - ScaleupMech:lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context
  - ScaleupMech:ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context
  - ScaleupMech:paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer
  - ScaleupMech:s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context
  - ScaleupMech:viola-palustris-kendon2021-temporary-immersion-scale-context
  - ScaleupMech:wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context
checks:
- check_id: inspect
  name: Inspect the applied records and complete history
  command: .venv/bin/python -B .temp/review-prose-deep/capture_deep.py
  exit_code: 0
  status: passed
  required: true
  target_ids:
  - ScaleupMech:celosia-argentea-ramlall2025-bioreactor-scale-context
  - ScaleupMech:chlorella-sp-hs5-cho2026-dry-biomass-scale-context
  - ScaleupMech:cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context
  - ScaleupMech:lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context
  - ScaleupMech:ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context
  - ScaleupMech:paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer
  - ScaleupMech:s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context
  - ScaleupMech:viola-palustris-kendon2021-temporary-immersion-scale-context
  - ScaleupMech:wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context
  summary: Nine native records, ten earlier sidecars and nine new EDIT sidecars passed
    record and linkage checks. All 30 captured hashes agree with the working tree.
  evidence_ids:
  - files
- check_id: compare
  name: Replay the corrections against the original revision
  command: .venv/bin/python -B .temp/review-prose-deep/review_deep.py
  exit_code: 0
  status: passed
  required: true
  target_ids:
  - ScaleupMech:celosia-argentea-ramlall2025-bioreactor-scale-context
  - ScaleupMech:chlorella-sp-hs5-cho2026-dry-biomass-scale-context
  - ScaleupMech:cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context
  - ScaleupMech:lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context
  - ScaleupMech:ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context
  - ScaleupMech:paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer
  - ScaleupMech:s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context
  - ScaleupMech:viola-palustris-kendon2021-temporary-immersion-scale-context
  - ScaleupMech:wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context
  summary: All nine reported examples were corrected. The replay matched 118,413 inserted
    spaces across 20,936 fields. It preserved all 96 embedded arrays in edited passages
    and restricted changes inside objects to the reviewed prose keys.
  evidence_ids:
  - request
  - selection
  - replay
- check_id: apply
  name: Verify applications against proposals and receipts
  command: .venv/bin/python -B .temp/review-prose-deep/check_applications.py
  exit_code: 0
  status: passed
  required: true
  target_ids:
  - ScaleupMech:celosia-argentea-ramlall2025-bioreactor-scale-context
  - ScaleupMech:chlorella-sp-hs5-cho2026-dry-biomass-scale-context
  - ScaleupMech:cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context
  - ScaleupMech:lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context
  - ScaleupMech:ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context
  - ScaleupMech:paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer
  - ScaleupMech:s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context
  - ScaleupMech:viola-palustris-kendon2021-temporary-immersion-scale-context
  - ScaleupMech:wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context
  summary: Each application matches its approved proposal plus one new linked EDIT.
    Prior inline entries, prior sidecars and all other content are unchanged.
  evidence_ids:
  - linkage
  - files
  - replay
- check_id: controls
  name: Exercise the independent comparison in fresh processes
  command: .venv/bin/python -B .temp/review-prose-deep/negative.py
  exit_code: 0
  status: passed
  required: true
  target_ids:
  - ScaleupMech:celosia-argentea-ramlall2025-bioreactor-scale-context
  - ScaleupMech:chlorella-sp-hs5-cho2026-dry-biomass-scale-context
  - ScaleupMech:cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context
  - ScaleupMech:lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context
  - ScaleupMech:ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context
  - ScaleupMech:paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer
  - ScaleupMech:s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context
  - ScaleupMech:viola-palustris-kendon2021-temporary-immersion-scale-context
  - ScaleupMech:wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context
  summary: Each of 98 alterations to an in-memory copy was rejected with the expected
    reason. The control runner exited successfully.
  evidence_ids:
  - controls
evidence:
- evidence_id: request
  kind: authority
  reference: https://github.com/CultureBotAI/ScaleupMech/issues/98
  locator: Requested correction and example table
  summary: Restore missing prose spaces through the history helper while preserving
    source readings, units, literal labels, identifiers and locators.
  accessed_at: '2026-12-29T23:55:26Z'
  support: supports
  snapshot_sha256: 42b9aef7ab030ea1c57ffa0df6805b7fa2711a7ec5f6d8a3c9ee43ed42dd74a6
- evidence_id: selection
  kind: validation
  reference: .temp/review-prose-deep/combined-receipt.json
  locator: Nine initial file digests and counts of approved space insertions
  summary: I reviewed all nine initial proposals and identified 37,012 further boundaries
    in 10,743 fields. Each position is tied to a file digest. The later replay includes
    every suggested position.
  accessed_at: '2026-12-29T23:53:50Z'
  support: supports
  snapshot_sha256: 35a7ced0c774eda1504ca5a3422b2fb587df5a31473f106c4d8f168728fec918
- evidence_id: replay
  kind: validation
  reference: .temp/review-prose-deep/reconstruction.json
  locator: The nine source, proposal and final candidate hashes, original examples
    and protected field counts
  summary: The starting files match the same Git blobs at 02df605 and 4aeb831. Only
    spaces were inserted in prose. All 4,889 reported values and their units, 16,573
    reference, title and locator triples, and 15,891 source licence placements are
    unchanged.
  accessed_at: '2026-12-29T23:53:50Z'
  support: supports
  snapshot_sha256: cc17bd5602f631124896a66fcb4d1da6106a011f4f3ee468dbc14bdd853b7d0a
- evidence_id: linkage
  kind: validation
  reference: .temp/review-prose-deep/applied-nine.json
  locator: One entry per application with prior and new event hashes and linked issue
    receipt
  summary: Dry runs preceded live issue rechecks and successful applications. All
    supplied matches have dispositions. I compared every applied record with the reviewed
    proposal plus its single EDIT and checked earlier event bytes against both Git
    trees.
  accessed_at: '2026-12-29T23:55:18Z'
  support: supports
  snapshot_sha256: 19a9153bd207f1cda012b5fb8d82f207f7c9e8e54863edd2b49c64d0950487fc
- evidence_id: files
  kind: validation
  reference: .temp/review-prose-deep/native-nine.json
  locator: Nine paths, all 19 linked history files and the native validator results
  summary: Each applied record passed the native record and history validators. Each
    history directory was enumerated directly, including ignored and hidden entries.
    The canonical inspection captured 30 inputs including the schema and validator.
  accessed_at: '2026-12-29T23:55:15Z'
  support: supports
  snapshot_sha256: 8e8e46c9764d1bead854cc5a59e5638e9729f66a6ebaab31f335ca983deba1c0
- evidence_id: controls
  kind: validation
  reference: .temp/review-prose-deep/negative.json
  locator: 98 separate child processes, their input changes and observed rejection
    reasons
  summary: Ten tests per record challenged a restored join, protected fields or history.
    Eight additional tests challenged an embedded page number, raw worksheet value,
    sample heading, exact quantity or unit transcription, quoted literal, test description
    and a second independently identified join.
  accessed_at: '2026-12-29T23:55:12Z'
  support: supports
  snapshot_sha256: f854f6847deee76bdc2651f6deb75b1e458fba4397d411f5dc9e48003719eb4f
- evidence_id: record1
  kind: record_content
  reference: data/scale_transfers/celosia-argentea-ramlall2025-bioreactor-scale-context.yaml
  locator: /description and all modified fields, with history/records/celosia-argentea-ramlall2025-bioreactor-scale-context/2026-12-29T235336Z-codex-scaleup-lead-993319.yaml
  summary: The original example reads “seed,screening”. The applied reading is “seed,
    screening”. The description separates the list and the combined five-week phrase.
    Both earlier events and the workbook addresses are preserved.
  accessed_at: '2026-12-29T23:55:17Z'
  support: supports
  snapshot_sha256: 6c0831c91213a9599afea411ece00340a624a2d19b0177803c1f74049942d589
- evidence_id: record2
  kind: record_content
  reference: data/scale_transfers/chlorella-sp-hs5-cho2026-dry-biomass-scale-context.yaml
  locator: /name and all modified fields, with history/records/chlorella-sp-hs5-cho2026-dry-biomass-scale-context/2026-12-29T235344Z-codex-scaleup-lead-026c65.yaml
  summary: The original example reads “screening,optimization”. The applied reading
    is “screening, optimization”. The title separates screening from optimization.
    Limitation 3 separates initial medium and restores the two sentence boundaries
    before quantities.
  accessed_at: '2026-12-29T23:55:17Z'
  support: supports
  snapshot_sha256: 9cc7fbdda6b5b4247910015c8a5919f64f455d9e79058d68c49b3cf2aba7010f
- evidence_id: record3
  kind: record_content
  reference: data/scale_transfers/cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context.yaml
  locator: /evidence/101/claim and all modified fields, with history/records/cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context/2026-12-29T235357Z-codex-scaleup-lead-863076.yaml
  summary: The original example reads “aerobicmaltoseutilization”. The applied reading
    is “aerobic maltose utilization”. The quoted facts now separate the words in the
    example. Only scope, limits and facts changed inside the affected objects. Literal
    lists remain intact.
  accessed_at: '2026-12-29T23:55:17Z'
  support: supports
  snapshot_sha256: df8138ce26f0fe6c21a7497156df6851a75b2dd9e15ff19c1c9ce44be09b06fc
- evidence_id: record4
  kind: record_content
  reference: data/scale_transfers/lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context.yaml
  locator: /limitations/17 and all modified fields, with history/records/lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context/2026-12-29T235423Z-codex-scaleup-lead-c51344.yaml
    and /evidence/168/claim through the stored sample rows
  summary: The original example reads “stableextractaftertwoconsecutivedays;discussion”.
    The applied reading is “stable extract after two consecutive days; discussion”.
    The limitation restores the full sentence. The 4,116 repeated sample descriptions
    match the heading cells and all 18 stored filename, MS-Omics ID and Customer ID
    triples. Two exact about55 transcriptions and six score out of10 units remain
    compact. Only the editorial paraphrase uses about 55%.
  accessed_at: '2026-12-29T23:55:18Z'
  support: supports
  snapshot_sha256: ab3c7bebaee02683a03f6ec6d70b860419856c82979c7559ff56f0d75d443385
- evidence_id: record5
  kind: record_content
  reference: data/scale_transfers/ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context.yaml
  locator: /conditions/8/evidence/1/claim and all modified fields, with history/records/ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context/2026-12-29T235434Z-codex-scaleup-lead-d3defa.yaml
  summary: The original example reads “height,shoot”. The applied reading is “height,
    shoot”. The claim separates the repeated endpoint list. Treatment labels and reported
    measurements retain their original context.
  accessed_at: '2026-12-29T23:55:18Z'
  support: supports
  snapshot_sha256: 84f3cf8f1531956af4975099960ab5803139069490bbb8b457e79c697eba4542
- evidence_id: record6
  kind: record_content
  reference: data/scale_transfers/paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer.yaml
  locator: /limitations/6 and all modified fields, with history/records/paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer/2026-12-29T235444Z-codex-scaleup-lead-3e2ed9.yaml
  summary: The original example reads “andaround”. The applied reading is “and around”.
    The limitation separates the conjunction from around. The phrase from MMS retains
    its full medium abbreviation. Worksheet values and addresses remain intact.
  accessed_at: '2026-12-29T23:55:18Z'
  support: supports
  snapshot_sha256: c0ac9d0c18e06e668ae7eb4f3c0b4a044bb85a30a77515b6c9a8f73618df1711
- evidence_id: record7
  kind: record_content
  reference: data/scale_transfers/s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context.yaml
  locator: /measurements/16/sampling_context and all modified fields, with history/records/s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context/2026-12-29T235452Z-codex-scaleup-lead-3032cf.yaml
  summary: The original example reads “assay.Within”. The applied reading is “assay.
    Within”. The sampling context separates two sentences. The arm references and
    significance letters retain their source identities.
  accessed_at: '2026-12-29T23:55:18Z'
  support: supports
  snapshot_sha256: 7d9abfb02ed723819a41fe44a0e70377df5ffa12306c9999bdafe881a05f92a7
- evidence_id: record8
  kind: record_content
  reference: data/scale_transfers/viola-palustris-kendon2021-temporary-immersion-scale-context.yaml
  locator: /description and all modified fields, with history/records/viola-palustris-kendon2021-temporary-immersion-scale-context/2026-12-29T235500Z-codex-scaleup-lead-4c35b6.yaml
  summary: The original example reads “multiplication,photoautotrophic”. The applied
    reading is “multiplication, photoautotrophic”. The description now separates the
    two stages. Accession numbers, stage labels and schematic multipliers are preserved.
  accessed_at: '2026-12-29T23:55:18Z'
  support: supports
  snapshot_sha256: 90cef63690a5e6a71dec567491f5736e6b64fd3352a659b6655174edc62f3a23
- evidence_id: record9
  kind: record_content
  reference: data/scale_transfers/wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context.yaml
  locator: /conditions/51/description and all modified fields, with history/records/wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context/2026-12-29T235510Z-codex-scaleup-lead-6e15a0.yaml
    and /evidence/161/claim
  summary: The original example reads “each,overnight”. The applied reading is “each,
    overnight”. The description separates the timing phrase. The test description
    in evidence item 161 now separates its words. Literal strings, row arrays and
    source labels remain unchanged.
  accessed_at: '2026-12-29T23:55:18Z'
  support: supports
  snapshot_sha256: 61f8ec3afd777aeaa26772b24a00740f3fdd5bd408bb2307d1a8af0caaa2d987
assessments:
- assessment_id: review1
  area: provenance
  topic: Celosia argentea
  target_ids:
  - ScaleupMech:celosia-argentea-ramlall2025-bioreactor-scale-context
  outcome: supported
  summary: 27,518 inserted spaces in 1,878 fields. All 195 reported value and unit
    pairs and 1,167 locators are unchanged. The description separates the list and
    the combined five-week phrase. Both earlier events and the workbook addresses
    are preserved.
  evidence_ids:
  - record1
  - request
  - replay
  - linkage
  - controls
- assessment_id: review2
  area: provenance
  topic: Chlorella HS5
  target_ids:
  - ScaleupMech:chlorella-sp-hs5-cho2026-dry-biomass-scale-context
  outcome: supported
  summary: 3,523 inserted spaces in 410 fields. All 93 reported value and unit pairs
    and 171 locators are unchanged. The title separates screening from optimization.
    Limitation 3 separates initial medium and restores the two sentence boundaries
    before quantities.
  evidence_ids:
  - record2
  - request
  - replay
  - linkage
  - controls
- assessment_id: review3
  area: provenance
  topic: Cyberlindnera C6.1
  target_ids:
  - ScaleupMech:cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context
  outcome: supported
  summary: 3,606 inserted spaces in 2,186 fields. All 633 reported value and unit
    pairs and 3,562 locators are unchanged. The quoted facts now separate the words
    in the example. Only scope, limits and facts changed inside the affected objects.
    Literal lists remain intact.
  evidence_ids:
  - record3
  - request
  - replay
  - linkage
  - controls
- assessment_id: review4
  area: provenance
  topic: Lachancea KBI 12.1
  target_ids:
  - ScaleupMech:lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context
  outcome: supported
  summary: 47,741 inserted spaces in 11,378 fields. All 2,304 reported value and unit
    pairs and 8,843 locators are unchanged. The limitation restores the full sentence.
    The 4,116 repeated sample descriptions match the heading cells and all 18 stored
    filename, MS-Omics ID and Customer ID triples. Two exact about55 transcriptions
    and six score out of10 units remain compact. Only the editorial paraphrase uses
    about 55%.
  evidence_ids:
  - record4
  - request
  - replay
  - linkage
  - controls
- assessment_id: review5
  area: provenance
  topic: Ocimum Genovese
  target_ids:
  - ScaleupMech:ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context
  outcome: supported
  summary: 976 inserted spaces in 308 fields. All 47 reported value and unit pairs
    and 244 locators are unchanged. The claim separates the repeated endpoint list.
    Treatment labels and reported measurements retain their original context.
  evidence_ids:
  - record5
  - request
  - replay
  - linkage
  - controls
- assessment_id: review6
  area: provenance
  topic: Paraburkholderia SOS3
  target_ids:
  - ScaleupMech:paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer
  outcome: supported
  summary: 10,039 inserted spaces in 2,143 fields. All 800 reported value and unit
    pairs and 955 locators are unchanged. The limitation separates the conjunction
    from around. The phrase from MMS retains its full medium abbreviation. Worksheet
    values and addresses remain intact.
  evidence_ids:
  - record6
  - request
  - replay
  - linkage
  - controls
- assessment_id: review7
  area: provenance
  topic: S. eubayanus CRUB 1568T
  target_ids:
  - ScaleupMech:s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context
  outcome: supported
  summary: 179 inserted spaces in 151 fields. All 132 reported value and unit pairs
    and 303 locators are unchanged. The sampling context separates two sentences.
    The arm references and significance letters retain their source identities.
  evidence_ids:
  - record7
  - request
  - replay
  - linkage
  - controls
- assessment_id: review8
  area: provenance
  topic: Viola palustris
  target_ids:
  - ScaleupMech:viola-palustris-kendon2021-temporary-immersion-scale-context
  outcome: supported
  summary: 3,610 inserted spaces in 353 fields. All 24 reported value and unit pairs
    and 214 locators are unchanged. The description now separates the two stages.
    Accession numbers, stage labels and schematic multipliers are preserved.
  evidence_ids:
  - record8
  - request
  - replay
  - linkage
  - controls
- assessment_id: review9
  area: provenance
  topic: Wickerhamomyces H403
  target_ids:
  - ScaleupMech:wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context
  outcome: supported
  summary: 21,221 inserted spaces in 2,129 fields. All 661 reported value and unit
    pairs and 1,114 locators are unchanged. The description separates the timing phrase.
    The test description in evidence item 161 now separates its words. Literal strings,
    row arrays and source labels remain unchanged.
  evidence_ids:
  - record9
  - request
  - replay
  - linkage
  - controls
findings: []
actions: []
boundary_decisions:
- action: retain
  target_ids:
  - ScaleupMech:celosia-argentea-ramlall2025-bioreactor-scale-context
  - ScaleupMech:chlorella-sp-hs5-cho2026-dry-biomass-scale-context
  - ScaleupMech:cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context
  - ScaleupMech:lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context
  - ScaleupMech:ocimum-basilicum-genovese-kiferle2011-phase-fresh-mass-scale-context
  - ScaleupMech:paraburkholderia-sp-sos3-petersen2021-flask-bioreactor-cultivation-scale-transfer
  - ScaleupMech:s-eubayanus-crub1568t-burini2022-apparent-attenuation-scale-context
  - ScaleupMech:viola-palustris-kendon2021-temporary-immersion-scale-context
  - ScaleupMech:wickerhamomyces-pijperi-h403-leischtfeld2025-cocoa-scale-context
  evidence_ids:
  - request
  - selection
  - files
  rationale: The records share a documentary correction and the same requirement to
    preserve embedded and structured source data. Their distinct study, strain and
    condition identities remain separate.
limitations:
- This technical review did not reassess scientific support in the primary literature.
  It covers the stated wording and provenance corrections only.
- Compact source notation, verbatim arrays, worksheet cells, headings, labels and
  uncertain joins were deliberately preserved. The check does not establish that every
  possible typographic issue in the corpus has been located.
- Repository-wide tests, vendored consistency, prevention of future joins and disposition
  of other open issues are outside this nine-record review.
links:
- https://github.com/CultureBotAI/ScaleupMech/issues/98
tags:
- prose
- history
- provenance
```
