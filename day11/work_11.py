import json
import os
import random
import sys


def check_root(rname, rpw):
    if rname.strip() == "admin" and rpw.strip() == "admin":
        return True
    else:
        return False


def init_info():
    data_dir = "data"
    info_path = os.path.join(data_dir, "info.json")
    os.makedirs(data_dir, exist_ok=True)
    if not os.path.exists(info_path):
        with open(info_path, "w", encoding="utf-8") as f:
            json.dump([], f, ensure_ascii=False, indent=4)
    return info_path


def load_info(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_info(file_path, info_data):
    with open(file_path, "w+", encoding="utf-8") as f:
        json.dump(info_data, f, ensure_ascii=False, indent=4)


def gen_uid(info_data):
    mid_list = []
    for item in info_data:
        mid_list.append(item["mid"])
    while True:
        mid = random.randint(10000, 99999)
        if mid in mid_list:
            continue
        break
    return mid


def add_info(file_path, info_data, name, sex, age):
    new_info_dict = {
        "mid": gen_uid(info_data),
        "name": name,
        "sex": sex,
        "age": age,
    }
    info_data.append(new_info_dict)
    save_info(file_path, info_data)
    return new_info_dict


def del_info(file_path, info_data, mid):
    """按会员编号(mid)删除会员信息，删除成功返回 True，否则返回 False。"""
    for idx, item in enumerate(info_data):
        if item.get("mid") == mid:
            info_data.pop(idx)
            save_info(file_path, info_data)
            return True
    return False


def show_info(info_data):
    """查看所有会员信息。"""
    if not info_data:
        print("\n暂无会员信息。")
        return
    print("\n--- 会员信息列表 ---")
    print(f"{'编号(mid)':<12} {'姓名':<12} {'性别':<8} {'年龄':<6}")
    print("-" * 42)
    for item in info_data:
        print(f"{item['mid']:<12} {item['name']:<12} {item['sex']:<8} {item['age']:<6}")
    print("-" * 42)


def sort_by_age_desc(file_path, info_data):
    """按年龄降序排序并持久化保存。"""
    info_data.sort(key=lambda item: item.get("age", 0), reverse=True)
    save_info(file_path, info_data)
    return info_data


def show_menu():
    """打印操作菜单。"""
    print("\n========== 会员管理系统 ==========")
    print("1. 添加会员信息")
    print("2. 删除会员信息")
    print("3. 查看会员信息")
    print("4. 按年龄降序排序")
    print("5. 退出")
    print("==================================")


def handle_add(file_path, info_data):
    """处理添加会员的输入交互。"""
    name = input("请输入会员姓名: ").strip()
    if not name:
        print("姓名不能为空。")
        return
    sex = input("请输入会员性别(男/女): ").strip()
    if sex not in ("男", "女"):
        print("性别只能输入“男”或“女”。")
        return
    age_str = input("请输入会员年龄: ").strip()
    if not age_str.isdigit() or int(age_str) <= 0:
        print("年龄必须是正整数。")
        return
    created = add_info(file_path, info_data, name, sex, int(age_str))
    print(f"添加成功！会员编号为：{created['mid']}")


def handle_delete(file_path, info_data):
    """处理删除会员的输入交互。"""
    if not info_data:
        print("当前没有会员信息可删除。")
        return
    mid_str = input("请输入要删除的会员编号(mid): ").strip()
    if not mid_str.isdigit():
        print("会员编号必须为数字。")
        return
    if del_info(file_path, info_data, int(mid_str)):
        print("删除成功。")
    else:
        print("未找到该会员编号。")


def main():
    rname = input("请输入管理员账号: ")
    rpw = input("请输入管理员密码: ")
    if not check_root(rname, rpw):
        print("登录失败，账号或密码错误！")
        return

    print("登录成功！")
    file_path = init_info()
    info_data = load_info(file_path)

    while True:
        show_menu()
        op = input("请输入操作编号(1-5): ").strip()
        if op == "1":
            handle_add(file_path, info_data)
        elif op == "2":
            handle_delete(file_path, info_data)
        elif op == "3":
            show_info(info_data)
        elif op == "4":
            sort_by_age_desc(file_path, info_data)
            print("已按年龄降序排序：")
            show_info(info_data)
        elif op == "5":
            save_info(file_path, info_data)
            print("已退出系统。")
            sys.exit(0)
        else:
            print("输入无效，请输入 1 到 5 之间的编号。")


if __name__ == "__main__":
    main()