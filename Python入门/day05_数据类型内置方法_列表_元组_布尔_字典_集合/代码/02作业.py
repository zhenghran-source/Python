# -*-coding: Utf-8 -*-
# @File : 02作业 .py
# author: Chimengmeng
# blog_url : https://www.cnblogs.com/dream-ze/
# Time：2024/7/19
# 给定一个正确的年龄
# 让用户输入年龄
# 比对年龄
# 判断年龄是否正确并且给错误次数


# 分析流程
# 用户名和密码多次登录验证
# 【1】定义一个正确的用户名和密码、
# 【2】让用户输入用户名和密码
# 【3】比对用户输入的用户名和密码和原本的用户名和密码是否一致
# 【4】如果一致 提示登陆成功
# 【5】如果不一致 提示用户名或密码错误 并记录错误次数
# 【6】判断错误次数是否小于 3 次
# 【7】尝试第三次也失败的时候让用户选择是否继续输入
# 【8】如果继续输入就再给他三次 如果不继续 就结束整个流程


'''
# 【1】定义一个正确的用户名和密码
true_username_password = "dream|521"
# 【2】让用户输入用户名和密码
username = input("请输入用户名 :>>>> ").strip()
password = input("请输入密码(数字) :>>>> ").strip()
# 【3】比对用户输入的用户名和密码和原本的用户名和密码是否一致
# （1）对正确的用户名和密码进行切分
true_username, true_password = true_username_password.split("|")
# （2）判断当前密码是数字格式
if not password.isdigit():
    print(f"当前密码 {password} 格式不正确!")
# （3）判断用户名是否存在
if username != true_username:
    print(f"当前用户名 {username} 不存在!")
# （4）判断密码是否正确
elif int(password) != int(true_password):
    print(f"当前密码 {password} 不正确!")
# （5）用户名和密码正确登录成功
else:
    print(f"当前用户登录成功!")
# 【4】如果一致 提示登陆成功
# 【5】如果不一致 提示用户名或密码错误 并记录错误次数
# 【6】判断错误次数是否小于 3 次
# 【7】尝试第三次也失败的时候让用户选择是否继续输入
# 【8】如果继续输入就再给他三次 如果不继续 就结束整个流程

'''

# 【1】定义一个正确的用户名和密码
true_username_password = "dream|521"
try_count = 0
try_choices = 0
# 判断错误次数是否小于 3 次
while try_count < 4:
    # 如果不一致 提示用户名或密码错误 并记录错误次数
    try_count += 1
    if try_count == 4 and try_choices == 3:
        break
    # 尝试第三次也失败的时候让用户选择是否继续输入
    if try_count == 4:
        is_continue = input("请选择是否继续尝试 (y/n) :>>>> ").strip()
        # 如果继续输入就再 给他三次
        if is_continue.lower() == "y":
            try_count = 0
            try_choices += 3
            continue
        # 如果不继续 就结束整个流程
        else:
            print(f"欢迎大爷下次来玩 ~~~ ")
            break
    # 【2】让用户输入用户名和密码
    username = input("请输入用户名 :>>>> ").strip()
    password = input("请输入密码(数字) :>>>> ").strip()
    # 【3】比对用户输入的用户名和密码和原本的用户名和密码是否一致
    # （1）对正确的用户名和密码进行切分
    true_username, true_password = true_username_password.split("|")
    # （2）判断当前密码是数字格式
    if not password.isdigit():
        print(f"当前密码 {password} 格式不正确!")
        continue
    # （3）判断用户名是否存在
    if username != true_username:
        print(f"当前用户名 {username} 不存在!")
        continue
    # （4）判断密码是否正确
    elif int(password) != int(true_password):
        print(f"当前密码 {password} 不正确!")
        continue
    # （5）用户名和密码正确登录成功
    # 如果一致 提示登陆成功
    print(f"当前用户登录成功!")
    break
