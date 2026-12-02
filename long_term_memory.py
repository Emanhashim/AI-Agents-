
import json
from pathlib import Path


# 1. CREATE MEMORY FILE PATH

memory_file = Path("user_memory.json")


# 2. SAVE INFORMATION

def save_memory(data):

    with open(memory_file, "w", encoding="utf-8") as file:

        json.dump(data, file, indent=4)


# 3. LOAD INFORMATION

def load_memory():

    if not memory_file.exists():

        return {}

    with open(memory_file, "r", encoding="utf-8") as file:

        return json.load(file)


# 4. CREATE USER INFORMATION

user_data = {
    "name": "Eman",
    "preferred_language": "English",
    "interests": [
        "AI Engineering",
        "Python",
        "Machine Learning"
    ]
}


# 5. SAVE TO FILE

save_memory(user_data)

print("Memory saved successfully!")


# 6. LOAD FROM FILE

saved_data = load_memory()

print("\n========== LOADED MEMORY ==========")

print(json.dumps(saved_data, indent=4))
