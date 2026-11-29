import csv
import sys
from pathlib import Path

# Add project root to Python path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage, AIMessage

from shared.config import GROQ_API_KEY, GROQ_MODEL
from shared.prompts import SYSTEM_PROMPT


# Initialize Groq LLM
llm = ChatGroq(
    model=GROQ_MODEL,
    temperature=0.3,
    api_key=GROQ_API_KEY
)


# Create the chat prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "{system_prompt}"),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])


# Create the LangChain pipeline
chain = prompt | llm | StrOutputParser()


# Store conversation history
history = []


def ask_ai(question: str) -> str:
    """Send a customer question to the LangChain chatbot."""

    answer = chain.invoke({
        "system_prompt": SYSTEM_PROMPT,
        "history": history,
        "question": question
    })

    history.append(HumanMessage(content=question))
    history.append(AIMessage(content=answer))

    # Keep the latest 10 messages
    if len(history) > 10:
        del history[:-10]

    return answer


def run_tests(path: str = "Day-3/tests.csv") -> None:
    """Run automated chatbot tests using a CSV file."""

    with open(path, "r", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    passed = 0

    for row in rows:
        question = row["question"]
        expected = row["must_include"]

        try:
            answer = chain.invoke({
                "system_prompt": SYSTEM_PROMPT,
                "history": [],
                "question": question
            })

            success = expected.lower() in answer.lower()

            if success:
                passed += 1
                print(f"PASS | {question}")
            else:
                print(f"FAIL | {question}")
                print(f"Expected: {expected}")
                print(f"Actual: {answer[:150]}")

        except Exception as error:
            print(f"ERROR | {question}: {error}")

    print(f"\nResults: {passed}/{len(rows)} tests passed")


def main():
    print("\nSathemmatalli Sea Foods - LangChain Assistant")
    print("Type 'exit' to end the conversation.\n")

    while True:
        question = input("Customer: ").strip()

        if question.lower() == "exit":
            print("Conversation ended.")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:
            answer = ask_ai(question)
            print("\nAI Assistant:", answer, "\n")

        except Exception as error:
            print("\nSorry, something went wrong:", error, "\n")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        run_tests()
    else:
        main()
