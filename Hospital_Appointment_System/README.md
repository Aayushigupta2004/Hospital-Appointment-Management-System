# Hospital Appointment Management System

## Project Overview
The Hospital Appointment Management System is a Python-based project developed to manage hospital appointments easily and efficiently. It allows users to add, view, search, update, cancel, and delete appointment records.

The project uses CSV file storage to save appointment details so that records remain available even after the program is closed.

## Student Details
- **University:** KR Mangalam University
- **Student Name:** Aayushi
- **Programme:** B.Tech CSE (AI & ML)
- **Section:** G
- **Submitted To:** Pinki Kumari

## Objectives
- To manage hospital appointment records digitally.
- To store patient and doctor details in a structured format.
- To provide options for searching and updating appointments.
- To validate appointment dates, times, and required fields.
- To reduce the effort involved in manual appointment record management.

## Features
1. **Add Appointment:** Create a new appointment.
2. **View Appointments:** Display all saved appointments.
3. **Search Appointment:** Find an appointment using its ID.
4. **Update Appointment:** Modify existing appointment details.
5. **Delete Appointment:** Permanently remove an appointment record after confirmation.
6. **Cancel Appointment:** Cancel an appointment while keeping its record.
7. **CSV File Storage:** Save appointment data for future use.
8. **Input Validation:** Check required fields and date/time formats.

## Technologies Used
- Python
- CSV module
- OS module
- Datetime module
- Visual Studio Code
- GitHub

## Project Structure
```text
Hospital-Appointment-Management-System/
│
├── main.py
├── appointments.csv
├── analysis.py
├── requirements.txt
├── README.md
└── screenshots/
```

*Note: This structure shows the planned project files. Keep only the files that actually exist in your repository.*

## How to Run the Project

### Step 1: Install Python
Install Python on your computer and verify the installation:

```bash
python --version
```

### Step 2: Download or Clone the Repository
```bash
git clone https://github.com/YOUR-USERNAME/Hospital-Appointment-Management-System.git
```

Replace `YOUR-USERNAME` with your GitHub username.

### Step 3: Open the Project Folder
```bash
cd Hospital-Appointment-Management-System
```

### Step 4: Run the Application
```bash
python main.py
```

## Data Storage
Appointment records are stored in `appointments.csv`. Each record contains:
- Appointment ID
- Patient Name
- Doctor Name
- Date
- Time
- Status

The application creates the CSV file with column headings if the file does not exist.

## Testing
The application can be tested using the following cases:
- Adding a valid appointment.
- Attempting to add a duplicate appointment ID.
- Viewing saved appointments.
- Searching for an existing or nonexistent appointment.
- Updating appointment details.
- Cancelling and deleting appointments.
- Entering invalid dates or times.

## Future Improvements
- Graphical user interface (GUI).
- Doctor availability scheduling.
- Appointment reminders.
- Database integration using SQLite.
- Appointment statistics and charts using Pandas and Matplotlib.

## Conclusion
The Hospital Appointment Management System demonstrates the use of Python functions, loops, conditional statements, input validation, and CSV file handling. It provides a simple foundation for managing appointment records and can be extended with additional features in the future.

## Disclaimer
This is an educational project developed for academic purposes. It is not intended to replace a secure, professionally validated hospital management system.
