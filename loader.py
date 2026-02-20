import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


def load_llm():

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("❌ GROQ_API_KEY not found in .env")

    client = Groq(api_key=api_key)

    print("✅ Groq LLM ready!")

    return client
