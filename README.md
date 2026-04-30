# Hospital Rota to Calendar Generator

This Python script automates the process of extracting individual shift schedules from a master hospital rota (Excel file) and converting them into a universal calendar file (`.ics`). 

Instead of manually typing dozens of shifts into a calendar, this tool generates a file that can be imported into Outlook, Apple Calendar, or Google Calendar in a single click.

## Features
* **Direct Excel Reading:** Reads the original `.xlsx` file directly (no need to convert to CSV).
* **Smart Shift Matching:** Automatically detects shift types (e.g., NWD, Night, LD) and applies the correct start and end times based on a customizable dictionary.
* **Overnight Logic:** Automatically detects if a shift crosses midnight and adjusts the calendar end-date to the following day.
* **Universal Output:** Generates an `.ics` (iCalendar) file compatible with nearly all modern calendar applications.

## Prerequisites

Before running the script, you must have Python installed on your computer. You also need to install the required helper libraries. 

Open your terminal or command prompt and run the following command:
```bash
pip install pandas openpyxl ics
```
*(Note: If you encounter an error regarding `tatsu.util` when running the script, you may need to downgrade the `tatsu` library by running `pip install tatsu==5.5.0`)*

## How to Use

1. **Place your files:** Ensure your Python script (`Main.py`) and the master Excel rota (e.g., `UHNM Ortho live rota Aug 25-26.xlsx`) are in the **same folder**.
2. **Edit Settings:** Open the Python script in any text editor and update the top section to match the person you are generating the schedule for:
   ```python
   INITIALS = 'SI' # Change this to the exact initials used in the Excel file
   INPUT_FILE = 'UHNM Ortho live rota Aug 25-26.xlsx' # Ensure this matches your file exactly
   ```
3. **Run the Script:** Open your terminal, navigate to the folder, and run:
   ```bash
   python Main.py
   ```
4. **Get your File:** If successful, the terminal will tell you how many shifts were found, and a new file (e.g., `SI_schedule.ics`) will appear in your folder.

## How to Import the `.ics` File

Once the script generates the `.ics` file, you can email or text it to the person who needs it. 

* **Microsoft Outlook / Apple Calendar:** Simply double-click the `.ics` file on your computer or phone. The app will open automatically and ask if you want to import the events. Click "Yes/Import".
* **Google Calendar (Phone):** Tap the file and choose to open it with the Google Calendar app. Tap "Add All".
* **Google Calendar (Web):** Go to calendar.google.com -> Settings (Gear icon) -> Import & export -> Select the `.ics` file from your computer -> Click Import.

## Customizing Shift Times

If the hospital changes their shift hours, or you need to add a new type of shift, you can easily update the `SHIFT_TIMES` dictionary in the code. 

**Important:** Ensure the keys (e.g., "NWD", "NIGHT") are entirely uppercase, as the script converts the Excel data to uppercase to avoid typo errors. Hours must be in 24-hour format.
```python
SHIFT_TIMES = {
    "NWD": {"start": "08:00", "end": "17:00", "desc": "Normal Working Day"},
    "NIGHT": {"start": "20:00", "end": "08:30", "desc": "Night Shift"},
    # Add new shifts here
}
```
