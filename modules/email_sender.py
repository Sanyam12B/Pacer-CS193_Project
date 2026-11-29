import resend
import os
from dotenv import load_dotenv
import html
import datetime
from modules.data_manager import load_json

load_dotenv()

resend.api_key = os.getenv("RESEND_API_KEY")
rec_email = os.getenv("RECIPIENT_EMAIL")
today = datetime.date.today()


def build_email(analysis, next_day_plan):
    analysis = html.escape(analysis)
    next_day_plan = html.escape(next_day_plan)

    return f"""
    <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px;">
      <h1 style="color: #fc4c02; margin-bottom: 4px;">Pacer</h1>
      <p style="color: #888; margin-top: 0;">Your daily running report</p>

      <h2 style="font-size: 18px; border-bottom: 2px solid #eee; padding-bottom: 6px;">Analysis</h2>
      <p style="line-height: 1.5; color: #333;">{analysis}</p>

      <h2 style="font-size: 18px; border-bottom: 2px solid #eee; padding-bottom: 6px;">Tomorrow's plan</h2>
      <p style="line-height: 1.5; color: #333;">{next_day_plan}</p>
    </div>
    """

def send_email(email_html):
    return resend.Emails.send({
        "from": "onboarding@resend.dev",
        "to": rec_email,
        "subject": f"Pacer - Your Running Analysis for {today}",
        "html": email_html,
    })
