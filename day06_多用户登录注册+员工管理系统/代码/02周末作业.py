# -*-coding: Utf-8 -*-
# @File : 02周末作业 .py
# author: Chimengmeng
# blog_url : https://www.cnblogs.com/dream-ze/
# Time：2024/7/22

# 【一】登录注册
# 多用户的登陆和注册

menu = '''
############ 功能菜单 ############
            1.注册
            2.登陆
            3.退出
############ 功能菜单 ############
'''

# 声明数据存储位置
user_data = {}

while True:
    # 【1】打印功能菜单
    print(menu)
    # 【2】用户输入功能ID
    func_id = input("请输入功能ID :>>>> ").strip()
    # 【3】判断当前功能ID是否是整数
    if not func_id.isdigit():
        print(f"当前功能ID非法!")
        continue
    func_id = int(func_id)
    # 【4】判断用户输入的功能ID是否存在
    if func_id not in [1, 2, 3]:
        print(f"当前功能ID不存在！")
        continue
    # 【5】进入到登陆或者注册逻辑中
    if func_id == 1:
        print(f"欢迎来到注册功能!")
        # （1）让用户输入用户名和密码
        username = input("请输入用户名 :>>>> ").strip()
        password = input("请输入密码 :>>>> ").strip()
        # （2）判断当前用户是否存在 如果不存在才能注册
        if user_data.get(username):
            print(f"当前用户{username} 已存在!请登录!")
            continue
        # 判断密码必须是三位
        if len(password) != 3:
            print("密码长度必须为3位!")
            continue
        # 判断密码必须包含数字 / 包含大小写字母
        num_list = []
        for i in range(0, 10):
            num_list.append(str(i))
        # num_list= ["1","2","3"]
        # password = "123"
        _data = {}
        # {"1":1}
        for i in password:
            # i : 1
            if i in num_list:
                _data[i] = 1
        if len(_data) == 0:
            print("密码必须包含数字!")
            continue
        # （3）注册用户信息
        user_data[username] = {
            "username": username,
            "password": password
        }
        print(f"当前用户 {username} 注册成功!")
    elif func_id == 2:
        print(f"欢迎来到登陆功能!")
        # （1）让用户输入用户名和密码
        username = input("请输入用户名 :>>>> ").strip()
        password = input("请输入密码 :>>>> ").strip()
        # （2）判断当前用户是否存在 如果存在才能继续登陆
        if username not in user_data.keys():
            print(f"当前用户{username}不存在!请先注册!")
            continue
        # （3）取出当前用户的用户名和密码进行登陆
        if password != user_data[username]["password"]:
            print(f"当前用户 {username} 密码错误!")
        else:
            print(f"登录成功!")
