import json

# 1. dict转变成json的string
# dict和json的string区别：打印出来的时候True以及string是单引号还是双引号
# dict：True，单引号；  json_string：true，双引号
person = {"Name":"QHC", "age":18, "tel":["13092455732", "18851869782"], "IsSingle":False}
print(person)
print(type(person))
JsonStr = json.dumps(person)
# JsonStr = json.dumps(person, indent=4)  # 首行缩进4个字符，美观化输出
# JsonStr = json.dumps(person, indent=4, sort_keys=True)  # 对每个键值对进行排序，看key的排序

print(JsonStr)
print(type(JsonStr))

# print(person[0], JsonStr[0])  # person[0]会报错，因为dict没有[]下标操作
print(person['Name'], JsonStr[0])  # person[0]会报错，因为dict没有[]下标操作

json.dump(person, open('python-practice/json_person', 'w'))
# json.dump(person, open('python-practice/json_person', 'w'), indent=4)
# json.dump(person, open('python-practice/json_person', 'w'), indent=4, sort_keys=True)


# json_str转换成python对象
pyobj = json.loads(JsonStr)
print(pyobj)
print(type(pyobj))

person2 = json.load(open('python-practice/json_person', 'r'))
print(person2)
print(type(person2))