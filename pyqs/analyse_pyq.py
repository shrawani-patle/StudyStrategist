import json
import glob 
import os
from collections import Counter
import pdfplumber
from dotenv import load_dotenv
from google import genai
from google.genai import types
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def read_papers(folder):
    text=""
    for file in sorted(glob.glob(os.path.join(folder, "*.pdf"))):
        text += f"\n=== Paper: {os.path.basename(file)} ===\n"
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text+=page_text+"\n"
    return text

subject = input("Subject folder name (e.g. OS): ").strip()
text=read_papers(f"pyqs/{subject}")
if not text.strip():
    print("No text found.")
    raise SystemExit

prompt = f"""
Below are university question papers for the subject "{subject}.
List every question. For each question, give:
- "chapter" : the broad chapter or unit it belongs to
- "topic" : the specific topic it tests
- "marks" : the marks, or null if not shown

Rules:
- Use short, standard textbook names for chapters and topics
- Use the same name every time for teh same concept
- reply only with JSON in this format:
[{{"question": "...", "chapter" : "...", "topic" : "...", "marks" : 5}}]

Question papers:
{text}
"""

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=prompt,
    config=types.GenerateContentConfig(response_mime_type="application/json"),

)
questions=json.loads(response.text)
chapter_counts=Counter(q["chapter"] for q in questions)
topics_counts = Counter(q["topic"] for q in questions)
print(f"\nTotal questions found: {len(questions)}")
print(f"\n=== {subject}: questions per chapter ===")
for name, n in chapter_counts.most_common():
    print(f"{name}: {n}")

print(f"\n=== {subject}: most repeated topics ===")
for name, n in topics_counts.most_common():
    print(f"{name}:{n}")
with open(f"{subject}_analysis.json", "w", encoding="utf-8") as f:
    json.dump(questions, f, indent=2)
print(f"\nSaved details to {subject}_analysis.json")