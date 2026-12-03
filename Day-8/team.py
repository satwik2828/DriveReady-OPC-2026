from datetime import datetime
from pathlib import Path
LOG_FILE = Path(__file__).parent / "team.log"


def log_event(agent: str, action: str):
    """Record agent activities in team.log."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {agent}: {action}\n")

from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from agents import (
    marketing_agent,
    sales_agent,
    owner_approval_agent,
    operations_agent,
)


class TeamState(TypedDict):
    message: str
    reply: str
    order: dict
    approved: bool
    invoice: str
    post: str
    done: list
    next: str


def supervisor(state: TeamState):
    """Coordinate the agents and decide the next step."""

    done = state["done"]
    message = state["message"].lower()

    if state.get("approved") and "operations" not in done:
        return {"next": "operations"}

    if "owner_approval" in done:
        return {"next": "end"}

    if "sales" in done and state.get("order"):
        return {"next": "owner_approval"}

    if any(word in message for word in
           ["offer", "festival", "promotion", "post", "menu"]):
        return {"next": "marketing"}

    if "sales" not in done:
        return {"next": "sales"}

    return {"next": "end"}


def marketing_node(state: TeamState):
    post = marketing_agent(state["message"])

    return {
        "post": post,
        "reply": "Marketing draft prepared for owner review.",
        "done": state["done"] + ["marketing"],
    }
log_event("Marketing", "Promotional draft prepared")

def sales_node(state: TeamState):
    reply = sales_agent(state["message"])

    return {
        "reply": reply,
        "done": state["done"] + ["sales"],
    }
log_event("Sales", "Customer enquiry handled")

def approval_node(state: TeamState):
    approved = owner_approval_agent(state["order"])
    log_event(
    "Owner Approval",
    "Order approved" if approved else "Order rejected"
)
    return {
        "approved": approved,
        "done": state["done"] + ["owner_approval"],
    }


def operations_node(state: TeamState):
    invoice = operations_agent({
        **state["order"],
        "approved": state["approved"],
    })
    log_event("Operations", "Approved order processed and invoice generated")
    return {
        "invoice": invoice,
        "reply": invoice,
        "done": state["done"] + ["operations"],
    }


def route_next(state: TeamState):
    return state["next"]


builder = StateGraph(TeamState)

builder.add_node("supervisor", supervisor)
builder.add_node("marketing", marketing_node)
builder.add_node("sales", sales_node)
builder.add_node("owner_approval", approval_node)
builder.add_node("operations", operations_node)

builder.add_edge(START, "supervisor")

builder.add_conditional_edges(
    "supervisor",
    route_next,
    {
        "marketing": "marketing",
        "sales": "sales",
        "owner_approval": "owner_approval",
        "operations": "operations",
        "end": END,
    },
)

builder.add_edge("marketing", END)
builder.add_edge("sales", "supervisor")
builder.add_edge("owner_approval", "supervisor")
builder.add_edge("operations", END)

team = builder.compile()
