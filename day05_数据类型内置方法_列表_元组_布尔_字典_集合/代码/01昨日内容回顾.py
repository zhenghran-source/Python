# -*-coding: Utf-8 -*-
# @File : 01昨日内容回顾 .py
# author: Chimengmeng
# blog_url : https://www.cnblogs.com/dream-ze/
# Time：2024/7/19

# 【一】三元表达式
# 为真的结果 if 判断条件 else 为假的结果
# 三元表达式只适用于简短的逻辑运算
# ()[判断表达式] ---> 判断表达式 ---> 真或假 ---> 1 / 0 ---> ()[1/0]
# {}[判断表达式] ---> 判断表达式 ---> 真或假 ---> True / False ---> {}[1/0]

# 【二】数据类型的内置方法
# 【1】整数类型的内置方法
# 可以将符合整数格式的字符串强制转换为整数
# 整数就是运来进行数学运算的
# 进制转换
# bin 十进制转二进制
# oct 十进制转八进制
# hex 十进制转十六进制

# print(bin(999))  # 0b1111100111
# print(oct(999))  # 0o1747
# print(hex(999))  # 0x3e7

# int 进行进制转换 能将其他进制的结果转换为十进制

# 【2】浮点数类型的内置方法
# 强制类型转换
# 可以将符合浮点数格式的字符串强制转换为浮点数

# 补充一个方法：判断当前字符串是否符合整数类型格式
# isdigit() ---> True / False


# 【三】字符串类型
# ==========================================
# 【三】字符串类型
# ==========================================

# 1. 强制类型转换 ---> 将其他类型转换为字符串类型
num = 123
print(str(num))  # '123'
print(type(str(num)))  # <class 'str'>
print(str(3.14))  # '3.14'
print(str(True))  # 'True'
print(str([1, 2, 3]))  # '[1, 2, 3]'

# 2. 字符串拼接
# 方式一：+ 号拼接
# join() 方法要求列表中的元素必须是字符串类型
s1 = "hello"
s2 = "world"
print(s1 + " " + s2)  # 'hello world'

# 方式二：''.join(可迭代类型)
# 可迭代类型：列表、元组、字符串等可以 for 循环遍历的类型
lst = ["a", "b", "c"]
print("".join(lst))  # 'abc'
print("-".join(lst))  # 'a-b-c'
print("|".join("123"))  # '1|2|3' (字符串本身也是可迭代的)

# 3. 索引取值（正向 / 负向）
# 字符串可以被索引取值，但是不能被索引修改值
s = "python"
# 正向索引：从 0 开始
print(s[0])  # 'p'
print(s[1])  # 'y'
# 负向索引：从 -1 开始（最后一个字符）
print(s[-1])  # 'n'
print(s[-2])  # 'o'
# 尝试修改会报错：
# s[0] = "P"             # ❌ TypeError: 'str' object does not support item assignment

# 4. 切片 [起始索引:结束索引:步长]
# 默认步长是 1，顾头不顾尾（包含起始，不包含结束）
s = "abcdefg"
print(s[1:4])  # 'bcd'   （取索引 1,2,3）
print(s[:3])  # 'abc'   （从头取到索引 2）
print(s[3:])  # 'defg'  （从索引 3 取到末尾）
print(s[:])  # 'abcdefg'
print(s[::2])  # 'aceg'  （步长为 2）
print(s[::-1])  # 'gfedcba'（字符串翻转）

# 5. 计算长度 len()
s = "hello"
print(len(s))  # 5
print(len(""))  # 0

# 6. 成员运算 in / not in
s = "hello world"
print("hello" in s)  # True
print("python" in s)  # False
print("python" not in s)  # True
print("o" in s)  # True（单个字符也可以）

# 7. 去除特殊字符 .strip() / .lstrip() / .rstrip()
# 只能去除首尾两端的特殊字符，中间的不受影响
s = "   hello world   "
print(s.strip())  # 'hello world'（默认去除首尾空格/换行）
print(s.lstrip())  # 'hello world   '（只去左侧）
print(s.rstrip())  # '   hello world'（只去右侧）

s2 = "***hello***"
print(s2.strip("*"))  # 'hello'（指定去除的字符）
print(s2.lstrip("*"))  # 'hello***'
print(s2.rstrip("*"))  # '***hello'

