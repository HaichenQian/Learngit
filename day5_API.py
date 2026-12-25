# import os
# from openai import OpenAI
# from dotenv import load_dotenv

# load_dotenv()  # 加载环境变量

# client = OpenAI(
#     api_key=os.environ.get('DEEPSEEK_API_KEY'),
#     base_url="https://api.deepseek.com",
# )

# response = client.chat.completions.create(
#     model="deepseek-flash",
#     messages=[
#         {"role": "system", "content": "You are a helpful assistant"},
#         {"role": "user", "content": "Hello"},
#     ],
#     stream=False,
#     reasoning_effort="low",  # 思考强度有low、high和max三档
#     extra_body={"thinking": {"type": "enabled"}},
# )

# print(response.choices[0].message.content)

# # 测试
# import os
# from openai import OpenAI
# from dotenv import load_dotenv

# load_dotenv()  # 加载环境变量

# client = OpenAI(
#     api_key = os.getenv("DEEPSEEK_API_KEY"),  # 使用os.getenv获取环境变量
#     base_url = "https://api.deepseek.com",
# )

# response = client.chat.completions.create(
#     model = "deepseek-flash",
#     messages = [
#         {"role" : "system", "content": "你是一名Python编程老师。"},
#         {"role" : "user", "content": "解释一下python中的字典是什么"},
#     ],
#     stream = False,
#     reasoning_effort = "low",
#     extra_body = {"thinking": {"type": "enabled"}},
# )

# print(response.choices[0].message.content)


# # 模型的响应内容的其他信息
# # 1. 完整返回结果
# print(response.model_dump_json(indent=4))

# # 2. 使用的模型
# print("模型名称：", response.model)

# # 3. 回答数量
# print("回答数量：", len(response.choices))

# # 4. 回答角色
# print("回答角色：", response.choices[0].message.role)

# # 5. 回答内容
# print("回答内容：", response.choices[0].message.content)

# # 6. 结束原因
# print("结束原因：", response.choices[0].finish_reason)

# # 7. Token消耗
# if response.usage:
#     print("输入Token：", response.usage.prompt_tokens)
#     print("输出Token：", response.usage.completion_tokens)
#     print("总计Token：", response.usage.total_tokens)



# 更换信息
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()  # 加载环境变量

client = OpenAI(
    api_key = os.getenv("DEEPSEEK_API_KEY"),  # 使用os.getenv获取环境变量
    base_url = "https://api.deepseek.com",
)

question = input("请输入你的问题：")
response = client.chat.completions.create(
    model = "deepseek-flash",
    messages = [
        {"role" : "system", "content": "你是一个腹有诗书气自华的老者，知识渊博，善于解答各种问题。"},
        {"role" : "user", "content": question},
    ],
    stream = False,
    reasoning_effort = "low",
    extra_body = {"thinking": {"type": "enabled"}},
)

print(response.choices[0].message.content)
if response.usage:
    print("输入Token：", response.usage.prompt_tokens)
    print("输出Token：", response.usage.completion_tokens)
    print("总计Token：", response.usage.total_tokens)