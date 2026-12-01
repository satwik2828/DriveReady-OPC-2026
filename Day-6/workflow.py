
import sys
import re
from pathlib import Path
from typing_extensions import TypedDict
from typing import Any, cast
from langchain_groq import ChatGroq
from langchain.tools import tool
from langgraph.graph import StateGraph, START, END

# --------------------------------------------------
# 1. Configure project paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / "Day-5"))

# --------------------------------------------------
# 2. Import project resources
# --------------------------------------------------

from shared.config import GROQ_API_KEY, GROQ_MODEL
from shared.prompts import SYSTEM_PROMPT
from shared.business_data import SEAFOOD_INVENTORY
from rag import search_faq

# --------------------------------------------------
# 3. Initialize Groq LLM
# --------------------------------------------------

llm = ChatGroq(
    model=GROQ_MODEL,
    api_key=GROQ_API_KEY,
    temperature=0
)

# --------------------------------------------------
# 4. Define workflow state
# --------------------------------------------------

class SeafoodState(TypedDict):
    message: str
    intent: str
    reply: str


# --------------------------------------------------
# 5. Define seafood tools
# --------------------------------------------------

@tool
def get_price(seafood_name: str) -> str:
    """Get the price per kilogram of a seafood item."""

    for item in SEAFOOD_INVENTORY:
        if item["name"].lower() == seafood_name.strip().lower():
            return (
                f'{item["name"]} costs '
                f'₹{item["price_per_kg"]} per kg.'
            )

    return f"{seafood_name} is not listed. Please confirm with the vendor."


@tool
def check_stock(seafood_name: str) -> str:
    """Check available stock quantity."""

    for item in SEAFOOD_INVENTORY:
        if item["name"].lower() == seafood_name.strip().lower():
            return (
                f'{item["name"]}: '
                f'{item["available_quantity_kg"]} kg available.'
            )

    return f"{seafood_name} is not listed. Please confirm with the vendor."


@tool
def calculate_total(seafood_name: str, quantity_kg: float) -> str:
    """Calculate the total price of a seafood item."""

    if quantity_kg <= 0:
        return "Quantity must be greater than zero."

    for item in SEAFOOD_INVENTORY:
        if item["name"].lower() == seafood_name.strip().lower():
            total = item["price_per_kg"] * quantity_kg

            return (
                f'{quantity_kg} kg of {item["name"]} '
                f'costs ₹{total:.2f}.'
            )

    return f"{seafood_name} is not listed. Please confirm with the vendor."


# --------------------------------------------------
# 6. Classify customer intent
# --------------------------------------------------

def classify(state: SeafoodState) -> dict:

    message = state["message"].lower()

    order_keywords = [
        "order", "buy", "purchase",
        "want to buy", "place an order"
    ]

    faq_keywords = [
        "price", "cost", "payment",
        "stock", "available", "availability",
        "timing", "delivery", "policy",
        "location", "hours", "method"
    ]

    if any(word in message for word in order_keywords):
        return {"intent": "order"}

    if any(word in message for word in faq_keywords):
        return {"intent": "faq"}

    return {"intent": "other"}


# --------------------------------------------------
# 7. FAQ Agent using RAG
# --------------------------------------------------

def answer_faq(state: SeafoodState) -> dict:

    # Retrieve relevant FAQ information
    retrieved_faqs = search_faq.invoke({
        "question": state["message"]
    })

    faq_context = "\n".join(retrieved_faqs)

    # Generate an answer using retrieved information
    response = llm.invoke([
        (
            "system",
            SYSTEM_PROMPT
            + """
You are the FAQ assistant for Sathemmatalli Sea Foods.

Answer the customer using ONLY the retrieved FAQ information.

Rules:
- Never invent payment methods or business policies.
- Never use general knowledge to fill missing information.
- If the retrieved information does not answer the question,
  ask the customer to confirm with the vendor.
- Keep your answer concise.
"""
        ),
        (
            "human",
            f"""
Customer question:
{state["message"]}

Retrieved FAQ information:
{faq_context}
"""
        )
    ])

    return {"reply": response.content}


