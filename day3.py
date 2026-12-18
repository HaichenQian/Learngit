import json
import os

file_dir = 'python-practice'
file_name = 'day3_json.json'

def get_index(tasks):  # modified_task和delete_task都需要获取index，因此将获取index的功能单独封装成一个函数可以简化代码
    if not tasks:  # 如果tasks为空，则没法修改和删除任务，因此返回None，并提示用户没有任务可用
        print("No tasks available.")
        return None
    while True:
        try:
            index = int(input("Enter the task number: "))
            if 0 <= index < len(tasks):
                return index
            else:
                print(f"Invalid task number. Please enter a number between 0 and {len(tasks)-1}.")
        except ValueError:
            print("Invalid input. Please enter a valid task number.")

def get_bool():  # 这个函数用于获取用户输入的布尔值（True或False），并进行验证，确保输入有效。
    while True:
        value = input("请输入 True 或 False: ").strip().lower()

        if value in ("true", "false"):
            return value == "true"

        print("输入无效，请重新输入。")

def load_tasks(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            tasks = json.load(f)
    except FileNotFoundError:
        tasks = []
        print(f"File {file_path} does not exist. Creating a new file.")
    return tasks

def save_tasks(file_path, tasks):
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(tasks, f, indent=4, ensure_ascii=False)

def add_task(tasks, task):
    tasks.append(task)
    return tasks

def modify_task(tasks):
    index = get_index(tasks)
    if index is None:
        return tasks
    for keys, values in tasks[index].items():
        print(f"{keys}: {values}")
    key_to_modify = input("Enter the key you want to modify: ")
    if key_to_modify not in tasks[index]:
        print(f"Invalid key. Available keys are: {', '.join(tasks[index].keys())}")
        return tasks
    if key_to_modify == "done":
        new_value = get_bool()
    else:
        new_value = input("Enter the new value: ")
    tasks[index][key_to_modify] = new_value
    return tasks

def delete_task(tasks):
    index = get_index(tasks)
    if index is None:
        return tasks
    tasks.pop(index)
    return tasks

if __name__ == "__main__":
    file_path = os.path.join(file_dir, file_name)
    tasks = load_tasks(file_path)  # 一开始就初始化tasks，否则如果第一次输入action！=1，tasks就没有初始化，会报错

    while True:
        try:
            action = int(input("Do you want to add a new task or modify an existing one? (1.load/2.add/3.modify/4.delete/5.quit): "))
            if action == 1:
                tasks = load_tasks(file_path)
                print("Current tasks:")
                for i, task in enumerate(tasks):
                    print(f"{i}: {task}")
            elif action == 2:
                title = input("Enter the task title: ")
                # done = input("Is the task done? (True/False): ").strip().lower() == 'true'  # .strip()去除输入字符串首尾的空白字符（空格、换行、制表符等）
                done = get_bool()
                new_task = {"title": title, "done": done}
                tasks = add_task(tasks, new_task)
                save_tasks(file_path, tasks)
            elif action == 3:
                tasks = modify_task(tasks)
                save_tasks(file_path, tasks)
            elif action == 4:
                tasks = delete_task(tasks)
                save_tasks(file_path, tasks)
            elif action == 5:
                save_tasks(file_path, tasks)
                print("Updated tasks:", tasks)
                break
            else:
                print("Invalid action.")
        except ValueError:
            print("Invalid input. Please enter a number.")
