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



def ask_ai(question):
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        temperature=0.2,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question}
        ]
    )

    print("\n--- Token Usage ---")
    print("Input tokens:", response.usage.prompt_tokens)
    print("Output tokens:", response.usage.completion_tokens)
    print("Total tokens:", response.usage.total_tokens)

    return response.choices[0].message.content



if __name__ == "__main__":
    question = input("Customer: ")

    answer = ask_ai(question)

    print("\nAI Assistant:")
    print(answer)
