# # # # for i in range(97,123):
# # # #     print(chr(i),end=" ")

# # # a = "123"
# # # print(callable(a))
# # # def b():
# # #     return 3

# # # c = lambda x:x+1
# # # print(callable(b))
# # # print(callable(c))
# # info = {
# #     "hadoop": {
# #         'id': 10,
# #         'age': 119
# #     },
# #     "root": {
# #         'id': 20,
# #         'age': 29
# #     },
# #     "seven": {
# #         'id': 9,
# #         'age': 9
# #     },
# #     "admin": {
# #         'id': 11,
# #         'age': 139
# #     },
# # }
# # res_list = list(info.items())
# # print(res_list)

# import random

# num = random.randint(1,200)
# while 1:
#     try:
#         guess = input("请输入数字或者q退出")
#     except Exception as e:
#         pritn(e)
#         print("输入有误重新输入")
#         continue
#     else:
#         if guess == "q":
#             print(f"正确答案{num}")
#             break
#         else:
#             try:
#                 guess = int(guess)
#             except Exception as e:
#                 print(e)
#                 continue
#             else:

#                 if guess > num:
#                     print("小一点")
#                 elif guess < num:
#                     print("大一点")
#                 else:
#                     print("OKKKKKKKKKKKKKKKKKKKK")
#                     break
                
with open(r"G:\python_project\day10\data\test.txt","a+",encoding="utf-8") as f:
    f.write("abcd")
    f.seek(0)
    print(f.read())
