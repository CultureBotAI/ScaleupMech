"""Build the Pages catalogue from the validated native inventory."""

import json
import re
from pathlib import Path

from .validate import validate_repository


def catalogue(root: Path, revision: str) -> dict:
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("A full source commit is required for record links")
    rows = []

    def add_row(path: str, record: dict) -> None:
        rows.append({"id": record["id"], "label": record["name"], "group": "Record kind",
                     "categories": [record["record_kind"]],
                     "url": f"https://github.com/CultureBotAI/ScaleupMech/blob/{revision}/{path}"})

    validated = validate_repository(root, on_record=add_row)
    if len(rows) != validated:
        raise ValueError(f"Pages validated {validated} records but found {len(rows)} catalogue rows")
    return {"title": "ScaleupMech records", "records": rows}


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(json.dumps(catalogue(Path.cwd(), args.revision), ensure_ascii=False) + "\n",
                           encoding="utf-8")
