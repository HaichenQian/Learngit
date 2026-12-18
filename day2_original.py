import os

filename = "tasks.txt"
dir_path = "python-practice"

def display_tasks(task_list):
    if not task_list:
        print("No tasks available.")
    else:
        for index, task in enumerate(task_list):
            print(f"Task {index}: Title: {task['title']}, Description: {task['description']}")

def add_task(task_list, task):
    task_list.append(task)
    return task_list

def modified_task(task_list, index):
    if index > len(task_list) or index < 0 or task_list == []:
        print("Invalid index")
    else:
        print("Which part would you like to modify?")
        for key in task_list[index].keys():
            print(key)
        part = input("Enter the part to modify: ")
        if part in task_list[index]:
            new_value = input(f"Enter the new value for {part}: ")
            task_list[index][part] = new_value
        else:
            print("Invalid part")
        return task_list

def remove_task(task_list, task):
    if task in task_list:
        task_list.pop(task)
    return task_list

def menu(task_list):
    while True:
        print("Choose an option:")
        print("1. Display Tasks")
        print("2. Add Task")
        print("3. Modify Task")
        print("4. Remove Task")
        print("5. Exit")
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
            add_task(task_list, task)
            print(f"Task '{task['title']}' added.")
        elif choice == '3':
            index = int(input("Enter the index of the task to modify: "))
            modified_task(task_list, index)
            print(f"Task at index {index} modified.")
        elif choice == '4':
            task = input("Enter the task to remove: ")
            remove_task(task_list, task)
            print(f"Task '{task}' removed.")
        elif choice == '5':
            with open(os.path.join(dir_path, filename), "w", encoding="utf-8") as f:
                for task in task_list:
                    f.write(f"Title: {task['title']}, Description: {task['description']}\n")
            print(f"Tasks saved to file {filename}.")
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    tasks = []
    with open(os.path.join(dir_path, filename), "r", encoding="utf-8") as f:
        for line in f:
            title, description = line.strip().split(", Description: ")
            task = {'title': title.replace("Title: ", ""), 'description': description}
            tasks.append(task)
    menu(tasks)

# test