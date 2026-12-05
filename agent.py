from dotenv import load_dotenv
import os
from datetime import datetime
from google import genai
from google.genai import types
from planner import build_plan, load_json, save_json

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def find_subject(name):
    data = load_json("exams.json", {"exams": []})
    for e in data["exams"]:
        if e["subject"].lower() == name.lower():
            return e["subject"]
    return None


# ---------- TOOLS the AI can use ----------

def get_today() -> str:
    """Returns today's date."""
    return datetime.now().strftime("%A, %d %B %Y")


def show_plan(days: int = 3) -> list:
    """Shows the study plan for the next few days."""
    plan = load_json("plan.json", [])
    return plan[:days]


def replan() -> str:
    """Rebuilds the whole study plan starting from today.
    Use this when the student missed a day or fell behind."""
    result = build_plan()
    if isinstance(result, str):
        return result
    return f"Plan rebuilt from today. Days planned: {len(result)}"


def mark_topic_done(subject: str, topic: str) -> str:
    """Marks a topic as finished so it is removed from the plan.
    Use the exact subject and topic names from the plan."""
    real = find_subject(subject)
    if real is None:
        return "Subject not found."
    done = load_json("progress.json", {})
    done.setdefault(real, [])
    if topic not in done[real]:
        done[real].append(topic)
    save_json("progress.json", done)
    build_plan()
    return f"Marked '{topic}' in {real} as done and rebuilt the plan."


def set_strength(subject: str, strength: int) -> str:
    """Changes how strong the student feels in a subject,
    from 1 (very weak) to 5 (very strong), then rebuilds the plan."""
    real = find_subject(subject)
    if real is None:
        return "Subject not found."
    data = load_json("exams.json", None)
    for e in data["exams"]:
        if e["subject"] == real:
            e["strength"] = strength
    save_json("exams.json", data)
    build_plan()
    return f"Set {real} strength to {strength} and rebuilt the plan."


def change_hours(hours_per_day: float) -> str:
    """Changes how many hours per day the student can study,
    then rebuilds the plan."""
    data = load_json("exams.json", None)
    if data is None:
        return "No exams.json found."
    data["hours_per_day"] = hours_per_day
    save_json("exams.json", data)
    build_plan()
    return f"Now studying {hours_per_day} hours per day. Plan rebuilt."


# ---------- THE AGENT ----------

config = types.GenerateContentConfig(
    system_instruction=(
        "You are a friendly study planning assistant for a college student. "
        "Use your tools to look at or change the study plan. "
        "Never make up plan details: always use show_plan to see them. "
        "After you change something, tell the student briefly what changed "
        "and show the next 3 days."
    ),
    tools=[get_today, show_plan, replan, mark_topic_done,
           set_strength, change_hours],
)

def new_chat():
    return client.chats.create(model="gemini-3.5-flash", config=config)


if __name__ == "__main__":
    chat = new_chat()
    print("Study agent ready! Type 'exit' to stop.")
    while True:
        message = input("\nYou: ").strip()
        if message.lower() in ["exit", "quit"]:
            break
        try:
            response = chat.send_message(message)
            print("\nAgent:", response.text)
        except Exception as e:
            print("Problem:", e)

