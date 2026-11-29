from datetime import date, timedelta
import pandas as pd

def last_seven_days(runs):
    cutoff = (date.today() - timedelta(days=7)).isoformat()

    last_7_days = [run for run in runs if run["start_date_local"] > cutoff]

    today = date.today().isoformat()
    df = pd.DataFrame(last_7_days)
    if df.empty:
        return {
                "ran_today": False,
                "today_km": 0,
                "week_km": 0,
                "weekly_moving_time": 0,
                "runs_this_week": 0,
                "avg_pace_week": None,
                "long_run": 0,
        }
    
    today_run = df[df["start_date_local"] == today]

    total_km = (df["distance"].sum()) / 1000
    total_moving_time = (df["moving_time"].sum())
    pace_per_km = total_moving_time / total_km
    mins, secs = divmod(round(pace_per_km), 60)
    pace = f"{mins}:{secs:02d}"

    return {
        "ran_today": not today_run.empty,
        "today_km": float(((today_run["distance"].sum()) / 1000)),
        "week_km": float(total_km),
        "weekly_moving_time": float((total_moving_time / 60)),
        "runs_this_week": int(len(df)),
        "avg_pace_week": pace,
        "long_run": float((df["distance"].max() / 1000)),
    }