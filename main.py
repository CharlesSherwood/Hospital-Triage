"""Demonstration of the TriageSystem priority queue."""

from triage_system import TriageSystem

SAMPLE_PATIENTS = [
    ("Sofia", 5), ("Bob", 2), ("Charlie", 4), ("Diana", 3),
    ("Eli", 1), ("Tom", 4), ("Alice", 5), ("Rachel", 4),
]


def main():
    triage = TriageSystem()

    print("----- Adding patients (arrival order) -----")
    for name, severity in SAMPLE_PATIENTS:
        triage.add_patient(name, severity)
        print(f"Arrived: {name} (severity {severity})")

    print("\n----- Peek at the next patient -----")
    size_before = triage.size()
    print(f"Next patient: {triage.peek_next()}")
    print(f"Size before peek: {size_before}, after peek: {triage.size()}")

    print("\n----- Treating patients in priority order -----")
    while not triage.is_empty():
        name, severity = triage.process_next()
        print(f"Treating: {name} (severity {severity})")

    print("\n----- Empty queue -----")
    print(f"process_next() -> {triage.process_next()}")
    print(f"peek_next()    -> {triage.peek_next()}")

    print("\n----- Invalid input -----")
    for name, severity in [("Zoe", 9), ("", 3), ("Max", "high"), ("Ann", 2.5)]:
        try:
            triage.add_patient(name, severity)
        except ValueError as error:
            print(f"add_patient({name!r}, {severity!r}) -> ERROR: {error}")
    print(f"Patients waiting after invalid attempts: {triage.size()}")


if __name__ == "__main__":
    main()
