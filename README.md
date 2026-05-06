# DemandIQ

**Author:** Shrushti Kurve
**Project:** Demand forecasting and inventory decision app

DemandIQ is a small Streamlit app for turning recent sales into a demand forecast and a simple inventory decision. It is built to feel like a lightweight business tool: quick to open, easy to use, and focused on the numbers that matter.

## What it does

- Takes the last three sales values plus day and month input.
- Predicts the next demand value using the saved model in `models/forecast.pkl`.
- Shows a short inventory suggestion so the result is easier to act on.

## Run it locally

Install the dependencies first:

```bash
pip install -r requirements.txt
```

Start the app:

```bash
streamlit run ui.py
```

## Project layout

- `ui.py` - Streamlit interface
- `src/predict.py` - model loading and prediction logic
- `models/forecast.pkl` - trained model used by the app
- `data/train.csv` - training data used during development
- `notebook/Demand Forecasting.ipynb` - notebook for experimentation

## Notes

- The app expects `models/forecast.pkl` to be present.
- If you change the model, keep the input fields in `ui.py` and `src/predict.py` aligned.

## Built for

People who want a simple demand view without digging through dashboards or spreadsheets.

## Created by

Shrushti Kurve
