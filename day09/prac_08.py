# # # # help(sorted)
# # # names = ["张三", "澜", "欧阳修", "诸葛孔明"]
# # # sorted_names = sorted(names,key=lambda item:len(item),reverse=True)
# # # print(sorted_names)

# # def sum_all_time(num):
# #     return num + sum_all_time(num-1) if num > 1 else 1
# # print(sum_all_time(5))
# def func(num):
#     yield num * 2
#     yield num * 3

# for i in func(5):
#     print(i)

# 案例:
# 生成 300w个4位随机数
import random
import time

# 使用生成器函数
# 定义一个函数start_time = time.time()
def get_code(max_num):
    """
    根据传入的max_num 生成随机数,每次生成一个
    :param max_num: 最大随机数个数
    :return: 随机数
    """
    # 记录生成了多个随机数
    count = 0
    while count < max_num:
        yield random.randint(1000,9999)
        count += 1
# 调用
# 1.生成 生成器对象
g = get_code(3000000)
print([i for i in g])
