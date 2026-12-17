# -*-coding: Utf-8 -*-
# @File : 08作业 .py
# author: Chimengmeng
# blog_url : https://www.cnblogs.com/dream-ze/
# Time：2024/7/19

# 【一】多用户登录注册
# 【1】用户可以注册
# 校验当前用户是否注册过 如果注册过就让他去登录
# 如果当前听用户没有注册过就允许注册
# 【2】用户可以登陆
# 先校验用户是否存在
# 如果存在就允许登陆
# 否则就提示让用户去注册

# 【提供思路】
# 想要校验用户是否存在 ---> 需要知道原来的用户有哪些
'''
data_info = [
    {"username": "dream", "password": "521"},
    {"username": "ze", "password": "521"},
    {"username": "meng", "password": "521"}
]

username = input(":>>>")
name_list = []
for i in data_info:
    # i :  {"username": "dream", "password": "521"},
    name_list.append(i["username"])
if username  in name_list:
    ...
'''

'''
data_list = [
    "dream|521", "opp|666", "poo|888"
]
name_list = []
for i in data_list:
    username,password = i.split("|")
    name_list.append(username)
    
if username  in name_list:
    ...
'''

'''
data_info = {
    "dream": {
        "username": "dream",
        "password": "521"
    }
}
username = input(":>>>")
data_info.get(username)
'''

# 【二】作业做一个简易的员工管理系统
# 有一个数据来存储所有的员工信息
data_info = {
    "00001": {
        "name": "dream",
        "age": 18,
        "hobby": ["music", "run"]
    },
    "00002": {
        "name": "dream",
        "age": 18,
        "hobby": ["music", "run"]
    },
    "00003": {
        "name": "dream",
        "age": 18,
        "hobby": ["music", "run"],
        "role": "admin"
    }

}

# 【1】添加员工 ---> 加一个权限 只有管理员才能添加员工
# 【2】查看员工信息
# （1）查看所有员工信息
# （2）查看指定员工的员工信息 让用户输入ID 找用户 / 让用户输入用户名找 用户
# 【3】删除员工信息
# （1）删除所有员工信息
# （2）删除指定员工的员工信息
# 【4】修改员工信息
# 管理员才能修改员工信息

