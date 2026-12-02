
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from graph import build_graph
from langgraph.types import Command


if __name__ == "__main__":
    graph = build_graph()

    config = {
        "configurable": {
            "thread_id": "bakery-order-001"
        }
    }

    # Start the workflow
    result = graph.invoke(
        {
            "customer_message": "I want to order a chocolate cake."
        },
        config=config
    )

    print("\nPending order:", result["order"])

    # Get owner decision
    decision = input("\nOwner, approve this order? (yes/no): ")

    # Resume the paused workflow
    result = graph.invoke(
        Command(resume=decision.lower() == "yes"),
        config=config
    )

    print("\nFinal response:", result["reply"])
