# Prose spacing investigation (issue 98)

The three inspected rounds start with already-joined, model-authored prose in
retained Python string literals. The serializers preserve those strings. Shared
evidence objects then repeat the same wording at many record paths. These traces
do not identify an extractor or line-joining algorithm that removes spaces from
a correctly spaced input.

The table names repository-relative private evidence paths. These historical
inputs remain unchanged; they are not current record generators or distributed
source files. The scope is one traced example per round, not every historical
spacing defect.

| Round | First retained definition | Propagation |
| --- | --- | --- |
| #98 | `.temp/oa-20261213/ramlall2025-fungal-author-v1/author.py:109` directly defines the Celosia description with `sourcecalculations,analyticalobservations`. | The private target's complete description is identical to that literal. `author.py:307` passes it to the JSON writer at lines 13–14. The first native occurrence is in `ae8ea050b41b`. |
| #184 | `.temp/oa-20261213/saad2021-atomic-red-complete-root-v1/read_supplement.py:102` defines `printed24509` in a curator source-conflict note. | `supplement-source-facts.json` retains it at `/source_conflicts/0/primary`. `expand_candidate.py:80` joins existing fields **with spaces**, preserving the interior join. Its full result equals the expanded claim and the first native occurrence at `96de4ebfdb2d`. |
| Further 122 | `.temp/oa-20261213/schoepp2013-complete-root-v1/save_reading.py:73` already defines `approximately20dayshealthy` in a compact reading note. | `primary-source-reading.json` preserves it at `/production/continuous`. `author_complete.py:184` directly types `approximately20days` in the complete Porphyridium sentence; lines 188–190 reuse it as evidence and a description. The private candidate and first native occurrence at `b0de4f7af74d` retain that sentence. |

The three hazelnut records supply an additional trace: the already-joined
`sampling_context` strings occur in
`.temp/oa-20261213/elcicek2020-complete-root-v1/source-tables.jsonl`, lines 1, 3,
5 (`printed49`) and 13–15 (`printed70`). `expand_candidates.py:239–240` reads
those fields and passes them unchanged to the measurement writer at line 125.
This establishes propagation from the retained ledger; it does not establish
how text preceding that ledger was authored.

Origin-file SHA-256 pins, in table order:

- Celosia `author.py`: `c0c225f599198ec3a173406bb36b96566e276da3966939d99e85e98bd43cd4aa`.
- Daucus `read_supplement.py`: `46157a9d0eb9e5bd3ccf9824b62db9efa91e7507d2f6987e3464e72827e827a3`.
- Schoepp `save_reading.py`: `04153193c938a974872c309f4e44a29867f92ddc2c2423fb223a414cffab8070`.
- Schoepp `author_complete.py`: `d58834a8a87f51792e72cdb6730a2c96d079157303e2f6ea9e5ae329348a13b5`.

The small reproduction starts with `Physical p8 / printed24509`, serializes and
loads one description field, and checks exact equality. The accepted guard at
`171f2b90` accepts that input; the extended guard rejects it with the record ID,
field path and passage. No historical producer, source acquisition or admission
is rerun to obtain this result.

## Prevention and limits

`src/scaleupmech/prose.py` retains the earlier punctuation and fused-word checks
and adds the observed numeral boundaries after *printed*, *approximately*,
*chapter*, *cycle*, *temperature* and *roughly*, ignoring case. Native previews,
apply and repository validation use this guard. It reports rather than rewrites.
Tests cover nested evidence, rejection before history staging, repair of existing
records, exact literal preservation and prose before/after embedded metadata.

For this added rule, names and complete embedded JSON objects/arrays remain
outside automatic prose checking. Structured citation/quantity fields already
have their own schema scope. The earlier checks still apply unchanged, including
to names. Incomplete JSON does not grant a metadata exception. Exclusions need
separate review and do not certify their spelling as correct.

The initial scan of all 596 records found 125 raw matches: the authorized 122
prose errors and three excluded placements. Only the authorized four records
are corrected, with one native EDIT each. The other placements remain listed:

| Record | Field | Joined text | Disposition |
| --- | --- | --- | --- |
| `cyberlindnera-subsufficiens-c6-1-bellut2019-brewing-scale-context` | `/evidence/98/claim`, embedded literals array | `approximately23PU` | Existing metadata exclusion; unchanged. |
| `lachancea-fermentati-kbi12-1-bellut2020-brewing-scale-context` | `/evidence/126/claim`, embedded conditions metadata | `temperature16/22/28°C` | Existing metadata exclusion; unchanged. |
| `vaccinium-vitis-ideae-p120092-karkkainen2018-fresh-biomass-scale-transfer` | `/conditions/5/name` | `approximately1cm²` | Additional name-field match; outside the authorized four records, unchanged and not certified correct. |

The vocabulary is deliberately bounded. Passing this guard does not establish
complete prose quality, source support or scientific acceptance. Future authors
must write normally spaced curator prose and review complete drafts before
using the history helper, including names and metadata.
