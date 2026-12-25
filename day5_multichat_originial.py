import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()  # 加载环境变量

client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)

print("========== AI 聊天助手 ==========")
print("输入clear清空聊天记录")
print("输入 'exit' 或 'quit' 退出程序")

messages = [
    {"role": "system", "content": "你是一名Python编程老师。"},
]  
while True:
    print("\n请输入你的问题：")
    user_input = input("用户: ")
    if user_input.lower() in ['exit', 'quit']:
        print("退出程序。")
        break
    if user_input.lower() == 'clear':
        messages = [
            {"role": "system", "content": "你是一名Python编程老师。"},
        ]
        print("聊天记录已清空。")
        continue
    messages.append({"role": "user", "content": user_input})
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=messages,
        stream=False,
        reasoning_effort="low",
        extra_body={"thinking": {"type": "enabled"}},
    )
    reply = response.choices[0].message.content
    print("AI: ", reply)
    messages.append({"role": "assistant", "content": reply})

