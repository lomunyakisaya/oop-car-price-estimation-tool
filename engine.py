class VehiclePriceEstimator:
    """Estimate a vehicle's resale value using a simple depreciation model."""

    CONDITION_FACTORS = {
        "excellent": 1.05,
        "good": 1.0,
        "fair": 0.85,
        "poor": 0.70,
    }

    def estimate(self, vehicle, current_year):
        age = max(0, current_year - vehicle["year"])

        age_factor = 1.0
        if age:
            age_factor = max(0.20, 1 - 0.15 - 0.08 * (age - 1))

        expected_mileage = max(age, 1) * 15000
        mileage_ratio = vehicle["mileage"] / expected_mileage
        mileage_factor = 1 - max(0, mileage_ratio - 1) * 0.05
        mileage_factor += max(0, 1 - mileage_ratio) * 0.025
        mileage_factor = min(1.05, max(0.80, mileage_factor))

        condition_factor = self.CONDITION_FACTORS[vehicle["condition"]]
        estimated_price = (
            vehicle["initial_price"]
            * age_factor
            * mileage_factor
            * condition_factor
        )
        return round(estimated_price, 2)