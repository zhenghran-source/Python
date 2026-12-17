# -*-coding: Utf-8 -*-
# @File : 06流程控制语句 .py
# author: Chimengmeng
# blog_url : https://www.cnblogs.com/dream-ze/
# Time：2024/7/17

# 【一】什么是流程控制语句
# 就是程序在运行过程中控制流程的语句
# 程序到了 10：00 发邮件通知上班
# 17：30 发邮件通知下班

# 【二】流程控制的三种方式
# 顺序结构 ----> 按照顺序执行代码
# 分支结构 ----> 有条件约束，达到了某个条件才会执行代码
# 循环结构 ----> 循环执行代码

# 【三】顺序结构
# 【1】程序按照顺序依次执行代码，一句接一句的执行
# 我们平常写的代码都是顺序结构
print("a")
print("b")
print("c")

# 【四】分支结构
# 【1】分支结构式程序在运行过程中达到某一条件才会执行代码的结构

# 【2】单分支结构
#  程序在运行过程中，如果达到了某个条件，就会执行该条件下的代码
'''
score = 89
if score >= 90:
    print(f"优秀")
'''

# 【3】双分支结构
# 程序在运行过程中有两个条件 要么达到条件一 执行条件一的代码
# 要么达到条件二 执行条件二的代码
'''
if 条件1:
    ...
else:
    ...
'''

'''
score = 60
if score >= 90:
    print(f"优秀")
else:
    print(f"还需努力")
'''

# 【3】多分支结构
# 程序在运行过程中有多个条件进行约束和判断
# 当程序执行遇到某一个条件就执行当前条件下的代码
'''
if 条件一:
    条件1执行的代码
elif 条件二:
    条件2执行的代码
elif 条件三:
    条件3执行的代码
else:
    上面所有条件均不符合的代码
'''
'''
age = 20
if 28 >= age >= 18:
    if age == 20:
        print(f"请注意节制")
    print(f"当前已成年可以看爱情动作片")
elif 38 >= age >= 28:
    print(f"当前已成熟可以看 日本 爱情动作片")
elif 48 >= age >= 38:
    print(f"当前已成熟可以看 韩国 爱情动作片")
elif 58 >= age >= 48:
    print(f"当前已成熟可以看 大陆 爱情动作片")
else:
    print(f"身体不行就别看了!好好休息!")
'''

# true_username = "dream"
# true_password = "521"


# 登录注册练习
# 让用户输入 用户名和密码
# 比对用户名和密码是否正确
# 正确打印登陆成功
# 失败就打印登陆失败 并且告诉用户是用户名失败了还是密码失败了

true_username = "dream"
true_password = 521

username = input("请输入用户名:")
password = input("请输入密码:")

# 理想状态下 用户只输入数字
password = int(password)

if username != true_username:
    print(f"当前输入的用户名错误")
elif password != true_password:
    print(f"当前输入的用户名错误")
elif username != true_username and password != true_password:
    print(f"当前输入的用户名和密码错误")
else:
    print(f"登陆成功")
