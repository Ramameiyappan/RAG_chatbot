import google.generativeai as genai
import json
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in environment variables")
genai.configure(api_key=api_key)
client = genai.GenerativeModel("gemini-2.5-flash")

# System behavior
system_prompt = """
You are a senior software engineer and coding assistant.

Rules:
- Give clean, optimized code
- Explain in simple terms
- If debugging, explain step by step
- Use Python by default
- Format code properly
"""

# Memory storage
messages = []

def trim_memory(messages, max_turns=6):
    # Keep system + last N conversations
    return messages[-max_turns:]

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    # Add user input
    messages.append(f"user: {user_input}")

    # Trim memory
    messages = trim_memory(messages)
    prompt = system_prompt + "\n\n" + "\n".join(messages)
    # LLM call
    response = client.generate_content(prompt)

    reply = response.text
    print("\nBot:\n", reply)

    # Save response
    messages.append(f"Bot: {reply}")

with open("chat_history.json", "w") as f:
    json.dump(messages, f)