from datetime import date, datetime, timezone

from flask import Flask, render_template, request

from engine import VehiclePriceEstimator
from storage import StorageError, save_estimate
from validator import InputValidationError, validate_vehicle

app = Flask(__name__)
estimator = VehiclePriceEstimator()
@app.route("/", methods=["GET", "POST"])
def home():
    form = request.form if request.method == "POST" else {}
    error = None
    result = None
    vehicle = {}
    if request.method == "POST":
        try:
            vehicle = validate_vehicle(request.form)
            result = estimator.estimate(vehicle, date.today().year)
            record = {
                **vehicle,
                "estimated_price": result,
                "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            }
            save_estimate(record)
        except InputValidationError as exc:
            error = str(exc)
        except StorageError as exc:
            error = f"Estimate calculated, but has never been saved: {exc}"

    return render_template("estimator.html", form=form, error=error, result=result, vehicle=vehicle)
if __name__ == "__main__":
    app.run(debug=False, port=8000)
