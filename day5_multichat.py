import os
from dotenv import load_dotenv
from openai import (
    OpenAI,
    APIError,
    APIStatusError,
    APIConnectionError,
    APITimeoutError
)

load_dotenv()  # 加载环境变量

# api_key检测
api_key = os.environ.get('DEEPSEEK_API_KEY')
if not api_key:
    raise ValueError("未配置DEEPSEEK_API_KEY，请检查.env文件")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com",
)

print("========== AI 聊天助手 ==========")
print("输入clear清空聊天记录")
print("输入 'exit' 或 'quit' 退出程序")

SYSTEM_PROMPT = "你是一名Python编程老师。"  # 这样的写方式更容易维护和修改
messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
]  
while True:
    print("\n请输入你的问题：")
    user_input = input("用户: ").strip()  # 去除输入的前后空格
    if not user_input:
        print("输入不能为空，请重新输入。")
        continue
    if user_input.lower() in ['exit', 'quit']:
        print("退出程序。")
        break
    if user_input.lower() == 'clear':
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
        ]
        print("聊天记录已清空。")
        continue
    messages.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model="deepseek-flash",
            messages=messages,
            stream=False,
            reasoning_effort="low",
            extra_body={"thinking": {"type": "enabled"}},
        )

    except APITimeoutError:
        print("请求超时，请稍后重试")
        messages.pop()  # 因为请求失败，所以将用户输入从消息列表中移除，防止信息污染
        continue

    except APIConnectionError:
        print("网络连接失败，请检查网络")
        messages.pop()
        continue

    except APIStatusError as e:  # HTTP的状态码和API的状态码的错误异常的方式不一样，API不需要raise_for_status()，直接捕获异常即可
        code = e.status_code

        if code == 400:
            print("请求格式错误，请检查输入内容")

        elif code == 401:
            print("未授权，请检查API密钥")

        elif code == 402:
            print("账户余额不足，请检查账户余额")

        elif code == 408:
            print("服务器报告请求超时，请稍后重试")

        elif code == 422:
            print("请求参数错误，请检查模型参数")

        elif code == 429:
            print("请求频率过高，请稍后重试")

        elif code == 500:
            print("服务器内部错误，请稍后重试")

        elif code == 503:
            print("服务器繁忙，请稍后重试")

        else:
            print("其他HTTP错误：", code)

        messages.pop()
        continue

    except APIError as e:
        print("其他API错误：", e)
        messages.pop()
        continue

    # 请求成功后执行
    reply = response.choices[0].message.content

    print("AI:", reply)

    messages.append({"role": "assistant", "content": reply})

