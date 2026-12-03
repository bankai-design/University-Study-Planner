from flask import Blueprint, render_template
import requests
from datetime import datetime
import calendar
from icalendar import Calendar as ICSParser


calBP = Blueprint("calBP", __name__, template_folder="templates", static_folder="static")

@calBP.route("/calendar")
def viewCalendar():
    now = datetime.now()
    year, month = now.year, now.month

    firstDayWeekday, totalDays = calendar.monthrange(year, month) # returns a two tuple of the weekday that the 1st occurs in and the total num of days in this current month

    icsURL = "https://ical.timetables.qmul.ac.uk/default.aspx?StudentiCalHash&p1=d5fd113b1c1305768f2f15f7619b43e6"
    eventsByDay = {}

    try:
        response = requests.get(icsURL) # sends a HTTP GET request in order to retrieve the raw ICS file content from the url --> icsURL
        if response.status_code == 200: # checks if HTTP request was successfull with  status code 200
            cal_data = ICSParser.from_ical(response.text) # parses the raw test into a structured calendar object using the ICS parser library

            for component in cal_data.walk("vevent"): # loops through all vevents of parsed calendar data
                dtstart = component.get("dtstart") # retrieves the start date/time property object from the event component
                if dtstart: # ensures that there is a starting time of the event
                    event_date = dtstart.dt # holds the pure python datetime object
                    if isinstance(event_date, datetime): # checks if event_date is a full datetime object rather than just a plain date
                        event_date = event_date.date() # converts the full datetime object into a pure date object stripping time component

                        if event_date.year == year and event_date.month == month: # Filters events occuring in current month/year
                            day_num = int(event_date.day) # extracts day of month as an integer

                            start_prop = component.get("dtstart")
                            end_prop = component.get("dtend")

                            start_dt = start_prop.dt if start_prop else None # shortened way of doing code above, .get() "dtstart" above and after checking if there is a starting time of event 
                            end_dt = end_prop.dt if end_prop else None

                            start_time_str = start_dt.strftime("%H:%M") if isinstance(start_dt, datetime) else "" # built in python datetime method --> strftime --> string format time --> turns datetime object into formatted text --> HH:MM --> %H meaning two digits
                            end_time_str = end_dt.strftime("%H:%M") if (end_dt and isinstance(end_dt, datetime)) else "" # checking if end_dt as dtstart was already checked above --> if dtstart:

                            summary = str(component.get("summary")) # extracts the title of event and converts it into str

                            event_obj = {"start" : start_time_str,   # whats going to be displayed
                                         "end" : end_time_str,
                                         "summary" : summary,
                                         "sort_key": start_time_str}                            

                            if day_num not in eventsByDay:  # make sure there is an empty list at that day for you to append to it
                                eventsByDay[day_num] = []   # if no empty list then create it

                            if event_obj not in eventsByDay[day_num]: # if the date (key) doesn't contain any value
                                eventsByDay[day_num].append(event_obj) # append those values to the date (key)

            for day_num in eventsByDay:
                eventsByDay[day_num].sort(key=lambda x: x["sort_key"]) # sorts the list of events for each day chronologically based on start time

    except Exception as e:  # catches any error, can include --> network timeouts or parsing bugs etc.
        print(f"Could not load timetable feed: {e}")

    return render_template("cal.html", firstDayWeekday=firstDayWeekday, totalDays=totalDays, eventsByDay=eventsByDay)