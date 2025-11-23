"""
High-level orchestration utilities for GIKAtlas.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple

from tabulate import tabulate

from .graph import build_campus_graph, Graph
from .landmarks import Instruction, generate_instructions
from .pathfinding import (
    PathResult,
    a_star,
    breadth_first_search,
    depth_first_search,
    dijkstra,
    greedy_best_first,
)
from .reliability import (
    ReliabilityModels,
    ReliabilityPrediction,
    extract_route_features,
    predict_reliability,
    synthesize_reliability_data,
    train_reliability_models,
)
from .eta import EtaModels, EtaPrediction, extract_eta_features, predict_eta, synthesize_eta_data, train_eta_models


@dataclass
class ModelBundle:
    reliability: ReliabilityModels
    eta: EtaModels
    reliability_metrics: Dict[str, float]
    eta_metrics: Dict[str, float]


@dataclass
class RouteInsight:
    algorithm: str
    path: List[str]
    distance_m: float
    explored_nodes: int
    instructions: List[Instruction]
    reliability: ReliabilityPrediction
    eta: EtaPrediction


def train_models() -> ModelBundle:
    """Train ML models using synthetic placeholders."""

    reliability_data = synthesize_reliability_data()
    reliability_models, reliability_metrics = train_reliability_models(reliability_data)

    eta_data = synthesize_eta_data()
    eta_models, eta_metrics = train_eta_models(eta_data)

    return ModelBundle(
        reliability=reliability_models,
        eta=eta_models,
        reliability_metrics=reliability_metrics,
        eta_metrics=eta_metrics,
    )


def _route_stats(graph: Graph, path: List[str]) -> Tuple[float, int, float]:
    distance = sum(graph.distance(path[i], path[i + 1]) for i in range(len(path) - 1))
    turns = max(len(path) - 2, 0)
    weights = [graph.distance(path[i], path[i + 1]) for i in range(len(path) - 1)]
    variance = float((sum((w - (distance / len(weights))) ** 2 for w in weights) / len(weights))) if weights else 0.0
    return distance, turns, variance


def _congestion_factor(turns: int) -> float:
    return 1.0 + min(turns, 10) * 0.03


def enrich_route(graph: Graph, path_result: PathResult, models: ModelBundle, time_of_day: int = 1) -> RouteInsight:
    distance, turns, variance = _route_stats(graph, path_result.path)
    reliability_features = extract_route_features(distance, turns, variance, time_of_day)
    reliability_pred = predict_reliability(models.reliability, reliability_features)

    eta_features = extract_eta_features(distance, turns, _congestion_factor(turns))
    eta_pred = predict_eta(models.eta, eta_features)

    instructions = generate_instructions(graph, path_result.path)

    return RouteInsight(
        algorithm=path_result.algorithm,
        path=path_result.path,
        distance_m=distance,
        explored_nodes=path_result.explored,
        instructions=instructions,
        reliability=reliability_pred,
        eta=eta_pred,
    )


def run_all_algorithms(graph: Graph, start: str, goal: str) -> List[PathResult]:
    algorithms = [
        dijkstra,
        a_star,
        greedy_best_first,
        breadth_first_search,
        depth_first_search,
    ]
    results: List[PathResult] = []
    for algo in algorithms:
        try:
            results.append(algo(graph, start, goal))
        except ValueError:
            continue
    return results


def summarize_algorithms(route_insights: List[RouteInsight]) -> str:
    table = [
        [
            insight.algorithm,
            f"{insight.distance_m:.1f} m",
            insight.explored_nodes,
            f"{insight.eta.seconds/60:.2f} min",
            f"{insight.reliability.label} ({insight.reliability.probability:.0%})",
        ]
        for insight in route_insights
    ]
    headers = ["Algorithm", "Distance", "Explored Nodes", "ETA", "Reliability"]
    return tabulate(table, headers=headers, tablefmt="github")
