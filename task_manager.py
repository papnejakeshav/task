
import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"


# Load tasks from JSON file
def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []


# Save tasks in JSON file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# Add a new task
def add_task(tasks):
    task_name = input("Enter your task: ").strip()

    if not task_name:
        print("Task cannot be empty!")
        return

    task = {
        "id": max((t["id"] for t in tasks), default=0) + 1,
        "task": task_name,
        "status": "Pending",
        "date": datetime.now().strftime("%d-%m-%Y %H:%M")
    }

    tasks.append(task)
    save_tasks(tasks)

    print("Task added successfully!")


# View all tasks
def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks available.")
        return

    print("\n========== YOUR TASKS ==========")

    for task in tasks:
        print(f"\nID: {task['id']}")
        print(f"Task: {task['task']}")
        print(f"Status: {task['status']}")
        print(f"Date: {task['date']}")

    print("\n================================")


# Mark task as completed
def complete_task(tasks):
    view_tasks(tasks)

    try:
        task_id = int(input("\nEnter task ID to complete: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "Completed"
            save_tasks(tasks)
            print("Task completed successfully!")
            return

    print("Task ID not found!")


# Delete a task
def delete_task(tasks):
    view_tasks(tasks)

    try:
        task_id = int(input("\nEnter task ID to delete: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted successfully!")
            return

    print("Task ID not found!")


# Main program
def main():
    tasks = load_tasks()

    while True:
        print("\n========== PYTHON TASK MANAGER ==========")
        print("1. Add New Task")
        print("2. View All Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            complete_task(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            print("Thank you for using Task Manager!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
