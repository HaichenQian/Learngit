import os

# os.getenv(key, default=None)，default表示找不到时返回的默认值，非必填
print(os.getenv("USERNAME"))
print(os.getenv("OS"))
print(os.getenv("USERPROFILE"))
print(os.getenv("ABCXYZ123"))