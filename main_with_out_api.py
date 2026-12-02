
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
# 2. CREATE TOOL REGISTRY
# ==========================================

tool_registry = {
    "calculate_total": calculate_total,
    "get_order_status": get_order_status,
    "get_weather": get_weather
}


# ==========================================
# 3. SIMULATE LLM TOOL REQUESTS
# ==========================================

# Normally, the LLM would decide these tools.
# For now, we manually simulate its decisions.

tool_calls = [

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
        "name": "get_weather",
        "arguments": {
            "city": "Addis Ababa"
        }
    }

]


# ==========================================
# 4. EXECUTE MULTIPLE TOOLS
# ==========================================

tool_results = []

for tool_call in tool_calls:

    tool_name = tool_call["name"]

    arguments = tool_call["arguments"]

    print(f"\nExecuting tool: {tool_name}")

    # Check whether the tool exists
    if tool_name not in tool_registry:

        print("Unknown tool:", tool_name)
        continue

    try:

        # Get the Python function
        function = tool_registry[tool_name]

        # Execute the function
        result = function(**arguments)

        # Save the result
        tool_results.append({
            "tool": tool_name,
            "result": result
        })

        print("Result:", result)

    except (TypeError, ValueError) as error:

        print("Tool execution error:", error)


# ==========================================
# 5. COMBINE THE RESULTS
# ==========================================

print("\n========== FINAL TOOL RESULTS ==========")

print(json.dumps(tool_results, indent=4))


# ==========================================
# 6. SIMULATED AGENT RESPONSE
# ==========================================

print("\n========== AGENT RESPONSE ==========")

print("Your order is currently processing.")
print("The total cost for 3 products is $60.")
print("The weather in Addis Ababa is sunny, 22°C.")
