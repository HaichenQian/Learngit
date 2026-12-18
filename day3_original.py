import json
import os

file_dir = 'python-practice'
file_name = 'day3_json.json'

# str = {"title": "学习 JSON", "done": False}  # 中文转义使用ensure_ascii=False否则会输出\u5b66\u4e60即unicode编码
# json_str = json.dumps(str, indent=4)

# print(json_str, type(json_str))

# obj = json.loads(json_str)
# print(obj, type(obj))

# with open(os.path.join(file_dir, file_name), 'w', encoding='utf-8') as f:
#     json.dump(str, f, indent=4, ensure_ascii=False)  # ensure_ascii=False 可以让中文不被转义

# with open(os.path.join(file_dir, file_name), 'r', encoding='utf-8') as f:
#     obj2 = json.load(f)
#     print(obj2, type(obj2))

# # 读取文件时，可能会遇到文件不存在的情况，因此使用try-except来处理异常
# try:  # try后应该接可能报错的语句，然后再用except捕获异常
#     with open(os.path.join(file_dir, file_name), 'r', encoding='utf-8') as f:
#         tasks = json.load(f)
# except FileNotFoundError:
#     tasks = []
#     print(f"File {file_name} does not exist. Creating a new file.")

# # 读取用户输入的任务编号，并检查输入是否合法
# try:
#     input_data = int(input("Enter the task number:"))
# except ValueError:
#     print("Invalid input. Please enter a valid task number.")


# # 如果输入的是整数，再检查编号是否在有效范围内。
# while True:
#     try:
#         input_data = int(input("Enter the task number:"))
#         if 0 <= input_data < len(tasks):
#             print(f"Task {input_data}: {tasks[input_data]}")
#             break
#         else:
#             print(f"Invalid task number. Please enter a number between 0 and {len(tasks)-1}.")
#     except ValueError:
#         print("Invalid input. Please enter a valid task number.")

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
    while True:
        try:
            index = int(input("Enter the task number to modify: "))
            if 0 <= index < len(tasks):
                break
            else:
                print(f"Invalid task number. Please enter a number between 0 and {len(tasks)-1}.")
        except ValueError:
            print("Invalid input. Please enter a valid task number.")
    for keys, values in tasks[index].items():
        print(f"{keys}: {values}")
    key_to_modify = input("Enter the key you want to modify: ")
    if key_to_modify not in tasks[index]:
        print(f"Invalid key. Available keys are: {', '.join(tasks[index].keys())}")
        return tasks
    new_value = input("Enter the new value: ")
    if key_to_modify == "done":
        new_value = new_value.lower() == 'true'
    tasks[index][key_to_modify] = new_value
    return tasks

def delete_task(tasks):
    while True:
        try:
            index = int(input("Enter the task number to delete: "))
            if 0 <= index < len(tasks):
                break
            else:
                print(f"Invalid task number. Please enter a number between 0 and {len(tasks)-1}.")
        except ValueError:
            print("Invalid input. Please enter a valid task number.")
    tasks.pop(index)
    return tasks

if __name__ == "__main__":
    file_path = os.path.join(file_dir, file_name)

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
                done = input("Is the task done? (True/False): ").strip().lower() == 'true'  # .strip()去除输入字符串首尾的空白字符（空格、换行、制表符等）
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
