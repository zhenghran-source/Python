# -*-coding: Utf-8 -*-
# @File : 03字符串的内置方法 .py
# author: Chimengmeng
# blog_url : https://www.cnblogs.com/dream-ze/
# Time：2024/7/17

# 数据类型的内置方法
# 当我们在操作 字符串 / 列表
# 想到对字符串或者列表做一些高级的操作
# 字符串 判断这个字符是否以 某个字符开头
# 列表 添加元素 删除元素 修改元素 ...

# 官方就根据上面的功能给我们提供了一些公共的接口(方法)

# 【一】整数类型
# 语法 变量名=整数值

num = 42

# 【1】强制类型转换
# 可以将符合整数类型的字符串强制转换成整数类型
num_str = "55"
num_str_int = int(num_str)
print(num_str, type(num_str))  # 55 <class 'str'>
print(num_str_int, type(num_str_int))  # 55 <class 'int'>

# 【2】进制转换
# 十进制 ： 我们平常使用的数字就是十进制
# 二进制 : 每一个元素组成都小于2 并且 以 0b 开头
print(bin(999))  # 0b1111100111
# 八进制 ： 每一个元素组成都小于8 并且 以 0o 开头
print(oct(999))  # 0o1747
# 十六进制 ：在元素中会出现大写或小写字母 以 0x 开头
print(hex(999))  # 0x3e7

# 【3】int 也能做类型转换
print(int("0b1111100111", 2))  # 999
print(int("0o1747", 8))  # 999
print(int("0x3e7", 16))  # 999

# 【二】浮点数类型
# 语法 变量名=浮点数值
# 【1】强制类型转换
# 能够将符合浮点数格式的字符串转换为浮点数
print(float("1.11"))

# 【整数类型和浮点数类型方法补充】
# 【1】判断当前字符串是否符合整数类型格式
num1 = b'4'  # bytes
print(num1, type(num1))  # b'4' <class 'bytes'>
num2 = '4'  # unicode，Python 3 中不需要在字符串前加 'u'
num3 = '四'  # 中文数字
num4 = 'Ⅳ'  # 罗马数字

# 【2】判断当前数字是否符合数字类型
print(num1.isdigit())  # True
print(num2.isdigit())  # True
print(num3.isdigit())  # False
print(num4.isdigit())  # False
# 二进制形式和字符串形式的整数类型都是整数
# 中文汉字和罗马数字不符合整数类型

# 【3】判断当前字符串
#
# print(num1.isdecimal())
print(num2.isdecimal())  # "4"
print(num3.isdecimal())  # "四"
print(num4.isdecimal())  # "Ⅳ"

# 小结
# 在Python中没有判断当前字符串是否是浮点数格式的方法


age = input("请输入年龄 :>>>> ")
if age.isdigit():
    age = int(age)
else:
    print(f"当前 {age} 不是合法的数字")
