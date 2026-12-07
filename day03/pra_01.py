# # # ==============================
# # # 🎮 限定游戏购买验证系统
# # # 综合知识点：算术、赋值、关系、逻辑、成员、身份运算
# # # ==============================

# # print("=" * 40)
# # print("   欢迎来到「星际探险」限定游戏商店   ")
# # print("=" * 40)

# # # 1.输入用户信息
# # username = input("请输入用户姓名：")
# # age = int(input("请输入您的年龄："))
# # points = int(input("请输入您的积分："))
# # balance = float(input("请输入您的账户余额："))

# # # 2.预定义游戏的限制,年龄,积分要求
# # GAME_PRICE = 198       # 游戏价格（常量，全大写）
# # REQUIRED_AGE = 16      # 最低游玩年龄
# # REQUIRED_POINTS = 1000 # 最低积分要求
# # BLACKLIST = ["hack001", "cheater007"] # 黑名单用户
# # TEST_ACCOUNT = "admin" # 内部测试账号（用于身份运算演示）

# # # 3.身份验证,如果是内部用户,直接放行,如果是普通用户,校验年龄,积分,账号余额
# # if username is TEST_ACCOUNT:
# #     print("内部账号!")
# #     print("购买成功！游玩愉快～")
# # else:
# #     # 各种校验
# #     # 成员运算：黑名单校验
# #     if username in BLACKLIST:
# #         print("抱歉，您已被列入黑名单，无法购买该游戏。")
# #     # 关系运算 + 逻辑运算：年龄、积分、余额综合校验
# #     elif age < REQUIRED_AGE:
# #         print(f"抱歉，您的年龄未满 {REQUIRED_AGE} 岁，无法购买该游戏。")
# #     elif points < REQUIRED_POINTS:
# #         print(f"抱歉，您的积分不足，需要至少 {REQUIRED_POINTS} 积分。")
# #     elif balance < GAME_PRICE:
# #         print(f"抱歉，您的账户余额不足，游戏价格为 {GAME_PRICE} 元。")
# #     else:
# #         # 赋值运算 + 算术运算：扣款、扣积分
# #         balance -= GAME_PRICE
# #         points -= REQUIRED_POINTS
# #         print("购买成功！游玩愉快～")
# #         print(f"剩余余额：{balance:.2f} 元，剩余积分：{points}")
# sum_num = 0
# for i in range(1,101):
#     sum_num += i
#     print(f"当前数字：{i}，当前和：{sum_num}")
# print(sum_num)
# sum_num = 0
# for i in range(1,10001):
#     sum_num += i
# print(sum_num)
# num = 100
# num_list = []
# while num>0:
#     if num%2!=0:
#         num_list.append(num)
#         print(num)
#     num -= 1

for front_num in range(1,10):
    for back_num in range(1,front_num+1):
        print(f"{front_num}*{back_num}={front_num*back_num}",end="\t")
    print()