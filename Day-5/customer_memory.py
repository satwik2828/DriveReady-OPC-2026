import json
from pathlib import Path

MEMORY_FILE = Path(__file__).with_name("customers.json")


def load_customers():
    if not MEMORY_FILE.exists():
        return {}

    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_customer(customer_id, customer_data):
    customers = load_customers()
    customers[customer_id] = customer_data

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(customers, file, indent=4)


def get_customer(customer_id):
    customers = load_customers()
    return customers.get(customer_id)