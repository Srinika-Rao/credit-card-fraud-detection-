# Dataset

This project expects the public Credit Card Fraud Detection dataset (`creditcard.csv`) in this directory. The dataset is not included in this repository because it is a large third-party dataset.

1. Obtain the dataset from the original Kaggle Credit Card Fraud Detection dataset page.
2. Place the file at `data/creditcard.csv`.
3. Run `python train.py`.

The CSV must contain `Time`, `Amount`, `V1` through `V28`, and `Class` columns. `Class` is the target (1 = fraud, 0 = legitimate).
