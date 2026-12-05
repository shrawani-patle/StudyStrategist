import json
from datetime import datetime

exams = []
print("Enter your exams. Press Enter on an empty subject name when done.")

while True:
    subject = input("\nSubject name: ").strip()
    if subject == "":
        break

    date_text = input("Exam date (DD-MM-YYYY): ").strip()
    try:
        exam_date = datetime.strptime(date_text, "%d-%m-%Y")
    except ValueError:
        print("Wrong format. Use DD-MM-YYYY, like 15-01-2027. Try this subject again.")
        continue

    level = input("How strong are you? (1 = very weak, 5 = very strong): ").strip()
    if level not in ["1", "2", "3", "4", "5"]:
        print("Please type a number from 1 to 5. Try this subject again.")
        continue

    exams.append({
        "subject": subject,
        "date": exam_date.strftime("%Y-%m-%d"),
        "strength": int(level),
    })

hours = float(input("\nHow many hours can you study per day? "))

data = {"hours_per_day": hours, "exams": exams}

with open("exams.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)

print("\nSaved! You entered", len(exams), "exams.")