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

    def test_process_next_returns_name_and_positive_severity(self):
        self.triage.add_patient("Sofia", 5)
        self.assertEqual(self.triage.process_next(), ("Sofia", 5))

    def test_peek_returns_next_without_changing_size(self):
        self.triage.add_patient("Bob", 2)
        self.triage.add_patient("Sofia", 5)
        self.assertEqual(self.triage.peek_next(), ("Sofia", 5))
        self.assertEqual(self.triage.peek_next(), ("Sofia", 5))
        self.assertEqual(self.triage.size(), 2)

    def test_empty_queue_returns_none(self):
        self.assertIsNone(self.triage.process_next())
        self.assertIsNone(self.triage.peek_next())

    def test_invalid_severity_raises_and_queue_unchanged(self):
        self.triage.add_patient("Bob", 2)
        for bad in (0, 6, -1, 2.5, "3", None, True):
            with self.subTest(severity=bad):
                with self.assertRaises(ValueError):
                    self.triage.add_patient("Eve", bad)
        self.assertEqual(self.triage.size(), 1)
        self.assertEqual(self.triage.peek_next(), ("Bob", 2))

    def test_invalid_name_raises_and_queue_unchanged(self):
        for bad in ("", "   ", None, 42):
            with self.subTest(name=bad):
                with self.assertRaises(ValueError):
                    self.triage.add_patient(bad, 3)
        self.assertTrue(self.triage.is_empty())

    def test_failed_add_does_not_advance_arrival_counter(self):
        self.triage.add_patient("First", 3)
        with self.assertRaises(ValueError):
            self.triage.add_patient("Bad", 99)
        self.triage.add_patient("Second", 3)
        self.assertEqual(self.triage._arrival_counter, 2)
        self.assertEqual(process_all(self.triage), ["First", "Second"])

    def test_size_is_empty_and_clear(self):
        self.assertTrue(self.triage.is_empty())
        self.assertEqual(self.triage.size(), 0)
        self.triage.add_patient("A", 1)
        self.triage.add_patient("B", 2)
        self.assertFalse(self.triage.is_empty())
        self.assertEqual(self.triage.size(), 2)
        self.triage.process_next()
        self.assertEqual(self.triage.size(), 1)
        self.triage.clear()
        self.assertTrue(self.triage.is_empty())
        self.assertEqual(self.triage.size(), 0)

    def test_queue_usable_after_clear(self):
        self.triage.add_patient("Old", 5)
        self.triage.clear()
        self.triage.add_patient("New", 1)
        self.assertEqual(self.triage.process_next(), ("New", 1))

    def test_interleaved_arrivals_and_processing(self):
        self.triage.add_patient("Bob", 2)
        self.triage.add_patient("Charlie", 4)
        self.assertEqual(self.triage.process_next(), ("Charlie", 4))
        self.triage.add_patient("Sofia", 5)
        self.triage.add_patient("Tom", 4)
        self.assertEqual(self.triage.process_next(), ("Sofia", 5))
        self.assertEqual(self.triage.process_next(), ("Tom", 4))
        self.assertEqual(self.triage.process_next(), ("Bob", 2))
        self.assertIsNone(self.triage.process_next())

    def test_separate_systems_have_independent_queues_and_counters(self):
        other = TriageSystem()
        self.triage.add_patient("A", 3)
        self.assertTrue(other.is_empty())
        other.add_patient("B", 3)
        self.assertEqual(other._arrival_counter, 1)


if __name__ == "__main__":
    unittest.main()
