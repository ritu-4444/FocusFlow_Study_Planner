
import json
import os

tasks = []
FILE = "tasks.json"


def load_tasks():
    global tasks
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            tasks = json.load(f)


def save_tasks():
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)


def add_task():
    name = input("Enter study task: ")
    subject = input("Enter subject: ")

    tasks.append({
        "name": name,
        "subject": subject,
        "completed": False
    })

    save_tasks()
    print("Task added successfully!")


def view_tasks():
    if not tasks:
        print("No tasks found!")
    else:
        for i, task in enumerate(tasks, 1):
            status = "Done" if task["completed"] else "Pending"
            print(i, task["name"], "-", task["subject"], "-", status)


def complete_task():
    view_tasks()

    if tasks:
        try:
            number = int(input("Enter task number: "))

            if 1 <= number <= len(tasks):
                tasks[number - 1]["completed"] = True
                save_tasks()
                print("Task completed!")
            else:
                print("Invalid task number!")

        except ValueError:
            print("Enter a valid number!")


def show_progress():
    total = len(tasks)
    completed = sum(task["completed"] for task in tasks)
    pending = total - completed

    print("\nTotal Tasks:", total)
    print("Completed:", completed)
    print("Pending:", pending)

    if total > 0:
        print("Progress:", int(completed / total * 100), "%")


def main():
    load_tasks()

    while True:
        print("\n===== FOCUSFLOW STUDY PLANNER =====")
        print("1. Add Study Task")
        print("2. View All Tasks")
        print("3. Mark Task Completed")
        print("4. View Study Progress")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            show_progress()
        elif choice == "5":
            save_tasks()
            print("Thank you for using FocusFlow!")
            break
        else:
            print("Invalid choice!")


main()

