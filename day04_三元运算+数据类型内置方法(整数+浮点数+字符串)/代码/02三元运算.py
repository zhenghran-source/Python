# -*-coding: Utf-8 -*-
# @File : 02三元运算 .py
# author: Chimengmeng
# blog_url : https://www.cnblogs.com/dream-ze/
# Time：2024/7/17

# 三元运算
# ● 三元表达式（三目运算符）能够简洁我们的代码
#   ○ 三元表达式其实是将if...else...判断语句的简化表达，代替很多if else
# ● 和if-else一样，只有一个表达式会被执行。
#   ○ 因此，三元表达式中的if和else可以包含大量的计算，但只有True的分支会被执行
# ● 在Java、C、JavaScript等语言中，他们的格式为：
# 返回布尔值的判断条件？为真时的结果：为假时的结果

# 在Python中
a, b = 10, 20

if a > b:
    print(a)
else:
    print(b)

# 三元表达式 优化代码
# 为真的结果 if 条件 else 条件为假的结果

print(a if a > b else b)

# 用到元组或者字典上
# a < b 布尔值 真 - 1 或 假 - 0
# (b, a) = (20 ,10)[1] ---> 10
# (b, a) = (20 ,10)[0] ---> 20
print((b, a)[a < b])

# a < b 布尔值 真 - True 或 假 - False
print({True: a, False: b}[a < b])

# 三元表达式只适用于简单的逻辑判断 而不能适用于复杂的逻辑判断
