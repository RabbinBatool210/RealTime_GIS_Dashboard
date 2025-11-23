"""
Campus graph data for GIKAtlas.

This module exposes the raw node and edge information alongside helpers
to work with the data in a normalized way.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Tuple


@dataclass(frozen=True)
class Node:
    """Simple container representing a campus location."""

    id: int
    name: str
    longitude: float
    latitude: float


@dataclass(frozen=True)
class Edge:
    """Directed edge between two campus nodes."""

    source: str
    target: str
    distance_m: float


NODE_DATA: Dict[int, Tuple[str, float, float]] = {
    0: ("Main Gate", 72.64441162, 34.06817076),
    1: ("Clock Tower", 72.64518665, 34.06853819),
    2: ("Admin", 72.64384096, 34.06822645),
    3: ("AHA Auditorium", 72.64423934, 34.06974959),
    4: ("FCSE/ FEE", 72.64348974, 34.06952355),
    5: ("FCSE/ FEE", 72.64305999, 34.06876414),
    6: ("Tennis Court", 72.64238185, 34.06836558),
    7: ("Sports Ground", 72.64152529, 34.06894772),
    8: ("FES", 72.64206225, 34.06936555),
    9: ("FES", 72.64262561, 34.06970212),
    10: ("Academic Block", 72.6430675, 34.0702205),
    11: ("Academic Block", 72.64316676, 34.07053452),
    12: ("Library", 72.6436385, 34.07111185),
    13: ("FME", 72.64460331, 34.06955101),
    14: ("FMCE", 72.6452253, 34.07014423),
    15: ("Mosque", 72.6414004, 34.0694484),
    16: ("Guest House", 72.645999, 34.06869548),
    17: ("HBL Bank", 72.64629011, 34.06945418),
    18: ("Transport office", 72.6471283, 34.0694546),
    19: ("Tuc area", 72.6471184, 34.0700648),
    20: ("Tuc area", 72.64723833, 34.07076408),
    21: ("Cafe", 72.64372605, 34.06963965),
    22: ("Brabers Building", 72.64495761, 34.07150647),
    23: ("Incubation center", 72.64575473, 34.07166708),
    24: ("Graduate Hostel", 72.64489218, 34.07222031),
    25: ("New GH", 72.64571309, 34.07232143),
    26: ("New GH", 72.64603432, 34.07204423),
    27: ("Old GH", 72.64636269, 34.07176345),
    28: ("Old GH", 72.6468481, 34.07201091),
    29: ("Medical Center", 72.64665298, 34.0713875),
    30: ("Medical Center", 72.64681478, 34.07165876),
    31: ("Helipad", 72.64406114, 34.07268256),
    32: ("Faculty Club", 72.64268343, 34.07262808),
    33: ("C-types Houses", 72.64767139, 34.07262006),
    34: ("Bechelor Hostel", 72.6502388, 34.0740146),
    35: ("D-types Houses", 72.65119049, 34.07375826),
    36: ("Sports Complex", 72.6400504, 34.0681848),
    37: ("BasketBall Court", 72.6408476, 34.068232),
    38: ("Hostel 9", 72.64033551, 34.0687106),
    39: ("Hostel 10", 72.6395146, 34.06868086),
    40: ("Hostel 1", 72.64033551, 34.06907942),
    41: ("Hostel 2", 72.6395265, 34.06897234),
    42: ("Hostel 3", 72.64024033, 34.0698349),
    43: ("Hostel 4", 72.63936588, 34.0698111),
    44: ("Hostel 5", 72.64024033, 34.07010854),
    45: ("Hostel 6", 72.63936588, 34.07009069),
    46: ("Hostel 8", 72.64113625, 34.0702228),
    47: ("Central Mess", 72.64099581, 34.06996577),
}

ROAD_DATA: List[Tuple[str, str, float]] = [
    ('Main Gate', 'Admin', 81.7011),
    ('Admin', 'Main Gate', 81.7011),
    ('Main Gate', 'AHA Auditorium', 147.0),
    ('AHA Auditorium', 'Main Gate', 147.0),
    ('Main Gate', 'Tennis Court', 243.633599),
    ('Tennis Court', 'Main Gate', 243.633599),
    ('Main Gate', 'Sports Ground', 244.0),
    ('Sports Ground', 'Main Gate', 244.0),
    ('Main Gate', 'FME', 200.99),
    ('FME', 'Main Gate', 200.99),
    ('Main Gate', 'FCSE/ FEE', 221.0435),
    ('FCSE/ FEE', 'Main Gate', 221.0435),
    ('Main Gate', 'Clock Tower', 124.465),
    ('Clock Tower', 'Main Gate', 124.465),
    ('Main Gate', 'FMCE', 287.88046),
    ('FMCE', 'Main Gate', 287.88046),
    ('Main Gate', 'Academic Block', 302.8757),
    ('Academic Block', 'Main Gate', 302.8757),
    ('Main Gate', 'FES', 299.0782),
    ('FES', 'Main Gate', 299.0782),
    ('Main Gate', 'HBL Bank', 281.699504),
    ('HBL Bank', 'Main Gate', 281.699504),
    ('Main Gate', 'Guest House', 343.247114),
    ('Guest House', 'Main Gate', 343.247114),
    ('Main Gate', 'New GH', 580.645637),
    ('New GH', 'Main Gate', 580.645637),
    ('Main Gate', 'Tuc area', 411.37),
    ('Tuc area', 'Main Gate', 411.37),
    ('AHA Auditorium', 'FME', 40.76),
    ('FME', 'AHA Auditorium', 40.76),
    ('AHA Auditorium', 'FCSE/ FEE', 43.58),
    ('FCSE/ FEE', 'AHA Auditorium', 43.58),
    ('AHA Auditorium', 'FMCE', 77.88),
    ('FMCE', 'AHA Auditorium', 77.88),
    ('AHA Auditorium', 'FES', 114.59),
    ('FES', 'AHA Auditorium', 114.59),
    ('AHA Auditorium', 'Academic Block', 98.54),
    ('Academic Block', 'AHA Auditorium', 98.54),
    ('Hostel 10', 'Hostel 2', 30.45),
    ('Hostel 2', 'Hostel 10', 30.45),
    ('Hostel 9', 'Hostel 1', 15.91),
    ('Hostel 1', 'Hostel 9', 15.91),
    ('Hostel 3', 'Hostel 5', 25.0),
    ('Hostel 5', 'Hostel 3', 25.0),
    ('Hostel 4', 'Hostel 6', 25.0),
    ('Hostel 6', 'Hostel 4', 25.0),
    ('Hostel 1', 'Hostel 3', 203.64),
    ('Hostel 3', 'Hostel 1', 203.64),
    ('Hostel 5', 'Hostel 8', 84.18),
    ('Hostel 8', 'Hostel 5', 84.18),
    ('Hostel 1', 'Hostel 8', 208.32),
    ('Hostel 8', 'Hostel 1', 208.32),
    ('Hostel 8', 'Central Mess', 7.43),
    ('Central Mess', 'Hostel 8', 7.43),
    ('Central Mess', 'Academic Block', 228.62),
    ('Academic Block', 'Central Mess', 228.62),
    ('Academic Block', 'Library', 146.77),
    ('Library', 'Academic Block', 146.77),
    ('Library', 'Brabers Building', 101.45),
    ('Brabers Building', 'Library', 101.45),
    ('Brabers Building', 'Incubation center', 56.63),
    ('Incubation center', 'Brabers Building', 56.63),
    ('Incubation center', 'Graduate Hostel', 133.0),
    ('Graduate Hostel', 'Incubation center', 133.0),
    ('Graduate Hostel', 'Helipad', 156.97),
    ('Helipad', 'Graduate Hostel', 156.97),
    ('Helipad', 'Faculty Club', 156.97),
    ('Faculty Club', 'Helipad', 156.97),
    ('Faculty Club', 'Sports Complex', 110.0),
    ('Sports Complex', 'Faculty Club', 110.0),
    ('Sports Complex', 'BasketBall Court', 100.0),
    ('BasketBall Court', 'Sports Complex', 100.0),
    ('BasketBall Court', 'Mosque', 140.0),
    ('Mosque', 'BasketBall Court', 140.0),
    ('Mosque', 'Sports Ground', 54.0),
    ('Sports Ground', 'Mosque', 54.0),
    ('Mosque', 'Hostel 4', 160.0),
    ('Hostel 4', 'Mosque', 160.0),
    ('Sports Ground', 'Hostel 10', 89.0),
    ('Hostel 10', 'Sports Ground', 89.0),
    ('Sports Ground', 'Hostel 9', 110.0),
    ('Hostel 9', 'Sports Ground', 110.0),
    ('FCSE/ FEE', 'Cafe', 60.0),
    ('Cafe', 'FCSE/ FEE', 60.0),
    ('Cafe', 'FME', 40.0),
    ('FME', 'Cafe', 40.0),
]


def iter_nodes() -> Iterable[Node]:
    """Yield Node objects for every entry in NODE_DATA."""

    for node_id, (name, lon, lat) in NODE_DATA.items():
        yield Node(id=node_id, name=name, longitude=lon, latitude=lat)


def iter_edges() -> Iterable[Edge]:
    """Yield Edge objects for every entry in ROAD_DATA."""

    for source, target, distance in ROAD_DATA:
        yield Edge(source=source, target=target, distance_m=distance)


def node_lookup() -> Dict[str, Node]:
    """Create a lookup dictionary by node name."""

    return {node.name: node for node in iter_nodes()}


def get_coordinates(name: str) -> Tuple[float, float]:
    """Return longitude/latitude tuple for the given node name."""

    nodes_by_name = node_lookup()
    if name not in nodes_by_name:
        raise KeyError(f"Unknown node: {name}")
    node = nodes_by_name[name]
    return node.longitude, node.latitude
