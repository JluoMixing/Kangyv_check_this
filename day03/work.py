# 1. 从控制台输入一个数，判断一个数是否能被3整除
num = int(input("请输入一个整数: "))
if num % 3 == 0:
    print(f"{num} 能被3整除")
else:
    print(f"{num} 不能被3整除")
# 2. 从控制台输入一个数，判断一个数是否能同时被5和8整除
num = int(input("请输入一个整数: "))
if num % 5 == 0 and num % 8 == 0:
    print(f"{num} 能同时被5和8整除")
else:
    print(f"{num} 不能同时被5和8整除")
# 3. 模拟玩骰子游戏，根据骰子点数决定什么惩罚【例如：1.跳舞，2.唱歌....】
dice = int(input("请输入骰子点数(1-6): "))
if dice == 1:
    print("跳舞")
elif dice == 2:
    print("唱歌")
elif dice == 3:
    print("做俯卧撑")
elif dice == 4:
    print("唱跳")
elif dice == 5:
    print("背着101大厦做俯卧撑")
else:
    print("背着101大厦唱跳")
# 4. 从控制台输入一个年份，判断该年是否是闰年，是闰年的条件: 能被4整除但是不能被100整除或者能够被400整除的年
year = int(input("请输入一个年份: "))
if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
    print(f"{year} 是闰年")
else:
    print(f"{year} 不是闰年")
# 5. 定义两个变量保存一个人的身高和体重，编程实现判断这个人的身材是否正常! 
#        公式: 体重(kg)/身高(m)的平方值 在18.5 ~ 24.9之间属于正常。
height = float(input("请输入身高(米): "))
weight = float(input("请输入体重(公斤): "))
bmi = weight / (height ** 2)
if 18.5 <= bmi <= 24.9:
    print(f"身材正常，BMI值为: {bmi:.2f}")
else:
    print(f"身材不正常，BMI值为: {bmi:.2f}")
# 6. x 为 0-99 取一个数,y 为 0-199 取一个数,如果 x>y 则输出 x， 如果 x 等于 y 则输出 x+y，否则输出y
x = int(input("请输入一个0-99的整数: "))
y = int(input("请输入一个0-199的整数: "))
if x > y:
    print(x)
elif x == y:
    print(x + y)
else:
    print(y)
# 7. 从控制台输入三个数，输出较大的值
num_list = []
for i in range(3):
    num = int(input(f"请输入第 {i + 1} 个数: "))
    num_list.append(num)
print(f"较大的值是: {max(num_list)}")
# 8. 从控制台输入一个三位数，如果是水仙花数就打印“是水仙花数”，否则打印“不是水仙花数”，例如：153 = 1的三次方 + 5的三次方 + 3的三次方，则153是水仙花数
num = input("请输入一个三位数: ")
if len(num) == 3 and num.isdigit():
    sum_of_cubes = sum(int(digit) ** 3 for digit in num)
    if sum_of_cubes == int(num):
        print(f"{num} 是水仙花数")
    else:
        print(f"{num} 不是水仙花数")
# 9. 从控制台输入一个五位数，如果是回文数就打印“是回文数”，否则打印“不是回文数”，例如：11111   12321   12221
num = input("请输入一个五位数: ")
if num == num[::-1]:
    print(f"{num} 是回文数")
else:
    print(f"{num} 不是回文数")
# 选做题:
# 设计用户登录系统,用户输入用户名和密码登录
# 要求:
# 1.用户可以自行决定是否退出登录
# 2.如果用户输错5次自动退出
# 3.给用户一个提示,显示已经输入账号密码的次数
print("*"*20 + "欢迎使用登录系统" + "*"*20)

exit_flag = 5

while exit_flag > 0:
    username = input("请输入用户名(输入q退出系统): ")
    if username == "q":
        print("退出登录系统")
        break
    password = input("请输入密码: ")
    if username == "admin" and password == "123456":
        print("登录成功")
        break
    else:
        exit_flag -= 1
        print(f"用户名或密码错误,您已经输入了 {5 - exit_flag} 次,您还有 {exit_flag} 次机会")

