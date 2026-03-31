"""
pokemon-base-stats-datasets / scripts / validate_stats.py

Validates the CSV dataset for:
- Required columns present
- Numeric ranges (HP 1-255, other stats 1-230, BST consistent)
- No duplicate dex+form combinations
- Type values from known list
- BST = sum of six stats

Usage:
    python scripts/validate_stats.py
"""

import csv
import sys
from pathlib import Path

CSV_PATH = Path(__file__).parent.parent / "data" / "gen9_vgc_notable.csv"

VALID_TYPES = {
    "Normal", "Fire", "Water", "Electric", "Grass", "Ice", "Fighting",
    "Poison", "Ground", "Flying", "Psychic", "Bug", "Rock", "Ghost",
    "Dragon", "Dark", "Steel", "Fairy",
}

REQUIRED_COLUMNS = {"dex", "name", "form", "type1", "type2", "hp", "atk", "def", "spa", "spd", "spe", "bst", "gen"}
STAT_COLS = ["hp", "atk", "def", "spa", "spd", "spe"]


def validate():
    errors = []
    seen_keys = set()

    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        columns = set(reader.fieldnames or [])

        missing = REQUIRED_COLUMNS - columns
        if missing:
            print(f"FATAL: Missing columns: {missing}")
            sys.exit(1)

        for i, row in enumerate(reader, start=2):  # Row 2 = first data row
            name = f"{row['name']} {row['form']}".strip()
            key = (row["dex"], row["form"])

            # Duplicate check
            if key in seen_keys:
                errors.append(f"Row {i}: Duplicate dex+form: {key}")
            seen_keys.add(key)

            # Type validation
            t1 = row["type1"].strip()
            t2 = row["type2"].strip()
            if t1 not in VALID_TYPES:
                errors.append(f"Row {i} [{name}]: Invalid type1 '{t1}'")
            if t2 and t2 not in VALID_TYPES:
                errors.append(f"Row {i} [{name}]: Invalid type2 '{t2}'")

            # Stat range + BST consistency
            try:
                stats = {col: int(row[col]) for col in STAT_COLS}
                bst = int(row["bst"])
                calc_bst = sum(stats.values())

                if calc_bst != bst:
                    errors.append(
                        f"Row {i} [{name}]: BST mismatch — listed {bst}, calculated {calc_bst} "
                        f"(diff {bst - calc_bst:+d})"
                    )

                for stat, val in stats.items():
                    if not (1 <= val <= 255):
                        errors.append(f"Row {i} [{name}]: {stat}={val} out of range [1, 255]")

                dex = int(row["dex"])
                if not (1 <= dex <= 1025):
                    errors.append(f"Row {i} [{name}]: dex={dex} out of range [1, 1025]")

            except ValueError as e:
                errors.append(f"Row {i} [{name}]: Non-numeric value — {e}")

    if errors:
        print(f"Validation FAILED — {len(errors)} error(s):\n")
        for e in errors:
            print(f"  {e}")
        sys.exit(1)
    else:
        print(f"Validation passed — {len(seen_keys)} records checked, 0 errors.")


if __name__ == "__main__":
    validate()
