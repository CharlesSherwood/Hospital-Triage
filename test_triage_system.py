import unittest

from triage_system import TriageSystem

SAMPLE_PATIENTS = [
    ("Sofia", 5), ("Bob", 2), ("Charlie", 4), ("Diana", 3),
    ("Eli", 1), ("Tom", 4), ("Alice", 5), ("Rachel", 4),
]


def process_all(triage):
    """Drain the queue and return the names in treatment order."""
    order = []
    while not triage.is_empty():
        order.append(triage.process_next()[0])
    return order


class TestTriageSystem(unittest.TestCase):
    def setUp(self):
        self.triage = TriageSystem()

    def test_higher_severity_processed_first(self):
        self.triage.add_patient("Minor", 1)
        self.triage.add_patient("Serious", 3)
        self.triage.add_patient("Critical", 5)
        self.assertEqual(process_all(self.triage), ["Critical", "Serious", "Minor"])

    def test_equal_severity_is_first_come_first_served(self):
        for name in ["Zed", "Amy", "Mike"]:  # not alphabetical on purpose
            self.triage.add_patient(name, 4)
        self.assertEqual(process_all(self.triage), ["Zed", "Amy", "Mike"])

    def test_full_sample_scenario_order(self):
        for name, severity in SAMPLE_PATIENTS:
            self.triage.add_patient(name, severity)
        self.assertEqual(
            process_all(self.triage),
            ["Sofia", "Alice", "Charlie", "Tom", "Rachel", "Diana", "Bob", "Eli"],
        )
