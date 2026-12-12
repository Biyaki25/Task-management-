from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# Each task is a dictionary; all tasks are stored in this list
tasks = []


def add_task(title, description, due_date):
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)
    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")


def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Invalid task number.")


def view_pending_tasks(tasks=tasks):
    pending = [(i, t) for i, t in enumerate(tasks, start=1) if not t["completed"]]
    if len(pending) == 0:
        print("No pending tasks.")
        return
    print("Pending tasks:")
    for number, task in pending:
        print(f"{number}. {task['title']} - {task['description']} (Due: {task['due_date']})")


def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0
    completed = sum(1 for task in tasks if task["completed"])
    return (completed / len(tasks)) * 100
