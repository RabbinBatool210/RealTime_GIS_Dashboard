"""
Pathfinding algorithms powering GIKAtlas route planning.
"""

from __future__ import annotations

import heapq
from collections import deque
from dataclasses import dataclass
from typing import Callable, Deque, Dict, Iterable, List, Optional, Set, Tuple

from .graph import Graph


CostFn = Callable[[str, str, float], float]
HeuristicFn = Callable[[str, str], float]


@dataclass
class PathResult:
    algorithm: str
    path: List[str]
    cost: float
    explored: int


def straight_line_heuristic(graph: Graph) -> HeuristicFn:
    """Return a heuristic function using Euclidean distance on coordinates."""

    def _heuristic(node: str, goal: str) -> float:
        lon1, lat1 = graph.coordinates(node)
        lon2, lat2 = graph.coordinates(goal)
        return ((lon1 - lon2) ** 2 + (lat1 - lat2) ** 2) ** 0.5

    return _heuristic


def _default_cost(_: str, __: str, weight: float) -> float:
    return weight


def _reconstruct_path(came_from: Dict[str, Optional[str]], current: str) -> List[str]:
    path = [current]
    while came_from[current] is not None:
        current = came_from[current]
        path.append(current)
    path.reverse()
    return path


def dijkstra(graph: Graph, start: str, goal: str, cost_fn: CostFn | None = None) -> PathResult:
    cost_fn = cost_fn or _default_cost
    queue: List[Tuple[float, str]] = [(0.0, start)]
    distances: Dict[str, float] = {start: 0.0}
    came_from: Dict[str, Optional[str]] = {start: None}
    explored = 0

    while queue:
        current_cost, current = heapq.heappop(queue)
        explored += 1

        if current == goal:
            return PathResult("dijkstra", _reconstruct_path(came_from, goal), current_cost, explored)

        for neighbor in graph.neighbors(current):
            edge_cost = cost_fn(current, neighbor.node, neighbor.distance_m)
            new_cost = current_cost + edge_cost
            if new_cost < distances.get(neighbor.node, float("inf")):
                distances[neighbor.node] = new_cost
                came_from[neighbor.node] = current
                heapq.heappush(queue, (new_cost, neighbor.node))

    raise ValueError(f"No route from {start} to {goal}")


def a_star(
    graph: Graph,
    start: str,
    goal: str,
    heuristic: HeuristicFn | None = None,
    cost_fn: CostFn | None = None,
) -> PathResult:
    heuristic = heuristic or straight_line_heuristic(graph)
    cost_fn = cost_fn or _default_cost

    open_set: List[Tuple[float, str]] = [(0.0, start)]
    came_from: Dict[str, Optional[str]] = {start: None}
    g_score: Dict[str, float] = {start: 0.0}
    explored = 0

    while open_set:
        current_f, current = heapq.heappop(open_set)
        explored += 1

        if current == goal:
            return PathResult("a_star", _reconstruct_path(came_from, goal), g_score[current], explored)

        for neighbor in graph.neighbors(current):
            tentative_g = g_score[current] + cost_fn(current, neighbor.node, neighbor.distance_m)
            if tentative_g < g_score.get(neighbor.node, float("inf")):
                came_from[neighbor.node] = current
                g_score[neighbor.node] = tentative_g
                f_score = tentative_g + heuristic(neighbor.node, goal)
                heapq.heappush(open_set, (f_score, neighbor.node))

    raise ValueError(f"No route from {start} to {goal}")


def greedy_best_first(graph: Graph, start: str, goal: str, heuristic: HeuristicFn | None = None) -> PathResult:
    heuristic = heuristic or straight_line_heuristic(graph)
    open_set: List[Tuple[float, str]] = [(heuristic(start, goal), start)]
    came_from: Dict[str, Optional[str]] = {start: None}
    explored = 0

    while open_set:
        _, current = heapq.heappop(open_set)
        explored += 1

        if current == goal:
            path = _reconstruct_path(came_from, goal)
            cost = sum(graph.distance(path[i], path[i + 1]) for i in range(len(path) - 1))
            return PathResult("greedy_best_first", path, cost, explored)

        for neighbor in graph.neighbors(current):
            if neighbor.node in came_from:
                continue
            came_from[neighbor.node] = current
            heapq.heappush(open_set, (heuristic(neighbor.node, goal), neighbor.node))

    raise ValueError(f"No route from {start} to {goal}")


def breadth_first_search(graph: Graph, start: str, goal: str) -> PathResult:
    queue: Deque[str] = deque([start])
    came_from: Dict[str, Optional[str]] = {start: None}
    explored = 0

    while queue:
        current = queue.popleft()
        explored += 1

        if current == goal:
            path = _reconstruct_path(came_from, goal)
            cost = sum(graph.distance(path[i], path[i + 1]) for i in range(len(path) - 1))
            return PathResult("bfs", path, cost, explored)

        for neighbor in graph.neighbors(current):
            if neighbor.node not in came_from:
                came_from[neighbor.node] = current
                queue.append(neighbor.node)

    raise ValueError(f"No route from {start} to {goal}")


def depth_first_search(graph: Graph, start: str, goal: str) -> PathResult:
    stack: List[str] = [start]
    came_from: Dict[str, Optional[str]] = {start: None}
    explored = 0

    while stack:
        current = stack.pop()
        explored += 1

        if current == goal:
            path = _reconstruct_path(came_from, goal)
            cost = sum(graph.distance(path[i], path[i + 1]) for i in range(len(path) - 1))
            return PathResult("dfs", path, cost, explored)

        for neighbor in graph.neighbors(current):
            if neighbor.node not in came_from:
                came_from[neighbor.node] = current
                stack.append(neighbor.node)

    raise ValueError(f"No route from {start} to {goal}")
