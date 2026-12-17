# -*-coding: Utf-8 -*-
# @File : 04字符串的内置方法 .py
# author: Chimengmeng
# blog_url : https://www.cnblogs.com/dream-ze/
# Time：2024/7/17

# 【一】字符串的语法
# 变量名 = "字符"

# 【二】优先记住的内置方法
# 【1】字符串的拼接
# + 号可以进行字符串的拼接
print("1" + "2")
# 扩充 ''.join(可迭代类型) # 借助列表或者元组
print(''.join(["1", "2", "3"]))
# "字符"
print('|'.join(["1", "2", "3"]))
print('*'.join(["1", "2", "3"]))
print("-".join("dream"))
# 【2】字符串索引取值
# 正向索引 ：从0开始 从左向右
# 负向索引 ： 从 -1 开始 从右向左
print("dream"[0])
print("dream"[-1])
# 字符串可以索引取值但是不支持索引改值
# name = "dream"
# name[0] = "s"
# print(name) # 'str' object does not support item assignment

# 【3】切片
# 按照指定位置将某部分隔离出来
# "dream" --> "re"
# 字符串[索引] ---> 索引取值
# 字符串[索引1:索引2] ---> 根据索引区间将整体某部分切粒出来
# 顾头不顾尾
print("dream"[1:3])
# 字符串[起始索引:终止索引:步长] ---> 根据索引区间将整体某部分按照步长切离出来
print("dream"[1:4:2])

# d r e a m
# -5 -4 -3 -2 -1
print("dream"[-1:-3])
print("dream"[-3:-1])

# 字符串[::-1] 将整个字符串进行翻转
print("dream"[::-1])

# 【4】计算长度
# len(变量名)
print(len("dream"))  # 5

# 【5】成员运算
# 判断某个字符是否在某个成员内
# "dream" --> 判断 d 是否在 "dream"里面
print("d" in "dream")  # True

# 【6】去除特殊字符
# 一个字符串 "$dream$" ---> 将首尾的 $ 去除掉
print("$dream$".strip("$"))
# strip 默认值 是空格或者换行
data_str = "    dream     "
data_str_one = '''
dream 
dream
dream
'''
print(data_str)
print(data_str.strip())
print(data_str_one, len(data_str_one))
print(data_str_one.strip(), len(data_str_one.strip()))

# 控制左右去除的位置
# 去除左面的特殊字符
print("$dream$".lstrip("$"))  # dream$
# 去除右面的特殊字符
print("$dream$".rstrip("$"))  # $dream

# 【7】切分字符串
# 按照指定的分隔符将字符串进行切割 并且分隔符会消失
names = "dream|opp|oppp|hope"
print(names.split("|"))

user_pwd = "username:password"
username, password = user_pwd.split(":")
print(f"username :>>> {username}")
print(f"password :>>> {password}")

# 【8】遍历字符串
# for 循环遍历
# while 循环用索引取值

# 【9】字符串重复
# 字符串 * 数字

# 【10】大小写转换
name = "UserName"
# 将上面的单词转换为全大写
print(name.upper())
# 将上面的单词转换为全小写
print(name.lower())

# 【11】首尾字符判断
# "dream" 判断当前用户名是否以 d 开头 以 m 结尾
print("dream"[0] == "d")
print("dream"[-1] == "m")
print("dream".startswith("d"))
print("dream".endswith("m"))

# 【11】格式化输出语法
# %s
# '{}'.format()
# f"{a}"

# 【12】替换指定字符
# dream ---> d 替换成 a
name = "dream"
# name[0] = "a"
# 前面放需要被替换的内容,后面放替换进去的内容
print(name.replace("d", "a"))

# 【13】判断当前字符串是否是否符合整数类型
print("1".isdigit())

# 【三】了解的内置方法
# 【1】查找
# 在字符串中查找某个字符所在的索引位置
# （1）find
# 从左向右找 找到一个就返回索引位置 不会继续向后找
print("draeam".find("a"))

# 从右向左找 找到一个就返回索引位置 不会继续向前找
print("draeam".rfind("a"))

# 如果需要查找的字符在当前字符串中不存在 就会返回 -1
print("draeam".rfind("x"))

# （2）index
# 从左向右找 找到一个就返回索引位置 不会继续向后找
print("draeam".index("a"))

# 从右向左找 找到一个就返回索引位置 不会继续向前找
print("draeam".rindex("a"))

# 如果需要查找的字符在当前字符串中不存在 就会直接报错
# print("draeam".rindex("x"))

# 【2】统计当前字符在当前字符串中出现的次数
print("draeam".count("a"))  # 2

# 【3】填充
# （1）填充在两侧
# --dream--
# center(填充的数据长度[要基于原本的数据长度进行填充],需要填充的字符)
name = "dream"
print(name.center(len(name) + 2, "*"))

# 如果填充的长度是奇数， 优先填充右侧然后在填充左侧
print(name.center(len(name) + 3, "*"))

# （2）左对齐
# 左对齐使用的是 右边的 rjust
print(name.rjust(len(name) + 3, "-"))

# （3）右对齐
# 右对齐使用的是 左边的 ljust
print(name.ljust(len(name) + 3, "-"))

# （4）填充 0
# 默认使用 0 填充至指定的长度 并且是从左向右填充
print(name.zfill(len(name) + 3))

# 【4】首字母大写
# my name is dream.
sentence = "my name is dream."
print(sentence.capitalize())  # My name is dream.

# 【5】大小写翻转
# 全大写 .upper()
# 全小写 .lower()
# 让大写变小写 小写变大写
name = "UserName"
print(name.swapcase())

# 【6】让整句话的每一个单词首字母大写
# 每个单词要用空格隔开 否则不生效
sentence = "my name is dream."
print(sentence.title())  # My Name Is Dream.
sentence = "myname is dream."
print(sentence.title())  # My Name Is Dream.
