# -*-coding: Utf-8 -*-
# @File : 07循环结构 .py
# author: Chimengmeng
# blog_url : https://www.cnblogs.com/dream-ze/
# Time：2024/7/17

# 循环结构：重复执行代码直至代码达到某个条件才会终止

# 循环结构 while

'''
while 终止条件:
    代码
# 让 while 里面的代码一直执行 执行到 符合 终止条件 的时候自动终止循环
#
'''

'''
count = 0

while count < 5:
    print(count)
    count += 1
'''

# 【1】关键字 range
# int 转换符合数字类型字符串
# （1）生成一个 指定区间的数字列表
print(range(1, 5))  # range(1, 5)
print(list(range(1, 5)))  # [1, 2, 3, 4]
print(tuple(range(1, 5)))  # (1, 2, 3, 4)
print(set(range(1, 5)))  # {1, 2, 3, 4}

# （2）重复执行代码 执行次数
'''
print("你好")
print("你好")
print("你好")
'''

# range(起始数字,结束数字)
# range 结束的数字是取不到 顾头不顾尾
for i in range(0, 3):
    print(i)
    print("你好")

# range 如果第一个位置的参数不写 默认就是 0
for i in range(3):
    print(i)
    print("你好")

# 【2】continue
# 搭配 while 循环使用
# 在while循环内部 如果当前条件满足的时候不需要执行跳过即可
count = 0

while count < 5:
    count += 1
    # 当count = 3的时候不打印3 其他的打印
    # continue ： 让当前while循环跳出本次循环
    if count == 3:
        print(f"已跳出本次循环 {count}")
        continue
    else:
        print(count)
# 【3】break关键字
# 当程序循环执行达到某一条件的时候就想结束整个程序

count = 0

while count < 5:
    count += 1
    # 当count = 3的时候不打印3 其他的打印
    # continue ： 让当前while循环跳出本次循环
    if count == 3:
        print(f"已跳出本次循环 {count}")
        continue
    elif count == 4:
        # 当count = 4的时候 结束整个程序
        print(f"已结束循环 {count}")
        break
    else:
        print(count)

# 【标志位】
count = 0
tag = True
while tag:
    count += 1
    # 当count = 3的时候不打印3 其他的打印
    # continue ： 让当前while循环跳出本次循环
    if count == 3:
        print(f"已跳出本次循环 {count}")
        continue
    elif count == 4:
        # 当count = 4的时候 结束整个程序
        print(f"已结束循环 {count}")
        # break
        tag = False
    else:
        print(count)

# 【死循环】
# while 的循环条件一直为真的时候就会一直循环执行
# while 内部的代码
# 在写代码的时候应该避免出现死循环
while True:
    print(1)
