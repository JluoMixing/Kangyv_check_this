# # # class1 = ["小明","小红","小王"]
# # # class2 = ["小张","小红","小李"]
# # # print(set(class1) & set(class2))

# # text = "Hollo World! Python Is Fun!"
# # up_text = set()
# # for word in text:
# #     if word.isupper():
# #         up_text.add(word)
# # print(up_text)
# list1 = [1, 2, 3, 4, 5, 6]
# list2 = [4, 5, 6, 7, 8, 9]
# print({i for i in list1 if i % 2 == 0} & {j for j in list2 if j % 2 == 0})

# {

#     1:{
#         "a":1
#     },
#     2:{
#         "b":2
#     },
#     3:{
#         "c":{
#             3:"c"
#         }
#     }
# }
def is_num(num):
    try:
        float(num)
        return True
    except ValueError:
        return False

def add_num(num1, num2):
    if is_num(num1) and is_num(num2):
        return (float(num1)+float(num2))
    else:
        return None
print(add_num(1,"3"))
print(True + True)