from datetime import date


class InputValidationError(ValueError):
    pass


def validate_vehicle(form):
    make = form.get("make", "").strip()
    model = form.get("model", "").strip()
    condition = form.get("condition", "").strip().lower()

    if not make or len(make) > 50:
        raise InputValidationError("The field make is required and must be 50 characters or fewer.")
    if not model or len(model) > 50:
        raise InputValidationError("The field model is required and must be 50 characters or fewer.")

    numeric_fields = {
        "year": ("Year", 1950, date.today().year + 1),
        "mileage": ("Mileage (km)", 0, 2_000_000),
        "engine_capacity": ("Engine capacity (cc)", 50, 10_000),
        "initial_price": ("Original price", 1, 100_000_000),
    }
    values = {}
    for field, (label, minimum, maximum) in numeric_fields.items():
        raw_value = form.get(field, "").strip()
        try:
            value = int(raw_value)
        except (TypeError, ValueError):
            raise InputValidationError(f"{label} must be a whole number.") from None
        if not minimum <= value <= maximum:
            raise InputValidationError(
                f"{label} must be between {minimum:,} and {maximum:,}."
            )
        values[field] = value

    valid_conditions = {"excellent", "good", "fair", "poor"}
    if condition not in valid_conditions:
        raise InputValidationError("Condition can only be: Excellent, Good, Fair, or Poor. Please use our default choises.")

    return {
        "make": make,
        "model": model,
        "condition": condition,
        **values,
    }
