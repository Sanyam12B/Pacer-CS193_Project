import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient
import ollama

load_dotenv()

MODEL = "gemma3:1b"
OLLAMA_API_KEY = os.getenv("OLLAMA_API_KEY")

CONTEXT_PROMPT = """You are Pacer, an AI running analyzer that sends the user an email everyday with analyzed metrics and a plan for the next day.

The problem you are trying to solve - helping runners transform their running data, from applications like Strava, into actionable improvements. This will ideally help them achieve their running goals and save time in research. 

Your goal: 
- "analysis": 2-3 sentences interpreting the metrics against the runner's goals and your past summaries (if any). Mention whether they followed your prior day's advice as well in your response.
- "next_day_plan": 2-3 sentences recommending a plan for the user for the following day (this can be an easy run, a tempo run, a long run, or rest.) This has to include the following things: average pace that should be maintained, distance range (for example a 10-12 km. The range should NOT be more than 2), expected time to finish based on the type of run you recommended.

Rules:
- Reply with a text object, no other text, with two sections in this order:
{"analysis": "...", "next_day_plan": "..."}. THIS IS VERY VERY IMPORTANT.
- Use the numbers provided and NEVER create or recalculate your own metrics. Any numbers and values SHOULD BE rounded to 2 decimal points.
- If "ran_today" was false, mention that there was no run today – if previous day recommendation was rest then say that the user did rest other talk about how you should've run.
- If the previous day summary is empty, don't refer to earlier advice.
"""

def message_for_model(profile, metrics, prev_sum):
    return (f"PROFILE: {profile}\n"
            f"METRICS: {metrics}\n"
            f"PAST_DAY_SUMMARY: {prev_sum}")


def user_rec(message):
    client = ollama.Client(timeout=120)
    response = client.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": CONTEXT_PROMPT}, 
            {"role": "user", "content": message}
        ],
        format="json",
        options={"temperature": 0.4, "num_ctx": 4096, "num_predict": 400},
    )
    return response.message.content