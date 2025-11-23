"""
Route reliability estimation using classical ML models.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Literal, Tuple

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

ReliabilityClass = Literal["Low", "Medium", "High"]


@dataclass
class ReliabilityModels:
    logistic: LogisticRegression
    forest: RandomForestClassifier
    scaler: StandardScaler
    feature_columns: List[str]


@dataclass
class ReliabilityPrediction:
    label: ReliabilityClass
    probability: float
    logistic_prob: float
    forest_prob: float


def synthesize_reliability_data(num_samples: int = 240) -> pd.DataFrame:
    """Create a reproducible synthetic dataset for demonstration."""

    rng = np.random.default_rng(7)
    distance = rng.normal(loc=220, scale=80, size=num_samples).clip(40, 600)
    turns = rng.integers(1, 12, size=num_samples)
    variance = rng.uniform(5, 80, size=num_samples)
    time_of_day = rng.choice([0, 1, 2], size=num_samples)  # 0=morning,1=day,2=night

    base = 0.4 * (1 - distance / 700) + 0.3 * (1 - variance / 100) + 0.3 * (1 - turns / 12)
    time_penalty = np.where(time_of_day == 2, -0.1, 0.05)
    score = np.clip(base + time_penalty, 0, 1)

    def bucketize(value: float) -> ReliabilityClass:
        if value >= 0.8:
            return "High"
        if value >= 0.5:
            return "Medium"
        return "Low"

    labels = np.array([bucketize(val) for val in score])

    return pd.DataFrame(
        {
            "distance_m": distance,
            "num_turns": turns,
            "path_variance": variance,
            "time_of_day": time_of_day,
            "label": labels,
        }
    )


def train_reliability_models(data: pd.DataFrame) -> Tuple[ReliabilityModels, Dict[str, float]]:
    """Fit logistic regression and random forest classifiers."""

    X = data[["distance_m", "num_turns", "path_variance", "time_of_day"]]
    y = data["label"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    logistic = LogisticRegression(max_iter=200, multi_class="auto")
    logistic.fit(X_train_scaled, y_train)

    forest = RandomForestClassifier(n_estimators=200, random_state=42)
    forest.fit(X_train, y_train)

    metrics = {
        "logistic_accuracy": float(logistic.score(X_test_scaled, y_test)),
        "forest_accuracy": float(forest.score(X_test, y_test)),
    }

    models = ReliabilityModels(
        logistic=logistic,
        forest=forest,
        scaler=scaler,
        feature_columns=list(X.columns),
    )

    return models, metrics


def extract_route_features(distance_m: float, num_turns: int, path_variance: float, time_of_day: int) -> Dict[str, float]:
    return {
        "distance_m": distance_m,
        "num_turns": num_turns,
        "path_variance": path_variance,
        "time_of_day": time_of_day,
    }


def predict_reliability(models: ReliabilityModels, features: Dict[str, float]) -> ReliabilityPrediction:
    vector = pd.DataFrame([features], columns=models.feature_columns)
    scaled = models.scaler.transform(vector)

    logistic_probs = models.logistic.predict_proba(scaled)[0]
    forest_probs = models.forest.predict_proba(vector)[0]

    classes = models.logistic.classes_
    avg_probs = (logistic_probs + forest_probs) / 2
    best_index = int(np.argmax(avg_probs))

    return ReliabilityPrediction(
        label=classes[best_index],
        probability=float(avg_probs[best_index]),
        logistic_prob=float(logistic_probs[best_index]),
        forest_prob=float(forest_probs[best_index]),
    )
