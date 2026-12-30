"""Flag likely missing spaces in curator prose without rewriting source text."""

from __future__ import annotations

import re

_PROSE_FIELDS = {
    "name", "description", "claim", "summary", "reason", "basis", "sampling_context",
    "interpretation", "comparability_basis", "component", "limitations",
}

# These compact forms occur verbatim in source labels, references or notation.
# The two coefficient labels are printed in Vegas et al. (2015), Table 1, p. 75.
_LITERAL = re.compile(
    r"https?://\S+|\bCoef\.Conting\.(?:Cramer|Pearson)\b"
    r"|\bFront\.Microbiol\.2016\b|\bCbiomass,max\b|\b(?i:(?:cis|trans),(?:cis|trans))-(?=[A-Za-z])"
)

# Require substantial words on both sides of punctuation. This leaves decimal
# commas, short letter groups and abbreviations alone. For missing word breaks
# within a phrase use a limited vocabulary to avoid guessing at scientific terms.
_JOIN = re.compile(
    r"(?<=[a-z]{3})[,;](?=[a-z]{3})|(?<=[a-z]{4})\.(?=[A-Z][a-z]{2})"
    r"|\b(?i:(?:and|or|for|with|without|not|versus|source|reported|initial|final|working|"
    r"analytical|combined|additional|separate|two|three|five|each|total|independent)"
    r"(?:washed|carbohydrate|acclimatization|measurements?|comparisons?|calculations?|observations?|"
    r"fermentation(?:trials?)?|cultures?|five|samples?|conditions?|volumes?|replicates?|"
    r"medium|biomass|results?|yields?|growth|assays?|treatments?|control|trials?))\b",
)


def _prose(value, path="", field=""):
    if isinstance(value, dict):
        for key, item in value.items():
            if key != "curation_history":
                yield from _prose(item, f"{path}/{key}", key)
    elif isinstance(value, list):
        for index, item in enumerate(value):
            yield from _prose(item, f"{path}/{index}", field)
    elif isinstance(value, str) and field in _PROSE_FIELDS:
        yield path, value


def validate_prose(record: dict) -> None:
    """Report the first suspect passage, leaving the correction to the curator."""
    for path, text in _prose(record):
        masked = _LITERAL.sub(lambda match: " " * len(match[0]), text)
        match = _JOIN.search(masked)
        if match:
            sample = text[max(0, match.start() - 20) : match.end() + 20]
            raise ValueError(
                f"{record['id']} {path}: possible missing space in prose near {sample!r}"
            )
