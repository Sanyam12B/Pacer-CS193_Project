import os
from dotenv import load_dotenv
from datetime import datetime, date
import requests

load_dotenv()

# url for the authentication; user allowing us to use their data
url = "https://www.strava.com/oauth/token"
data = {
    "client_id": os.getenv("STRAVA_CLIENT_ID"),
    "client_secret": os.getenv("STRAVA_CLIENT_SECRET"),
    "refresh_token": os.getenv("STRAVA_REFRESH_TOKEN"),
    "grant_type": "refresh_token",
}

def get_access_token():
    response = requests.post(url, data=data)
    response.raise_for_status()
    return response.json()["access_token"]

token = get_access_token()
act_url = "https://www.strava.com/api/v3/athlete/activities"

def fetch_act():
    response = requests.get(
        act_url,
        headers={"Authorization": f"Bearer {token}"},
    )
    acts = response.json()
    return acts

# get today's date and check if it is equal to the date in the activity to filter activites that the user engaged in today
# today = date.today()
today = date.fromordinal(date.today().toordinal() - 1)
runs_today = []
activities = fetch_act()

for run in activities:
    run_date = date.fromisoformat(run["start_date_local"][:10])

    if ((today.year == run_date.year)
        and (today.month == run_date.month)
        and (today.day == run_date.day) 
        and (run["type"] == "Run")):
        runs_today.append(run)

def last_month_data():
    return activities

def og_data():
    return runs_today

def simp_data(runs=runs_today):
    run_data = []
    for sing_run in runs_today:
        pace_per_km = sing_run["moving_time"] / (sing_run["distance"] / 1000)
        mins, secs = divmod(round(pace_per_km), 60)
        pace = f"{mins}:{secs:02d}"
        run_data.append({
            "id": sing_run["id"],
            "name": sing_run["name"],
            "date": sing_run["start_date_local"][:10],
            "distance": (sing_run["distance"] / 1000),
            "moving_time": (sing_run["moving_time"] / 60),
            "average_pace": pace,
            "low_elev": sing_run["elev_low"],
            "high_elev": sing_run["elev_high"],
        })

    return run_data

for sim_data in simp_data():
    print(sim_data)
