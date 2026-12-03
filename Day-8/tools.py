
import csv
from datetime import datetime
from pathlib import Path

from langchain_core.tools import tool


# Demo bakery menu
MENU = {
    "Chocolate Cake": 500,
    "Vanilla Cake": 450,
    "Cupcake": 80,
    "Brownie": 100,
}

ORDERS_FILE = Path(__file__).parent / "data" / "orders.csv"


@tool
def get_price(item_name: str) -> str:
    """Get the price of a bakery item."""
    for item, price in MENU.items():
        if item.lower() == item_name.lower():
            return f"{item} costs Rs. {price}."

    return f"{item_name} is not available in the current menu."


@tool
def is_open() -> str:
    """Check the bakery's demo working hours."""
    return "Sweet Crumbs is open from 10 AM to 8 PM (demo hours)."


@tool
def search_faq(question: str) -> str:
    """Answer common bakery questions using the demo FAQ knowledge."""
    faqs = {
        "delivery": "Delivery availability must be confirmed by the bakery owner.",
        "payment": "Accepted payment methods must be confirmed by the bakery owner.",
        "location": "Please contact the bakery owner for the exact location.",
        "custom cake": "Custom cake requests require confirmation from the bakery owner.",
    }

    for keyword, answer in faqs.items():
        if keyword in question.lower():
            return answer

    return "I don't have that information. Please confirm with the bakery owner."


@tool
def save_order(order: dict) -> str:
    """Save an order after the owner has approved it."""
    if not order.get("approved", False):
        return "Order not saved because owner approval is missing."

    ORDERS_FILE.parent.mkdir(parents=True, exist_ok=True)

    file_exists = ORDERS_FILE.exists()

    with open(ORDERS_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "customer_name",
                "item",
                "quantity",
                "total",
                "saved_at",
            ],
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "customer_name": order.get("customer_name", ""),
            "item": order.get("item", ""),
            "quantity": order.get("quantity", ""),
            "total": order.get("total", ""),
            "saved_at": datetime.now().isoformat(timespec="seconds"),
        })

    return "Approved order saved successfully."
