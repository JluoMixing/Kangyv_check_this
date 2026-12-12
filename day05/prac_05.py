# # li1 = [str(i) for i in range(1, 10) if i % 2 == 0]
# # print(li1)
# a = [[10,20], 2, 3]
# b = a[:] # 切片是浅拷贝
# a[0][0] = 99
# print(a is b)
# print(id(a) , id(b))
# print(a)
# print(b)
data = '张三|admin123|zhangsan@163.com'
user_name = input("name")
user_code = input("code")
if user_name == data.split("|")[0] and user_code == data.split("|")[1]:
    print(111)
else:
    print(222)