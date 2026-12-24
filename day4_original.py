import requests
import time
from requests.exceptions import (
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

file_dir = 'python-practice'
file_name = 'day4.json'
base_url = "https://jsonplaceholder.typicode.com/todos"

def get_html(url, timeout=5, params=None):
    try:
        response = requests.get(url, timeout=timeout, params=params)
        response.raise_for_status()
    except Timeout as e:
        print("请求超时: ", e)
    except ConnectionError as e:
        print("连接错误: ", e)
    except HTTPError as e:
        print("HTTP错误: ", e)
        print("响应状态码: ", e.response.status_code)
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
        return response.text
    return None

def get_todo(todo_id):
    kw = {'id': todo_id}
    html = get_html("https://jsonplaceholder.typicode.com/todos", timeout=5, params=kw)
    if html is not None:
        print("ID为 {} 的任务信息: {}".format(todo_id, html))
        return html
    else:
        print("请求失败，未获取到任务信息。")
        return None


def get_user_todos(user_id):
    kw = {'userId': user_id}
    html = get_html("https://jsonplaceholder.typicode.com/todos", timeout=5, params=kw)
    if html is not None:
        print("ID为 {} 的用户任务信息: {}".format(user_id, html))
        return html
    else:
        print("请求失败，未获取到用户任务信息。")
        return None


def get_unfinished_todos(user_id):
    kw = {'userId': user_id, 'completed': 'false'}
    html = get_html("https://jsonplaceholder.typicode.com/todos", timeout=5, params=kw)
    if html is not None:
        print("ID为 {} 的用户未完成任务信息: {}".format(user_id, html))
        return html
    else:
        print("请求失败，未获取到用户未完成任务信息。")
        return None


def save_to_json(data):
    file_path = os.path.join(file_dir, file_name)
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print("数据已保存到 {} 文件中。".format(file_path))
    except Exception as e:
        print("保存数据时发生错误: ", e)

def main():
    while True:
        print("\n========= 待办事项查询系统 =========")
        print("1. 根据任务ID查询任务")
        print("2. 根据用户ID查询所有任务")
        print("3. 查询指定用户未完成的任务")
        print("4. 将查询结果保存到JSON文件")
        print("5. 退出程序")

        choice = input("请输入你的选择：")
        data = None  # 初始化data变量，用于保存查询结果

        if choice == '1':
            todo_id = int(input("请输入任务ID："))
            data = get_todo(todo_id)
        elif choice == '2':
            user_id = int(input("请输入用户ID："))
            data = get_user_todos(user_id)
        elif choice == '3':
            user_id = int(input("请输入用户ID："))
            data = get_unfinished_todos(user_id)
        elif choice == '4':
            print("将查询结果保存到JSON文件。")
            save_to_json(data)
        elif choice == '5':
            print("退出程序。")
            break
        else:
            print("无效的选择，请重新输入。")

