# -*-coding: Utf-8 -*-
# @File : 04程序与用户交互 .py
# author: Chimengmeng
# blog_url : https://www.cnblogs.com/dream-ze/
# Time：2024/7/17

# 【一】什么是程序要与用户交互
# 就是人向代码中输入内容
# 代码运行结果输出内容

# 【二】为什么要交互
# 登陆某个网站的时候需要输入用户名和密码
# 代码如何知道你的用户名和密码正确与否 ---> 经过逻辑认证
# 程序向我们反馈登陆的结果

# 【三】如何交互
# 【1】用户输入内容
# input : 在 输入框内提示需要用户输入的信息
# username = input("username :>>>> ")  # 1
# password = input("password :>>>> ")  # 2

# 通过 input 语句输入的内容获取到的结果是字符串类型
'''
print(username, type(username))  # 1 <class 'str'>
print(password, type(password))
result = username + password  # 1 + 2 = 3
print(result)  # 12
'''

# 既然得到的事字符串的 1  ---> 转换成 数字类型的 1
# 数字类型  int 类型
# 只能转换符合整数类型的字符串
'''
username = int(username)
password = int(password)
result = username + password  # 1 + 2 = 3
print(result)
'''
# 【2】输出
# 就是 print 语句
print("Hello World")
# 打印变量
name = "dream"
print(name)
# 有一个默认参数 end="\n" \n 表示换行
print("dre\nam")
print(1,end="*")
print(2)
print(3)
