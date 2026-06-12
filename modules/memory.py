print("memory loaded")
import json
import os

HISTORY_FILE = "chat_history.json"

def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    return []

def save_history(history):
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)

def add_to_history(user_input, response):
    history = load_history()

    history.append({
        "user": user_input,
        "assistant": response
    })

    save_history(history)

def clear_history():
    save_history([])