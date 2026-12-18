
# class Lib:
#     cate = 0

#     def __init__(self,name,author,hive):
#         self.name = name
#         self.author = author
#         self.hive = hive
#         Lib.cate += 1

#     def show(self):
#         print(f"图书{self.name},作者{self.author},库存还剩{self.hive}")

#     @classmethod
#     def modify_cate(cls,num):
#         cls.cate = num

#     @staticmethod
#     def intro():
#         print("="*20)

# if __name__ == '__main__':
#     b1 = Lib('海底','laoser','15')
#     b2 = Lib("两万里","jl",16)
#     b1.show()
#     b2.show()
#     print(Lib.cate)
#     Lib.modify_cate(30)
#     print(Lib.cate)
#     Lib.intro()

class Company:
    total_emp = 0
    emp_list = []
    comp_name = "强盛集团"

    def __init__(self,name,dep):
        self.name = name
        self.dep = dep
        Company.total_emp += 1
        Company.emp_list.append(self.name)

    def check_on(self):
        print(f"{self.name}打卡上班！")

    @classmethod
    def comp_info(cls):
        print(f"公司名称：{cls.comp_name},当前员工总数：{cls.total_emp}")

    @staticmethod
    def show_info(info_list):
        info = ";".join(info_list)
        print(info)
if __name__ == '__main__':

    e1 = Company("laoser", "研发部")
    e2 = Company("小张", "市场部")

    # 1. 测试实例方法（员工个人行为）
    e1.check_on()
    e2.check_on()

    # 2. 测试类方法 & 查看花名册（公司整体信息）
    Company.comp_info()
    print("员工花名册：", Company.emp_list)

    # 3. 测试静态方法（通用工具）
    msg = ["明天大检查", "明天穿正装"]
    Company.show_info(msg)