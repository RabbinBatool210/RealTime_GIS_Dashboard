"""
Landmark reasoning and natural-language direction generation.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Sequence

from .graph import Graph

# Manually curated landmark importance
HIGH_VALUE_LANDMARKS = {
    "Main Gate",
    "Clock Tower",
    "Central Mess",
    "Library",
    "AHA Auditorium",
    "Academic Block",
    "Cafe",
    "Mosque",
}


@dataclass
class Landmark:
    name: str
    score: float


@dataclass
class Instruction:
    step: int
    text: str


def score_landmarks(graph: Graph) -> Dict[str, Landmark]:
    """Score nodes using degree, centrality proxy, and manual boosts."""

    scores: Dict[str, float] = {}

    # Precompute node degrees
    degrees = {node: len(list(graph.neighbors(node))) for node in graph.nodes()}
    max_degree = max(degrees.values(), default=1)

    for node in graph.nodes():
        degree_component = degrees[node] / max_degree
        manual_boost = 0.5 if node in HIGH_VALUE_LANDMARKS else 0.0
        scores[node] = round(0.5 * degree_component + manual_boost, 3)

    return {node: Landmark(name=node, score=score) for node, score in scores.items()}


def _select_landmarks(path: Sequence[str], scores: Dict[str, Landmark]) -> List[str]:
    """Pick notable landmarks along a path."""

    threshold = 0.4
    selected: List[str] = []
    for node in path:
        landmark = scores.get(node)
        if not landmark:
            continue
        if landmark.score >= threshold or node in HIGH_VALUE_LANDMARKS:
            selected.append(node)
    if path[-1] not in selected:
        selected.append(path[-1])
    return selected


def generate_instructions(graph: Graph, path: Sequence[str]) -> List[Instruction]:
    """Translate a path into human-friendly instructions."""

    if len(path) < 2:
        return [Instruction(step=1, text="You are already at the destination.")]

    scores = score_landmarks(graph)
    selected = _select_landmarks(path, scores)
    instructions: List[Instruction] = []
    step = 1

    for i in range(len(selected) - 1):
        current = selected[i]
        nxt = selected[i + 1]
        segment = _extract_segment(path, current, nxt)
        if not segment:
            continue
        verb = "Head" if i == 0 else "Continue"
        instructions.append(
            Instruction(
                step=step,
                text=f"{verb} from {current} towards {segment[-1]} and look for {nxt} as your next landmark.",
            )
        )
        step += 1

    instructions.append(Instruction(step=step, text=f"Arrive at {path[-1]}."))
    return instructions


def _extract_segment(path: Sequence[str], start: str, end: str) -> List[str]:
    collect = False
    segment: List[str] = []
    for node in path:
        if node == start:
            collect = True
        if collect:
            segment.append(node)
        if node == end and collect:
            break
    return segment
