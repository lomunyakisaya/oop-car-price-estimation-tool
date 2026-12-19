# Used Vehicle Price Estimator

A small Flask application that estimates a second-hand vehicle's value from its
original price, year, mileage, and condition. It uses a simple depreciation
formula for learning purposes; it is not a live market valuation.

## Requirements

- Python 3.10
- Flask

## Run

Open a terminal in this project folder and run:

```text
python -m pip install -r requirements.txt
python main.py
```
This installs all dependencies required by the project, and runs the project using our main python file.

Open `http://127.0.0.1:8000` in a browser which is our the default port our project listens on. The form accepts make, model, year,
mileage in kilometres, engine capacity in cc, original price, and condition.
Values are checked before the estimate is calculated. Engine capacity and
make/model are recorded for context; the generic formula uses age, mileage,
condition, and original price.

## Estimation formula

- Depreciation is 15% for the first year and a further 8% for each later year,
  with the age factor not falling below 20%.
- Expected mileage is 15,000 km per year. Mileage above or below that baseline
  adjusts the estimate, with the adjustment limited to 20% down or 5% up.
- Condition multipliers are 1.05 (excellent), 1.00 (good), 0.85 (fair), and
  0.70 (poor).
- The final estimate is rounded to two decimal places.

## Files

- `main.py` runs the Flask app and renders the form.
- `engine.py` contains the object-oriented price estimator.
- `validator.py` validates and converts submitted form values.
- `storage.py` saves each estimate in JSON and CSV format beside the source
  files (`estimates.json` and `estimates.csv`).
- `cars.json` contains example vehicle data.

"# oop-car-price-estimation-tool" 