# --------------------------------------------------
# 8. Order Agent
# --------------------------------------------------

def take_order(state: SeafoodState) -> dict:

    message = state["message"].lower()

    # Find seafood item in inventory
    selected_item = None

    for item in SEAFOOD_INVENTORY:
        if item["name"].lower() in message:
            selected_item = item
            break

    if selected_item is None:
        return {
            "reply": "Which seafood item would you like to order?"
        }

    seafood_name = selected_item["name"]

    # Extract quantity from customer message
    quantity_match = re.search(
        r"(\d+(?:\.\d+)?)\s*(?:kg|kgs|kilograms?)\b",
        message
    )

    # Get price and stock
    price = get_price.invoke({
        "seafood_name": seafood_name
    })

    stock = check_stock.invoke({
        "seafood_name": seafood_name
    })

    if quantity_match is None:
        return {
            "reply": (
                f"{price}\n{stock}\n"
                "How many kilograms would you like?"
            )
        }

    quantity = float(quantity_match.group(1))

    if quantity <= 0:
        return {
            "reply": "Please provide a quantity greater than zero."
        }

    available_quantity = selected_item["available_quantity_kg"]

    if quantity > available_quantity:
        return {
            "reply": (
                f"Sorry, only {available_quantity} kg of "
                f"{seafood_name} is currently listed as available.\n"
                "Please confirm availability with the vendor."
            )
        }

    total = calculate_total.invoke({
        "seafood_name": seafood_name,
        "quantity_kg": quantity
    })

    return {
        "reply": (
            f"{price}\n"
            f"{stock}\n"
            f"{total}\n"
            "This is only a cost calculation. "
            "Your order is not placed or confirmed. "
            "Please contact the vendor for confirmation."
        )
    }


# --------------------------------------------------
# 9. Handle other messages
# --------------------------------------------------

def other(state: SeafoodState) -> dict:

    return {
        "reply": (
            "Hello! Welcome to Sathemmatalli Sea Foods.\n"
            "I can help with seafood prices, availability, "
            "orders and business information."
        )
    }


# --------------------------------------------------
# 10. Define routing function
# --------------------------------------------------

def route(state: SeafoodState) -> str:
    return state["intent"]


# --------------------------------------------------
# 11. Build LangGraph workflow
# --------------------------------------------------

workflow = StateGraph(cast(Any,SeafoodState))

workflow.add_node("classify", classify)
workflow.add_node("answer_faq", answer_faq)
workflow.add_node("take_order", take_order)
workflow.add_node("other", other)

workflow.add_edge(START, "classify")

workflow.add_conditional_edges(
    "classify",
    route,
    {
        "faq": "answer_faq",
        "order": "take_order",
        "other": "other"
    }
)

workflow.add_edge("answer_faq", END)
workflow.add_edge("take_order", END)
workflow.add_edge("other", END)

app = workflow.compile()

print("Seafood LangGraph workflow compiled successfully!")


# --------------------------------------------------
# 12. Visualize workflow
# --------------------------------------------------

try:

    graph_image = app.get_graph().draw_mermaid_png()

    image_path = Path(__file__).with_name(
        "seafood_workflow.png"
    )

    image_path.write_bytes(graph_image)

    print(f"Workflow diagram saved at: {image_path}")

except Exception as error:
    print("Graph visualization unavailable:", error)


# --------------------------------------------------
# 13. Run chatbot
# --------------------------------------------------

def main():

    print("\nSathemmatalli Sea Foods - LangGraph Workflow")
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

            result = app.invoke({
                "message": question
            })

            print("\nDetected Intent:", result["intent"])
            print("AI Assistant:", result["reply"], "\n")

        except Exception as error:
            print("\nSomething went wrong:", error, "\n")


if __name__ == "__main__":
    main()
