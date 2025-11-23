"""
Graph abstractions for GIKAtlas.

The module exposes a light-weight Graph class tailored for pathfinding.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from typing import Dict, Iterable, List, Tuple

from .data import campus_graph


@dataclass(frozen=True)
class Neighbor:
    """Descriptor for outgoing connection details."""

    node: str
    distance_m: float


class Graph:
    """Adjacency-list graph optimized for classical search algorithms."""

    def __init__(self) -> None:
        self._edges: Dict[str, List[Neighbor]] = defaultdict(list)
        self._coordinates = campus_graph.node_lookup()

    def add_edge(self, source: str, target: str, distance_m: float) -> None:
        self._edges[source].append(Neighbor(node=target, distance_m=distance_m))

    def neighbors(self, node: str) -> Iterable[Neighbor]:
        return self._edges.get(node, [])

    def nodes(self) -> Iterable[str]:
        return self._edges.keys()

    def distance(self, source: str, target: str) -> float:
        for neighbor in self._edges.get(source, []):
            if neighbor.node == target:
                return neighbor.distance_m
        raise KeyError(f"No edge from {source} to {target}")

    def coordinates(self, node: str) -> Tuple[float, float]:
        if node not in self._coordinates:
            raise KeyError(f"Unknown node: {node}")
        record = self._coordinates[node]
        return record.longitude, record.latitude


def build_campus_graph() -> Graph:
    """Construct a Graph instance with the official campus data."""

    graph = Graph()
    for edge in campus_graph.iter_edges():
        graph.add_edge(edge.source, edge.target, edge.distance_m)
    return graph
