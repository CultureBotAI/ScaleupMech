# Independent primary-source review of ATCC 8014 BBP scale context

- Review: 20261213T090543Z-atcc8014-independent
- Repository: CultureBotAI/ScaleupMech
- Started UTC: 2026-12-13T09:03:50Z
- Finished UTC: 2026-12-13T09:05:43Z
- Reviewer: Codex discover_yeast_fungal review agent (/root/discover_yeast_fungal) (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The record faithfully separates two actual BBP cultures from four fitted model parameters and one separately reported observed bench maximum. Nominal and working volumes, changed sucrose and mixing, Table 3 units, and source timing discrepancies are preserved. SCALE_CONTEXT and context-only comparisons avoid a matched observed scale-transfer claim. No curation defect was confirmed.

## Scope And Provenance

All fields of one canonical ATCC 8014 record, including strain identity, two cultivation conditions, four volume quantities, five outcome quantities, two comparisons, source claims, exclusions, research gaps, licence attribution and native CREATE history.

Selection: Exact newly applied record selected for independent adversarial source review after a complete frozen-draft preliminary review.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 8bf50e3b313b4777c00ff59b71a3965b1f5a50d4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context | data/scale_transfers/lactobacillus-plantarum-atcc8014-bbp-scale-context.yaml | maintained | Lactobacillus plantarum ATCC 8014 BBP cultivation and fitted growth across scales |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Independent primary-source and canonical-content comparison | passed | True | ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context | Read the publisher article identity, Sections 2.3–2.8 and 3.1, Figures 1–2 captions, Tables 1 and 3, and copyright statement. The canonical scientific content equals frozen draft SHA256 c10fa396b1e672a433f4f6fe8e5b2719880240fd22826926254fac35fa92a344, whose full content was previously checked; canonical history was inspected separately. |
| Native schema, reference and append-only history validation | passed | True | ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context | The actual command passed and reported 9 validated scale-transfer records, including this target. |
| Initial incorrect validator-script invocation | failed | False | ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context | This exploratory invocation failed because scripts/validate.py is not the repository entrypoint. It executed no validation. The documented native console validator was then run successfully as recorded above. |

## Scientific And Domain Assessments

### Source-reported strain and bibliographic identity

identity: supported. Targets: ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context.

The historical organism label and ATCC 8014 strain match the source. No current taxonomic reassignment or independent accession resolution is asserted.

### Actual cultures and separate nominal/working volumes

representation: supported. Targets: ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context.

Both conditions are observed experiments. The four volume quantities retain their roles and no volume is derived by summing components or converting inoculum percentages. Temperature, duration, replication and mixing match the cited methods.

### Scale-specific composition and pH statements

evidence: supported. Targets: ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context.

Exact recipe literals are supported; the changed sucrose and distinct pH descriptions are explicit, and 825 mg/L is not turned into an inferred final-medium concentration.

### Fitted parameters remain model-derived outcomes

quantity: supported. Targets: ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context.

All four Table 3 literals and units are accurate. MODEL_PREDICTED serves as the model-derived category, while each name and basis explicitly says fitted parameter; no observed growth rate or direct maximum is inferred.

### Separate observed bench viability and unresolved source timing

quantity: supported. Targets: ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context.

The observed 9.58log CFU/mL result is separated from fitted 9.4136 and from MRS. The 52-h prose maximum is retained with an explicit 12-h sampling discrepancy rather than presented as a verified sampled instant.

### Context-only comparisons retain medium and operation confounding

scope: supported. Targets: ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context.

SCALE_CONTEXT and CONTEXT_ONLY are supported. Paired IDs point to fitted endpoints; SOURCE_REPORTED_DIFFERENT reflects the authors’ higher fitted bench values, with no statistical or scale-only causal inference.

### MRS, model outputs and downstream outcomes remain separated

scope: supported. Targets: ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context.

The unselected MRS reference, total-carbohydrate/EPS speculation, other fitted coefficients and meat/sensory outcomes are not substituted for an observed paired BBP transfer endpoint.

### Licence, locators and native creation history

provenance: supported. Targets: ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context.

CC-BY-4.0 and authorship are supported by publisher metadata, evidence locators are specific, and native history identifies the actual drafting agent. Current native validation passes.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| identity-rights | https://www.mdpi.com/2311-5637/6/2/45; Publisher title, author/date/DOI metadata; Section 2.3; copyright statement after Table 7 | supports | The primary publication is Barragán, Sánchez and Henao-Rojas, Fermentation 6(2), 45, 26 April 2020, DOI 10.3390/fermentation6020045. Section 2.3 identifies Lactobacillus plantarum ATCC 8014 obtained from ATCC. Copyright is by the authors, 2020, with the CC BY 4.0 licence link. |
| cultures-volumes | https://www.mdpi.com/2311-5637/6/2/45; Sections 2.6–2.7 and Figure 1 caption | supports | The laboratory experiment uses a 250-mL Erlenmeyer with 150-mL effective/working volume. The bench vessel is 3 L and Figure 1b explicitly gives 2.5 L working volume. Both are actual triplicate cultures, 2.5%(v/v) inoculum, 37 °C, 60 h and 12-h sampling. Laboratory cultivation is unshaken; bench cultivation uses 40 rpm without air supply. No strict anaerobiosis or continuous pH control is established. |
| medium | https://www.mdpi.com/2311-5637/6/2/45; Section 2.5 and Table 1 | supports | Table 1 lists hydrolyzed BBP 750 mL/L, described with amino nitrogen 825 mg/L, and sucrose 20.00 g/L at laboratory scale versus 80.00 g/L at bench scale. Listed salts are potassium diacid phosphate 2.00 g/L, sodium acetate 5.00 g/L, ammonium citrate 2.00 g/L, magnesium sulfate 0.20 g/L and manganese sulfate 0.05 g/L. Methods adjust pH 6.2; Table 1 separately states 6.4 ± 0.2 at 25 °C. No final-medium amino-nitrogen calculation is supplied by the record. |
| fitted-values | https://www.mdpi.com/2311-5637/6/2/45; Section 2.8 Equation (1) and parameter estimation; Section 3.1 before Table 3; Table 3; Figure 1 caption | supports | Nonlinear regression fits the modified logistic model to experimental data. Table 3 gives laboratory/bench μ_max 0.0111/0.0545 h−1 and X_max 7.4410/9.4136 log CFU/mL. Figure 1 differentiates discrete measured points from calculated model lines. The source explicitly describes higher bench fitted values, without a between-scale statistical-significance test for these entries. No confidence intervals are supplied for the selected parameters. |
| observed-maximum | https://www.mdpi.com/2311-5637/6/2/45; Abstract; Section 3.1 paragraphs before Figure 2; Section 2.7; Figure 2 caption | supports | The text separately reports maximum bench BBP viability 9.58 log CFU/mL and a 52-h maximum. Methods specify 12-h sampling; the main article does not explain how 52 h corresponds to that schedule. The 9.53 log CFU/mL at 24 h reference is a separate laboratory MRS culture, not the laboratory BBP arm. No numerical uncertainty for the 9.58 value is supplied. |
| unit-conflict | https://www.mdpi.com/2311-5637/6/2/45; Section 2.8 Equation (1) definitions; Table 3 X_max row; Section 3.1 immediately preceding Table 3 | supports | Table 3 and Equation 1 define X_max in log CFU/mL; surrounding bench prose prints 9.4136 CFU/mL without log. The record follows the explicit table/model units while preserving the conflicting prose. The model uses log-transformed viable counts and does not establish a directly measured conventional growth-rate pair. |
| history | history/records/lactobacillus-plantarum-atcc8014-bbp-scale-context/2026-12-13T090128Z-codex-discover-bacterial-ea128d.yaml | supports | The CREATE sidecar and canonical history identify the correct target and AI agent codex-discover-bacterial, GPT-Rosalind, Codex, at 2026-12-13T09:01:28Z. The canonical scientific content is identical to the reviewed frozen draft. Raw canonical and history hashes are retained in source.inputs. |
| native-log | .temp/oa-20261213/review-atcc8014-native.log | supports | The reviewer executed the native validator and observed exit 0 with 9 records validated. |

## Limits And Additional Notes

- The source’s 52-h maximum is unexplained relative to 12-h sampling; the source bench X_max prose omits log while its table and model definition include it. Both discrepancies remain explicit.
- No confidence intervals are reported for the fitted parameters and no uncertainty is reported for the 9.58log CFU/mL observation. No exact observed laboratory BBP maximum was transcribed or digitized.
- The selected paired quantitative endpoints are fitted parameters. The source changes sucrose and mixing, so neither causal scale-only improvement nor observed quantitative equivalence is established.
- The primary publisher HTML was independently read. No raw source-snapshot hash was available for this review; acquisition and shared-library registration remain root-owned and are not certified here.
- Current native validation covers 9 records; final full repository, governed-artifact and hosted batch checks remain root-owned integration gates. An earlier six-record pass is not asserted for this target.
- This review does not independently validate the mathematical model, hydrolysis method, food safety or sensory claims. No new biological quantity, ratio or unit conversion was calculated.
- No gene, regulatory or transcriptomic claim requires an iModulonDB cross-check; no PISCES process-equivalence claim is made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T090543Z-atcc8014-independent
kind: record
repository: CultureBotAI/ScaleupMech
title: Independent primary-source review of ATCC 8014 BBP scale context
started_at: '2026-12-13T09:03:50Z'
finished_at: '2026-12-13T09:05:43Z'
reviewer:
  identity: Codex discover_yeast_fungal review agent (/root/discover_yeast_fungal)
  kind: agent
  model: GPT-Rosalind
  independence: independent
  independence_basis: The discover_bacterial agent authored the frozen draft and root
    applied it. This reviewer did not author or edit this record and independently
    read every draft field and the primary publisher article. Canonical scientific
    content was compared with the frozen draft and is identical; the appended history
    was separately read. The reviewer authored other records in this batch, which
    are outside this scientific verdict.
skill: .claude/skills/review-yaml-record/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The record faithfully separates two actual BBP cultures from four fitted
  model parameters and one separately reported observed bench maximum. Nominal and
  working volumes, changed sucrose and mixing, Table 3 units, and source timing discrepancies
  are preserved. SCALE_CONTEXT and context-only comparisons avoid a matched observed
  scale-transfer claim. No curation defect was confirmed.
source:
  git_revision: 8bf50e3b313b4777c00ff59b71a3965b1f5a50d4
  state: working_tree
  inputs:
  - path: data/scale_transfers/lactobacillus-plantarum-atcc8014-bbp-scale-context.yaml
    sha256: 4241bb5f941b8c48e057dd42cb0a76c49f02ed9e56373ae12e52c041dcacebe1
    role: target
  - path: history/records/lactobacillus-plantarum-atcc8014-bbp-scale-context/2026-12-13T090128Z-codex-discover-bacterial-ea128d.yaml
    sha256: 81af5c75ef9080821e942b2a8675efef57f853941c48cfe922c1ed748214fcf9
    role: context
  - path: src/scaleupmech/schema/scaleupmech.yaml
    sha256: f6837fbd7cbf708bb6abc30dcb327d126b9a114473c2c4edf261c44d866d9061
    role: context
scope:
  description: All fields of one canonical ATCC 8014 record, including strain identity,
    two cultivation conditions, four volume quantities, five outcome quantities, two
    comparisons, source claims, exclusions, research gaps, licence attribution and
    native CREATE history.
  selection: Exact newly applied record selected for independent adversarial source
    review after a complete frozen-draft preliminary review.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  exclusions:
  - target: Other ScaleupMech records
    reason: Outside the single-record scientific verdict; current native validation
      also checks their structural validity.
  - target: MRS reference culture and downstream pepperoni experiments
    reason: Read sufficiently to establish separation, but not admitted as paired
      BBP scale endpoints or independently reviewed as product claims.
  - target: Unselected q_p, n and total-carbohydrate trajectories
    reason: The record scopes selected growth parameters and observed viability; it
      does not assert direct exopolysaccharide quantification or comprehensive model
      validation.
targets:
- target_id: ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  path: data/scale_transfers/lactobacillus-plantarum-atcc8014-bbp-scale-context.yaml
  label: Lactobacillus plantarum ATCC 8014 BBP cultivation and fitted growth across
    scales
  kind: maintained
  record_class: ScaleTransferRecord
  owner_paths:
  - repository: CultureBotAI/ScaleupMech
    path: data/scale_transfers/lactobacillus-plantarum-atcc8014-bbp-scale-context.yaml
    role: Native scientific record maintained through just new-history
checks:
- check_id: primary-source-review
  name: Independent primary-source and canonical-content comparison
  status: passed
  required: true
  summary: Read the publisher article identity, Sections 2.3–2.8 and 3.1, Figures
    1–2 captions, Tables 1 and 3, and copyright statement. The canonical scientific
    content equals frozen draft SHA256 c10fa396b1e672a433f4f6fe8e5b2719880240fd22826926254fac35fa92a344,
    whose full content was previously checked; canonical history was inspected separately.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - identity-rights
  - cultures-volumes
  - medium
  - fitted-values
  - observed-maximum
  - unit-conflict
  - history
- check_id: native-validation
  name: Native schema, reference and append-only history validation
  status: passed
  required: true
  command: .venv/bin/scaleupmech validate
  exit_code: 0
  expected_exit_code: 0
  summary: The actual command passed and reported 9 validated scale-transfer records,
    including this target.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - native-log
  scope_note: This deterministic check does not establish scientific support. Final
    just check, just check-vendored and hosted checks for the growing batch remain
    root-owned integration gates; previous six-record results are not claimed to cover
    this record.
- check_id: initial-validator-path-diagnostic
  name: Initial incorrect validator-script invocation
  status: failed
  required: false
  command: UV_CACHE_DIR=.temp/uv-cache uv run --locked python scripts/validate.py
  exit_code: 2
  summary: This exploratory invocation failed because scripts/validate.py is not the
    repository entrypoint. It executed no validation. The documented native console
    validator was then run successfully as recorded above.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
evidence:
- evidence_id: identity-rights
  kind: primary_source
  reference: https://www.mdpi.com/2311-5637/6/2/45
  locator: Publisher title, author/date/DOI metadata; Section 2.3; copyright statement
    after Table 7
  accessed_at: '2026-12-13T09:03:50Z'
  support: supports
  summary: The primary publication is Barragán, Sánchez and Henao-Rojas, Fermentation
    6(2), 45, 26 April 2020, DOI 10.3390/fermentation6020045. Section 2.3 identifies
    Lactobacillus plantarum ATCC 8014 obtained from ATCC. Copyright is by the authors,
    2020, with the CC BY 4.0 licence link.
- evidence_id: cultures-volumes
  kind: primary_source
  reference: https://www.mdpi.com/2311-5637/6/2/45
  locator: Sections 2.6–2.7 and Figure 1 caption
  accessed_at: '2026-12-13T09:03:50Z'
  support: supports
  summary: The laboratory experiment uses a 250-mL Erlenmeyer with 150-mL effective/working
    volume. The bench vessel is 3 L and Figure 1b explicitly gives 2.5 L working volume.
    Both are actual triplicate cultures, 2.5%(v/v) inoculum, 37 °C, 60 h and 12-h
    sampling. Laboratory cultivation is unshaken; bench cultivation uses 40 rpm without
    air supply. No strict anaerobiosis or continuous pH control is established.
- evidence_id: medium
  kind: primary_source
  reference: https://www.mdpi.com/2311-5637/6/2/45
  locator: Section 2.5 and Table 1
  accessed_at: '2026-12-13T09:03:50Z'
  support: supports
  summary: Table 1 lists hydrolyzed BBP 750 mL/L, described with amino nitrogen 825
    mg/L, and sucrose 20.00 g/L at laboratory scale versus 80.00 g/L at bench scale.
    Listed salts are potassium diacid phosphate 2.00 g/L, sodium acetate 5.00 g/L,
    ammonium citrate 2.00 g/L, magnesium sulfate 0.20 g/L and manganese sulfate 0.05
    g/L. Methods adjust pH 6.2; Table 1 separately states 6.4 ± 0.2 at 25 °C. No final-medium
    amino-nitrogen calculation is supplied by the record.
- evidence_id: fitted-values
  kind: primary_source
  reference: https://www.mdpi.com/2311-5637/6/2/45
  locator: Section 2.8 Equation (1) and parameter estimation; Section 3.1 before Table
    3; Table 3; Figure 1 caption
  accessed_at: '2026-12-13T09:03:50Z'
  support: supports
  summary: Nonlinear regression fits the modified logistic model to experimental data.
    Table 3 gives laboratory/bench μ_max 0.0111/0.0545 h−1 and X_max 7.4410/9.4136
    log CFU/mL. Figure 1 differentiates discrete measured points from calculated model
    lines. The source explicitly describes higher bench fitted values, without a between-scale
    statistical-significance test for these entries. No confidence intervals are supplied
    for the selected parameters.
- evidence_id: observed-maximum
  kind: primary_source
  reference: https://www.mdpi.com/2311-5637/6/2/45
  locator: Abstract; Section 3.1 paragraphs before Figure 2; Section 2.7; Figure 2
    caption
  accessed_at: '2026-12-13T09:03:50Z'
  support: supports
  summary: The text separately reports maximum bench BBP viability 9.58 log CFU/mL
    and a 52-h maximum. Methods specify 12-h sampling; the main article does not explain
    how 52 h corresponds to that schedule. The 9.53 log CFU/mL at 24 h reference is
    a separate laboratory MRS culture, not the laboratory BBP arm. No numerical uncertainty
    for the 9.58 value is supplied.
- evidence_id: unit-conflict
  kind: primary_source
  reference: https://www.mdpi.com/2311-5637/6/2/45
  locator: Section 2.8 Equation (1) definitions; Table 3 X_max row; Section 3.1 immediately
    preceding Table 3
  accessed_at: '2026-12-13T09:03:50Z'
  support: supports
  summary: Table 3 and Equation 1 define X_max in log CFU/mL; surrounding bench prose
    prints 9.4136 CFU/mL without log. The record follows the explicit table/model
    units while preserving the conflicting prose. The model uses log-transformed viable
    counts and does not establish a directly measured conventional growth-rate pair.
- evidence_id: history
  kind: record_content
  reference: history/records/lactobacillus-plantarum-atcc8014-bbp-scale-context/2026-12-13T090128Z-codex-discover-bacterial-ea128d.yaml
  accessed_at: '2026-12-13T09:05:43Z'
  support: supports
  summary: The CREATE sidecar and canonical history identify the correct target and
    AI agent codex-discover-bacterial, GPT-Rosalind, Codex, at 2026-12-13T09:01:28Z.
    The canonical scientific content is identical to the reviewed frozen draft. Raw
    canonical and history hashes are retained in source.inputs.
- evidence_id: native-log
  kind: validation
  reference: .temp/oa-20261213/review-atcc8014-native.log
  accessed_at: '2026-12-13T09:05:43Z'
  support: supports
  summary: The reviewer executed the native validator and observed exit 0 with 9 records
    validated.
assessments:
- assessment_id: identity
  area: identity
  topic: Source-reported strain and bibliographic identity
  outcome: supported
  summary: The historical organism label and ATCC 8014 strain match the source. No
    current taxonomic reassignment or independent accession resolution is asserted.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - identity-rights
- assessment_id: cultivation
  area: representation
  topic: Actual cultures and separate nominal/working volumes
  outcome: supported
  summary: Both conditions are observed experiments. The four volume quantities retain
    their roles and no volume is derived by summing components or converting inoculum
    percentages. Temperature, duration, replication and mixing match the cited methods.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - cultures-volumes
- assessment_id: medium
  area: evidence
  topic: Scale-specific composition and pH statements
  outcome: supported
  summary: Exact recipe literals are supported; the changed sucrose and distinct pH
    descriptions are explicit, and 825 mg/L is not turned into an inferred final-medium
    concentration.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - medium
- assessment_id: fitted-outcomes
  area: quantity
  topic: Fitted parameters remain model-derived outcomes
  outcome: supported
  summary: All four Table 3 literals and units are accurate. MODEL_PREDICTED serves
    as the model-derived category, while each name and basis explicitly says fitted
    parameter; no observed growth rate or direct maximum is inferred.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - fitted-values
  - unit-conflict
- assessment_id: observed-outcome
  area: quantity
  topic: Separate observed bench viability and unresolved source timing
  outcome: supported
  summary: The observed 9.58log CFU/mL result is separated from fitted 9.4136 and
    from MRS. The 52-h prose maximum is retained with an explicit 12-h sampling discrepancy
    rather than presented as a verified sampled instant.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - observed-maximum
  - fitted-values
- assessment_id: comparison
  area: scope
  topic: Context-only comparisons retain medium and operation confounding
  outcome: supported
  summary: SCALE_CONTEXT and CONTEXT_ONLY are supported. Paired IDs point to fitted
    endpoints; SOURCE_REPORTED_DIFFERENT reflects the authors’ higher fitted bench
    values, with no statistical or scale-only causal inference.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - fitted-values
  - medium
  - cultures-volumes
- assessment_id: boundary
  area: scope
  topic: MRS, model outputs and downstream outcomes remain separated
  outcome: supported
  summary: The unselected MRS reference, total-carbohydrate/EPS speculation, other
    fitted coefficients and meat/sensory outcomes are not substituted for an observed
    paired BBP transfer endpoint.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - observed-maximum
  - fitted-values
- assessment_id: provenance
  area: provenance
  topic: Licence, locators and native creation history
  outcome: supported
  summary: CC-BY-4.0 and authorship are supported by publisher metadata, evidence
    locators are specific, and native history identifies the actual drafting agent.
    Current native validation passes.
  target_ids:
  - ScaleupMech:lactobacillus-plantarum-atcc8014-bbp-scale-context
  evidence_ids:
  - identity-rights
  - history
  - native-log
findings: []
actions: []
limitations:
- The source’s 52-h maximum is unexplained relative to 12-h sampling; the source bench
  X_max prose omits log while its table and model definition include it. Both discrepancies
  remain explicit.
- No confidence intervals are reported for the fitted parameters and no uncertainty
  is reported for the 9.58log CFU/mL observation. No exact observed laboratory BBP
  maximum was transcribed or digitized.
- The selected paired quantitative endpoints are fitted parameters. The source changes
  sucrose and mixing, so neither causal scale-only improvement nor observed quantitative
  equivalence is established.
- The primary publisher HTML was independently read. No raw source-snapshot hash was
  available for this review; acquisition and shared-library registration remain root-owned
  and are not certified here.
- Current native validation covers 9 records; final full repository, governed-artifact
  and hosted batch checks remain root-owned integration gates. An earlier six-record
  pass is not asserted for this target.
- This review does not independently validate the mathematical model, hydrolysis method,
  food safety or sensory claims. No new biological quantity, ratio or unit conversion
  was calculated.
- No gene, regulatory or transcriptomic claim requires an iModulonDB cross-check;
  no PISCES process-equivalence claim is made.
links:
- https://doi.org/10.3390/fermentation6020045
- https://www.mdpi.com/2311-5637/6/2/45
- https://creativecommons.org/licenses/by/4.0/
tags:
- independent
- open-access
- bacterial
- scale-context
- model-parameters
```
