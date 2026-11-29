from pydantic import BaseModel, Field, field_validator

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from shared.business_data import SEAFOOD_INVENTORY


class SeafoodOrder(BaseModel):
    customer_name: str = Field(min_length=2)
    seafood_name: str = Field(min_length=2)
    quantity_kg: float = Field(gt=0)

    @field_validator("seafood_name")
    @classmethod
    def validate_seafood(cls, value):
        valid_items = [
            item["name"].lower()
            for item in SEAFOOD_INVENTORY
        ]

        if value.strip().lower() not in valid_items:
            raise ValueError("Seafood item is not in the inventory.")

        return value.strip()