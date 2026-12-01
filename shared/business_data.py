from typing import TypedDict


class SeafoodItem(TypedDict):
    name: str
    price_per_kg: int
    available_quantity_kg: int
    availability: str
BUSINESS_INFO = {
    "business_name": "sathemmatalli Seafoods",
    "location": "Kumbhabhishekam, Kakinada, Andhra Pradesh",
    "business_type": "Seafood sales and supply",
    "languages": ["Telugu", "English", "Hindi"],
    "working_hours": "To be confirmed by vendor",
    "delivery_available": "To be confirmed by vendor",
}

SEAFOOD_INVENTORY: list[SeafoodItem] = [
    {
        "name": "Prawns",
        "price_per_kg": 400,
        "available_quantity_kg": 20,
        "availability": "Available",
    },
    {
        "name": "Crab",
        "price_per_kg": 350,
        "available_quantity_kg": 10,
        "availability": "Available",
    },
    {
        "name": "Rohu Fish",
        "price_per_kg": 220,
        "available_quantity_kg": 15,
        "availability": "Available",
    },
    {
        "name": "Pomfret",
        "price_per_kg": 600,
        "available_quantity_kg": 5,
        "availability": "Available",
    },
]

BUSINESS_POLICIES = {
    "ordering": "Orders must be confirmed by the vendor.",
    "pricing": "Prices are subject to change.",
    "payment": "Payment methods must be confirmed by the vendor.",
    "delivery": "Delivery availability must be confirmed by the vendor.",
}
