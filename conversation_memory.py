
# ==========================================
# CONVERSATION MEMORY
# ==========================================

conversation_history = []


# 1. ADD USER MESSAGE

def add_user_message(message):

    conversation_history.append({
        "role": "user",
        "content": message
    })


# 2. ADD ASSISTANT MESSAGE

def add_assistant_message(message):

    conversation_history.append({
        "role": "assistant",
        "content": message
    })


# 3. SIMULATE A CONVERSATION

add_user_message("My name is Eman.")

add_assistant_message("Nice to meet you, Eman!")

add_user_message("I want to buy three laptops.")

add_assistant_message("Sure! Each laptop costs $800.")


# 4. DISPLAY CONVERSATION HISTORY

print("========== CONVERSATION HISTORY ==========")

for message in conversation_history:

    role = message["role"]

    content = message["content"]

    print(f"{role.upper()}: {content}")


# 5. COUNT MESSAGES

print("\nTotal messages:", len(conversation_history))
