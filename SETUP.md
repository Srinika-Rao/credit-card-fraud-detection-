# Local Setup Guide

## Requirements

- macOS or Linux
- Python 3.11
- Git
- The public credit-card transaction CSV, downloaded separately

## 1. Create and activate a virtual environment

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

## 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 3. Add the dataset

Place the downloaded `creditcard.csv` file at `data/creditcard.csv`. Do not commit this dataset; it is excluded by `.gitignore`. Required columns are documented in `data/README.md`.

## 4. Train both models

```bash
python train.py
```

Training saves timestamped Random Forest, XGBoost, feature-name, and scaler artifacts in `models/`, plus evaluation reports and plots in `reports/`.

## 5. Start the Streamlit app

```bash
streamlit run app/app.py
```

Open the local URL printed in the terminal, normally `http://localhost:8501`.

## Troubleshooting

- If the app says models or scaler are missing, complete `python train.py` first.
- If imports fail, confirm the `.venv` is active and install dependencies with `python -m pip install -r requirements.txt`.
- If the dataset cannot be found, check the exact path `data/creditcard.csv` and the filename capitalization.
