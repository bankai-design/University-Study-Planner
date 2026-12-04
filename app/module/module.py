from flask import Blueprint, render_template
import requests
from icalendar import Calendar as ICSParser

moduleBP = Blueprint("moduleBP", __name__, static_folder="static", template_folder="templates")

@moduleBP.route("/modules")
def modulePage():
    icsURL = "https://ical.timetables.qmul.ac.uk/default.aspx?StudentiCalHash&p1=d5fd113b1c1305768f2f15f7619b43e6"
    modules_dict = {}

    try:
        response = requests.get(icsURL)
        if response.status_code == 200:
            cal_data = ICSParser.from_ical(response.text)

            for component in cal_data.walk("vevent"):
                summary = str(component.get("summary"))

                if summary and summary != "None":
                    code = summary.split()[0]

                    if code not in modules_dict:
                        modules_dict[code] = {
                            "code": code,
                            "full_title": summary
                        }

    except Exception as e:
        print(f"Could not load modules feed: {e}")

    sorted_modules = sorted(modules_dict.values(), key=lambda x: x["code"])

    return render_template("module.html", modules=sorted_modules)