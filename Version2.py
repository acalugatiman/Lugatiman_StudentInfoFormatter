# Added date formatting
from datetime import datetime

event_title = input("Enter event title: ").strip()
year = int(input("Enter year: ").strip())
month = int(input("Enter month: ").strip())
day = int(input("Enter day: ").strip())

# Formatted the event title and date
formatted_title = event_title.upper()
event_date = datetime(year, month, day)
readable_date = event_date.strftime("%B ") + str(event_date.day) + event_date.strftime(", %Y")
month_name = event_date.strftime("%B")
weekday_name = event_date.strftime("%A")

# Display the formatted output
print("\nFormatted Output:")
print("Event:", formatted_title)
print("Date:", readable_date)
print("Year:", year)
print("Month:", month_name)
print("Day:", day)
print("Weekday:", weekday_name)
