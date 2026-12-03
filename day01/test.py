print("==============================")
print("      Python 基础语法实验")
print("==============================\n")

print("hello world")
print("hello world2")
print("scott")
print("scott", "smith")
print("scott", "smith", sep="-")
print("scott", "smith", end=" ")
print("hello")

print()

name = "张三"
print(name)
print(f"我叫：{name}")

age = 20
print(f"我的姓名是：{name}，我的年龄是：{age}")

print()

name = input("请输入你的姓名：")
age = int(input("请输入你的年龄："))

print(f"你的姓名是：{name}，你的年龄是：{age}")
print(type(name))
print(type(age))
print(age + 1)
print(f"年龄是{age + 1}")

print()

print(123)
print(123 + 1)
print(123 - 1)
print(123 * 2)
print(123 / 2)
print(9 % 2)
print(2 ** 8)

print("hello")
print("I'm jack")

text = """锄禾日当午，
汗滴禾下土"""
print(text)

print(1 < 2)
print(3 < 2)
print(True)
print(False)
print(1 == 2)

print(3.14)
print(3 / 2)
print(type(3 / 2))

print()

Name = "张三"
name = "李四"
print(Name)
print(name)

_age = 18
my_age = 19
name2 = "张三"

print(_age)
print(my_age)
print(name2)

import keyword
print(keyword.kwlist)

str_ = "abc"
print(str_)

print()

username = input("请输入用户名：")

if username == "张三":
    print(f"恭喜{username}，登录成功")
else:
    print(f"你的输入有误，账号错误{username}")

print()

student_name = input("请输入学生姓名：")
student_age = int(input("请输入学生年龄："))
student_score = float(input("请输入学生成绩："))

print(f"姓名：{student_name}")
print(f"年龄：{student_age}")
print(f"成绩：{student_score}")

if student_score >= 60:
    print("成绩：及格")
else:
    print("成绩：不及格")

print("实验结束！")
