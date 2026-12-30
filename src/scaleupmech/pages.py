"""Build the Pages catalogue from the validated native inventory."""

import json
import re
from pathlib import Path

from .validate import load, validate_repository


def catalogue(root: Path, revision: str) -> dict:
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("A full source commit is required for record links")
    validated = validate_repository(root)
    sources = sorted((root / "data/scale_transfers").rglob("*.yaml"))
    if len(sources) != validated:
        raise ValueError(f"Pages validated {validated} records but found {len(sources)} YAML files")
    rows = []
    for source in sources:
        path = source.relative_to(root).as_posix()
        record = load(source.read_text(encoding="utf-8"))
        rows.append({"id": record["id"], "label": record["name"], "group": "Record kind",
                     "categories": [record["record_kind"]],
                     "url": f"https://github.com/CultureBotAI/ScaleupMech/blob/{revision}/{path}"})
    return {"title": "ScaleupMech records", "records": rows}


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(json.dumps(catalogue(Path.cwd(), args.revision), ensure_ascii=False) + "\n",
                           encoding="utf-8")
