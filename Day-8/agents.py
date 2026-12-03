from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage

from tools import get_price, is_open, search_faq, save_order
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from tools import get_price, is_open, search_faq, save_order,MENU


llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
)


def call_agent(system_prompt: str, message: str) -> str:
    """Send a task to the LLM and return its response."""
    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=message),
    ])
    return response.content


def marketing_agent(message: str) -> str:
    """Draft a promotional post for owner review."""
    return call_agent(
        "You are the Marketing Agent for Sweet Crumbs Home Bakery. "
        "Draft attractive promotional posts using only the information provided. "
        "Never invent prices, discounts, or offers. Do not publish anything.",
        message,
    )



def sales_agent(message: str) -> str:
    """Handle customer enquiries using bakery tools."""

    question = message.lower()

    # Check FAQ-related questions first
    faq_keywords = [
        "payment", "delivery", "location",
        "custom cake", "custom order",
    ]

    if any(word in question for word in faq_keywords):
        return search_faq.invoke({"question": message})

    # Check price-related questions
    if "price" in question or "cost" in question:
        return call_agent(
            "You are the Sales Agent. Never invent prices. "
            "Use only the bakery menu information provided.",
            message + "\nMenu: " + str(MENU),
        )

    # Check working hours
    if "open" in question or "timing" in question or "hours" in question:
        return is_open.invoke({})

    return call_agent(
        "You are the Sales and Support Agent for Sweet Crumbs Home Bakery. "
        "Never invent prices, payment methods, delivery policies or offers. "
        "If information is unavailable, ask the owner for confirmation. "
        "Never claim an order is confirmed or saved.",
        message,
    )


def owner_approval_agent(order: dict) -> bool:
    """Return whether the owner approved the order."""
    decision = input(
        f"\nOwner approval required for this order:\n{order}\n"
        "Approve this order? (yes/no): "
    ).strip().lower()

    return decision in ("yes", "y")


def operations_agent(order: dict) -> str:
    """Save an approved order and generate its invoice."""
    if not order.get("approved", False):
        return "Order rejected or not approved. Nothing was saved."

    result = save_order.invoke({"order": order})

    if "successfully" not in result.lower():
        return result

    total = order.get("total", 0)

    return (
        "INVOICE\n"
        "----------------------\n"
        f"Customer: {order.get('customer_name', 'Not provided')}\n"
        f"Item: {order.get('item', 'Not provided')}\n"
        f"Quantity: {order.get('quantity', 0)}\n"
        f"Total: Rs. {total}\n"
        "----------------------\n"
        "Order saved successfully."
    )
