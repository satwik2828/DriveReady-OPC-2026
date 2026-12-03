
from team import team
from tools import MENU


def main():
    print("\n===== SWEET CRUMBS HOME BAKERY =====")

    message = input("\nCustomer message: ").strip()

    if not message:
        print("Please enter a message.")
        return

    order = {}

    # Collect structured details for an order
    if any(word in message.lower() for word in
           ["order", "buy", "purchase", "book"]):

        print("\nAvailable Menu:")
        for item, price in MENU.items():
            print(f"{item}: Rs. {price}")

        customer_name = input("\nCustomer name: ").strip()
        item_name = input("Enter item name: ").strip()
        quantity = input("Enter quantity: ").strip()

        matched_item = next(
            (item for item in MENU if item.lower() == item_name.lower()),
            None,
        )

        if not customer_name or not matched_item:
            print("Invalid customer name or menu item.")
            return

        try:
            quantity = int(quantity)
            if quantity <= 0:
                raise ValueError
        except ValueError:
            print("Quantity must be a positive whole number.")
            return

        total = MENU[matched_item] * quantity

        order = {
            "customer_name": customer_name,
            "item": matched_item,
            "quantity": quantity,
            "total": total,
        }

    initial_state = {
        "message": message,
        "reply": "",
        "order": order,
        "approved": False,
        "invoice": "",
        "post": "",
        "done": [],
        "next": "",
    }

    print("\nAI Workforce is starting...\n")

    try:
        result = team.invoke(
            initial_state,
            config={"recursion_limit": 10},
        )

        print("\n===== WORKFLOW RESULT =====")

        if result.get("invoice"):
            print("\n", result["invoice"])

        elif result.get("post"):
            print("\nMarketing Draft:", result["post"])

        elif result.get("reply"):
            print("\nReply:", result["reply"])

        if (
            result.get("approved") is False
            and "owner_approval" in result.get("done", [])
        ):
            print("\nOwner rejected the order. Nothing was saved.")

        print("\nAgents completed:", result.get("done", []))

    except Exception as error:
        print("\nWorkflow error:", error)


if __name__ == "__main__":
    main()
