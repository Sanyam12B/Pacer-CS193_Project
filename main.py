from modules.strava import last_month_data
from modules.data_manager import save_activities, save_sums, load_json, save_json
from modules.analytics import last_seven_days
from modules.data_manager import load_json
from modules.ai_coach import message_for_model, user_rec
import os
import json
from dotenv import load_dotenv
from modules.email_sender import build_email, send_email

load_dotenv()

def get_up():
    with open("data/user_profile.md", "r") as f:
        content = f.read()
    
    return content


def save_acts():
    runs = last_month_data()
    save_activities(runs)


def main():
    save_acts()
    runs = load_json("data/activities.json")
    last_runs = last_seven_days(runs)
    prev_sums = load_json("data/summaries.json")
    message = message_for_model(profile=get_up(), metrics=last_runs, prev_sum=prev_sums)
    res = user_rec(message=message)
    data = json.loads(res)
    save_sums(data)

    message_html = build_email(data['analysis'], data['next_day_plan'])
    send_email(message_html)

    

if __name__ == "__main__":
    main()