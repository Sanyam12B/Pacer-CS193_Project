# Pacer

An AI running analyzer that sends the user an email everyday with analyzed metrics and a plan for the next day.

## The Problem

Helping runners transform their running data, from applications like Strava, into actionable improvements. This will ideally help them achieve their running goals and save time in research. 

## How It Works

The program takes in the data from Strava every day (provided by the Strava API) in JSON file, analyzes the metrics, and stores some meaningful results in a JSON file. This information then is saved and also sent to Ollama which then gives feedback to the user based on their past data and creates an actionable plan for the following day (this is done using a model that is run locally on the user's system). The saved information (from the metrics) and the plan for the following day is then sent to the user in a scheduled email (at 11:59 pm) every day.

## Tech Stack

- **Language:** Python, Bash, JSON, HTML
- **Libraries:** pandas, requests, ollama, json, resend, python-dotenv, datetime
- **External tools:** Strava API, Ollama, Resend API, cron

## Setup

### Steps to get the repo cloned and running.

```bash
git clone https://github.com/Sanyam12B/Pacer-CS193_Project.git
cd Pacer-CS193_Project
```

### Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install the required dependencies

```bash
pip install -r requirements.txt
```

### Create a Strava API App

1. Go to https://www.strava.com/settings/api
2. Create the app and name it Pacer
3. Set the **Authorization Callback Domain** to **localhost**
4. Copy your **Client ID** and **Client Secret** from the App

### Create a .env file in the root directory and fill the following credentials (leave the STRAVA_REFRESH_TOKEN, HF_TOKEN, and RESEND_API_KEY blank for now; next steps will fill it)

```
STRAVA_CLIENT_ID=
STRAVA_CLIENT_SECRET=
STRAVA_REFRESH_TOKEN=
RESEND_API_KEY=
RECIPIENT_EMAIL=ENTER YOUR EMAIL HERE
```

### Generate your Strava refresh token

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

### Setting up Ollama (running an AI model locally on your system)

- **Note - Your system must have 806 MB of RAM available to download the gemma3:1B model locally (a few GB is recommended to be safe)**
- You can replace the `MODEL` in the `ai_coach.py` file with any model of your choice depending on the specifications of your machine. The gemma3:1B model has been used here for the sake of speed and testing.

1. download the installer from "https://ollama.com/download"

2. Start the Ollama server on the terminal using the following command:

```bash
ollama serve
```

3. Download the model (you can download any model of your choice and change it in `ai_coach.py`, however this is the current model being used).

```bash
ollama pull gemma3:1b
```

4. Verify its installation by running:

```bash
ollama list
```

5. Create an API key on "https://ollama.com/settings/keys". Subsequently, paste it in the `.env` file in the `OLLAMA_API_KEY` section.

### Using Resend to send emails

1. Go on "https://resend.com/" and create an account.

2. Create an API Key an paste it in the `RESEND_API_KEY` in the `.env` file.

3. Paste the email you signed up to Resend with in the slot that says `ENTER YOUR EMAIL HERE` in the `.env` file

## Usage

Edit the user_profile.md markdown file to have your goals and your own personal profile so that the output is personalized to your goals.

Option 1: Manual execution of the program (sends email instantly).

```bash
python main.py
```

Option 2: using cron to schedule the email for 11:59 pm everyday

First, run the following command to open the configurations for cron

```bash
crontab -e
```

Then store the next command in the configuration to schedule send the emails (the program runs every day at 11:59 pm). Replace the paths in the command below with the actual paths to the Pacer app and the `main.py`file.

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

- [X] Analysis of metrics pulled from the Strava App using the Strava API.
- [X] Integration of AI to create action plans for the user (using Ollama).
- [X] Sending scheduled emails to the user every day.
- [X] Saving metrics and daily summaries using JSON.

## Author

Sanyam Bhansali, https://github.com/Sanyam12B/Pacer-CS193_Project.