s3 = "\nhello\n"
print(s3.strip())  # 'hello'（换行也能去）

s4 = "  hello  world  "
print(s4.strip())  # 'hello  world'（中间空格保留）

# 8. 切分字符串 .split()
# 按照指定字符切分，切分字符会消失
# 默认按照空格切分，切完的结果是列表
s = "a|b|c"
print(s.split("|"))  # ['a', 'b', 'c']（指定字符切分）
print(s.split("|")[0])  # 'a'（可以索引取）

s2 = "hello world python"
print(s2.split())  # ['hello', 'world', 'python']（默认按空格）
print(s2.split(" "))  # ['hello', 'world', 'python']（效果同上）
print(s2.split(" ", 1))  # ['hello', 'world python']（限制切 1 次）

s3 = "a,b,c,d"
print(s3.split(","))  # ['a', 'b', 'c', 'd']
# 强制类型转换 ---> 将其他类型转换为字符串类型
# 【1】必须掌握的内置方法
# 字符串拼接 + / ''.join(可迭代类型) 可迭代类型可以for循环遍历的类型
# 索引取值 正向索引 / 负向索引 ---> 字符串可以被索引取值但是不能被索引修改值
# 切片 [起始索引:结束索引:步长] 默认步长是 1 ---> 顾头不顾尾 [::-1] 字符串翻转
# 计算长度 len()
# 成员运算 判断某个字符是否在某个字符串中 in / not in
# 去除特殊字符 只能去除首尾两端的特殊字符  .strip() 默认去除两段的空格或者换行 .lstrip() 去除左侧 rstrip() 去除右侧
# 切分字符串 按照指定字符切分字符传 切分的字符会消失  默认按照空格切 .split("|") 切完之后的结果是一个列表
# 遍历字符串 for while
"""
data_str = "dream"
count = 0
while count < len(data_str):
    print(data_str[count])
    count += 1

for i in data_str:
    print(i)
"""
# 字符串重复 字符串 * 数字 让指定字符重复出现指定次数 并且 每一个字符首尾相连
# 大小写转换 将英文字符串转换为纯大写或纯小写的字符串 upper() lower()
# 首尾字符判断 判断某个字符是否以指定字符开头或结尾 .startswith() .endswith()
# 字符串格式化输出语法 %s '{}'.format() f"{}"
# 字符替换 用指定字符替换字符串中的某个字符 ''.replace(需要被替换的字符,替换进去的字符)
# 判断是否是整数格式的字符串 .isdigit()

# 【2】了解即可的内置方法
# find 查找指定字符在当前字符串中所在的索引位置 默认从左向右找 找到就返回索引找不到就返回 -1 只能照一次
# rfind 查找指定字符在当前字符串中所在的索引位置 默认从右向左找 找到就返回索引找不到就返回 -1 只能照一次
# index 查找指定字符在当前字符串中所在的索引位置 默认从左向右找 找到就返回索引找不到就报错
# rindex 查找指定字符在当前字符串中所在的索引位置 默认从右向左找 找到就返回索引找不到就报错
# count 统计指定字符在当前字符串中出现的次数
# center(基于原本字符串的长度,添加的字符) 居中显示 默认居中显示 并且 字符串的两侧会填充指定字符 如果是偶数 填充两侧相等 如果是奇数 默认以右侧优先填充
"""
data_str = "L"

print(data_str.center(len(data_str) + 2, '*'))  # *L*
print(data_str.center(len(data_str) + 3, '*'))  # *L**
print(data_str.center(len(data_str) + 3, '-'))  # -L--
"""
# ljust(基于原本字符串的长度,添加的字符) 左对齐显示 默认左对齐显示 并且 字符串的右侧会填充指定字符
# print("d".ljust(1+2, '*')) # d**
# rjust(基于原本字符串的长度,添加的字符) 右对齐显示 默认右对齐显示 并且 字符串的左侧会填充指定字符
# print("d".rjust(1+2, '*')) # **d
# zfill(基于原本字符串的长度) 以0填充至指定长度
# capitalize 首字母大写 一句英文短句的第一个单词的开头首字母大写
# title 首字母大写 一句英文短句的每一个单词的开头首字母大写
# swapcase 大小写翻转 让英文单词里面的大写转小写 小写转大写
