# ## 二、编程题 

# ### 题目1（lambda + map/filter）
# 编写代码：
# 给定列表 `data = [1, -3, 6, -2, 9, -5, 7]`
# 1. 使用`map`+lambda，把列表每一个元素求平方，打印处理后列表；
# 2. 使用`filter`+lambda，筛选出列表中大于0的数字，打印筛选后的列表。
data = [1, -3, 6, -2, 9, -5, 7]
map_data = list(map(lambda x:x**2,data))
print(map_data)
filter_data = list(filter(lambda x:x>0,data))
print(filter_data)
# ### 题目2（递归）
# 使用**递归函数**实现：计算 2的n次方。
# > 公式：$2^n= 2 * 2^{n\(2^n= 2 * 2^{n‑1}\)1}$，基线条件：n=0 返回1。
# 要求：
# ```
# 输入：3
# 输出：8
# 输入：5
# 输出：32
# ```
def two_sqr_n(n):
    try:
        if n < 0:
            raise ValueError
        return 2*two_sqr_n(n-1) if n>0 else 1
    except ValueError:
        print("请输入大于或等于0的数字")
print(two_sqr_n(3))
print(two_sqr_n(5))
# ### 题目3（异常处理）
# 编写程序：循环接收用户输入两个整数，做除法计算。
# 要求捕获2种异常：
# - `ValueError`：用户输入不是数字，提示：`请输入合法整数！`
# - `ZeroDivisionError`：除数为0，提示：`除数不能为0！`
# 用户输入`q`就结束程序。

# 示例运行效果：
# ```
# 请输入被除数：10
# 请输入除数：0
# 除数不能为0！
# 请输入被除数：abc
# 请输入合法整数！
# 请输入被除数：q
# 程序结束
# ```

while 1:
    s1 = input("请输入被除数：").strip()
    if s1 == "q":
        print("程序结束")
        break

    try:
        a = int(s1)
        s2 = input("请输入除数：").strip()
        if s2 == "q":
            print("程序结束")
            break

        b = int(s2)
        print(a / b)

    except ValueError:
        print("请输入合法整数！")
    except ZeroDivisionError:
        print("除数不能为0！")

# ---

# ## 三、综合大题
# ### 题目：学生成绩简易管理
# 需求：
# 1. 有学生数据列表：
# ```python
student_list = [
    {"name":"小明","score":88},
    {"name":"小红","score":72},
    {"name":"小刚","score":95},
    {"name":"小丽","score":66}
]
# ```
# 2. 功能：
# ① 使用`sorted`结合**lambda表达式**，按照`score`分数**降序**排序，输出排序后的全部学生；
# ② 封装函数`get_avg(stu_list)`，计算所有学生平均分并返回结果；
# ③ 增加异常处理：函数内部判断，如果传入不是列表，抛出捕获异常，返回`None`并打印提示："传入参数必须是列表类型"；
# ④ 调用函数打印平均分，格式：`学生平均分为：XX.XX`。

# > 提示：注意处理分数求和，异常使用try except。

sorted_list = list(sorted(student_list,key=lambda item:item["score"],reverse=True))
for stu in sorted_list:
    print(f"姓名：{stu['name']}，分数：{stu['score']}")

def get_avg(stu_list):
    try:
        if not isinstance(stu_list, list):
            raise TypeError

        if len(stu_list) == 0:
            return 0.0
        try:
            total_score = 0
            for stu in stu_list:
                if not (isinstance(stu['score'],int) or isinstance(stu['score'],float)):
                    raise TypeError("非数字")
                total_score += stu['score']
                
            
            return total_score / len(stu_list)
        except TypeError:
            print("学生分数必须是数字")
    except TypeError:
        print("传入参数必须是列表类型")
        return None


avg_score = get_avg(student_list)
if avg_score is not None:
    print(f"学生平均分为：{avg_score:.2f}")
