import csv
import json
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
JSON_HISTORY = PROJECT_DIR / "recents/estimates.json"
CSV_HISTORY = PROJECT_DIR / "recents/estimates.csv"
CSV_FIELDS = [
    "created_at",
    "make",
    "model",
    "year",
    "mileage",
    "engine_capacity",
    "initial_price",
    "condition",
    "estimated_price",
]


class StorageError(Exception):
    pass

def save_estimate(record):
    try:
        if JSON_HISTORY.exists():
            with JSON_HISTORY.open("r", encoding="utf-8") as file:
                history = json.load(file)
            if not isinstance(history, list):
                raise StorageError("estimates.json must contain a JSON list.")
        else:
            history = []

        history.append(record)
        with JSON_HISTORY.open("w", encoding="utf-8") as file:
            json.dump(history, file, indent=2)

        needs_header = not CSV_HISTORY.exists() or CSV_HISTORY.stat().st_size == 0
        with CSV_HISTORY.open("a", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=CSV_FIELDS)
            if needs_header:
                writer.writeheader()
            writer.writerow({field: record[field] for field in CSV_FIELDS})
    except StorageError:
        raise
    except (OSError, json.JSONDecodeError, KeyError) as exc:
        raise StorageError(f"Unable to write estimate history: {exc}") from exc
