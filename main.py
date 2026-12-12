"""Task Manager: menu loop and display."""
from task_manager.tasks import add_task, complete_task, get_pending_tasks, calculate_progress
from task_manager.validation import get_non_empty_string, get_menu_choice, get_task_number

MENU = """
===== Task Manager =====
1. Add a task
2. Mark a task as complete
3. View pending tasks
4. View progress
5. Quit
"""


def show_pending(tasks):
    pending = get_pending_tasks(tasks)
    if not pending:
        print("No pending tasks.")
        return
    print("Pending tasks:")
    for number, task in pending:
        print(f"  {number}. {task['title']}")


def show_progress(tasks):
    done = sum(1 for t in tasks if t["completed"])
    print(f"Completed {done} of {len(tasks)} tasks ({calculate_progress(tasks):.1f}%)")


def main():
    tasks = []
    while True:
        print(MENU)
        choice = get_menu_choice("Choose an option (1-5): ", ["1", "2", "3", "4", "5"])

        if choice == "1":
            title = get_non_empty_string("Enter task description: ")
            add_task(tasks, title)
            print(f"Added task: {title}")
        elif choice == "2":
            if not tasks:
                print("There are no tasks yet.")
                continue
            show_pending(tasks)
            number = get_task_number("Enter task number to complete: ", len(tasks))
            if complete_task(tasks, number):
                print(f"Task {number} marked as complete.")
            else:
                print(f"Task {number} was already complete.")
        elif choice == "3":
            show_pending(tasks)
        elif choice == "4":
            show_progress(tasks)
        else:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
