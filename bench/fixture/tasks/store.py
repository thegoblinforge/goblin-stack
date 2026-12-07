import json, os

PATH = os.environ.get("TASKS_FILE", "tasks.json")

def load():
    if not os.path.exists(PATH):
        return []
    with open(PATH) as f:
        return json.load(f)

def save(items):
    with open(PATH, "w") as f:
        json.dump(items, f)
