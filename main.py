
import json


# ==========================================
# TOOL 1: Calculate the total price
# ==========================================

def calculate_total(price, quantity):

    if price < 0 or quantity < 0:
        raise ValueError("Values cannot be negative.")

    return price * quantity


# ==========================================
# TOOL 2: Check an order's status
# ==========================================

def get_order_status(order_id):

    orders = {
        101: "Shipped",
        102: "Processing",
        103: "Delivered"
    }

    return orders.get(order_id, "Order not found")


# ==========================================
# TOOL 3: Get weather information
# Simulated weather data
# ==========================================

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
# TOOL REGISTRY
# Connect tool names to Python functions
# ==========================================

tool_registry = {
    "calculate_total": calculate_total,
    "get_order_status": get_order_status,
    "get_weather": get_weather
}


# ==========================================
# SIMULATED LLM TOOL REQUEST
# The LLM has selected calculate_total
# ==========================================

tool_call = {
    "name": "calculate_total",
    "arguments": {
        "price": 20,
        "quantity": 3
    }
}


# ==========================================
# TOOL EXECUTION
# ==========================================

tool_name = tool_call["name"]

arguments = tool_call["arguments"]


# Check if the requested tool exists

if tool_name in tool_registry:

    # Retrieve the corresponding Python function
    function = tool_registry[tool_name]

    # Execute the function with its arguments
    result = function(**arguments)

    # Prepare structured tool output
    tool_output = {
        "tool": tool_name,
        "result": result
    }

    print("\n========== TOOL EXECUTION ==========")

    print(json.dumps(tool_output, indent=4))

else:

    print("Unknown tool requested.")
    

# ==========================================
# TEST THE OTHER TOOLS
# ==========================================

print("\n========== OTHER TOOL TESTS ==========")

print("Order status:", get_order_status(102))

print("Weather:", get_weather("Addis Ababa"))
