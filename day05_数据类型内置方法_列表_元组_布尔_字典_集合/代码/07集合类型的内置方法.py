# -*-coding: Utf-8 -*-
# @File : 07集合类型的内置方法 .py
# author: Chimengmeng
# blog_url : https://www.cnblogs.com/dream-ze/
# Time：2024/7/19

# 集合的特点是无序且去重
# 集合 变量名 = {元素1,元素2, 元素3, ...}

# 【1】支持类型强制转换
# 可以将其他类型转换为 集合
print(set("dreammmmm"))
print(set(list("dreammmmm")))
print(set(tuple("dreammmmm")))
print(set({"a": "1", "b": 2, "c": 3, "c": 4}))

# 【2】添加元素
num_set = {1, 2, 3, 4, 5}
# 添加单个元素
print(num_set.add(6))  # None
print(num_set)  # {1, 2, 3, 4, 5, 6}

# 一次性添加多个元素
num_set.update([11, 22, 33])
print(num_set)
# 【3】删除元素
num_set.remove(11)  # {1, 2, 3, 4, 5, 6, 11, 22, 33}
print(num_set)  # {1, 2, 3, 4, 5, 6, 22, 33}

# 集合 的 pop 是默认弹出第一个元素 而列表的pop默认是弹出最后一个位置的元素
num_set = set("dream")
print(num_set)  # {'e', 'd', 'r', 'a', 'm'}
print(num_set.pop())  # e 索引为0的位置
print(num_set)  # {'d', 'r', 'a', 'm'}

# 删除指定的元素 discard 如果元素不存在不会报错
num_set.discard("m")
print(num_set)

# 【公用方法】
# 计算长度 len
# 遍历循环 for
# 成员运算 in / not in

# remove ： 删除指定值数据 如果数据不存在就会报错 如果存在就会直接删除
num_set.remove(11)

