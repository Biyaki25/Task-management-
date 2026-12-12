# Task Manager

A command-line task manager written in Python. You can add tasks, mark them as complete, see which tasks are still pending and check how far along you are.

It was built as a lab exercise on using functions, modules, packages and input validation together in one program.

## Features

- **Add tasks** with a description (blank descriptions are rejected)
- **Mark tasks as complete** by number
- **View pending tasks**, numbered so you know which one to complete
- **Track progress** as completed / total and a percentage
- **Input validation**: invalid menu choices, non-numbers and out-of-range task numbers are rejected, and you're asked again instead of the program crashing

## Requirements

- Python 3.6 or newer
- No third-party packages

## Getting started

```bash
git clone https://github.com/Biyaki25/Task-management-.git
cd Task-management-
python main.py
```

On some systems the command is `python3` instead of `python`.

## Usage

When the program starts, it shows a menu:

```
===== Task Manager =====
1. Add a task
2. Mark a task as complete
3. View pending tasks
4. View progress
5. Quit
```

Example session:

```
Choose an option (1-5): 1
Enter task description: Buy milk
Added task: Buy milk

Choose an option (1-5): 1
Enter task description: Write report
Added task: Write report

Choose an option (1-5): 2
Pending tasks:
  1. Buy milk
  2. Write report
Enter task number to complete: abc
Please enter a whole number.
Enter task number to complete: 1
Task 1 marked as complete.

Choose an option (1-5): 4
Completed 1 of 2 tasks (50.0%)
```

Tasks are kept in memory only, so they are lost when the program exits.

## Project structure

```
.
├── main.py                  # Menu loop and display
└── task_manager/            # Package
    ├── __init__.py          # Exposes the package's functions
    ├── tasks.py             # Task logic
    └── validation.py        # Input validation
```

## How it works

### Data storage

Tasks are stored as a list of dictionaries, one dictionary per task:

```python
tasks = [
    {"title": "Buy milk", "completed": True},
    {"title": "Write report", "completed": False},
]
```

### `task_manager/tasks.py`

| Function | What it does |
| --- | --- |
| `add_task(tasks, title)` | Adds a new incomplete task |
| `complete_task(tasks, task_number)` | Marks a task complete; returns `False` if it was already complete |
| `get_pending_tasks(tasks)` | Returns `(number, task)` pairs for incomplete tasks |
| `calculate_progress(tasks)` | Returns the percentage completed; returns `0` when there are no tasks, so it never divides by zero |

### `task_manager/validation.py`

Each function keeps asking until the input is valid.

| Function | What it checks |
| --- | --- |
| `get_non_empty_string(prompt)` | The text is not blank |
| `get_menu_choice(prompt, valid_choices)` | The choice is one of the listed options |
| `get_task_number(prompt, max_number)` | The input is a whole number between 1 and `max_number` (this prevents `ValueError` and `IndexError`) |

### `main.py`

Imports the functions from the `task_manager` package, shows the menu and calls the right function for each choice.
