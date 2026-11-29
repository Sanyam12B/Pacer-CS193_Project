from modules.strava import last_month_data
from modules.data_manager import save_activities

def save_acts():
    runs = last_month_data()
    save_activities(runs)

def main():
    save_acts()

if __name__ == "__main__":
    main()