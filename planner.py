import json
import os
from collections import Counter
from datetime import datetime, timedelta


def load_json(path, default):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return default


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def build_plan():
    data = load_json("exams.json", None)
    if data is None:
        return "No exams.json found. Run plan_input.py first."

    done = load_json("progress.json", {})
    hours_per_day = data["hours_per_day"]
    exams = data["exams"]
    today = datetime.now().date()

    queues = {}
    for e in exams:
        name = e["subject"]
        path = f"{name}_analysis.json"
        if os.path.exists(path):
            questions = load_json(path, [])
            counts = Counter(q["topic"] for q in questions)
            topics = [t for t, n in counts.most_common()]
        else:
            topics = ["Full syllabus"]
        queues[name] = [t for t in topics if t not in done.get(name, [])]

    exam_date = {
        e["subject"]: datetime.strptime(e["date"], "%Y-%m-%d").date()
        for e in exams
    }
    strength = {e["subject"]: e["strength"] for e in exams}

    pointer = {name: 0 for name in queues}
    need = {name: 1.0 for name in queues}
    plan = []

    day = today
    last_day = max(exam_date.values())

    while day < last_day:
        active = [s for s in exam_date if exam_date[s] > day]
        if active:
            weights = {}
            for s in active:
                days_left = (exam_date[s] - day).days
                weights[s] = (6 - strength[s]) / days_left
            total = sum(weights.values())

            tasks = []
            for s in active:
                hours = hours_per_day * weights[s] / total
                while hours > 0.05:
                    if pointer[s] >= len(queues[s]):
                        tasks.append(f"{s}: Revision ({hours:.1f} h)")
                        break
                    topic = queues[s][pointer[s]]
                    spend = min(hours, need[s])
                    tasks.append(f"{s}: {topic} ({spend:.1f} h)")
                    hours -= spend
                    need[s] -= spend
                    if need[s] <= 0.05:
                        pointer[s] += 1
                        need[s] = 1.0

            plan.append({"date": str(day), "tasks": tasks})
        day += timedelta(days=1)

    save_json("plan.json", plan)
    return plan


if __name__ == "__main__":
    result = build_plan()
    if isinstance(result, str):
        print(result)
    else:
        print("Plan built with", len(result), "days.")
        for item in result[:3]:
            print(item["date"], item["tasks"])