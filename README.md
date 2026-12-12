# Task Manager

A command-line task manager written in Python. You can add tasks, mark them as complete, see which tasks are still pending and check how far along you are.

It was built as a lab exercise on using functions, modules, packages and input validation together in one program.

## Features

- **Add tasks** with a title, description and due date
- **Mark tasks as complete** by number
- **View pending tasks** with their descriptions and due dates
- **Track progress** as a percentage of tasks completed
- **Input validation**: empty titles and descriptions, badly formatted dates and invalid task numbers are caught with `ValueError` and reported, so the program doesn't crash

## Requirements

- Python 3.6 or newer
- No third-party packages

## Getting started

The files sit side by side in the repository, which is the layout the lab's auto-grader expects. The grader then moves `validation.py` and `task_utils.py` into a `task_manager` package. To run it yourself, do the same:

```bash
git clone https://github.com/Biyaki25/Task-management-.git
cd Task-management-
mkdir task_manager
mv validation.py task_utils.py task_manager/
python main.py
```

On some systems the command is `python3` instead of `python`. Don't commit the moved files back, or the grader won't find them.

## Usage

When the program starts, it shows a menu:

```
Task Management System
1. Add Task
2. Mark Task as Complete
3. View Pending Tasks
4. View Progress
5. Exit
```

Example session:

```
Enter your choice: 1
Enter task title: Buy milk
Enter task description: From the shop
Enter due date (YYYY-MM-DD): tomorrow
Error: Due date must be in YYYY-MM-DD format.

Enter your choice: 1
Enter task title: Buy milk
Enter task description: From the shop
Enter due date (YYYY-MM-DD): 2025-01-01
Task added successfully!

Enter your choice: 2
Enter the task number to mark as complete: 1
Task marked as complete!

Enter your choice: 4
Progress: 100.00%
```

Tasks are kept in memory only, so they are lost when the program exits.

## Project structure

```
.
├── main.py          # Menu loop; imports from the task_manager package
├── task_utils.py    # Task logic (moved into task_manager/ before running)
└── validation.py    # Input validation (moved into task_manager/ before running)
```

## How it works

### Data storage

Tasks are stored as a list of dictionaries, one dictionary per task:

```python
tasks = [
    {"title": "Buy milk", "description": "From the shop",
     "due_date": "2025-01-01", "completed": True},
]
```

### `task_utils.py`

| Function | What it does |
| --- | --- |
| `add_task(title, description, due_date)` | Validates the input and adds a new incomplete task |
| `mark_task_as_complete(index)` | Marks the task at a 0-based index complete, or reports an invalid number |
| `view_pending_tasks()` | Prints the numbered tasks that aren't complete |
| `calculate_progress()` | Returns the percentage completed; returns `0` when there are no tasks, so it never divides by zero |

### `validation.py`

Each function raises `ValueError` with a clear message when the input is invalid.

| Function | What it checks |
| --- | --- |
| `validate_task_title(title)` | The title is not blank (`if len(...) == 0`) |
| `validate_task_description(description)` | The description is not blank |
| `validate_due_date(due_date)` | The date is in `YYYY-MM-DD` format |

### `main.py`

Shows the menu, reads the user's choice and calls the matching function. It catches `ValueError` so invalid input prints an error message instead of crashing.
