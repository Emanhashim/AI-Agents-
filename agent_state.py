
# ==========================================
# AGENT STATE MANAGEMENT
# ==========================================

# 1. INITIALIZE STATE

agent_state = {

    "order_id": 102,

    "order_checked": False,

    "payment_calculated": False,

    "payment_confirmed": False,

    "delivery_arranged": False,

    "status": "in_progress"

}


# 2. CHECK ORDER

agent_state["order_checked"] = True

print("Order checked.")


# 3. CALCULATE PAYMENT

agent_state["payment_calculated"] = True

print("Payment calculated.")


# 4. CONFIRM PAYMENT

agent_state["payment_confirmed"] = True

print("Payment confirmed.")


# 5. ARRANGE DELIVERY

agent_state["delivery_arranged"] = True

print("Delivery arranged.")


# 6. COMPLETE WORKFLOW

if all([

    agent_state["order_checked"],

    agent_state["payment_calculated"],

    agent_state["payment_confirmed"],

    agent_state["delivery_arranged"]

]):

    agent_state["status"] = "completed"


# 7. DISPLAY FINAL STATE

print("\n========== FINAL AGENT STATE ==========")

for key, value in agent_state.items():

    print(f"{key}: {value}")
