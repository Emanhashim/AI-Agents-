
# ==========================================
# LESSON 9: MULTI-STEP AI AGENT WORKFLOW
# ==========================================

import json


# ==========================================
# 1. MOCK BUSINESS DATA
# ==========================================

inventory = {
    "laptop": 10,
    "phone": 5,
    "tablet": 0
}

product_prices = {
    "laptop": 800,
    "phone": 500,
    "tablet": 300
}

customer_balance = 3000


# ==========================================
# 2. DEFINE AGENT TOOLS
# ==========================================

# TOOL 1: CHECK PRODUCT AVAILABILITY

def check_inventory(product, quantity):

    available = inventory.get(product.lower(), 0)

    if quantity <= 0:
        raise ValueError("Quantity must be positive.")

    return {
        "product": product,
        "requested_quantity": quantity,
        "available_quantity": available,
        "in_stock": available >= quantity
    }


# TOOL 2: GET PRODUCT PRICE

def get_product_price(product):

    price = product_prices.get(product.lower())

    if price is None:
        raise ValueError("Product not found.")

    return price


# TOOL 3: CALCULATE TOTAL

def calculate_total(price, quantity):

    if price < 0 or quantity <= 0:
        raise ValueError("Invalid price or quantity.")

    return price * quantity


# TOOL 4: CHECK CUSTOMER BALANCE

def check_balance(total):

    if total < 0:
        raise ValueError("Invalid total.")

    return {
        "available_balance": customer_balance,
        "required_amount": total,
        "sufficient_balance": customer_balance >= total
    }


# ==========================================
# 3. REGISTER TOOLS
# ==========================================

tool_registry = {

    "check_inventory": check_inventory,

    "get_product_price": get_product_price,

    "calculate_total": calculate_total,

    "check_balance": check_balance

}


# ==========================================
# 4. CREATE AGENT STATE
# ==========================================

agent_state = {

    "product": "laptop",

    "quantity": 3,

    "inventory_checked": False,

    "price_retrieved": False,

    "total_calculated": False,

    "balance_checked": False,

    "status": "in_progress",

    "results": {}

}


# ==========================================
# 5. CREATE TOOL EXECUTOR
# ==========================================

def execute_tool(tool_name, arguments):

    if tool_name not in tool_registry:

        raise ValueError("Tool is not allowed.")

    function = tool_registry[tool_name]

    return function(**arguments)


# ==========================================
# 6. CREATE MULTI-STEP WORKFLOW
# ==========================================

def run_agent():

    print("\n========== AI AGENT STARTED ==========")

    product = agent_state["product"]

    quantity = agent_state["quantity"]


    # --------------------------------------
    # STEP 1: CHECK INVENTORY
    # --------------------------------------

    print("\nSTEP 1: Checking product availability...")

    inventory_result = execute_tool(
        "check_inventory",
        {
            "product": product,
            "quantity": quantity
        }
    )

    agent_state["results"]["inventory"] = inventory_result

    agent_state["inventory_checked"] = True

    print("Inventory result:", inventory_result)

    # Stop if insufficient stock

    if not inventory_result["in_stock"]:

        agent_state["status"] = "stopped_no_stock"

        print("\nAgent stopped: Not enough stock.")

        return


    # --------------------------------------
    # STEP 2: RETRIEVE PRODUCT PRICE
    # --------------------------------------

    print("\nSTEP 2: Retrieving product price...")

    price = execute_tool(
        "get_product_price",
        {
            "product": product
        }
    )

    agent_state["results"]["price"] = price

    agent_state["price_retrieved"] = True

    print("Product price:", price)


    # --------------------------------------
    # STEP 3: CALCULATE TOTAL
    # --------------------------------------

    print("\nSTEP 3: Calculating total...")

    total = execute_tool(
        "calculate_total",
        {
            "price": price,
            "quantity": quantity
        }
    )

    agent_state["results"]["total"] = total

    agent_state["total_calculated"] = True

    print("Total cost:", total)


    # --------------------------------------
    # STEP 4: CHECK CUSTOMER BALANCE
    # --------------------------------------

    print("\nSTEP 4: Checking customer balance...")

    balance_result = execute_tool(
        "check_balance",
        {
            "total": total
        }
    )

    agent_state["results"]["balance"] = balance_result

    agent_state["balance_checked"] = True

    print("Balance result:", balance_result)


    # Stop if insufficient balance

    if not balance_result["sufficient_balance"]:

        agent_state["status"] = "stopped_insufficient_balance"

        print("\nAgent stopped: Insufficient balance.")

        return


    # --------------------------------------
    # STEP 5: PREPARE ORDER SUMMARY
    # --------------------------------------

    print("\nSTEP 5: Preparing order summary...")

    agent_state["status"] = "completed"

    order_summary = {

        "product": product,

        "quantity": quantity,

        "unit_price": price,

        "total_price": total,

        "order_status": "Ready for customer approval"

    }


    # --------------------------------------
    # FINAL RESPONSE
    # --------------------------------------

    print("\n========== FINAL AGENT RESPONSE ==========")

    print(
        f"You requested {quantity} {product}(s)."
    )

    print(
        f"Price per product: ${price}"
    )

    print(
        f"Total cost: ${total}"
    )

    print(
        "Your balance is sufficient."
    )

    print(
        "Your order summary is ready for approval."
    )


    # --------------------------------------
    # DISPLAY AGENT STATE
    # --------------------------------------

    print("\n========== FINAL AGENT STATE ==========")

    print(json.dumps(agent_state, indent=4))


# ==========================================
# 7. RUN THE AGENT
# ==========================================

if __name__ == "__main__":

    try:

        run_agent()

    except (ValueError, TypeError) as error:

        agent_state["status"] = "failed"

        print("\nAgent execution error:", error)
