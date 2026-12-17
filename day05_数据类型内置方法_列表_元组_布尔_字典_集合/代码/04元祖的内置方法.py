# -*-coding: Utf-8 -*-
# @File : 04元祖的内置方法 .py
# author: Chimengmeng
# blog_url : https://www.cnblogs.com/dream-ze/
# Time：2024/7/19

# 元组定义
# 变量民 = (元素1, 元素2, 元素3, ...)

# 强调：
# 一个元素的元组也要加 ,
num_tuple = (1)
print(num_tuple, type(num_tuple))  # 1 <class 'int'>
num_tuple = (1,)
print(num_tuple, type(num_tuple))  # 1 (1,) <class 'tuple'>

# 在定义字符串或者其他数据类型的时候不要闲着没事加一个 ,
name_str = "dream",
print(name_str, type(name_str))  # ('dream',) <class 'tuple'>

# 【1】类型强制转换
# 可以将可迭代类型转换为元祖
print(tuple("dream"))
print(tuple([1, 2, 4, 3]))
print(tuple({1, 2, 4, 3}))
print(tuple({"name": "dream", "age": 18}))
# print(tuple(1)) # 'int' object is not iterable

# 【2】索引取值
num_tuple = (1, 2, 3, 4, 5, 6)
print(num_tuple[0])
# 可以索引取值 但是不能索引修改值
# num_tuple[0]= 999 # 'tuple' object does not support item assignment

# 【3】可以切片
# [起始索引:结束索引:步长]
print(num_tuple[1:3])
print(num_tuple[0:3:2])
print(num_tuple[::-1])

# sort 是列表的排序方法 不是元组的
# num_tuple.sort()

# 【4】计算长度 len

# 【5】成员运算 in / not in

# 【6】遍历循环
# for 循环 + while 循环

# 【7】元组拼接
num_tuple_one = (1, 2, 3)
num_tuple_two = (4, 5, 6)

# 元组.__add__(元组) ---> 返回一个新的元组不会影响到原来的元组
print(num_tuple_one.__add__((1,)))

# 方式一 直接将两个元祖进行 __add__
num_tuple_one = num_tuple_one.__add__(num_tuple_two)
print(num_tuple_one)  # (1, 2, 3, 4, 5, 6)
# 方式二 使用 + 进行拼接
print(num_tuple_one + num_tuple_two)  # (1, 2, 3, 4, 5, 6, 4, 5, 6)

# 【8】元组可以重复
# 元祖 * 数字 ----> 将当前元祖内的所有元素 重复 指定次数并添加到新的列表中
print(num_tuple_two * 3)

# 【9】元组不支持索引修改元素和删除元祖中的元素
# num_tuple_two[0] = 999 # 'tuple' object does not support item assignment
# del num_tuple_two[0] # 'tuple' object doesn't support item deletion
# print(num_tuple_two)

#