# 基础编程题:
# 1.已知字典 dic = {"k1": "v1", "k2": "v2", "k3": "v3"}，实现以下功能
dic = {"k1": "v1", "k2": "v2", "k3": "v3"}
# a.遍历字典 dic 中所有的key
for key in dic.keys():
    print(key)
# b.遍历字典 dic 中所有的value
for val in dic.values():
    print(val)
# c.循环遍历字典 dic 中所有的key和value
for key, val in dic.items():
    print(f"key:{key},value:{val}")
# d.添加一个键值对"k4","v4",输出添加后的字典 dic
dic["k4"] = "v4"
print(dic)

# e.删除字典 dic 中的键值对"k1","v1",并输出删除后的字典 dic
del dic["k1"]
print(dic)
# f.删除字典 dic 中 'k5' 对应的值，若不存在，使其不报错，并返回None
dic.pop("k5",None)
print(dic)
# g.获取字典 dic 中"k2"对应的值
v2 = dic.get("k2")
print(v2)
# h.已知字典dic2 = {'k1':"v111",'a':"b"} 编写程序，使得dic2 = {'k1':"v111",'k2':"v2",'k3':"v3",a':"b"}
dic2 = {'k1':"v111",'a':"b"}
last_key,last_value = dic2.popitem()
dic2.setdefault("k2","v2")
dic2.setdefault("k3","v3")
dic2.setdefault(last_key,last_value)
print(dic2)
# 2.已知列表list1 = [11,22,11,33,44,55,66,55,66],统计列表中每个元素出现的次数，生成一个字典，结果为{11:2,22:1.....}
list1 = [11,22,11,33,44,55,66,55,66]
uni_li = list(set(list1))
dic3 = {}
for num in uni_li:
    val = list1.count(num)
    dic3[num] = val
print(dic3)


# 3.图书借阅册数录入与统计
# 业务背景： 某图书馆需要录入一批图书的借阅册数，并进行简单统计。由于借阅记录登记后不允许随意篡改，因此这批数据使用元组保存。
# 已知初始数据：
books = ("《西游记》", "《水浒传》", "《三国演义》", "《红楼梦》")
counts = (85, 92, 78, 87)

# 书名和借阅册数分别用两个元组保存，且按位置一一对应。
# 要求： 完成以下功能：

# 1.遍历打印每本书和借阅册数，格式：《西游记》：85册；
for book, count in zip(books, counts):
    print(f"{book}:{count}册")
# 2.演示单元素元组的坑：分别定义 ("《朝花夕拾》") 和 ("《朝花夕拾》",)，打印它们的 type；
b1 = ("《朝花夕拾》")
b2 = ("《朝花夕拾》",)
print(type(b1),type(b2))
# 3.新增一本书 "《朝花夕拾》"，册数 88。由于元组不可变，不能 append，要求：

#  用 tuple([...]) 把列表转成元组后拼接到 books；

new_books = tuple(list(books)+["《朝花夕拾》"])
print(new_books)
#  用 tuple(表达式 for ...) 生成器表达式转成元组后拼接到 counts；
count_li = list(counts)
count_li.append(88)
new_counts = tuple(i for i in count_li)
print(new_counts)
# 4.将 "《三国演义》" 的册数从 78 改为 82。元组不能直接改，要求用生成器表达式 tuple(82 if c == 78 else c for c in counts) 重建；
counts = tuple(82 if c == 78 else c for c in counts)
print(counts)
# 5.删除 "《水浒传》" 的信息。元组没有 pop，要求：

# 先用 index() 找到位置，取出被删除的册数并打印；
idx = books.index("《水浒传》")
del_num = counts[idx]
print(f"被删除的册数为{del_num}")
# 再用切片 books[:i] + books[i+1:] 重建 books 和 counts；
books = books[:idx] + books[idx+1:]
counts = counts[:idx] + counts[idx+1:]
print(books,counts)
# 6.统计并打印：

# 总书目数（len）；
print(len(books))
# 平均借阅册数（保留 1 位小数）；
sum = 0
for num in counts:
    sum += num
avg = sum / len(books)
print("平均借阅数%.1f" %avg)
# 借阅册数最多的书名和册数（用 zip(books, counts) 循环比较）。
max_book = ""
max_count = 0
for book, count in zip(books,counts):
    if count > max_count:
        max_count = count
        max_book = book
print(f"借阅册数最多：{max_book} {max_count}册")
# 参考输出：

# text
# 《西游记》：85册
# 《水浒传》：92册
# 《三国演义》：78册
# 《红楼梦》：87册
# <class 'str'>
# <class 'tuple'>
# 删除《水浒传》的借阅册数：92
# 总书目数：4
# 平均借阅册数：85.5
# 借阅册数最多：《朝花夕拾》 88册

# 中级编程题
# 1.已知如下列表students，在列表中保存了6个学生的信息，根据要求完成下面的题目
students = [
{'name': '小花', 'age': 19, 'score': 90, 'gender': '女', 'tel':
'15300022839'},
{'name': '明明', 'age': 20, 'score': 40, 'gender': '男', 'tel':
'15300022838'},
{'name': '华仔', 'age': 18, 'score': 90, 'gender': '女', 'tel':
'15300022839'},
{'name': '静静', 'age': 16, 'score': 90, 'gender': '不明', 'tel':
'15300022428'},
{'name': 'Tom', 'age': 17, 'score': 59, 'gender': '不明', 'tel':
'15300022839'},
{'name': 'Bob', 'age': 18, 'score': 90, 'gender': '男', 'tel':
'15300022839'}
]
# a.统计不及格学生的个数
count = 0
for i in students:
    if i['score'] < 60:
        count += 1
print(f"不及格的学生个数为{count}")
# b.打印不及格学生的名字和对应的成绩
for i in students:
    if i['score'] < 60:
        print(f"不及格学生{i['name']},成绩{i['score']}")
# c.统计未成年学生的个数
count = 0
for i in students:
    if i['age'] < 18:
        count += 1
print(f"未成年学生个数：{count}")
# d.打印手机尾号是8的学生的名字
count = 0
for i in students:
    if i['tel'][-1] == 8:
        print(f"手机尾号是8的学生{i['name']}")
# e.打印最高分和对应的学生的名字
idx = 0
max_score = 0
for i in range(len(students)):
    if students[i]['score'] > max_score:
        idx = i
        max_score = students[i]['score']
print(f"最高分为{max_score},学生名字{students[idx]['name']}")
    
# f.删除性别不明的所有学生
list2 = []
for i in students:
    if i['gender'] == "不明":
        continue
    else:
        list2.append(i)
print(list2)
# 2.完成下列需求
dict_list = [
{"科目":"政治","成绩":98}, 
{"科目":"语文", "成绩":77}, 
{"科目":"数学", "成绩":99}, 
{"科目":"历史", "成绩":65}
]
# 去除列表中成绩小于70的字典 
# 结果为： [{"科目":"政治", "成绩":98}, {"科目":"语文", "成绩":77}, {"科目":"数学", "成绩":99}]

dict_list[:] = [item for item in dict_list if item["成绩"] >= 70]
print(dict_list)