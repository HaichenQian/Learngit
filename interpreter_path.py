import sys

print("当前Python解释器路径：")
print(sys.executable)

print("当前Python环境目录：")
print(sys.prefix)

print("是否正在使用虚拟环境：")
print(sys.prefix != sys.base_prefix)

# 使用终端来运行文件时是使用虚拟环境，vscode会使用默认环境