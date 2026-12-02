
# ==========================================
# LESSON 7: SAFE AI AGENT
# Permissions, validation and human approval
# ==========================================

import json


# ==========================================
# 1. DEFINE TOOLS
# ==========================================

def calculate_total(price, quantity):

    if isinstance(price, bool) or not isinstance(price, (int, float)):
        raise ValueError("Price must be a number.")

    if isinstance(quantity, bool) or not isinstance(quantity, int):
        raise ValueError("Quantity must be an integer.")

    if price < 0 or quantity < 0:
        raise ValueError("Values cannot be negative.")

    return price * quantity


def get_order_status(order_id):

    if isinstance(order_id, bool) or not isinstance(order_id, int):
        raise ValueError("Order ID must be an integer.")

    if order_id <= 0:
        raise ValueError("Order ID must be positive.")

    orders = {
        101: "Shipped",
        102: "Processing",
        103: "Delivered"
    }

    return orders.get(order_id, "Order not found")


def cancel_order(order_id):

    if isinstance(order_id, bool) or not isinstance(order_id, int):
        raise ValueError("Order ID must be an integer.")

    if order_id <= 0:
        raise ValueError("Order ID must be positive.")

    print(f"\nCancellation requested for order {order_id}.")

    approval = input("Approve cancellation? (yes/no): ")

    if approval.strip().lower() != "yes":
        return "Cancellation rejected by user."

    # Demonstration only:
    # A real system must also update its order database.
    return f"Order {order_id} cancellation approved."


# ==========================================
# 2. REGISTER AVAILABLE TOOLS
# ==========================================

tool_registry = {

    "calculate_total": calculate_total,

    "get_order_status": get_order_status,

    "cancel_order": cancel_order

}


# ==========================================
# 3. DEFINE AGENT PERMISSIONS
# ==========================================

allowed_tools = {

    "calculate_total",

    "get_order_status",

    "cancel_order"

}


# ==========================================
# 4. EXECUTE TOOLS SAFELY
# ==========================================

def execute_tool(tool_name, arguments):

    print("\nRequested tool:", tool_name)

    # Check permissions
    if tool_name not in allowed_tools:

        return {
            "success": False,
            "error": "Permission denied."
        }

    # Check whether tool exists
    if tool_name not in tool_registry:

        return {
            "success": False,
            "error": "Unknown tool."
        }

    try:

        # Retrieve function
        function = tool_registry[tool_name]

        # Execute function
        result = function(**arguments)

        return {
            "success": True,
            "tool": tool_name,
            "result": result
        }

    except (TypeError, ValueError) as error:

        return {
            "success": False,
            "error": str(error)
        }


# ==========================================
# 5. TEST OUR SAFETY SYSTEM
# ==========================================

test_requests = [

    {
        "name": "get_order_status",
        "arguments": {
            "order_id": 102
        }
    },

    {
        "name": "calculate_total",
        "arguments": {
            "price": 20,
            "quantity": 3
        }
    },

    {
        "name": "calculate_total",
        "arguments": {
            "price": -500,
            "quantity": 3
        }
    },

    {
        "name": "delete_all_customers",
        "arguments": {}
    }

]


# ==========================================
# 6. RUN THE TESTS
# ==========================================

for request in test_requests:

    result = execute_tool(
        request["name"],
        request["arguments"]
    )

    print(json.dumps(result, indent=4))
