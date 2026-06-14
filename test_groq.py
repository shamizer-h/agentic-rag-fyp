import os
from groq import Groq
from dotenv import load_dotenv

# This loads the GROQ_API_KEY from your .env file
load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

print("Testing Groq API connection...")

try:
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": "What is 2 + 2? Answer with just the number."}]
    )
    print("\nSuccess! The AI says:")
    print(response.choices[0].message.content)
    print("\nIf you see '4' above, your environment is ready.")
except Exception as e:
    print(f"\nError connecting to Groq: {e}")
    