import csv
from pathlib import Path

TASK_FILE = Path(__file__).with_name("tasks.txt")
STATUS_OPTIONS = {"1": "Done", "2": "Pending", "3": "Give up"}


def load_tasks():
    tasks = []
    if not TASK_FILE.exists():
        return tasks

    with TASK_FILE.open(encoding="utf-8-sig", newline="") as file:
        for number, line in enumerate(file, start=1):
            if not line.strip():
                continue
            if line.startswith("Title: "):
                # 旧版只有标题和描述，完成状态默认为待完成。
                title, separator, description = line[7:].rstrip("\r\n").partition(", Description: ")
                if separator:
                    tasks.append({"title": title, "description": description, "status": "Pending"})
                    continue
            else:
                fields = next(csv.reader([line], delimiter="\t"))
                if len(fields) == 3 and fields[0] in STATUS_OPTIONS.values():
                    status, title, description = fields
                    tasks.append({"title": title, "description": description, "status": status})
                    continue
            raise ValueError(f"Invalid task record in {TASK_FILE.name} on line {number}")
    return tasks


def save_tasks(task_list):
    with TASK_FILE.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, delimiter="\t")
        for task in task_list:
            writer.writerow([task["status"], task["title"], task["description"]])


def display_tasks(task_list):
    if not task_list:
        print("No tasks available.")
    else:
        for index, task in enumerate(task_list):
            status = task["status"]
            print(f"Task {index}: [{status}] Title: {task['title']}, Description: {task['description']}")


def read_index(task_list):
    display_tasks(task_list)
    if not task_list:
        return None
    try:
        index = int(input("Enter the task index: "))
    except ValueError:
        print("Please enter an integer.")
        return None
    if 0 <= index < len(task_list):
        return index
    print("Invalid index.")
    return None

def add_task(task_list, task):
    task_list.append(task)
    return task_list

def modified_task(task_list, index):
    part = input("Edit title or description: ").strip().lower()
    if part not in ("title", "description"):
        print("Invalid field.")
        return False
    task_list[index][part] = input(f"Enter the new value for {part}: ")
    return True

def remove_task(task_list, index):
    return task_list.pop(index)

def menu(task_list):
    while True:
        print("Choose an option:")
        print("1. Display Tasks")
        print("2. Add Task")
        print("3. Modify Task")
        print("4. Remove Task")
        print("5. Change Task Status")
        print("0. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            display_tasks(task_list)
        elif choice == '2':
            task = {}
            print("Enter the details of the task:")
            print("1. Title")
            task['title'] = input("Enter the title: ")
            print("2. Description")
            task['description'] = input("Enter the description: ")
            task['status'] = "Pending"
            add_task(task_list, task)
            print(f"Task '{task['title']}' added.")
        elif choice == '3':
            index = read_index(task_list)
            if index is not None and modified_task(task_list, index):
                print(f"Task at index {index} modified.")
        elif choice == '4':
            index = read_index(task_list)
            if index is not None:
                removed = remove_task(task_list, index)
                print(f"Task '{removed['title']}' removed.")
        elif choice == '5':
            index = read_index(task_list)
            if index is not None:
                for number, status in STATUS_OPTIONS.items():
                    print(f"{number}. {status}")
                status = STATUS_OPTIONS.get(input("Choose a status: ").strip())
                if status is None:
                    print("Invalid status choice.")
                    continue
                task_list[index]["status"] = status
                print(f"Task '{task_list[index]['title']}' set to {status}.")
        elif choice == '0':
            save_tasks(task_list)
            print(f"Tasks saved to file {TASK_FILE.name}.")
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    menu(load_tasks())
