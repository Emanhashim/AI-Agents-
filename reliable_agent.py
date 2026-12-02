
import logging

# ==========================================
# 1. LOGGING
# ==========================================

logging.basicConfig(
    filename="agent.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ==========================================
# 2. MOCK DATA
# ==========================================

orders = {
    101: "Shipped",
    102: "Processing",
    103: "Delivered"
}

# ==========================================
# 3. TOOLS
# ==========================================

def get_order_status(order_id):

    if not isinstance(order_id, int) or isinstance(order_id, bool):
        raise ValueError("Order ID must be an integer.")

    if order_id not in orders:
        raise ValueError("Order does not exist.")

    return orders[order_id]


def calculate_total(price, quantity):

    if not isinstance(price, (int, float)) or isinstance(price, bool):
        raise ValueError("Price must be numeric.")

    if not isinstance(quantity, int) or isinstance(quantity, bool):
        raise ValueError("Quantity must be an integer.")

    if price < 0 or quantity <= 0:
        raise ValueError("Invalid price or quantity.")

    return price * quantity


# ==========================================
# 4. TOOL REGISTRY
# ==========================================

tool_registry = {
    "get_order_status": get_order_status,
    "calculate_total": calculate_total
}


# ==========================================
# 5. SAFE TOOL EXECUTION
# ==========================================

def execute_tool(tool_name, arguments):

    if tool_name not in tool_registry:

        logging.warning("Unknown tool requested: %s", tool_name)

        return {
            "success": False,
            "error": "Unknown tool."
        }

    try:

        function = tool_registry[tool_name]

        result = function(**arguments)

        logging.info("Tool executed: %s", tool_name)

        return {
            "success": True,
            "result": result
        }

    except (ValueError, TypeError) as error:

        logging.warning("Invalid tool input: %s", error)

        return {
            "success": False,
            "error": str(error)
        }

    except Exception:

        logging.exception("Unexpected tool failure")

        return {
            "success": False,
            "error": "An internal error occurred."
        }


# ==========================================
# 6. AGENT CONTROL LOOP
# ==========================================

def run_agent():

    print("\nRELIABLE AI AGENT STARTED")

    # Simulated decisions from an LLM.
    # These are NOT real LLM-generated decisions yet.

    decisions = [

        {
            "type": "tool_call",
            "tool": "get_order_status",
            "arguments": {"order_id": 102}
        },

        {
            "type": "tool_call",
            "tool": "calculate_total",
            "arguments": {"price": 20, "quantity": 3}
        },

        {
            "type": "final_answer",
            "message": "Your order is processing. Your total is $60."
        }
    ]

    MAX_STEPS = 5

    step = 0

    while step < MAX_STEPS:

        if not decisions:
            print("Agent stopped: No more decisions.")
            break

        step += 1

        print(f"\nAgent step: {step}")

        decision = decisions.pop(0)

        if decision["type"] == "tool_call":

            tool_name = decision["tool"]

            arguments = decision["arguments"]

            print(f"Calling tool: {tool_name}")

            result = execute_tool(tool_name, arguments)

            print("Tool result:", result)

            if not result["success"]:
                print("Agent stopped because tool execution failed.")
                break

        elif decision["type"] == "final_answer":

            print("\nFINAL ANSWER:")
            print(decision["message"])

            break

        else:

            print("Unknown agent decision. Stopping.")
            break

    else:

        print("Maximum agent steps reached.")

    print("\nAgent finished.")


# ==========================================
# 7. START APPLICATION
# ==========================================

if __name__ == "__main__":
    run_agent()
