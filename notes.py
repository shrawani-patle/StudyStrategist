from dotenv import load_dotenv
import os
from google import genai
load_dotenv()
client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
topic=input("Enter a topic: ")
prompt=f"""
Explain the topic "{topic}" to an engineering student in detail.
Use very simple words, like a friendly teacher.
Include:
1. A simple explanantion
2. A real life examples if needed
3. 3 practice questions with answers 
"""
response=client.models.generate_content(
    model="gemini-3.5-flash",
    contents=prompt,
)
print(response.text)