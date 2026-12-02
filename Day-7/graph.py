
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from tools import save_order
from typing import TypedDict


class BakeryState(TypedDict, total=False):
    customer_message: str
    order: dict
    approved: bool
    reply: str


def sales_support_agent(state: BakeryState):
    """Prepare an order draft for owner approval."""

    order = {
        "customer_message": state["customer_message"],
        "status": "Pending owner approval"
    }

    print("\nSales & Support: Order draft prepared.")

    return {
        "order": order
    }

from langgraph.types import interrupt


def owner_approval(state: BakeryState):
    """Pause the workflow and wait for the owner's decision."""

    decision = interrupt({
        "message": "Owner approval required.",
        "order": state["order"]
    })

    return {
        "approved": decision
    }


def operations_agent(state: BakeryState):
    """Save the order only after owner approval."""

    if state.get("approved") is True:
        save_order(state["order"])

        print("\nOperations: Order approved and saved.")

        return {
            "reply": "Your order has been approved and saved successfully."
        }

    print("\nOperations: Order rejected. Nothing was saved.")

    return {
        "reply": "Sorry, your order was not approved."
    }



def route_after_approval(state: BakeryState):
    if state.get("approved") is True:
        return "operations"

    return "rejection"



def rejection_handler(state: BakeryState):
    """Handle rejected orders without saving them."""

    print("\nOwner rejected the order. Nothing was saved.")

    return {
        "reply": "Sorry, your order was not approved."
    }

def build_graph():
    builder = StateGraph(BakeryState)

    # Register workflow nodes
    builder.add_node("sales", sales_support_agent)
    builder.add_node("owner_approval", owner_approval)
    builder.add_node("operations", operations_agent)
    builder.add_node("rejection", rejection_handler)

    # Connect the workflow
    builder.add_edge(START, "sales")
    builder.add_edge("sales", "owner_approval")

    # Route according to the owner's decision
    builder.add_conditional_edges(
        "owner_approval",
        route_after_approval,
        {
            "operations": "operations",
            "rejection": "rejection"
        }
    )

    builder.add_edge("operations", END)
    builder.add_edge("rejection", END)

    # Enable checkpointing for pause and resume
    checkpointer = InMemorySaver()

    return builder.compile(checkpointer=checkpointer)
