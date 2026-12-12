# 1. 求1-2+3-4………+97-98+99-100的结果
result = 0
for i in range(1,101):
    if i % 2 == 0:
        result -= i
    else:
        result += i
        
print(result)   
# 2. 求15的阶乘
result = 1
for i in range(1, 16):
    result *= i
print(result)

# 3. 一张纸的厚度大约是0.08mm，对折多少次之后能达到珠穆朗玛峰的高度（8848.13⽶米）
thinkness = 0.08 / 1000
times = 0
while thinkness < 8848.13:
    thinkness *= 2
    times += 1
print(f"对折 {times} 次后能达到珠穆朗玛峰的高度")
# 4. 统计101~200中质数的个数，并且输出所有的质数
def is_prime(n):
    if n < 2:
        return False
    for j in range(2, int(n ** 0.5) + 1):
        if n % j == 0:
            return False
    return True
ct = 0
for i in range(101, 201):
    if is_prime(i):
        ct += 1
        print(i, end=" ")
print(f"\n101~200中质数的个数为: {ct}")


# 5. 输出9行内容:第1行输出1，第2行输出12，第3行输出123，以此类推，第9行输出123456789
res = ""
for i in range(1,10):
    res += str(i)
    print(res)

    
# 6. 编写一个程序：可以不断的输⼊数字，直到输入的数字是0时打印 over 后结束程序
while 1:
    num = int(input("请输入一个数字(输入0结束): "))
    if num == 0:
        print("over")
        break
# 7. 自定义一个数字列表，获取该列表中元素的最小值，注意: 自己实现，不能使用min函数
numbers = [5, 2, 8, 1, 9]
min_num = numbers[0]
for num in numbers:
    if num < min_num:
        min_num = num
print(f"列表中元素的最小值为: {min_num}")
# 选做练习

# ## 兴趣班报名费用统计

# 某兴趣班某天的报名数据用多个平行列表保存。每个列表长度相同，**相同下标对应同一条报名记录**:

# ```python
# ids = ["C001", "C002", "C003", "C004", "C005", "C006", "C007", "C008", "C009", "C010"]

# categories = ["艺术", "体育", "艺术", "艺术", "科技", "体育", "艺术", "科技", "艺术", "科技"]

# courses = ["绘画班", "篮球班", "书法班", "绘画班", "编程班", "篮球班", "书法班", "编程班", "绘画班", "编程班"]

# counts = [3, 5, 2, 4, 4, 3, 5, 2, 1, 2]

# fees = [30.0, 20.0, 15.0, 30.0, 10.0, 20.0, 15.0, 10.0, 30.0, 10.0]
# ```

# 字段含义依次为：

# ```text
# 报名编号、课程类别、课程名称、报名人数、每课时费用
# ```

# 请编写程序，使用**循环和列表操作**完成以下业务分析。
ids = ["C001", "C002", "C003", "C004", "C005", "C006", "C007", "C008", "C009", "C010"]

categories = ["艺术", "体育", "艺术", "艺术", "科技", "体育", "艺术", "科技", "艺术", "科技"]

courses = ["绘画班", "篮球班", "书法班", "绘画班", "编程班", "篮球班", "书法班", "编程班", "绘画班", "编程班"]

counts = [3, 5, 2, 4, 4, 3, 5, 2, 1, 2]

fees = [30.0, 20.0, 15.0, 30.0, 10.0, 20.0, 15.0, 10.0, 30.0, 10.0]

# ## 题目

# ### 1. 计算每条记录的总费用

# 总费用 = 报名人数 × 每课时费用。

# 请用循环计算每条记录的总费用，并把结果保存到一个新的平行列表 `total_fees` 中。

# 输出每条记录的编号和总费用，例如：

# ```text
# C001 90.0
# C002 100.0
# ...
# ```

# 最后输出 `total_fees`。
total_fees = []
for i in range(len(ids)):
    total_fee = counts[i] * fees[i]
    total_fees.append(total_fee)
    print(f"{ids[i]} {total_fee}")

print(total_fees)

# ---

# ### 2. 统计课程类别总费用

# 统计每个课程类别的总费用，并按总费用从高到低输出，格式例如：

# ```text
# 艺术：345.0元
# 体育：160.0元
# 科技：80.0元
# ```
art_total_fees = 0
pe_total_fees = 0
tec_total_fees = 0
for index, cate in enumerate(categories):
    current_fees = int(counts[index])*float(fees[index])
    if cate == "艺术":
        art_total_fees += current_fees
    elif cate == "体育":
        pe_total_fees += current_fees
    elif cate == "科技":
        tec_total_fees += current_fees

dic = {art_total_fees: "艺术",pe_total_fees:"体育", tec_total_fees:"科技"}
fees_list = [art_total_fees,pe_total_fees,tec_total_fees]
fees_list.sort()
for fee in fees_list:
    print(f"{dic[fee]}: {fee}元")







# ### 3. 统计热门课程

# 统计每个课程名称的总报名人数，同名课程合并。

# 找出总报名人数最高的课程名称和总人数。  
# 若有多门课程并列最高，需要全部输出。

# 要求使用两个平行列表保存统计结果，并用循环比较查找最高人数。

# 输出格式例如：

# ```text
# 绘画班，总人数 8
# 篮球班，总人数 8
# 编程班，总人数 8
# ```
course_list = []
count_lisit = []
for i in range(len(courses)):
    if courses[i] in course_list:
        idx = course_list.index(courses[i])
        count_lisit[idx] += counts[i]
    else:
        course_list.append(courses[i])
        count_lisit.append(counts[i])

max_count = count_list[0]
for count in count_list:
    if count > max_count:
        max_count = count

for j, count in enumerate(count_list):
    if count == max_count:
        print(f"{course_list[j]}，总人数 {count}")