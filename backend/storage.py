import json

FILE = "data.json"

def load_data():
    try:
        with open(FILE, "r") as f:
            content = f.read().strip()
            return json.loads(content) if content else []
    except:
        return []

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)