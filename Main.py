import pandas as pd
from ics import Calendar, Event
from datetime import datetime, timedelta

# Initials to find
INITIALS = 'SI'

# Excel file to read
INPUT_FILE = 'UHNM Ortho live rota Aug 25-26.xlsx'

# Shift definitions with start and end times
SHIFT_TIMES = {
    "NWD": {"start": "08:00", "end": "17:00", "desc": "Normal Working Day"},
    "AM": {"start": "08:00", "end": "13:00", "desc": "Morning Shift"},
    "PM": {"start": "13:30", "end": "17:00", "desc": "Afternoon Shift"},
    "ASCALF": {"start": "08:00", "end": "17:00", "desc": "ASCALF Shift"},
    "SCALF": {"start": "08:00", "end": "20:30", "desc": "SCALF Shift"},
    "NIGHT": {"start": "20:00", "end": "08:30", "desc": "Night Shift"},
    "ED": {"start": "08:00", "end": "20:00", "desc": "ED Shift"},
    "LD": {"start": "08:00", "end": "20:00", "desc": "Long Day Shift"}}

def create_schedule():
    print(f"Creating schedule for {INITIALS} from file {INPUT_FILE}...")
    cal = Calendar()
    count = 0

    # Load the Excel file
    try:
        df = pd.read_excel(INPUT_FILE, sheet_name="Spine Reg", header=2)
        print("Excel file loaded successfully.")
    except FileNotFoundError:
        print(f"Error: The file '{INPUT_FILE}' was not found.")
        return

    # Check if the required column exists
    if INITIALS not in df.columns:
        print(f"Error: Column '{INITIALS}' not found in the Excel file.")
        return

    # Process each row in the DataFrame
    for index, row in df.iterrows():
        # Extract the date from the second column (index 1)
        date_str = str(row.iloc[1])

        # Skip rows with invalid or missing dates
        if len(date_str) < 8 or "nan" in date_str.lower():
            continue

        # Attempt to parse the date
        try:
            curr_date = pd.to_datetime(date_str).date()
        except:
            print(f"Warning: Unable to parse date '{date_str}' at row {index}. Skipping.")
            continue
    
        # Extract the shift value for the specified initials
        shift_value = str(row[INITIALS]).upper().strip()

        # Define leave entries to skip
        leaves = ["EL", "SL", "AL", "NAN", "GAP", ""]

        # Check if the shift value indicates a leave entry
        if shift_value in leaves:
            print(f"Skipping leave entry '{shift_value}' for date {curr_date}.")
            continue

        # Determine the shift type based on the shift value
        shift_type = None
        for key in SHIFT_TIMES.keys():
            if key in shift_value:
                shift_type = SHIFT_TIMES[key]
                break
        
        # If a valid shift type is found, create an event in the calendar
        if shift_type:
            e = Event()

            # Set the event name to include the shift description and value
            e.name = f"{shift_type['desc']} ({shift_value})"

            # Set the event start time based on the shift type
            e.begin = f"{curr_date} {shift_type['start']}:00"

            # Determine if it is an overnight shift and adjust the end date accordingly
            start_hour = int(shift_type['start'].split(':')[0])
            end_hour = int(shift_type['end'].split(':')[0])

            if end_hour < start_hour:
                end_date = curr_date + timedelta(days=1)
            else:
                end_date = curr_date
            
            # Set the event end time based on the shift type
            e.end = f"{end_date} {shift_type['end']}:00"

            cal.events.add(e)
            count += 1
            print(f"Added event: {e.name} on {curr_date} from {shift_type['start']} to {shift_type['end']}.")

    # Save the calendar to an .ics file
    output_file = f"{INITIALS}_schedule.ics"
    with open(output_file, 'w') as f:
         f.writelines(cal.serialize())

    print(f"Schedule creation complete. {count} events added. Output saved to '{output_file}'.")

# Run the schedule creation function when the script is executed
if __name__ == "__main__":
    create_schedule()