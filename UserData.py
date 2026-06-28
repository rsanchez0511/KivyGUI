import json
import os
import hashlib

DATA_FILE = "users.json"

def hash_password(password):
    ##sha-256 converts password input into a fixed 64 character string
    return hashlib.sha256(password.encode()).hexdigest()

def save_user(username, password):
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump({}, f)


        with open(DATA_FILE, "r") as f:
            users = json.load(f)

        users[username] = hash_password(password)

        with open(DATA_FILE, "w") as f:
            json.dump(users, f, indent=4)

def verify_user(username, password):
    if not os.path.exists(DATA_FILE):
        return False
    
    with open(DATA_FILE, "r") as f:
        users = json.load(f)

    return users.get(username) == hash_password(password)

    