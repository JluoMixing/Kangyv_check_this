# # # # # # with open("test.txt","w+b") as f:
# # # # # #     f.write("张三".encode("utf-8"))

# # # # # # with open("test.txt","r",encoding="utf-8") as f :
# # # # # #     print(f.read())

# # # # # with open("test.txt","rt",encoding="utf-8") as f:
# # # # #     text = f.readlines()
# # # # #     print(text)
# # # # #     f.seek(0)
# # # # #     for line in f:
# # # # #         print(line)


# # # # def count_col_and_len(file_path):
# # # #     with open(file_path,"rt",encoding="utf-8") as f:
# # # #         sum_len = 0
# # # #         line_count = 0
# # # #         for line in f:
# # # #             line_count += 1
# # # #             sum_len += len(line.strip())
# # # #         return sum_len,line_count

# # # # file_path = "./test.txt"
# # # # sum_len, line_count = count_col_and_len(file_path=file_path)
# # # # print(f"行数为{line_count},总字符数为{sum_len}")

# # # with open("test1.txt","w+",encoding="utf-8") as f1:
# # #     f1.write("aaaaa")
# # #     f1.seek(0)
# # #     print(f1.read())

# # import json
# # # dic1 = {
# # #     "aa":1,
# # #     "bb":2,
# # #     "cc":[
# # #         {"aa":1},
# # #         {"bb":2}
# # #     ]
# # # }
# # # with open("json_test.json","x+",encoding="utf-8") as f:
# # #     json.dump(dic1,f,ensure_ascii=False,indent=4)

# # # with open("json_test.json","r",encoding="utf-8") as f:
# # #     print(f.read()[1:18].strip())
# # #     f.seek(0)
# # #     content = f.read()
# # #     dic1 = json.loads(content)
# # #     print(dic1["name"])
# # data = [[1,2],[3,4]]
# # import csv
# # with open("test.csv","w+",encoding="utf-8") as f:
# #     writer = csv.writer(f)
# #     writer.writerow(["aa","bb"])
# #     writer.writerows(data)
# #     reader = csv.reader(f)
# #     f.seek(0)
# #     next(reader)
# #     for row in reader:
# #         print(row)

# # import os
# # def is_dir_or_file(path):
# #     if not os.path.exists(path):
# #         print("资源/目录不存在")
# #     else:
# #         if os.path.isdir(path):
# #             print("目录")
# #         else:
# #             os.path.isfile(path)
# #             print("文件")

# # is_dir_or_file("./day09/prac_08.py")
# import os
# def find_python_file(path):
#     file_list = os.listdir(path)
#     python_list = [file for file in file_list if file.endswith(".py")]
#     print(f"有{len(python_list)}个python文件")

# find_python_file('./day11')
import os
import sys
file_path = os.path.join("D:\\","Desktop")

sys.path.append(file_path)
import xiangboran
