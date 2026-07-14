import json
import os

DB_PATH = "data/users.json"

def load_users() -> dict:
    if not os.path.exists(DB_PATH):
        return {}
    with open(DB_PATH) as f:
        return json.load(f)

def save_user(username: str, password_hash: str) -> None:
    users = load_users()
    users[username] = password_hash
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with open(DB_PATH, "w") as f:
        json.dump(users, f, indent=2)
