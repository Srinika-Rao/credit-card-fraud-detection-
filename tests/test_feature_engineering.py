import pandas as pd

from src.feature_engineering import FeatureEngineer


def test_zero_amount_is_assigned_to_first_amount_bin():
    frame = pd.DataFrame(
        {
            "Time": [0.0],
            "Amount": [0.0],
            **{f"V{i}": [0.1 * i] for i in range(1, 29)},
        }
    )

    engineered = FeatureEngineer().create_features(frame)

    assert pd.notna(engineered.loc[0, "Amount_bin"])
    assert engineered.loc[0, "Amount_bin"] == 0.0


def test_feature_engineering_produces_expected_model_feature_count():
    frame = pd.DataFrame(
        {
            "Time": [3600.0],
            "Amount": [149.62],
            **{f"V{i}": [0.1 * i] for i in range(1, 29)},
        }
    )

    engineered = FeatureEngineer().create_features(frame)
    model_features = engineered.drop(columns=[])

    # 30 input features (Time, Amount, V1..V28) + 22 engineered columns.
    assert model_features.shape[1] == 52
    assert "Class" not in model_features.columns
