import requests
import time
from requests.exceptions import (
    Timeout,
    ConnectionError,
    HTTPError,
    TooManyRedirects,
    RequestException
)

def get_html(url, timeout=0.001):
    try:
        response = requests.get(url, timeout=timeout)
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

url = "https://google.com"
html = get_html(url)
if html is not None:
    print("响应内容: ", html[:100])
else:
    print("请求失败，未获取到响应内容。")

urls = [
    "https://httpbin.org/status/200",
    "https://httpbin.org/status/403",
    "https://httpbin.org/status/404",
    "https://httpbin.org/status/500"
]

for url in urls:
    html = get_html(url, timeout=3)
    if html is not None:
        print(f"请求 {url} 成功，响应内容: ", html[:100])
    else:
        print(f"请求 {url} 失败，未获取到响应内容。")

url2 = url = "https://example.invalid"
html2 = get_html(url2, timeout=3)
if html2 is not None:
    print(f"请求 {url2} 成功，响应内容: ", html2[:100])
else:
    print(f"请求 {url2} 失败，未获取到响应内容。")