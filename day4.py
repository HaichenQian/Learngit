import requests
import time
from requests.exceptions import (
    JSONDecodeError,
    Timeout,
    ConnectionError,
    HTTPError,
    TooManyRedirects,
    RequestException
)
import os
import json

# ========== 待办事项查询系统 ==========

# 1. 根据任务ID查询任务
# 2. 根据用户ID查询所有任务
# 3. 查询指定用户未完成的任务
# 4. 将查询结果保存到JSON文件
# 5. 退出程序

# 请输入你的选择：

file_dir = os.path.dirname(os.path.abspath(__file__))  # 要不然可能保存路径出错
file_name = 'day4.json'
base_url = "https://jsonplaceholder.typicode.com/todos"

def get_data(url, timeout=5, params=None):
    try:
        response = requests.get(url, timeout=timeout, params=params)
        response.raise_for_status()
        data = response.json()  # 将响应内容解析为JSON格式
    except JSONDecodeError as e:  # 捕获JSON解析错误
        print("JSON数据解析失败", e)
    except Timeout as e:
        print("请求超时: ", e)
    except ConnectionError as e:
        print("连接错误: ", e)
    except HTTPError as e:
        code = e.response.status_code

        print("异常类型：", type(e).__name__)
        print("响应状态码：", code)

        if code == 403:
            print("服务器拒绝访问，请检查访问权限")

        elif code == 404:
            print("请求的网页不存在，请检查URL")

        elif code == 500:
            print("服务器内部错误，请稍后重试")

        else:
            print("其他HTTP错误：", e)
    except TooManyRedirects as e:
        print("重定向次数过多: ", e)
    except RequestException as e:
        print("其他请求异常: ", e)
    else:
        print("请求成功，响应状态码: ", response.status_code)
        return data  # 返回解析后的JSON数据
    return None

def get_valid_id(prompt):
    while True:
        try:
            number = int(input(prompt))

            if number <= 0:
                print("ID必须为正整数")
                continue
            return number

        except ValueError:
            print("输入错误，请输入整数")

def display_todos(data):  # 用来显示任务信息的函数
    for item in data:
        todo_id = item["id"]
        title = item["title"]
        completed = item["completed"]

        status = "已完成" if completed else "未完成"

        print(f"任务ID：{todo_id}")
        print(f"任务名称：{title}")
        print(f"完成状态：{status}")
        print("-" * 30)

def get_todo(todo_id):
    kw = {'id': todo_id}
    data = get_data(base_url, timeout=5, params=kw)
    if data is None:
        print("请求失败")

    elif not data:
        print("该用户没有任务")

    else:
        display_todos(data)
    return data


def get_user_todos(user_id):
    kw = {'userId': user_id}
    data = get_data(base_url, timeout=5, params=kw)
    if data is None:
        print("请求失败")

    elif not data:
        print("该用户没有任务")

    else:
        display_todos(data)
    return data


def get_unfinished_todos(user_id):
    kw = {'userId': user_id, 'completed': 'false'}
    data = get_data(base_url, timeout=5, params=kw)
    if data is None:
        print("请求失败")

    elif not data:
        print("该用户没有任务")

    else:
        display_todos(data)
    return data


def save_to_json(data):
    file_path = os.path.join(file_dir, file_name)
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print("数据已保存到 {} 文件中。".format(file_path))
    except Exception as e:
        print("保存数据时发生错误: ", e)

def main():
    data = None  # 初始化data变量，用于保存查询结果
    while True:
        print("\n========= 待办事项查询系统 =========")
        print("1. 根据任务ID查询任务")
        print("2. 根据用户ID查询所有任务")
        print("3. 查询指定用户未完成的任务")
        print("4. 将查询结果保存到JSON文件")
        print("5. 退出程序")

        choice = input("请输入你的选择：")


        if choice == '1':
            todo_id = get_valid_id("请输入任务ID：")
            data = get_todo(todo_id)
        elif choice == '2':
            user_id = get_valid_id("请输入用户ID：")
            data = get_user_todos(user_id)
        elif choice == '3':
            user_id = get_valid_id("请输入用户ID：")
            data = get_unfinished_todos(user_id)
        elif choice == '4':
            if data:
                print("将查询结果保存到JSON文件。")
                save_to_json(data)
            else:
                print("没有查询结果可保存，请先进行查询。")
        elif choice == '5':
            print("退出程序。")
            break
        else:
            print("无效的选择，请重新输入。")

if __name__ == "__main__":
    main()