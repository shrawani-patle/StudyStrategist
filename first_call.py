from dotenv import load_dotenv
import os
from google import genai
load_dotenv()
client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
response=client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Explain recursion to a 10 year old in 3 lines",
)
print(response.text)