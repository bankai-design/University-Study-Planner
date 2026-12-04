from flask import Blueprint, render_template
from datetime import date, datetime, timezone
import requests
from icalendar import Calendar as ICSParser

assignmentBP = Blueprint("assignmentBP", __name__, static_folder="static", template_folder="templates")

def normalize_sort_key(dt_val):
  if isinstance(dt_val, datetime):
    if dt_val.tzinfo is not None:
      return dt_val.astimezone(timezone.utc).replace(tzinfo=None)
    return dt_val
  if isinstance(dt_val, date):
    return datetime.combine(dt_val, datetime.min.time())
  return datetime.max


@assignmentBP.route("/assignment")
def assignmentPage():
    icsURL = "https://ical.timetables.qmul.ac.uk/default.aspx?StudentiCalHash&p1=d5fd113b1c1305768f2f15f7619b43e6"
    assignments = []

    try:
        response = requests.get(icsURL)
        if response.status_code == 200:
            cal_data = ICSParser.from_ical(response.text)

            for component in cal_data.walk("vevent"):
                summary = str(component.get("summary"))
                start_prop = component.get("dtstart")

                if start_prop and summary and summary != "None":
                    start_dt = start_prop.dt
                    event_date = start_prop.dt.date() if isinstance(start_dt, datetime) else start_dt # goes to else if start_dt is already a plain date --> no need for .date() --> for example if event didn't have a time

                    if event_date >= datetime.now().date():
                        start_time_str = start_dt.strftime("%H:%M") if isinstance(start_dt, datetime) else ""

                        event_obj = {
                            "date": event_date.strftime("%d %B %Y"), # formats event_date in a human readable date string with day, month name and year
                            "start": start_time_str,
                            "summary": summary,
                            "sort_key": start_dt
                        }

                        if any(keyword in summary.lower() for keyword in ["deadline", "submission", "coursework", "due"]):  # if keyword contains any of the listed words in summary then perform if statement below
                            if event_obj not in assignments:
                                assignments.append(event_obj)

            assignments.sort(key=lambda x: x["sort_key"])

    except Exception as e:
        print(f"Could not load assignments feed: {e}")

    return render_template("assignment.html", assignments=assignments)