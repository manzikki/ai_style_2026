import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

try:
    # Attempting a minimal call to see the specific error detail
    response = client.models.generate_content(
        model="gemini-2.5-flash-image",
        contents="A simple test prompt"
    )
except Exception as e:
    print(f"Direct Error: {e}")