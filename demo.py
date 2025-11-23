from __future__ import annotations

import argparse
import sys
from typing import List

from gikatlas.graph import build_campus_graph
from gikatlas.integration import enrich_route, run_all_algorithms, summarize_algorithms, train_models


def parse_args(argv: List[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="GIKAtlas Intelligent Navigation Demo")
    parser.add_argument("--start", required=True, help="Starting landmark, e.g., 'Main Gate'")
    parser.add_argument("--end", required=True, help="Destination landmark, e.g., 'Library'")
    parser.add_argument(
        "--time-of-day",
        type=int,
        default=1,
        choices=[0, 1, 2],
        help="0=Morning, 1=Daytime, 2=Night",
    )
    return parser.parse_args(argv)


def main(argv: List[str]) -> int:
    args = parse_args(argv)
    graph = build_campus_graph()
    models = train_models()

    path_results = run_all_algorithms(graph, args.start, args.end)
    if not path_results:
        print("No available route between the selected points.")
        return 1

    insights = [enrich_route(graph, result, models, time_of_day=args.time_of_day) for result in path_results]
    insights.sort(key=lambda r: r.distance_m)

    print("\n=== Algorithm Comparison ===")
    print(summarize_algorithms(insights))

    best = insights[0]
    print("\n=== Recommended Route (A* or nearest) ===")
    print(f"Algorithm: {best.algorithm}")
    print(f"Path: {' -> '.join(best.path)}")
    print(f"Total Distance: {best.distance_m:.1f} m")
    print(f"ETA: {best.eta.seconds/60:.2f} minutes")
    print(f"Reliability: {best.reliability.label} ({best.reliability.probability:.0%})")

    print("\nLandmark Instructions:")
    for instruction in best.instructions:
        print(f"{instruction.step}. {instruction.text}")

    print("\n=== Model Diagnostics ===")
    for key, value in models.reliability_metrics.items():
        print(f"{key}: {value:.3f}")
    for key, value in models.eta_metrics.items():
        print(f"{key}: {value:.3f}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
