
# ==========================================
# LESSON 8: AGENT MEMORY
# ==========================================

# 1. CREATE SHORT-TERM MEMORY

memory = {}


# 2. STORE INFORMATION

memory["name"] = "Eman"

memory["product"] = "Laptop"

memory["quantity"] = 3

memory["price"] = 800


# 3. RETRIEVE INFORMATION

print("========== AGENT MEMORY ==========")

print("Name:", memory["name"])

print("Product:", memory["product"])

print("Quantity:", memory["quantity"])

print("Price:", memory["price"])


# 4. USE MEMORY TO PERFORM A TASK

total = memory["quantity"] * memory["price"]

print("\n========== CALCULATION ==========")

print("Total price:", total)


# 5. UPDATE MEMORY

memory["quantity"] = 4

print("\n========== UPDATED MEMORY ==========")

print("New quantity:", memory["quantity"])

new_total = memory["quantity"] * memory["price"]

print("New total:", new_total)
