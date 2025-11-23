"""
ETA prediction models for GIKAtlas.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.model_selection import train_test_split


@dataclass
class EtaModels:
    linear: LinearRegression
    forest: RandomForestRegressor
    feature_columns: List[str]


@dataclass
class EtaPrediction:
    seconds: float
    linear_seconds: float
    forest_seconds: float


def synthesize_eta_data(num_samples: int = 240) -> pd.DataFrame:
    rng = np.random.default_rng(21)
    distance = rng.normal(loc=220, scale=90, size=num_samples).clip(40, 700)
    path_complexity = rng.integers(1, 12, size=num_samples)
    congestion_factor = rng.uniform(0.8, 1.4, size=num_samples)

    base_speed_mps = 1.4  # ~5 km/h walking
    raw_time = distance / (base_speed_mps * congestion_factor)
    penalty = path_complexity * rng.uniform(1.5, 3.5, size=num_samples)
    total_time = raw_time + penalty

    return pd.DataFrame(
        {
            "distance_m": distance,
            "path_complexity": path_complexity,
            "congestion_factor": congestion_factor,
            "actual_seconds": total_time,
        }
    )


def train_eta_models(data: pd.DataFrame) -> Tuple[EtaModels, Dict[str, float]]:
    X = data[["distance_m", "path_complexity", "congestion_factor"]]
    y = data["actual_seconds"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

    linear = LinearRegression()
    linear.fit(X_train, y_train)

    forest = RandomForestRegressor(n_estimators=300, random_state=42)
    forest.fit(X_train, y_train)

    linear_pred = linear.predict(X_test)
    forest_pred = forest.predict(X_test)
    def rmse(y_true, y_hat):
        return float(mean_squared_error(y_true, y_hat) ** 0.5)

    metrics = {
        "linear_rmse": rmse(y_test, linear_pred),
        "linear_mae": float(mean_absolute_error(y_test, linear_pred)),
        "forest_rmse": rmse(y_test, forest_pred),
        "forest_mae": float(mean_absolute_error(y_test, forest_pred)),
    }

    models = EtaModels(
        linear=linear,
        forest=forest,
        feature_columns=list(X.columns),
    )

    return models, metrics


def extract_eta_features(distance_m: float, path_complexity: int, congestion_factor: float) -> Dict[str, float]:
    return {
        "distance_m": distance_m,
        "path_complexity": path_complexity,
        "congestion_factor": congestion_factor,
    }


def predict_eta(models: EtaModels, features: Dict[str, float]) -> EtaPrediction:
    vector = pd.DataFrame([features], columns=models.feature_columns)
    linear_seconds = float(models.linear.predict(vector)[0])
    forest_seconds = float(models.forest.predict(vector)[0])
    avg_seconds = (linear_seconds + forest_seconds) / 2
    return EtaPrediction(seconds=avg_seconds, linear_seconds=linear_seconds, forest_seconds=forest_seconds)
