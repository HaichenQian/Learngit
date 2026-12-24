import requests
import time

# url = "https://baidu.com"
# header = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/54.0.2840.99 Safari/537.36"}

# try:
#     response = requests.get(url, timeout=(3, 10), headers=header)  # 设置连接超时为3秒，读取超时为10秒

#     response.raise_for_status()  # 不能忘记，否则HTTPError异常不会被捕获
# except requests.exceptions.Timeout as e:
#     print("请求超时: ", e)
# except requests.exceptions.ConnectionError as e:
#     print("连接错误: ", e)
# except requests.exceptions.HTTPError as e:
#     print("HTTP错误: ", e)
#     print("响应状态码: ", e.response.status_code)
# except requests.exceptions.TooManyRedirects as e:
#     print("重定向次数过多: ", e)
# except requests.exceptions.RequestException as e:
#     print("其他请求异常: ", e)

# else:  # 要加上请求成功的说明，否则如果请求成功了，但是没有任何输出，可能会让人误以为请求失败了
#     print("请求成功，响应状态码: ", response.status_code)
#     print("响应内容: ", response.text[:100])  # 打印前100个字符的响应内容

# finally:
#     print("请求结束")


# # 封装函数
# def get_html(url):
#     header = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/54.0.2840.99 Safari/537.36"}

#     try:
#         response = requests.get(url, timeout=(3, 10), headers=header)  # 设置连接超时为3秒，读取超时为10秒

#         response.raise_for_status()  # 不能忘记，否则HTTPError异常不会被捕获
#     except requests.exceptions.Timeout as e:
#         print("请求超时: ", e)
#     except requests.exceptions.ConnectionError as e:
#         print("连接错误: ", e)
#     except requests.exceptions.HTTPError as e:
#         print("HTTP错误: ", e)
#         print("响应状态码: ", e.response.status_code)
#     except requests.exceptions.TooManyRedirects as e:
#         print("重定向次数过多: ", e)
#     except requests.exceptions.RequestException as e:
#         print("其他请求异常: ", e)

#     else:  # 要加上请求成功的说明，否则如果请求成功了，但是没有任何输出，可能会让人误以为请求失败了
#         print("请求成功，响应状态码: ", response.status_code)
#         return response.text  # 返回响应内容

#     return None

# url = "https://google.com"
# html = get_html(url)
# if html is not None:  # 不写if html是因为有可能获取之后html的内容只有“”，这时候也是获取成功的
#     print("响应内容: ", html[:100])  # 打印前100个字符的响应内容
# else:
#     print("请求失败，未获取到响应内容")


# 带有尝试次数的封装函数
def get_html(url, max_retries=3):
    header = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/54.0.2840.99 Safari/537.36"}

    for attempt in range(1, max_retries + 1):
        print(f"尝试第 {attempt} 次请求...")

        try:
            response = requests.get(url, timeout=(3, 10), headers=header)  # 设置连接超时为3秒，读取超时为10秒

            response.raise_for_status()  # 不能忘记，否则HTTPError异常不会被捕获
        except requests.exceptions.Timeout as e:
            print("请求超时: ", e)
        except requests.exceptions.ConnectionError as e:
            print("连接错误: ", e)
        except requests.exceptions.HTTPError as e:
            print("HTTP错误: ", e)
            print("响应状态码: ", e.response.status_code)
        except requests.exceptions.TooManyRedirects as e:
            print("重定向次数过多: ", e)
        except requests.exceptions.RequestException as e:
            print("其他请求异常: ", e)

        else:  # 要加上请求成功的说明，否则如果请求成功了，但是没有任何输出，可能会让人误以为请求失败了
            print("请求成功，响应状态码: ", response.status_code)
            return response.text  # 返回响应内容
        if attempt < max_retries:
            print("请求失败，2秒后重试...")
            time.sleep(2)  # 等待2秒后重试

    return None

url = "https://google.com"
html = get_html(url, 3)
if html is not None:  # 不写if html是因为有可能获取之后html的内容只有“”，这时候也是获取成功的
    print("响应内容: ", html[:100])  # 打印前100个字符的响应内容
else:
    print("请求失败，未获取到响应内容")