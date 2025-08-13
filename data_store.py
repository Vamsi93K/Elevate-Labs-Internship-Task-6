import json
import os

DATA_FILE = 'messages.json'

def load_messages():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []

def save_message(name, email, message):
    messages = load_messages()
    messages.append({'name': name, 'email': email, 'message': message})
    with open(DATA_FILE, 'w') as f:
        json.dump(messages, f, indent=4)