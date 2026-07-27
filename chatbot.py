import os
from google import genai

# --- Configuration ---
# Option 1: Put your API key directly (quick for testing)
API_KEY = "YOUR_API_KEY_HERE"          # ← replace with your real key

# Option 2 (recommended): use environment variable
# export GEMINI_API_KEY="your_key_here"
# API_KEY = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)

# Choose a model (gemini-3.6-flash is a great default in 2026)
MODEL = "gemini-3.6-flash"

# Create a chat session (it automatically remembers conversation history)
chat = client.chats.create(model=MODEL)

print("Gemini Chatbot is ready!")
print("Type your message and press Enter. Type 'quit', 'exit' or 'bye' to stop.\n")

while True:
    user_input = input("You: ").strip()

    if user_input.lower() in {"quit", "exit", "bye"}:
        print("Bot: Goodbye! 👋")
        break

    if not user_input:
        continue

    try:
        response = chat.send_message(user_input)
        print(f"Bot: {response.text}\n")
    except Exception as e:
        print(f"Error: {e}\n")