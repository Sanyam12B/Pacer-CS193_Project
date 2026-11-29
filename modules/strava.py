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
today = date.today()
runs_today = []
activities = fetch_act()

for run in activities:
    run_date = date.fromisoformat(run["start_date"][:10])

    if (today.day == run_date.day):
        runs_today.append(run)

