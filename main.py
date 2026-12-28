
import os
from groq import Groq

# -------------------------
# CONFIGURATION
# -------------------------

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY")
)

# -------------------------
# JARVIS PERSONALITY
# -------------------------

SYSTEM_PROMPT = """
Du är JARVIS, en intelligent personlig AI-assistent.

Du kommunicerar på svenska.
Du är lugn, professionell, hjälpsam och lite humoristisk.
Du svarar tydligt och försöker alltid hjälpa användaren.

Du ska uppträda som en personlig assistent,
inte som en vanlig chatbot.
"""

# -------------------------
# AI FUNCTION
# -------------------------

def ask_jarvis(message):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": message}
        ]
    )

    return response.choices[0].message.content


# -------------------------
# MAIN PROGRAM
# -------------------------

print("=" * 35)
print("       J.A.R.V.I.S")
print("  Personal AI Assistant")
print("=" * 35)

print("\nJARVIS: God dag! Hur kan jag hjälpa dig?")
print("Skriv 'exit' för att avsluta.\n")

while True:

    user_input = input("Du: ")

    if user_input.lower() == "exit":
        print("\nJARVIS: Självklart. Vi hörs!")
        break

    if not user_input.strip():
        continue

    try:
        answer = ask_jarvis(user_input)
        print("\nJARVIS:", answer, "\n")

    except Exception as error:
        print("\nJARVIS: Ett fel uppstod.")
        print("Tekniskt fel:", error, "\n")
