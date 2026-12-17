# Name = "dream"
# print(Name[0])



# sentence_four = "my name is %s ,my age is %s"
# print(sentence_four % (18, "dream"))
# print(sentence_four % ("hope", 28))


# # 打印 my name is name ,my age is age ,my hobby is hobby

# data_info = ["hope","dream","opp",[
#     18,19,20,["reading","swimming"]
# ]]

# name_age = {"dream", 18}
# name, age = {"dream", 18}
# print(name, age)


# num_set = {1, 2, 3, 4, 5,1,1,1,1,1}
# print(num_set,type(num_set))

# dream_set = {"d","r","e","a","m"}
# print(dream_set, type(dream_set))

# set_list = {True}
# print(set_list, type(set_list))

# # 集合运算
# # 并集：将两个集合中的元素都放到一个集合中
# # 交集：将两个集合中共有的元素放到一个集合中
# # 差集：属于第一个集合、但不属于第二个集合的元素。有方向性，A - B 和 B - A 结果不同
# # 补集：在某个全集中的元素，但不在该集合中的元素（需先定义全集）

# # 向集合中添加元素
# print("--------------------")
# name_set = {"dream", "opp"}
# name_set.add("hobby")
# print(name_set)

# # 集合中删除元素
# name_set.remove("opp")
# print(name_set)

# # 集合运算
# set_a = {1,2,3,4,5,6}
# set_b = {4,5,6,7,8,9}
# # 并集(1,2,3,4,5,6,7,8,9)
# print(set_a.union(set_b))

# # 交集  4,5,6
# print(set_a.intersection(set_b))

# # 差集 
# # 1,2,3
# print(set_a.difference(set_b))
# # 7,8,9
# print(set_b.difference(set_a))


# 八大数据类型
'''
整型    int     1
浮点型  float   1.0
字符串  str     "dream"
列表    list    [1,2,3,4]       有序，可变
元组    tuple   (1,2,3,4)       有序，不可变
字典    dict    {key: "dream"}
集合    set     {1,2,3,4}       去重，无序，不可变
布尔    bool    True  False


'''

# print("-------------------------------")

# username = input("username :>>> ")
# password = input("password :>>> ")

# print(username, type(username))
# print(username, type(password))

# result = username + password
# print(result, type(result))

# username = int(username)
# password = int(password)

# print(username, type(username))
# print(password, type(password))


# print("dre\nam")
# print(1,end="*")
# print(2)
# print(3)


# print("基本运算符----------------------")
# 基本运算符
# + - * / % ** //
# a = 10 
# b = 3

# print(a + b)    # 13
# print(a - b)    # 7
# print(a * b)    # 30
# print(a / b)    # 3.33333333333
# print(a % b)    # 1
# print(a ** b)   # 1000
# print(a // b)   # 3

# print("比较运算符-----------------------------")
# # 比较运算符
# # > ≥ ＜ ≤ ==  !=
# print(a > b) 
# print(a >= b)
# print(a < b)
# print(a <= b)
# print(a == b)
# print(a != b)

# print("赋值运算符------------------------")
# # 赋值运算符
# # += -= *= /= %= **= //=
# a = 10 
# b = 3

# a += b
# # a = a+b
# print(a) # 13

# a -= b
# # a = a - b
# print(a) # 10

# a *= b
# # a = a * b
# print(a,type(a)) # 30

# a /= b
# # a = a / b 
# print(a,type(a))    # 10.0

# a %= b
# # a = a % b
# print(a) # 1

# a **= b
# # a = a ** b
# print(a) # 1

# a //= b
# # a = a // b
# print(a) # 0

# # 交叉赋值
# a = 10
# b = 3

# print(a)
# print(b)
# a, b = b, a
# print(a)
# print(b)

# 解压赋值
# num_list = [1, 2, 3]
# a, b, c = num_list
# print(a)
# print(b)
# print(c)

# 逻辑运算符
# 与 或 非
# and or not
# a = 10
# b = -10
# print(a > 0 and b < 0)          # True
# print(a > 0 and b > 0)          # False
# print(a > 0 or b < 0)           # True
# print(a > 0 or b > 0)           # True
# print(not a < 0)                # True
# print(10 > 0 and 5 > 0 and 3 < 0)   # False
# print(10 > 0 and 5 > 0 or 3 < 0)     # True
# print(10 > 0 or 5 > 0 or 3 < 0)     # True

# # 运算优先级 ： not > and > or
# print(3 > 4 and 4 > 3 or 1 == 3 and 'x' == 'x' or 3 > 3)        # False
# #      False      True      False      True         False
# #            False     or          False      or  False 


# print(3 > 4 and (4 > 3 or 1 == 3) and ('x' == 'x' or 3 > 3))
# #      假     and          真        and        真
#                         # 假

# # 成员运算
# num_list = [1, 2, 3]
# print(1 in num_list)
# print(6 in num_list)
# print(6 not in num_list)

# source = 80
# if source > 90:
#     print("优秀")
# else:
#     print("还需努力")


age = 20

if 18 <= age <= 28:
    if age == 20:
        print("请注意节制")
    print("当前已成年，可以看爱情动作片")
elif 28 <= age <= 38:
    print("当前已成熟，可以看日本爱情动作片")
elif 38 <= age <= 48:
    print("当前已成熟，可以看韩国爱情动作片")
elif 48 <= age <= 58:
    print("当前已成熟，可以看欧美爱情动作片")
else:
    print(f"身体不行就别看了!好好休息!")