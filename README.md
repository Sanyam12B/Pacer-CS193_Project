# Pacer

An AI running analyzer that sends the user an email everyday with analyzed metrics and a plan for the next day.

## The Problem

Helping runners transform their running data, from applications like Strava, into actionable improvements. This will ideally help them achieve their running goals and save time in research. 

## How It Works

The program takes in the data from Strava every day (provided by the Strava API) in JSON file, analyzes the metrics, and stores some meaningful results in a JSON file. This information then is saved and also sent to the HuggingFace API which then gives feedback to the user based on their past data and creates an actionable plan for the following day. The saved information (from the metrics) and the plan for the following day is then sent to the user in a scheduled email (at 11:59 pm) every day.

## Tech Stack

- **Language:** Python, Bash, JSON
- **Libraries:** pandas, requests, huggingface_hub, json
- **External tools:** Strava API, HuggingFace API, python-dotenv, Resend API, cron, curl, jq

## Setup

Steps to get the repo cloned and running.

```bash
git clone https://github.com/Sanyam12B/Pacer-CS193_Project.git
cd Pacer-CS193_Project
```

Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the required dependencies

```bash
pip install -r requirements.txt
```

Create a Strava API App

1. Go to https://www.strava.com/settings/api
2. Create the app and name it Pacer
3. Set the **Authorization Callback Domain** to **localhost**
4. Copy your **Client ID** and **Client Secret** from the App

Create a .env file in the root directory and fill the following credentials (leave the STRAVA_REFRESH_TOKEN, HF_TOKEN, and RESEND_API_KEY blank for now; next steps will fill it)

STRAVA_CLIENT_ID=<br>
STRAVA_CLIENT_SECRET=<br>
STRAVA_REFRESH_TOKEN=<br>
HF_TOKEN=<br>
RESEND_API_KEY=

Generate your Strava refresh token

Open the following URL in your browser and Authorize Pacer (replace **YOUR_CLIENT_ID** in the url with the client ID generated in the previous steps):

```
https://www.strava.com/oauth/authorize?client_id=YOUR_CLIENT_ID&response_type=code&redirect_uri=http://localhost&approval_prompt=force&scope=activity:read_all
```

Click authorize the copy the value of **code** in the url (Note - this page will fail to load, which is expected). This value is represented as **code=THIS_CODE_IS_TO_BE_COPIED**

Then run the following command in your terminal (replace YOUR_CLIENT_ID and YOUR_CLIENT_SECRET; replace **THE_CODE** with the code from the previous step):

```bash
curl -X POST https://www.strava.com/oauth/token \
  -d client_id=YOUR_CLIENT_ID \
  -d client_secret=YOUR_CLIENT_SECRET \
  -d code=THE_CODE \
  -d grant_type=authorization_code
```

After this, you have to copy the value for the **refresh_token** from the JSON response. (This will be shown as **"refresh_token":"YOUR_REFRESH_TOKEN"**). Paste the refresh token into your `.env` file as the value for `STRAVA_REFRESH_TOKEN`

## Usage

Manual execution of the program (sends email instantly).

```bash
python main.py
```

Using cron to schedule the email for 11:59 pm everyday

First, run the following command to open the configurations for cron

```bash
crontab -e
```

Then store the next command in the configuration to schedule send the emails (the program runs every day at 11:59 pm).

```bash
59 23 * * * cd /path/to/Pacer && /path/to/Pacer/venv/bin/python main.py
```

Then exit vim using ":wqa" to save and exit vim. You can check your scheduled crontab tasks using the following command.

```bash
crontab -l
```

## Roadmap

Features you haven't built yet but plan to (pull these from your
"Schedule" quadrant in the Eisenhower Matrix).

- [ ] Analysis of metrics pulled from the Strava App using the Strava API.
- [ ] Integration of AI to create action plans for the user (using HuggingFace).
- [ ] Sending scheduled emails to the user every day.
- [ ] Saving metrics and daily summaries using JSON.

## Author

Sanyam Bhansali, https://github.com/Sanyam12B/Pacer-CS193_Project.