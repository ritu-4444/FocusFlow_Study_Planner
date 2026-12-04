# FocusFlow – Smart Study Planner

## About the Project
FocusFlow is a beginner-friendly Python CLI-based study planner designed to help students organize their study tasks and track their progress.

It allows students to add study tasks, view pending and completed tasks, mark tasks as completed, and monitor their overall study progress.

## Features
- **Add Study Task:** Add a task with its name and subject.
- **View All Tasks:** Display all study tasks.
- **Mark Task Completed:** Update a task's status as completed.
- **View Study Progress:** Display total, completed, and pending tasks with a progress percentage.
- **Save Tasks:** Store tasks in a JSON file so they remain available when the program is reopened.

## Technologies Used
- Python
- JSON
- VS Code / Cursor
- GitHub

## Project Structure

```text
FocusFlow_Study_Planner/
│
├── main.py
├── README.md
└── tasks.json (created automatically when tasks are saved)
```

## How to Run the Project

1. Install Python on your computer.
2. Clone or download this repository.
3. Open the project folder in VS Code or Cursor.
4. Open the terminal.
5. Run the following command:

```bash
python main.py
```

## Sample Output

```text
===== FOCUSFLOW STUDY PLANNER =====
1. Add Study Task
2. View All Tasks
3. Mark Task Completed
4. View Study Progress
5. Exit

Enter choice: 4

Total Tasks: 2
Completed: 1
Pending: 1
Progress: 50 %
```

*Note: This is an illustrative sample output.*

## AI Tool Used
**Cursor AI**

Cursor AI was used to understand and review the Python code, explain the project functionality, and identify possible improvements.

The generated suggestions were reviewed before using them.

## Testing and Verification
- Tested adding study tasks.
- Checked whether all tasks were displayed correctly.
- Tested marking tasks as completed.
- Verified the study progress calculation.
- Checked that tasks were saved using JSON.

## Future Enhancements
- Add deadlines for study tasks.
- Set priorities for different subjects.
- Add daily study reminders.
- Develop a graphical user interface (GUI).

