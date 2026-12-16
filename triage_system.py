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

    def add_patient(self, name, severity):
        """Add a waiting patient. O(log n).

        Args:
            name: Non-empty string (surrounding spaces are removed).
            severity: Integer from 1 to 5.

        Raises:
            ValueError: If the name is not a non-empty string or the severity
                is not an integer from 1 to 5. The queue and the arrival
                counter are unchanged when this happens.
        """
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string.")
        # bool is a subclass of int, so reject it explicitly.
        if (
            not isinstance(severity, int)
            or isinstance(severity, bool)
            or not self.MIN_SEVERITY <= severity <= self.MAX_SEVERITY
        ):
            raise ValueError(
                f"Severity must be an integer from {self.MIN_SEVERITY} "
                f"to {self.MAX_SEVERITY}."
            )
        heapq.heappush(self._heap, (-severity, self._arrival_counter, name.strip()))
        self._arrival_counter += 1

    def process_next(self):
        """Remove and return the next patient as (name, severity). O(log n).

        Returns:
            (name, severity), or None if no patients are waiting.
        """
        if not self._heap:
            return None
        negative_severity, _arrival, name = heapq.heappop(self._heap)
        return (name, -negative_severity)

    def peek_next(self):
        """Return the next patient as (name, severity) without removing. O(1).

        Returns:
            (name, severity), or None if no patients are waiting.
        """
        if not self._heap:
            return None
        negative_severity, _arrival, name = self._heap[0]
        return (name, -negative_severity)

    def is_empty(self):
        """Return True if no patients are waiting. O(1)."""
        return not self._heap

    def size(self):
        """Return the number of waiting patients. O(1)."""
        return len(self._heap)

    def clear(self):
        """Remove all waiting patients. The arrival counter is not reset."""
        self._heap.clear()
