# 导入 requests 包
import requests

# 菜鸟教程的示例
# # 发送请求
# x = requests.get('https://www.runoob.com/')

# # 返回网页内容
# # print(x.text)

# print(x.encoding)  # 获取响应内容的编码格式

# print(x.status_code)  # 获取响应状态码
# print(x.reason)  # 获取响应状态码的原因

# print(x.headers)  # 获取响应头
# print(x.request.headers)  # 获取请求头
# # print(x.content)  # 获取响应内容

# print(x.cookies)  # 获取响应的 cookie
# print(x.url)  # 获取请求的 url
# print(x.history)  # 获取请求的历史记录
# print(x.elapsed)  # 获取请求的耗时
# print(x.request)  # 获取请求对象

# # 发送请求
# x = requests.get('https://www.runoob.com/try/ajax/json_demo.json')

# # 返回 json 数据
# print(x.json())

# # 使用requests.request()方法发送请求
# x = requests.request('get', 'https://www.runoob.com')
# print(x.status_code)  # 获取响应状态码

# # 使用 params 参数传递查询参数和设置请求头

# kw = {'s':'python 教程'}

# # 设置请求头
# headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/54.0.2840.99 Safari/537.36"}
 
# # params 接收一个字典或者字符串的查询参数，字典类型自动转换为url编码，不需要urlencode()
# response = requests.get("https://www.runoob.com/", params = kw, headers = headers)

# # 查看响应状态码
# print (response.status_code)

# # 查看响应头部字符编码
# print (response.encoding)

# # 查看完整url地址
# print (response.url)

# # 查看响应内容，response.text 返回的是Unicode格式的数据
# # print(response.text)

# # 发送post请求
# x = requests.post('https://www.runoob.com/try/ajax/demo_post.php')

# # 返回网页内容
# print(x.text)

# # 带参数的post请求
# # 表单参数，参数名为 fname 和 lname
# myobj = {'fname': 'RUNOOB','lname': 'Boy'}

# # 发送请求
# x = requests.post('https://www.runoob.com/try/ajax/demo_post2.php', data = myobj)

# # 返回网页内容
# print(x.text)


##################################################################################################################################################
##################################################################################################################################################

# GPT的示例
# # GET请求示例
# url = "https://jsonplaceholder.typicode.com/todos/1"

# response = requests.get(url, timeout=10)  # 这里的timeout设置的意义在于防止请求无限期地等待，如果在10秒内没有收到响应，则抛出requests.exceptions.Timeout异常

# print(response.status_code)
# print(response.text)

# data = response.json()

# print(type(data))
# print(data["title"])
# print(data["completed"])

# # 自己关于get的一些小测试
# kw = {'userId': 1}
# x = requests.get("https://jsonplaceholder.typicode.com/todos", params=kw)
# print(x.status_code)
# print(x.text)
# # 注意：这里的params参数会自动将字典转换为url编码的查询参数，所以最终请求的url会变成：https://jsonplaceholder.typicode.com/todos?userId=1
# # 但是如果使用url进行查询，无论userId为多少都返回一个东西，因为todos/1表示获取id为1的待办事项，这个接口会直接返回对应的数据，忽略提供的userId筛选条件

# kw2 = {'userId': 1, 'id': 1}
# x = requests.get("https://jsonplaceholder.typicode.com/todos", params=kw2)
# print(x.status_code)
# print(x.text)
# # 这样就只会查询到userId为1且id为1的待办事项，返回的结果是一个列表，里面只有一个字典元素

# # GET带参数请求示例
# url = "https://jsonplaceholder.typicode.com/posts"

# params = {
#     "userId": 1
# }

# response = requests.get(url, params=params, timeout=10)  # 获取posts中userId为1的所有帖子

# data = response.json()

# for item in data:
#     print(item["title"])  # 打印帖子中的所有title字段

# # POST请求示例
# url = "https://jsonplaceholder.typicode.com/posts"

# data = {
#     "title": "学习Agent开发",
#     "body": "今天学习HTTP和API",
#     "userId": 1
# }

# response = requests.post(url, json=data, timeout=10)

# print(response.status_code)
# print(response.json())
# # JSONPlaceholder 是免费的模拟接口，无需注册和 API Key，适合练习。它的写入操作是模拟的，提交的数据不会真正持久保存。

