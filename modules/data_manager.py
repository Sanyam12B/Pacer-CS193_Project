import json
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(PROJECT_ROOT, "data")

def load_json(path):
    try:
        with open(path) as f:
            return json.load(f)
    except(FileNotFoundError, json.JSONDecodeError):
        return []

def save_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

# SAVE ACTIVITIES IN activities.json
ACTIVITIES_PATH = os.path.join(DATA_DIR, "activities.json")

def save_activities(runs):
    save_json(ACTIVITIES_PATH, runs)


# SAVE DAILY SUMMARY FROM AI COACH IN summaries.json
SUMMARIES_PATH = os.path.join(DATA_DIR, "summaries.json")

def save_sums(summary):
    save_json(SUMMARIES_PATH, summary)