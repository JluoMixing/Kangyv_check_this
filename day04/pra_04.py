# # # # # # # import math
# # # # # import random

# # # # # # # print(int(float(3.41)))
# # # # # # # print(int(float(3.61)))
# # # # # import getpass
# # # # # # a = 1234
# # # # # # a_list = list(str(a))
# # # # # # print(a_list)  
# # # # # # random.shuffle(a_list)
# # # # # # a = int(''.join(a_list))
# # # # # # print(a)

# # # # # score = [0,0]
# # # # # flag = True
# # # # # print("*"*20 + "LETS ROLLLLLLLLLLLLL!!" + "*"*20)
# # # # # while flag:
# # # # #     sign = getpass.getpass("请输入任意键继续游戏(输入q退出):\n ")
# # # # #     # sign = input("-可以输入q退出\n-或者输入任意键继续\n")
# # # # #     if sign == "q":
# # # # #         flag = False
# # # # #     else:
# # # # #         player = random.randint(1,6)
# # # # #         zhuang = random.randint(1,6)
# # # # #         if player > zhuang:
# # # # #             print(f"你的点数是{player},庄家的点数是{zhuang},玩家赢")
# # # # #             score[0] += 1
# # # # #         else:
# # # # #             print(f"你的点数是{player},庄家的点数是{zhuang},庄家赢")
# # # # #             score[1] += 1
# # # # #         print(f"目前的比分是: 玩家{score[0]} : 庄家{score[1]}")
# # # # # print(f"最终比分是: 玩家{score[0]} : 庄家{score[1]}")

# # # # l1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# # # # print(l1[5:1:-1])
# # # list_date = list("2026年12月8日14:29:42")
# # # print(list_date)
# # # year = ""
# # # month = ""
# # # day = ""
# # # hour = ""
# # # minute = ""
# # # second = ""
# # li1 = [1,2,3,4]
# # li1.insert(2,2.5)
# # print(li1)
# import getpass
# li = []
# while True:
#     temp = getpass.getpass("添加用户(输入q退出): ")
#     if temp == "q":
#         break
#     li.append(temp)
# # print(li)
# li1 = [1, 2, 3, 4, 5]
# li2 = ['a', 'b', 'c', 'd', 'e']
# zip_list = list(zip(li1, li2))
# for item in zip_list:
#     print(item)
#     print(type(item))

shopping_list = []  # 空的购物清单

print("=" * 40)
print("       🛒 购物清单管理系统       ")
print("=" * 40)
while 1:
    print("=========================================================================")
    print("1. 添加商品")
    print("2. 删除商品")
    print("3. 查看商品")
    print("4.统计商品数量")
    print("5.清空购物清单")
    print("6. 退出系统")
    choice = input("请选择操作: ")
    if choice == "1":
        item = input("请输入要添加的商品: ")
        shopping_list.append(item)
        print(f"已添加商品: {item}")
    elif choice == "2":
        item = input("请输入要删除的商品: ")
        if item in shopping_list:
            shopping_list.remove(item)
            print(f"已删除商品: {item}")
        else:
            print(f"商品 {item} 不在购物清单中")
            continue
    elif choice == "3":
        print("购物清单中的商品有:")
        index = 1
        for item in shopping_list:
            print(f"{index}. {item}")
            index += 1
    elif choice == "4":
        print(f"购物清单中共有 {len(shopping_list)} 件商品")
    elif choice == "5":
        shopping_list.clear()
        print("购物清单已清空")
    elif choice == "6":
        print("退出系统")
        break
