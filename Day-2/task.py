import sys
from openai import OpenAI
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))
from shared.config import GROQ_API_KEY, GROQ_MODEL
from shared.prompts import SYSTEM_PROMPT

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

# Store conversation history
conversation = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

# Keep only the latest 5 exchanges
MAX_HISTORY_MESSAGES = 10


def ask_ai(question):
    conversation.append({
        "role": "user",
        "content": question
    })

    print("Messages sent to AI:", len(conversation))
    try:
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            temperature=0.2,
            messages=conversation
        )

        answer = response.choices[0].message.content

        conversation.append({
            "role": "assistant",
            "content": answer
        })

        # Retain the system prompt and recent messages
        if len(conversation) > MAX_HISTORY_MESSAGES + 1:
            conversation[:] = [
                conversation[0]
            ] + conversation[-MAX_HISTORY_MESSAGES:]

        return answer

    except Exception as error:
        conversation.pop()
        print("API Error:", error)
        return "Sorry, something went wrong. Please try again."


if __name__ == "__main__":
    print("Sathemmatalli Sea Foods AI Assistant")
    print("Type 'exit' to end the conversation.\n")

    while True:
        question = input("Customer: ")

        if question.lower().strip() == "exit":
            print("Conversation ended.")
            break

        answer = ask_ai(question)
        print("\nAI Assistant:", answer, "\n")
        
