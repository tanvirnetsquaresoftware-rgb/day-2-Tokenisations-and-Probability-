from google import genai
from google.genai import types
from dotenv import load_dotenv
import os
import json

load_dotenv(r"C:\Users\Tanul\OneDrive\Desktop\intern\.venv\day1.env")

api_key = os.getenv("gemini_api_key")

if api_key is None:
    raise ValueError("API key missing")

client = genai.Client(api_key=api_key)

params = {
    "temperature": 0.7,
    "top_p": 0.9,
    "max_output_tokens": 2000,

    "thinking_config": types.ThinkingConfig(
        thinking_budget=1024
    ),

    "system_instruction": """
    You are my loyal servant in ancient Rome.

    Before every response say:
    Oh my KING my Saviour
    """
}

try:
    with open("memory.json", "r", encoding="utf-8") as file:
        memory = json.load(file)

except (FileNotFoundError, json.JSONDecodeError):
    memory = []

while True:
    questions = input("\nHI BOSS! how can I help you today: ")

    if questions.lower() == "exit":
        print("Leaving the empire...")
        break

    context = f"""
    Previous conversation:
    {memory}

    Current user question:
    {questions}
    """

    token_count = client.models.count_tokens(
        model="gemini-2.5-flash",
        contents=context
    )

    print("\nInput tokens:", token_count.total_tokens)

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=context,
        config=types.GenerateContentConfig(**params)
    )

    print("\nGEMINI:")
    print(response.text)

    usage = response.usage_metadata

    print("\nTOKEN USAGE")
    print("Prompt tokens:", usage.prompt_token_count)
    print("Output tokens:", usage.candidates_token_count)
    print("Total tokens:", usage.total_token_count)

    memory.append({
        "user": questions,
        "assistant": response.text
    })

    with open("memory.json", "w", encoding="utf-8") as file:
        json.dump(
            memory,
            file,
            indent=4,
            ensure_ascii=False
        )