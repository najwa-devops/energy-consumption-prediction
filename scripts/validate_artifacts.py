"""Check that the published notebooks and result tables are readable."""

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

for notebook in sorted((ROOT / "notebooks").glob("*.ipynb")):
    document = json.loads(notebook.read_text(encoding="utf-8"))
    assert document.get("nbformat") == 4, f"Invalid notebook: {notebook}"
    assert any(cell.get("cell_type") == "code" for cell in document["cells"])
    print(f"OK notebook: {notebook.name}")

for table in sorted((ROOT / "results").glob("*.csv")):
    with table.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert rows and all(rows[0].keys()), f"Empty result table: {table}"
    print(f"OK results: {table.name} ({len(rows)} models)")
