tasks = []

def add_task(task):
    tasks.append({"task": task, "done": False})
    return f"✅ Task added: {task}"

def list_tasks():
    if not tasks:
        return "No tasks available."
    
    result = ""
    for i, t in enumerate(tasks):
        status = "✔️" if t["done"] else "❌"
        result += f"{i+1}. {t['task']} [{status}]\n"
    
    return result

def complete_task(index):
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        return "✅ Task marked as completed"
    return "❌ Invalid task number"