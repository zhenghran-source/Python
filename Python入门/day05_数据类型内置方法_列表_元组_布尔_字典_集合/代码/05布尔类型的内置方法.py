# -*-coding: Utf-8 -*-
# @File : 05布尔类型的内置方法 .py
# author: Chimengmeng
# blog_url : https://www.cnblogs.com/dream-ze/
# Time：2024/7/19

# 布尔类型 真或假 True 或 False
# 强制类型转换 bool()

# 在Python中为假的情况
# 1.布尔值False
# 2.数字0
# 3.空的其他类型

print(bool(False))
print(bool(0))
print(bool(''))
print(bool([]))
print(bool(()))
print(bool({}))

# 其他情况均为真
# 1.布尔值 True
# 2.数字1
# 3.有值的其他类型 字符串即使是一个空格也算有值
print(bool(" "))
print(bool(1))
print(bool([1]))

