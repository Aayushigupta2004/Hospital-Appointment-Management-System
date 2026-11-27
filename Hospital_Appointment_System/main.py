
import csv
import os
from datetime import datetime

FILE_NAME = "appointments.csv"

FIELDS = [
    "Appointment ID",
    "Patient Name",
    "Doctor Name",
    "Date",
    "Time",
    "Status"
]


# Create CSV file if it does not exist
def setup_file():
    if not os.path.exists(FILE_NAME) or os.path.getsize(FILE_NAME) == 0:
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


# Read all appointments
def load_appointments():
    setup_file()

    with open(FILE_NAME, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames or not set(FIELDS).issubset(reader.fieldnames):
            print("Error: CSV headings are incorrect.")
            print("Please check appointments.csv.")
            return None

        return list(reader)


# Save all appointments
def save_appointments(appointments):
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(appointments)


# Display one appointment
def show_appointment(appointment):
    print("-" * 35)
    for field in FIELDS:
        print(f"{field}: {appointment[field]}")


# Add appointment
def add_appointment():
    print("\n--- Add Appointment ---")

    appointments = load_appointments()
    if appointments is None:
        return

    appointment_id = input("Enter Appointment ID: ").strip()

    if not appointment_id:
        print("Appointment ID cannot be empty.")
        return

    if any(a["Appointment ID"] == appointment_id for a in appointments):
        print("This Appointment ID already exists!")
        return

    patient = input("Enter Patient Name: ").strip()
    doctor = input("Enter Doctor Name: ").strip()
    date = input("Enter Date (YYYY-MM-DD): ").strip()
    time = input("Enter Time (HH:MM, 24-hour format): ").strip()

    if not all([patient, doctor, date, time]):
        print("All fields are required!")
        return

    try:
        datetime.strptime(date, "%Y-%m-%d")
        datetime.strptime(time, "%H:%M")
    except ValueError:
        print("Invalid date or time format!")
        print("Example date: 2026-12-01")
        print("Example time: 10:30")
        return

    # Prevent double-booking the same doctor at the same date and time
    for a in appointments:
        if (
            a["Doctor Name"].casefold() == doctor.casefold()
            and a["Date"] == date
            and a["Time"] == time
            and a["Status"] == "Booked"
        ):
            print("This doctor already has a booked appointment at that time!")
            return

    appointment = {
        "Appointment ID": appointment_id,
        "Patient Name": patient,
        "Doctor Name": doctor,
        "Date": date,
        "Time": time,
        "Status": "Booked"
    }

    appointments.append(appointment)
    save_appointments(appointments)
    print("Appointment added successfully!")


# View all appointments
def view_appointments():
    print("\n--- All Appointments ---")

    appointments = load_appointments()
    if appointments is None:
        return

    if not appointments:
        print("No appointments found.")
        return

    for appointment in appointments:
        show_appointment(appointment)

    print("-" * 35)
    print("Total records:", len(appointments))


# Search appointment by ID
def search_appointment():
    print("\n--- Search Appointment ---")

    appointments = load_appointments()
    if appointments is None:
        return

    appointment_id = input("Enter Appointment ID: ").strip()

    for appointment in appointments:
        if appointment["Appointment ID"] == appointment_id:
            show_appointment(appointment)
            return

    print("Appointment not found!")


# Update appointment
def update_appointment():
    print("\n--- Update Appointment ---")

    appointments = load_appointments()
    if appointments is None:
        return

    appointment_id = input("Enter Appointment ID to update: ").strip()

    for appointment in appointments:
        if appointment["Appointment ID"] == appointment_id:
            show_appointment(appointment)

            print("\nPress Enter to keep the existing value.")

            patient = input("New Patient Name: ").strip()
            doctor = input("New Doctor Name: ").strip()
            date = input("New Date (YYYY-MM-DD): ").strip()
            time = input("New Time (HH:MM): ").strip()

            if patient:
                appointment["Patient Name"] = patient
            if doctor:
                appointment["Doctor Name"] = doctor

            new_date = date if date else appointment["Date"]
            new_time = time if time else appointment["Time"]

            try:
                datetime.strptime(new_date, "%Y-%m-%d")
                datetime.strptime(new_time, "%H:%M")
            except ValueError:
                print("Invalid date or time. Update cancelled.")
                return

            new_doctor = doctor if doctor else appointment["Doctor Name"]

            for other in appointments:
                if other["Appointment ID"] == appointment_id:
                    continue

                if (
                    other["Doctor Name"].casefold() == new_doctor.casefold()
                    and other["Date"] == new_date
                    and other["Time"] == new_time
                    and other["Status"] == "Booked"
                ):
                    print("Doctor is already booked at that time.")
                    return

            appointment["Doctor Name"] = new_doctor
            appointment["Date"] = new_date
            appointment["Time"] = new_time

            save_appointments(appointments)
            print("Appointment updated successfully!")
            return

    print("Appointment ID not found!")


# Delete appointment permanently
def delete_appointment():
    print("\n--- Delete Appointment ---")

    appointments = load_appointments()
    if appointments is None:
        return

    appointment_id = input("Enter Appointment ID to delete: ").strip()

    for appointment in appointments:
        if appointment["Appointment ID"] == appointment_id:
            show_appointment(appointment)

            confirm = input(
                "Permanently delete this record? (yes/no): "
            ).strip().lower()

            if confirm == "yes":
                appointments.remove(appointment)
                save_appointments(appointments)
                print("Appointment deleted successfully!")
            else:
                print("Deletion cancelled.")

            return

    print("Appointment ID not found!")


# Cancel appointment but keep its history
def cancel_appointment():
    print("\n--- Cancel Appointment ---")

    appointments = load_appointments()
    if appointments is None:
        return

    appointment_id = input("Enter Appointment ID to cancel: ").strip()

    for appointment in appointments:
        if appointment["Appointment ID"] == appointment_id:
            if appointment["Status"] == "Cancelled":
                print("This appointment is already cancelled.")
                return

            appointment["Status"] = "Cancelled"
            save_appointments(appointments)
            print("Appointment cancelled successfully!")
            return

    print("Appointment ID not found!")


# Main menu
def main():
    setup_file()

    while True:
        print("\n===== HOSPITAL APPOINTMENT SYSTEM =====")
        print("1. Add Appointment")
        print("2. View Appointments")
        print("3. Search Appointment")
        print("4. Update Appointment")
        print("5. Delete Appointment")
        print("6. Cancel Appointment")
        print("7. Exit")

        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            add_appointment()
        elif choice == "2":
            view_appointments()
        elif choice == "3":
            search_appointment()
        elif choice == "4":
            update_appointment()
        elif choice == "5":
            delete_appointment()
        elif choice == "6":
            cancel_appointment()
        elif choice == "7":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice! Enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
