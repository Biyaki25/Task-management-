"""Task logic. Tasks are stored as a list of dictionaries:
{'title': 'Buy milk', 'completed': False}
"""


def add_task(tasks, title):
    """Add a new, incomplete task to the list."""
    tasks.append({"title": title, "completed": False})


def complete_task(tasks, task_number):
    """Mark task number (1-based) complete. Return False if it was already complete."""
    task = tasks[task_number - 1]
    if task["completed"]:
        return False
    task["completed"] = True
    return True


def get_pending_tasks(tasks):
    """Return (number, task) pairs for tasks that are not complete."""
    return [(i, t) for i, t in enumerate(tasks, start=1) if not t["completed"]]


def calculate_progress(tasks):
    """Return the percentage of tasks completed (0 when there are no tasks)."""
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t["completed"])
    return done / len(tasks) * 100
