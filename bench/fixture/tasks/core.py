from . import store

def add(title, priority=1):
    items = store.load()
    new_id = len(items) + 1
    items.append({"id": new_id, "title": title, "priority": priority, "done": False})
    store.save(items)
    return new_id

def complete(task_id):
    items = store.load()
    for it in items:
        if it["id"] == task_id:
            it["done"] = True
    store.save(items)

def remove(task_id):
    items = [i for i in store.load() if i["id"] != task_id]
    store.save(items)

def list_tasks(show_done=False):
    items = store.load()
    if not show_done:
        items = [i for i in items if not i["done"]]
    return sorted(items, key=lambda i: i["priority"])
