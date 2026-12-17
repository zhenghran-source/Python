# -*-coding: Utf-8 -*-
# @File : 03八大基本数据类型 .py
# author: Chimengmeng
# blog_url : https://www.cnblogs.com/dream-ze/
# Time：2024/7/17

# 【一】学习变量的目的
# 为了在程序运行过程中，能够保存一些数据供后续的代码使用

# 【二】学习基本数据类型的目的
# 基本数据类型是Python中最基本的
# 也是最重要的数据类型

# 【三】八大基本数据类型
# 【1】数字类型
# 整数类型 int
# 浮点数类型 float
# 【2】字符串类型 str
# 【3】列表类型 list
# 【4】字典类型 dict
# 【5】元组类型 tuple
# 【6】布尔类型 bool
# 【7】集合类型 set

# 【一】数字类型
# 【1】整数类型 int
# 语法：变量名 = 整数值
age = 18
print(age, type(age))  # 18 <class 'int'>
# 主要功能：进行算数运算

# 【2】浮点数类型
# 语法：变量名 = 浮点数值(小数值)
salary = 100.23
print(salary, type(salary))  # 100.23 <class 'float'>
# 主要功能：为了更加精确的表示某个数据，可以进行算数运算

# 浮点数和整数可以运算但是精确度会发生变化
# print(3.11 + 1)
# 4.109999999999999

# 【二】字符串类型
# 用来表示一些常用的文本信息
# 名字 住址 ...
name = "dream"
print(name, type(name))  # dream <class 'str'>

# 语法：四种
# 一 单引号包裹的字符
# 二 双引号包裹的字符
# 三 三个双引号包裹的字符
# 四 三个单引号包裹的字符

# 【1】可以索引取值
# 字符串的每一个元素都有自己的索引下表
# 正向索引 ： 从 0 开始 从左向右
# 反向索引 ： 从 -1 开始 从右向左

# 字符串[索引下标]

# 【2】数学运算
# 字符串 + 字符串 = 字符串首尾拼接
# 字符串 * 数字 = 字符串重复出现数字次数

# 【3】字符串的格式化输出语法
# （1） %s 站位
# "my name is %s" % ("dream")
# %s 表示任意的文本类型 如果不是文本类型也可以被转换为文本
# %d 表示站位的是整数
# %f 表示站位的是浮点数
# %x 表示站位的是十六进制
# （2）format格式化输出
# "my name is {}".format("dream")
# 上面只能按照位置传递参数
# 可以按照关键字传递参数
# "my name is {name}".format(name="dream")
# （3） f" {name} "
# 在字符串的最前面 + f 在字符串的里面用 大括号站住位置 放变量名

# 【三】列表类型
# 当我们需要存储多个学生名字的时候，如果用字符串 字符串不好讲每一个名字取出来
# 列表里面可以存储多个相同类型的变量值或者不同类型也可以

# 语法：变量名 = [元素1, 元素2, 元素3, ...]
# 【1】索引取值
# 列表的每一个元素都有自己的索引下表
# 正向索引 ： 从 0 开始 从左向右
# 反向索引 ： 从 -1 开始 从右向左

# 列表[索引下标]

# 列表如果嵌套了很多层，只需要清楚地知道么一个元素的下表按下表不断取值即可

# 【四】字典类型
# 上面的列表 可以放多个值但是 这些值 没有标志
# 为每一个值增加上必要的说明
# 语法 ： 在大括号{} 中以键值对的方式存储的变量名和变量值

# {"key":"value"}
# key : 一般是对 value的描述性信息 建议大家 键 都是用字符串类型或者是数字类型
# value 是对键的补充 真正的数据

# {"name":"dream","age":18}

# 字典可以索引取值吗？

num_list = [1, 2, 3]
print(num_list[0])
data = {
    "name": "dream",
    "age": 18
}

# 字典[值] 按照键去字典中取值 字典中如果没有这个件就会报错
# 字典.get(键) 按照键去字典中取值 字典中如果没有这个键 就会返回 None
# print(data[0])

info = {
    'name': 'Dream',
    'addr': {
        '国家': '中国',
        'info': [666, 999, {'编号': 466722, 'hobby': ['read', 'study', 'music']}]
    }
}
print(f'''
    my name is {info.get("name")}
    my 国家 is {info.get("addr").get("国家")}
    my luck_num is {info.get("addr").get("info")[0], info.get("addr").get("info")[1]}

''')

# 【五】布尔类型
#  布尔类型 只有两个值 True 和 False
# 就是用来表示逻辑的对与错的两个值
# 用于判断 / 循环 ...
# 语法 变量名 = True / False

# 在Python中为真 True
# 除了假的情况以外的其他情况都是真的
# 1.数字1
# 2.True
# 3.非空的字符串 ...
print(bool(1))
print(bool(True))
print(bool(" "))

# 在Python中为假 False
# 1.False
# 2.0
# 3.空的变量 (空的字符串 / 空的 列表 / 空的字典 ... )
print(bool(False))
print(bool(0))
print(bool(""))
print(bool([]))
print(bool({}))

# 字符串中有空格 也被算作是 真
print(bool(" "))  # True

# 【六】元组类型
num_list = [1, 2, 3]
print(num_list[0])
num_list[0] = 999
print(num_list)

# ● 元组（tuple）是一种不可变的序列类型，类似于列表，用于存储多个有序元素。
# ● 元组与列表的主要区别在于元组的元素不能被修改、删除或添加，是不可变的数据类型。
# ● 元组通常用于存储相关联的数据，保持数据的完整性。

# num_tuple = (1,2,3)
# num_tuple[0] = 999 # 'tuple' object does not support item assignment

# 字符串 如果后面加了一个 ,

name = "dream",
name_tuple = ("dream")
name_tuple = (1)
print(name, type(name))  # ('dream',) <class 'tuple'>
print(name_tuple, type(name_tuple))  # dream <class 'str'>

# 总结
# 当元组中只有一个元素的时候要加 ,
# 如果是字符串或者整数类型的时候加上  , 就变成了元组类型

# 元祖按照位置解包
name_age = ("dream", 18)
name, age = ("dream", 18)
print(name, age)

# 【七】集合类型
#  集合（set）是一种无序且不重复的数据类型
#  用于存储多个无序且不重复的元素。
# 语法：以单个元素的形式在大括号中存储数据
num_set = {1, 2, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 11, 1}
print(num_set, type(num_set))  # {1, 2, 3} <class 'set'>

dream_set = {"d", "r", "e", "a", "m"}
print(dream_set)

# 当集合中的类型是数字类型的时候顺序一般不会被打乱
# 但是如果集合中的类型是字符串 就会被打乱

# 集合里面不能放 列表 或者 元祖 和 字典
set_list = {True}

# 集合运算：并交叉补

# 并集：将两个集合中的元素都放到一个集合中
# 交集： 两个集合共有的元素放到一个集合中
# 差集： 两个集合中独有的元素放到一个集合中
# 补集： 两个集合中独有的元素放到一个集合中

# 【1】向集合中添加元素
print("--------")
name_set = {"dream", "opp"}
name_set.add("oppp")
# 【2】集合中删除元素
# 按照指定的值删除指定元素
name_set.remove("opp")

# 【3】集合运算
set_a = {1, 2, 3, 4, 5, 6}
set_b = {4, 5, 6, 7, 8, 9}
# （1）并集
print(set_a.union(set_b))
# （2）交集
print(set_a.intersection(set_b))
# （3）差集
print(set_a.difference(set_b))

print(name_set)
