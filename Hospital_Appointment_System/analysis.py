
import csv
import os
from collections import Counter

FILE_NAME = "appointments.csv"


def analyze_appointments():
    if not os.path.exists(FILE_NAME):
        print("Appointments file not found.")
        return

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        appointments = list(reader)

    if not appointments:
        print("No appointments available for analysis.")
        return

    total = len(appointments)

    statuses = Counter(
        (row.get("Status") or "Unknown").strip().title()
        for row in appointments
    )

    doctors = Counter(
        (row.get("Doctor Name") or "Unknown").strip()
        for row in appointments
    )

    print("\n===== APPOINTMENT ANALYSIS =====")
    print("Total Appointments:", total)

    print("\nStatus-wise Appointments:")
    for status, count in statuses.items():
        print(status + ":", count)

    print("\nDoctor-wise Appointments:")
    for doctor, count in doctors.items():
        print(doctor + ":", count)

    print("\n===== ANALYSIS COMPLETE =====")


if __name__ == "__main__":
    analyze_appointments()
7