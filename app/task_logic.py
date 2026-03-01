from models import Task

def add_task(tasks, title, priority):
    task = Task(title, priority)
    tasks.append(task.to_dict())
    return f"Task '{title}' added successfully."

def list_tasks(tasks):
    if not tasks:
        return "No tasks found."
    
    priority_map = {"HIGH": 1, "MEDIUM": 2, "LOW": 3}
    sorted_tasks = sorted(tasks, key=lambda x: priority_map.get(x['priority'], 4))
    
    output = "\n--- Current Tasks ---"
    for t in sorted_tasks:
        output += f"\n[{t['id']}] {t['title']} | Priority: {t['priority']} | Status: {t['status']}"
    return output

def update_status(tasks, task_id):
    for t in tasks:
        if t['id'] == task_id:
            t['status'] = "COMPLETED"
            return "Task marked as completed."
    return "Task ID not found."

def delete_task(tasks, task_id):
    for i, t in enumerate(tasks):
        if t['id'] == task_id:
            tasks.pop(i)
            return "Task deleted."
    return "Task ID not found."

def edit_task(tasks, task_id, title=None, priority=None):
    for t in tasks:
        if t['id'] == task_id:
            if title: t['title'] = title
            if priority: t['priority'] = priority.upper()
            return f"Task {task_id} updated."
    return "Task ID not found."
