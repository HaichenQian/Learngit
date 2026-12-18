# **任务：**在 python-practice 中写一个 Python 程序，实现：
# 1. 让用户输入姓名和当天的学习内容。
# 2. 将输入保存到一个文本文件。
# 3. 再读取这个文本文件，并把内容打印到终端。
# 4. 从终端运行程序，检查生成的文件内容。

import os

name  = input("please input your name: ")
context = input("please input your learning content: ")
filename = "learning_log.txt"
dir_path = "python-practice"

with open(os.path.join(dir_path, filename), "a", encoding="utf-8") as f:
    f.write(f"姓名: {name}\n")
    f.write(f"学习内容: {context}\n")

with open(os.path.join(dir_path, filename), "r", encoding="utf-8") as f:
    print(f.read())