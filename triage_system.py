"""Hospital triage simulation using a heap-backed priority queue.

This is a programming model of priority handling, not a clinical protocol.
"""

import heapq


class TriageSystem:
    """Select the waiting patient with the highest severity first.

    Severity runs from 1 (minor) to 5 (life-threatening). Patients with the
    same severity are treated in arrival order (first come, first served).

    Heap entries are (-severity, arrival_order, name): the negative severity
    makes the most urgent patient the smallest tuple, and the unique arrival
    number breaks ties so names never decide the order.
    """

    MIN_SEVERITY = 1
    MAX_SEVERITY = 5

    def __init__(self):
        """Create an empty queue with this system's own arrival counter."""
        self._heap = []
        self._arrival_counter = 0
 