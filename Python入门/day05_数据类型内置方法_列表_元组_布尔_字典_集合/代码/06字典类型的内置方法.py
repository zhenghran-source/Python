# -*-coding: Utf-8 -*-
# @File : 06字典类型的内置方法 .py
# author: Chimengmeng
# blog_url : https://www.cnblogs.com/dream-ze/
# Time：2024/7/19

# 字典语法
# {"key":"value"} 以键值对存储数据

#   ○ 字典中的数据是无序的，不能通过索引来访问，而是通过键来访问。
#   ○ 字典中的键必须是不可变的，通常使用字符串、数字或布尔值作为键。
#   ○ 字典中的值可以是任意类型，包括数字、字符串、列表、字典等

data_dict = {
    "name": "dream",
    "age": 18,
    "gender": "male"
}
# 【1】取值
# （1）按照键中扩号取值 字典[key]
print(data_dict["name"])
# 字典中没有的键 如果[]取值就会报错 键不存在
# （2）字典.get(键) 取值
print(data_dict.get("name"))
# 字典.get(键) 取值 如果字典中没有当前键对应的值 返回的就是None
print(data_dict.get("hobby"))  # None
# 取不到的时候指定默认值
print(data_dict.get("hobby", "music"))  # music

# 【2】计算长度：计算当前字典中的键值对个数
print(len(data_dict))  # 3

# 【3】成员运算：判断某个键是否在字典中
# 某个键而不是某个值
print("name" in data_dict)  # True
print("dream" in data_dict)  # False

# 【4】增加
# 向字典中添加数据 因为字典是键值对数据 所以纪要添加键又要添加值
# 字典最大的特性 是 有则添加 无则修改
data_dict = {
    "name": "dream",
    "age": 18,
    "gender": "male"
}

# （1）方式一：字典[key] = value
print(data_dict["name"])  # dream
data_dict["name"] = "opp"
print(data_dict["name"])  # opp
data_dict["hobby"] = "music"
print(data_dict)  # {'name': 'opp', 'age': 18, 'gender': 'male', 'hobby': 'music'}

# （2）方式二：字典.update({key:value})
data_dict_detail = {
    "phone": "12563639696",
    "addr": "中国上海",
    "id": "001"
}
# 遍历新字典 添加到旧字典中
'''
for i in data_dict_detail:
    # print(i)
    # print(data_dict_detail[i])
    data_dict[i] = data_dict_detail[i]
print(data_dict)
'''
# 字典.update(键=值)
# 如果是遍历循环 键不会随着遍历而改变 一直是同一个
'''
for i in data_dict_detail:
    # print(i)
    # print(data_dict_detail[i])
    data_dict.update(key=data_dict_detail[i])
    print(data_dict)
'''
# 字典.update(字典)
# data_dict.update(data_dict_detail)
# print( data_dict)  # {'name': 'opp', 'age': 18, 'gender': 'male', 'hobby': 'music', 'phone': '12563639696', 'addr': '中国上海', 'id': '001'}

# setdefault(key,value) # 向字典中设置当前键 所对应的默认值
print(data_dict)
for i in data_dict_detail:
    data_dict.setdefault(i, data_dict_detail[i])
print(data_dict)

# 【5】删除
data_dict_detail = {
    "phone": "12563639696",
    "addr": "中国上海",
    "id": "001"
}

# 方式一：del 字典[key] 按照键删除字典中对应的键值对
print(data_dict_detail)
del data_dict_detail["phone"]
print(data_dict_detail)

# 方式二：字典.pop(key) 按照键删除字典中对应的键值对弹出
res = data_dict_detail.pop("addr")
print(res)
print(data_dict_detail)

# 方式三：清空字典
data_dict_detail.clear()
print(data_dict_detail)  # {}

# 方式四：弹出默认的最后一个位置的键值对
data_dict_detail = {
    "phone": "12563639696",
    "addr": "中国上海",
    "id": "001"
}
print("-----")
res = data_dict_detail.popitem()
print(res)  # ('id', '001')
print(data_dict_detail)

# 【6】补充方法
# （1）取出字典中所有的键对
print(data_dict_detail.keys(), type(data_dict_detail.keys()))
print("name" in data_dict_detail.keys())
print(list(data_dict_detail.keys()))

# （2）获取字典中的值对
print(data_dict_detail.values())

# （3）获取字典中的键值对
print(data_dict_detail.items())

for key, value in data_dict_detail.items():
    print(f"key :>>>> {key}")
    print(f"value :>>>> {value}")

# 【7】可以for循环遍历