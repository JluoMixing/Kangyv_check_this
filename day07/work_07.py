# 1.封装一个函数 验证一个年是否是闰年
# 闰年的条件：1. 能被4整除但是不能被100整除
#           2. 能被400整除
#         条件1和条件2 满足一个即可

def is_runyear(y):
    if y % 400 == 0 or (y % 4 ==0 and y%100 !=0):
        return True
    else:
        return False
if is_runyear(int(input("输入年份"))):
    print("是闰年")
else:
    print("不是闰年")


# 2.封装一个函数 获取指定月的天数
# 注意： 闰年和平年下  2月份的天数是不一样的

def day_of_month(y, month):
    to_month = [1,3,5,7,8,10,12]
    if month in to_month:
        return 31
    else:
        if month == 2:
            if y % 400 == 0 or (y % 4 ==0 and y%100 !=0):
                return 29
            else:
                return 28
        else:
            return 30
y = int(input("输入年份"))
m = int(input("输入月份"))
print(f"指定月的天数为{day_of_month(y,m)}")

# 3.封装一个函数 获取指定月所属的季节
# 3、4、5春季 6、7、8夏季 9、10、11秋季  12、1、2冬季

def get_season(month):
    if month in (3, 4, 5):
        return "春季"
    elif month in (6, 7, 8):
        return "夏季"
    elif month in (9, 10, 11):
        return "秋季"
    elif month in (12, 1, 2):
        return "冬季"
    else:
        return "无效月份"
print(f"指定月的季节为{get_season(int(input("输入指定月份")))}")

# 4.封装一个函数 验证指定数是否是质数
# 注意：质数：在大于1的自然数中，除了1和它本身以外不再有其他因数的自然数。
def is_zhi(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


num = int(input("请输入一个整数："))
if is_zhi(num):
    print("是质数")
else:
    print("不是质数")

is_zhi(75)
is_zhi(11)

# 5.封装一个函数 验证一个数是否是回文
# 回文： 颠倒过来 与 自身数据一样的称为回文  例如 111  121  1221 12321
def is_huiwen(num):
    num = str(num)
    if num == num[::-1]:
        return True
    else:
        return False
num = input("请输入一个数字")
if is_huiwen(num):
    print("是回文")
else:
    print("不是回文")

# 6.封装一个函数，获取多个数中的最大值和平均值
def get_max_n_avg(*args):
    if not args:
        return None, None
    return max(args), sum(args) / len(args)

raw_input = input("请输入多个数字用空格隔开: ").split()
num_list = [float(x) for x in raw_input]

max_value, avg_value = get_max_n_avg(*num_list)

print(f"最大值为: {max_value}")
print(f"平均值为: {avg_value}")
# 7.封装一个函数 获取多个数中的平均值并统计其中高于平均数的值个数
def get_avg_n_higherthanavg(*args):
    avg_value = sum(args) / len(args)
    count = 0
    for num in args:
        if num > avg_value:
            count += 1
    return avg_value, count


raw_input = input("请输入多个数字用空格隔开: ").split()
num_list = [float(x) for x in raw_input]
avg_v, count = get_avg_n_higherthanavg(*num_list)
print(f"平均值为{avg_v},高于平均数的个数为{count}")