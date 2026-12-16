"""Build the Pages catalogue from the validated native inventory."""

import json
import re
from pathlib import Path

from .validate import load, validate_repository


def catalogue(root: Path, revision: str) -> dict:
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("A full source commit is required for record links")
    validate_repository(root)
    rows = []
    for source in sorted((root / "data/scale_transfers").glob("*.yaml")):
        record = load(source.read_text(encoding="utf-8"))
        rows.append({"id": record["id"], "label": record["name"], "group": "Record kind",
                     "categories": [record["record_kind"]],
                     "url": f"https://github.com/CultureBotAI/ScaleupMech/blob/{revision}/{source.relative_to(root)}"})
    return {"title": "ScaleupMech records", "records": rows}


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(json.dumps(catalogue(Path.cwd(), args.revision), ensure_ascii=False) + "\n",
                           encoding="utf-8")
