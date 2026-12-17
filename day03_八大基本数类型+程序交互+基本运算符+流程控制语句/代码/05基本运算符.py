# -*-coding: Utf-8 -*-
# @File : 05基本运算符 .py
# author: Chimengmeng
# blog_url : https://www.cnblogs.com/dream-ze/
# Time：2024/7/17

# 算数运算符
# 逻辑运算符
# 比较运算符
# 增量运算符
# ...

# 【一】算数运算符
# 进行算数运算的运算符
# + - * / % ** //
a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)  # 取余数
print(a ** b)  # 幂次方
print(a // b)  # 取模

# 【二】比较运算符
# > >= < <= == !=
a = 10
b = 3
print(a > b)
print(a >= b)
print(a < b)
print(a <= b)
print(a == b)
print(a != b)

# 【三】赋值运算符
# = += -= *= /= %= //= **=
a = 10
b = 3

a += b
# a = a + b
print(a)  # 13

a -= b
# a = a - b
print(a)  # 10

a *= b
# a = a *  b
print(a)  # 30

a /= b  # 30 / 10
print(a)  # 10.0

a %= b
# a = a % b
# 10.0 % 3 = 1.0
print(a)

a //= b  #
# a = a // b
# 1.0 // 3
print(a)  # 0.0

# 【1】链式赋值
a = b = c = d = 99

# 【2】交叉赋值
a = 10
b = 3
print(a)
print(b)
a, b = b, a

print(a)
print(b)

# 【3】解压赋值
# 可以将列表 / 元组 / 集合 能够索引取值的类型中的每一个元素按照位置获取出来
num_list = [1, 2, 3]
a, b, c = num_list
# a,b,c = [1, 2, 3]
print(a)
print(b)
print(c)

# 列表中的元素个数不够前面的变量解压的时候就会报错
# a, b, c, d = num_list
# print(d)
# not enough values to unpack (expected 4, got 3)

# 如果列表中的元素多余位置变量的时候也会报错
# a, b = num_list
# print(a)
# print(b)  # too many values to unpack (expected 2)

# 可以用下划线来存储不需要的变量值
# a, b, _ = num_list
# print(a)
# print(b)

# 【四】逻辑运算符
# 与或非
# 与 ： 两者都必须 and
# 或 ： 两者任一 or
# 非 ： 取反 not
a = 10
b = -10
print(a > 0 and b < 0)
print(a > 0 and b > 0)
print(a > 0 or b < 0)
print(a > 0 or b > 0)
# a < 0 False not False ==> True
print(not a < 0)

# 连续多个and
print(10 > 0 and 5 > 0 and 3 < 0)  # False
print(10 > 0 and 5 > 0 or 3 < 0)  # True
print(10 > 0 or 5 > 0 or 3 < 0)  # True

# 提高运算的优先级 对优先的部分加 ()

# 运算优先级 ： not > and > or
print(3 > 4 and 4 > 3 or 1 == 3 and 'x' == 'x' or 3 > 3)
#       假  and  真    or  假   and       真     or    假
#             假         or         假     or  假

print(3 > 4 and (4 > 3 or 1 == 3) and ('x' == 'x' or 3 > 3))
#       假  and   真    or  假   and       真     or    假
#       假  and    真  and 真
# 假

# 【五】成员运算
# 判断某个成员在某个成员里面
# in / not in
num_list = [1, 2, 3]
print(1 in num_list)
print(6 in num_list)
print(6 not in num_list)

# 【六】身份运算
# 判断这这个值是否是另一个值
a = 1
b = "1"
print(a == b)  # 比较值 # False
print(a != b)  # True
print(a is b)  # False
print(a is not b)  # True

# 【== 和 is 的区别】
# == 比较的是值 两个值是否相等
# is 比较的是值 和 内存地址是否相等

name = "dream"
name_one = "dream"
print(id(name))
print(id(name_one))
print(name == name_one)  # True
print(name is name_one)  # True
