# # aaa = 1,2,3,4,5,6,[1,2,3,4],"aaa"
# # print(type(aaa[7]))
# # if "aa":
# #     print(1)

# print("-"*10 + "welcome to students management system"+"-"*10)
# name = input("please input your name:")
# age = int(input("please input your age:"))
# height = float(input("please input your height:"))
# weight = float(input("please input your weight:"))

# st_info = name, age, height, weight
# print("-"*10 + "load the information to the system"+"-"*10)
# print("-"*10 + f"name:{name},type:{type(name)}；age:{age},type:{type(age)}；height:{height},type:{type(height)}；weight:{weight},type:{type(weight)}"+"-"*10)
# name,*num_info = st_info
# if age <= 18:
#     print(f"{name} you're before the college")
# else:
#     print(f"{name} you're after the college")
# if height <= 1.7 and weight >= 70:
#     print(f"{name} bro you're a ball!!")
# elif height >=1.8 and weight <=60:
#     print(f"{name} bro you're a stick!!")
# else:
#     print(f"{name} bro you're a normal person(or a weird)!!")

# print("-"*10 + "see u next time!!"+"-"*10)


# a = input("type the num\n")
# b = input("type the sec num\n")
# print(f"{a}+{b}={int(a)+int(b)}")
# print(f"{a}-{b}={int(a)-int(b)}")
# print(f"{a}*{b}={int(a)*int(b)}")
# print(f"{a}/{b}={int(a)/int(b)}")

username = input("请输入用户名：")
password = input("请输入密码：")
if username == "张三" and password== "123":
    print("suc")
else:
    print("fail")
