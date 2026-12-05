import json
import os
from collections import Counter
from datetime import datetime, timedelta

with open("exams.json", encoding="utf-8") as f:
    data = json.load(f)

hours_per_day = data["hours_per_day"]
exams = data["exams"]
today = datetime.now().date()

# Topic list per subject, most-asked topics first
queues = {}
for e in exams:
    name = e["subject"]
    path = f"{name}_analysis.json"
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            questions = json.load(f)
        counts = Counter(q["topic"] for q in questions)
        queues[name] = [t for t, n in counts.most_common()]
    else:
        queues[name] = ["Full syllabus"]
        print(f"(No analysis file for {name}, using a general plan)")

exam_date = {
    e["subject"]: datetime.strptime(e["date"], "%Y-%m-%d").date() for e in exams
}
strength = {e["subject"]: e["strength"] for e in exams}

pointer = {name: 0 for name in queues}
need = {name: 1.0 for name in queues} # each topic gets 1 hour
plan = []

day = today
last_day = max(exam_date.values())

while day < last_day:
    # subjects whose exam is still ahead
    active = [s for s in exam_date if exam_date[s] > day]
    if active:
        # weight = weaker subject + closer exam = more hours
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

for item in plan:
    d = datetime.strptime(item["date"], "%Y-%m-%d")
    print(f"\n{d.strftime('%d %b, %A')}")
    for t in item["tasks"]:
        print(" -", t)

with open("plan.json", "w", encoding="utf-8") as f:
    json.dump(plan, f, indent=2)
print("\nPlan saved to plan.json")