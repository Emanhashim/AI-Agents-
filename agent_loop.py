
# ==========================================
# LESSON 5: BUILDING AN AGENT CONTROL LOOP
# ==========================================

import json


# ==========================================
# 1. DEFINE OUR TOOLS
# ==========================================

def calculate_total(price, quantity):

    if price < 0 or quantity < 0:
        raise ValueError("Values cannot be negative.")

    return price * quantity


def get_order_status(order_id):

    orders = {
        101: "Shipped",
        102: "Processing",
        103: "Delivered"
    }

    return orders.get(order_id, "Order not found")


def get_weather(city):

    weather_data = {
        "addis ababa": "Sunny, 22°C",
        "abu dhabi": "Hot, 32°C",
        "london": "Cloudy, 14°C"
    }

    return weather_data.get(
        city.lower(),
        "Weather information unavailable"
    )


# ==========================================
# 2. REGISTER OUR TOOLS
# ==========================================

tool_registry = {

    "calculate_total": calculate_total,

    "get_order_status": get_order_status,

    "get_weather": get_weather

}


# ==========================================
# 3. SIMULATE LLM DECISIONS
# ==========================================

# These represent decisions that an LLM
# would normally make during a conversation.

llm_decisions = [

    {
        "type": "tool_call",
        "name": "get_order_status",
        "arguments": {
            "order_id": 102
        }
    },

    {
        "type": "tool_call",
        "name": "calculate_total",
        "arguments": {
            "price": 20,
            "quantity": 3
        }
    },

    {
        "type": "final_answer",
        "content": "Your order is processing. "
                   "The total cost is $60."
    }

]


# ==========================================
# 4. CREATE THE AGENT LOOP
# ==========================================

def run_agent():

    print("AI AGENT STARTED")

    # Store all tool results
    memory = []

    # Start the loop
    while True:

        print("\nAgent is deciding what to do...")

        # Simulate the next LLM decision
        if not llm_decisions:

            print("No more simulated decisions.")
            break

        decision = llm_decisions.pop(0)

        # ==================================
        # CHECK IF THE LLM WANTS A TOOL
        # ==================================

        if decision["type"] == "tool_call":

            tool_name = decision["name"]

            arguments = decision["arguments"]

            print("\nTool requested:", tool_name)

            # Check if the requested tool exists
            if tool_name not in tool_registry:

                print("Unknown tool requested.")
                break

            try:

                # Find the Python function
                function = tool_registry[tool_name]

                # Execute the function
                result = function(**arguments)

                # Store the result
                tool_result = {
                    "tool": tool_name,
                    "result": result
                }

                memory.append(tool_result)

                print("Tool result:", result)

                # Continue the loop
                continue

            except (TypeError, ValueError) as error:

                print("Tool execution error:", error)
                break

        # ==================================
        # CHECK IF THE LLM HAS FINISHED
        # ==================================

        elif decision["type"] == "final_answer":

            print("\n========== FINAL ANSWER ==========")

            print(decision["content"])

            break

        else:

            print("Unknown decision type.")
            break

    # ==================================
    # DISPLAY AGENT MEMORY
    # ==================================

    print("\n========== TOOL HISTORY ==========")

    print(json.dumps(memory, indent=4))


# ==========================================
# 5. RUN THE AGENT
# ==========================================

run_agent()
