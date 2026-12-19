import csv
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import main
import storage
from engine import VehiclePriceEstimator
from storage import save_estimate
from validator import InputValidationError, validate_vehicle


class VehicleEstimatorTests(unittest.TestCase):
    def setUp(self):
        self.vehicle = {
            "make": "Toyota",
            "model": "Corolla",
            "year": 2025,
            "mileage": 15000,
            "engine_capacity": 1600,
            "initial_price": 10000,
            "condition": "good",
        }

    def test_estimate_applies_age_and_condition(self):
        estimator = VehiclePriceEstimator()
        self.assertEqual(estimator.estimate(self.vehicle, 2026), 8500)

        poor_condition = {**self.vehicle, "condition": "poor"}
        self.assertLess(estimator.estimate(poor_condition, 2026), 8500)

    def test_estimate_reduces_value_for_high_mileage(self):
        estimator = VehiclePriceEstimator()
        high_mileage = {**self.vehicle, "mileage": 30000}
        self.assertLess(estimator.estimate(high_mileage, 2026), 8500)

    def test_validator_rejects_non_numeric_values(self):
        invalid_form = {**self.vehicle, "year": "twenty"}
        with self.assertRaises(InputValidationError):
            validate_vehicle(invalid_form)

    def test_storage_writes_json_and_csv(self):
        record = {
            "created_at": "2026-01-01T00:00:00+00:00",
            **self.vehicle,
            "estimated_price": 8500,
        }
        with TemporaryDirectory() as temp_dir:
            json_path = Path(temp_dir) / "estimates.json"
            csv_path = Path(temp_dir) / "estimates.csv"
            with patch.object(storage, "JSON_HISTORY", json_path), patch.object(
                storage, "CSV_HISTORY", csv_path
            ):
                save_estimate(record)

            self.assertEqual(json.loads(json_path.read_text(encoding="utf-8")), [record])
            with csv_path.open(encoding="utf-8", newline="") as file:
                rows = list(csv.DictReader(file))
            self.assertEqual(rows[0]["estimated_price"], "8500")

    def test_flask_form_shows_estimate(self):
        with patch.object(main, "save_estimate"):
            with main.app.test_client() as client:
                response = client.post("/", data=self.vehicle)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Estimated value: 8,500.00", response.data)


if __name__ == "__main__":
    unittest.main()