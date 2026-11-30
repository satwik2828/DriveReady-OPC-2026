
import sys
from pathlib import Path

# Add project root to Python path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver
from langchain.tools import tool

from shared.config import GROQ_API_KEY, GROQ_MODEL
from shared.prompts import SYSTEM_PROMPT
from shared.business_data import SEAFOOD_INVENTORY

# Import RAG FAQ search tool
from rag import search_faq


@tool
def get_price(seafood_name: str) -> str:
    """Get the price per kilogram of a seafood item."""

    for item in SEAFOOD_INVENTORY:
        if item["name"].lower() == seafood_name.strip().lower():
            return f'{item["name"]} costs ₹{item["price_per_kg"]} per kg.'

    return f"{seafood_name} is not listed. Please confirm with the vendor."


@tool
def check_stock(seafood_name: str) -> str:
    """Check available stock quantity."""

    for item in SEAFOOD_INVENTORY:
        if item["name"].lower() == seafood_name.strip().lower():
            return f'{item["name"]}: {item["available_quantity_kg"]} kg available.'

    return f"{seafood_name} is not listed. Please confirm with the vendor."


@tool
def calculate_total(seafood_name: str, quantity_kg: float) -> str:
    """Calculate total price based on quantity."""

    if quantity_kg <= 0:
        return "Quantity must be greater than zero."

    for item in SEAFOOD_INVENTORY:
        if item["name"].lower() == seafood_name.strip().lower():
            total = item["price_per_kg"] * quantity_kg
            return f"{quantity_kg} kg of {item['name']} costs ₹{total:.2f}."

    return f"{seafood_name} is not listed. Please confirm with the vendor."


llm = ChatGroq(
    model=GROQ_MODEL,
    temperature=0.3,
    api_key=GROQ_API_KEY,
    max_retries=3
)

# Register all four tools
tools = [
    get_price,
    check_stock,
    calculate_total,
    search_faq
]

# Create a memory checkpointer
memory = InMemorySaver()

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=(
        SYSTEM_PROMPT
        + "\n\n"
        "Tool usage instructions:\n"
        "- Use get_price for seafood prices.\n"
        "- Use check_stock for stock availability.\n"
        "- Use calculate_total for cost calculations.\n"
        "- Use search_faq for business policies and general FAQ questions "
        "such as payment methods, delivery, working hours, and ordering rules.\n"
        "- Answer FAQ questions using only the retrieved information.\n"
        "- If information is unavailable or requires vendor confirmation, "
        "clearly tell the customer to confirm with the vendor.\n"
        "- Do not use FAQ results as a substitute for current prices or stock."
    ),
    checkpointer=memory
)

print("Sathemmatalli Sea Foods AI Agent with conversation memory and RAG initialized!")


def main():
    print("\nSathemmatalli Sea Foods - AI Agent")
    print("Type 'exit' to end the conversation.\n")

    config = {
        "configurable": {
            "thread_id": "customer_102"
        }
    }

    while True:
        question = input("Customer: ").strip()

        if question.lower() == "exit":
            print("Conversation ended.")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:
            result = agent.invoke(
                {
                    "messages": [
                        {"role": "user", "content": question}
                    ]
                },
                config=config
            )

            print("\nAI Assistant:", result["messages"][-1].content, "\n")

        except Exception as error:
            print("\nSorry, something went wrong. Please try again later.")
            print("Error:", error, "\n")


if __name__ == "__main__":
    main()
