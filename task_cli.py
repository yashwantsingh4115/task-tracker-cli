import json
import os
import sys
from datetime import datetime

FILE_NAME = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE_NAME):
        save_tasks([])
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        print("Error: tasks.json is not a valid JSON file")
        sys.exit(1)


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def find_task(tasks, task_id):
    if not task_id.isdigit():
        print("Error: ID must be a number")
        sys.exit(1)

    for task in tasks:
        if task["id"] == int(task_id):
            return task

    print(f"Error: No task found with ID {task_id}")
    sys.exit(1)


def add_task(description):
    if description.strip() == "":
        print("Error: Description cannot be empty")
        sys.exit(1)

    tasks = load_tasks()

    new_id = 1
    for task in tasks:
        if task["id"] >= new_id:
            new_id = task["id"] + 1

    now = current_time()
    tasks.append({
        "id": new_id,
        "description": description,
        "status": "todo",
        "createdAt": now,
        "updatedAt": now
    })

    save_tasks(tasks)
    print(f"Task added successfully (ID: {new_id})")


def update_task(task_id, description):
    if description.strip() == "":
        print("Error: Description cannot be empty")
        sys.exit(1)

    tasks = load_tasks()
    task = find_task(tasks, task_id)
    task["description"] = description
    task["updatedAt"] = current_time()
    save_tasks(tasks)
    print("Task updated successfully")


def delete_task(task_id):
    tasks = load_tasks()
    task = find_task(tasks, task_id)
    tasks.remove(task)
    save_tasks(tasks)
    print("Task deleted successfully")


def mark_task(task_id, status):
    tasks = load_tasks()
    task = find_task(tasks, task_id)
    task["status"] = status
    task["updatedAt"] = current_time()
    save_tasks(tasks)
    print(f"Task marked as {status}")


def list_tasks(status=None):
    if status not in [None, "todo", "in-progress", "done"]:
        print("Error: Status must be todo, in-progress or done")
        sys.exit(1)

    tasks = load_tasks()
    found = False

    for task in tasks:
        if status is None or task["status"] == status:
            print(f"[{task['id']}] {task['description']} ({task['status']})")
            print(f"    Created: {task['createdAt']} | Updated: {task['updatedAt']}")
            found = True

    if not found:
        print("No tasks found")


def show_help():
    print("Usage:")
    print('  task-cli add "description"')
    print('  task-cli update <id> "description"')
    print("  task-cli delete <id>")
    print("  task-cli mark-in-progress <id>")
    print("  task-cli mark-done <id>")
    print("  task-cli list [todo|in-progress|done]")


def main():
    args = sys.argv[1:]

    if len(args) == 0:
        show_help()
        return

    command = args[0]

    if command == "add" and len(args) == 2:
        add_task(args[1])
    elif command == "update" and len(args) == 3:
        update_task(args[1], args[2])
    elif command == "delete" and len(args) == 2:
        delete_task(args[1])
    elif command == "mark-in-progress" and len(args) == 2:
        mark_task(args[1], "in-progress")
    elif command == "mark-done" and len(args) == 2:
        mark_task(args[1], "done")
    elif command == "list" and len(args) == 1:
        list_tasks()
    elif command == "list" and len(args) == 2:
        list_tasks(args[1])
    else:
        print("Error: Invalid command or wrong number of arguments")
        show_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
