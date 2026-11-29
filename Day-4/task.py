import sys
from pathlib import Path

# Add project root to Python path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from shared.config import GROQ_API_KEY, GROQ_MODEL
from shared.prompts import SYSTEM_PROMPT
from langchain.tools import tool
from shared.business_data import SEAFOOD_INVENTORY


@tool
def get_price(seafood_name: str) -> str:
    """Get the price per kilogram of a seafood item from the business inventory."""

    for item in SEAFOOD_INVENTORY:
        if item["name"].lower() == seafood_name.strip().lower():
            return f'{item["name"]} costs ₹{item["price_per_kg"]} per kg.'

    return f"{seafood_name} is not listed in the inventory. Please confirm its price with the vendor."
@tool
def check_stock(seafood_name: str) -> str:
    """Check the available stock quantity of a seafood item in the inventory."""

    for item in SEAFOOD_INVENTORY:
        if item["name"].lower() == seafood_name.strip().lower():
            return (
                f'{item["name"]}: '
                f'{item["available_quantity_kg"]} kg available.'
            )

    return f"{seafood_name} is not listed in the inventory. Please confirm availability with the vendor."
@tool
def calculate_total(seafood_name: str, quantity_kg: float) -> str:
    """Calculate the total price for a seafood item based on its inventory price and requested quantity."""

    if quantity_kg <= 0:
        return "Quantity must be greater than zero."

    for item in SEAFOOD_INVENTORY:
        if item["name"].lower() == seafood_name.strip().lower():
            total = item["price_per_kg"] * quantity_kg

            return (
                f"{quantity_kg} kg of {item['name']} "
                f"costs ₹{total:.2f}."
            )

    return f"{seafood_name} is not listed in the inventory. Please confirm its price with the vendor."

# Initialize Groq LLM
llm = ChatGroq(
    model=GROQ_MODEL,
    temperature=0.3,
    api_key=GROQ_API_KEY,
    max_retries=3
)

# Register tools with the AI agent
tools = [
    get_price,
    check_stock,
    calculate_total
]

# Create the AI agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=(
        SYSTEM_PROMPT
        + "\n\nUse get_price for prices, check_stock for availability, "
          "and calculate_total for cost calculations. "
          "Never invent inventory information or claim that an order "
          "has been placed or confirmed."
    )
)

print("Sathemmatalli Sea Foods AI Agent initialized successfully!")

def main():
    print("\nSathemmatalli Sea Foods - AI Agent")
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
            result = agent.invoke({
                "messages": [
                    {"role": "user", "content": question}
                ]
            })

            print("\nAI Assistant:", result["messages"][-1].content, "\n")

        except Exception as error:
            print("\nSorry, something went wrong. Please try again later.")
            print("Error:", error, "\n")


if __name__ == "__main__":
    main()