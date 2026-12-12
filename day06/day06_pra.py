# # # # # li = [[1,3],[2,3]]
# # # # # print(dict(li))
# # # # dic1 = {"a":111,"b":222}
# # # # print(dic1.setdefault("b",3))
# # # # print(dic1)
# # # li = [1,2,3]

# # # li.append(3)
# # # print(li)
# # dic1 = {"a":1, "b":2, "c":1}
# # k,v = dic1.popitem()
# # print(v)
# # print(dic1)
# a = ["a","b"]
# b = [1,2]
# print({k:v for k,v in zip(a,b)})
v1 = {"k1": 1, "k2": 2}
v2 = {"k2":22, "k3":33}
v1_key_list = v1.keys()
repeat_key = []
for key in v1_key_list:
    if key in v2:
        repeat_key.append(key)
v3 = v1 | v2
for r_key in repeat_key:
    new_value = []
    new_value.append(v1[r_key])
    new_value.append(v2[r_key])
    v3[r_key] = new_value
print(v3)