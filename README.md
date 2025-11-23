# GIKAtlas – Intelligent Campus Navigation for GIKI

GIKAtlas is an AI-assisted navigation toolkit that combines classical search algorithms, landmark-aware guidance, and predictive analytics to deliver human-friendly routing experiences on the Ghulam Ishaq Khan Institute (GIKI) campus.

## Features

- **Graph + Routing Engine**: Dijkstra, A\*, Greedy Best-First, BFS, and DFS over curated GIKI topology.
- **Landmark Directions**: Scores important points of interest and transforms paths into natural instructions.
- **Reliability Insights**: Logistic Regression and Random Forest classifiers estimate how dependable a route is right now.
- **ETA Prediction**: Linear and Random Forest regressors provide expected arrival times based on historical/synthetic data.
- **Integrated Demo CLI**: Query the system for a start/destination pair and inspect algorithms, instructions, and predictions.

## Project Layout

```
gikatlas/
  data/               # Campus nodes + road network
  graph.py            # Graph abstraction
  pathfinding.py      # Search algorithms
  landmarks.py        # Landmark scoring + instruction generation
  reliability.py      # ML pipeline for reliability scores
  eta.py              # ML pipeline for ETA prediction
  integration.py      # High-level orchestration helpers
demo.py               # CLI entry point
pyproject.toml        # Dependencies
```

## Getting Started

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
python demo.py --start "Main Gate" --end "Library"
```

The demo script will:

1. Build the campus graph.
2. Run each pathfinding algorithm between the selected locations.
3. Produce landmark-based turn-by-turn instructions for the default (A\*) route.
4. Report ETA and reliability predictions with confidence labels.

## Evaluation Metrics

- **Routing**: Total distance, explored nodes, comparison of A\* vs Dijkstra runtime.
- **Reliability**: Accuracy/precision/recall on the synthetic dataset split.
- **ETA**: RMSE/MAE on held-out synthetic data.

## Extending the Platform

- Replace synthetic ML datasets with real telemetry.
- Hook into a web map or mobile app for visualization.
- Add dynamic environmental signals (weather, construction) to heuristics.

## License

This repository is provided as-is for prototyping and internal evaluation.
